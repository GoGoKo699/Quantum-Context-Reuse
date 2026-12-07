"""Small finite checks for repeated sampling from a Walsh phase state."""

from itertools import combinations, product
from fractions import Fraction
from math import comb
from random import Random

import numpy as np


def walsh_table(n):
    return np.array(
        [[1 - 2 * ((x & s).bit_count() % 2) for x in range(n)] for s in range(n)],
        dtype=np.int64,
    )


def fork_sample(n, k):
    support = Random(20261205 + n + k).sample(range(n), k)
    table = walsh_table(n)
    rows = table[support]
    # Overall sign reversal preserves the optimized norm.
    signs = np.array([(1, *tail) for tail in product((-1, 1), repeat=k - 1)])
    sums = signs @ rows
    scores = np.abs(sums).sum(axis=1)
    best = int(scores.argmax())
    phase = np.where(sums[best] >= 0, 1, -1)
    coefficients = (table @ phase) / n
    probabilities = coefficients**2
    assert np.isclose(probabilities.sum(), 1)
    l1 = np.abs(coefficients[support]).sum()
    # Maximizing over a and f in either order gives the same value.
    assert np.isclose(l1, scores[best] / n)
    mass = probabilities[support].sum()
    distinct = (1 - (1 - probabilities[support])**k).sum()
    assert l1*l1 >= k/2 - 1e-12
    assert distinct >= (1 - np.exp(-1))*k/4 - 1e-12
    print(f"N={n:3} k={k:2} L1={l1:.6f} mass={mass:.6f} "
          f"distinct={distinct:.6f} distinct/k={distinct/k:.6f}")


def parity_span(n, copies):
    reachable = {0}
    for _ in range(copies):
        reachable = {mask ^ (1 << index) for mask in reachable for index in range(n)}
    predicted = sum(comb(n, j) for j in range(copies % 2, min(n, copies) + 1, 2))
    assert len(reachable) == predicted
    # Compress identical tensor-product columns for all 2**n choices of signs.
    # The resulting degree-parity monomials are unnormalized orthogonal characters.
    kept = sorted(reachable)
    table = walsh_table(1 << n)[:, kept]
    assert np.array_equal(table.T @ table, (1 << n) * np.eye(predicted))
    print(f"N={n:3} copies={copies:2} span={predicted}")


def timed_signed_moments():
    # With two registers over eight sites the amplitudes times sqrt(32)
    # have integer magnitudes: two for the empty label and one for each pair.
    labels = [0] + [(1 << i) | (1 << j) for i, j in combinations(range(8), 2)]
    tuple_counts = np.zeros(256, dtype=np.int64)
    for first, second in product(range(8), repeat=2):
        tuple_counts[(1 << first) ^ (1 << second)] += 1
    magnitudes = np.array([2] + [1] * 28, dtype=np.int64)
    assert np.array_equal(tuple_counts[labels], 2 * magnitudes**2)
    assert np.count_nonzero(tuple_counts) == len(labels) == 29

    characters = walsh_table(256)
    columns = characters[:, labels] * magnitudes
    pair_difference = np.bitwise_xor.outer(labels, labels)
    for left, right in product(range(4), range(4, 8)):
        edge = (1 << left) | (1 << right)
        direct = columns.T @ (characters[:, edge, None] * columns)
        predicted = 256 * np.outer(magnitudes, magnitudes) * (pair_difference == edge)
        assert np.array_equal(direct, predicted)
        assert np.count_nonzero(direct) == 14
    print("Two-copy early readout: 29 parity labels and 16 exact signed moments")


def parity_peel(n, copies):
    counts = {0: 1}
    for _ in range(copies):
        prev = counts
        counts = {}
        for mask, multiplicity in prev.items():
            for i in range(n):
                next_mask = mask ^ (1 << i)
                counts[next_mask] = counts.get(next_mask, 0) + multiplicity
    prev_ids = sorted(prev)
    ids = sorted(counts)
    peel = np.zeros((len(prev_ids), n, len(ids)))
    for r, mask in enumerate(prev_ids):
        for i in range(n):
            parent = mask ^ (1 << i)
            peel[r, i, ids.index(parent)] = (prev[mask] / counts[parent])**0.5
    matrix = peel.reshape(-1, len(ids))
    assert np.allclose(matrix.T @ matrix, np.eye(len(ids)))
    for x in range(1 << n):
        sign = lambda mask: 1 - 2 * ((mask & x).bit_count() % 2)
        cache = np.array([sign(a) * (counts[a] / n**copies)**0.5 for a in ids])
        rest = np.array([sign(a) * (prev[a] / n**(copies - 1))**0.5 for a in prev_ids])
        extracted = np.array([sign(1 << i) / n**0.5 for i in range(n)])
        assert np.allclose((matrix @ cache).reshape(-1,n), np.outer(rest, extracted))
    print(f"peel N={n} copies={copies} rows={len(prev_ids)*n} columns={len(ids)}")


def complex_fourier(n, support):
    # Real signs respect the binary-input alphabet even for a complex readout.
    # Brute-force all 2**(n-1) sign strings, mod global sign.
    signs = np.array([(1, *tail) for tail in product((-1, 1), repeat=n - 1)])
    coefficients = np.fft.fft(signs, axis=1) / n
    scores = np.abs(coefficients[:, support]).sum(axis=1)
    chosen = coefficients[int(scores.argmax())]
    probabilities = np.abs(chosen)**2
    k = len(support)
    assert np.isclose(probabilities.sum(), 1)
    assert np.allclose(probabilities[1:], probabilities[:0:-1])
    distinct = (1 - (1 - probabilities[support])**k).sum()
    print(f"DFT N={n} S={support} max_L1={scores.max():.7f} "
          f"mass={probabilities[support].sum():.7f} distinct={distinct:.7f}")


def empirical_pair(numerator, l):
    samples = range(len(numerator))
    p = [Fraction(v, sum(numerator)) for v in numerator]
    bootstrap = {(i, j): Fraction() for i in samples for j in samples}
    for history in product(samples, repeat=l):
        weight = Fraction(1, l*l)
        for outcome in history:
            weight *= p[outcome]
        for i, j in product(history, repeat=2):
            bootstrap[i, j] += weight
    tv = sum(abs(mass - p[i]*p[j]) for (i,j), mass in bootstrap.items()) / 2
    expected = (1 - sum(mass*mass for mass in p)) / l
    assert tv == expected
    print(f"pair numerators={numerator} L={l} TV={tv}")


if __name__ == "__main__":
    for n, k in ((8, 3), (16, 4), (16, 5), (32, 7), (32, 8), (64, 9), (128, 11)):
        fork_sample(n, k)
    for n, copies in ((4, 1), (4, 2), (4, 3), (4, 4), (4, 6), (8, 2), (8, 3), (8, 4)):
        parity_span(n, copies)
    timed_signed_moments()
    parity_peel(4, 3)
    parity_peel(6, 2)
    complex_fourier(12, [1, 3, 4])
    empirical_pair([1, 2, 5], 4)
    empirical_pair([2, 3, 4, 6], 3)
    empirical_pair([1, 1], 1)
