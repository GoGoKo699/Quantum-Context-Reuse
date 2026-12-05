"""Finite checks for the Gold-phase decoder and its query-map calibration.

Run with Python 3 and NumPy. The training loop observes only sampled
ordinary output indices, never a mask coefficient or a probability table.
"""

from itertools import combinations
from random import Random

import numpy as np


IRREDUCIBLE = {3: 0b1011, 5: 0b100101, 7: 0b10000011}


def gf_tables(n):
    size = 1 << n
    modulus = IRREDUCIBLE[n]

    def multiply(a, b):
        total = 0
        while b:
            if b & 1:
                total ^= a
            b >>= 1
            a <<= 1
            if a & size:
                a ^= modulus
        return total

    mul = np.array([[multiply(i, j) for j in range(size)] for i in range(size)])
    trace = []
    for i in range(size):
        value = i
        total = 0
        for _ in range(n):
            total ^= value
            value = mul[value, value]
        assert total in (0, 1) and value == i
        trace.append(total)
    return mul, np.array(trace)


def row_reduce(rows, n):
    basis = [0] * n
    for value in rows:
        for bit in range(n - 1, -1, -1):
            if not (value >> bit & 1):
                continue
            if basis[bit]:
                value ^= basis[bit]
            else:
                basis[bit] = value
                break
    return [value for value in basis if value]


def apply_linear(columns, query):
    total = 0
    for i, column in enumerate(columns):
        if query >> i & 1:
            total ^= column
    return total


def verify(n):
    size = 1 << n
    rng = Random(3119 + n)
    mul, trace = gf_tables(n)
    cubes = [mul[mul[i, i], i] for i in range(size)]
    assert len(set(cubes)) == size
    walsh = 1 - 2 * trace[mul]
    assert np.array_equal(walsh @ walsh.T, size * np.eye(size))
    masks = 1 - 2 * trace[mul[:, cubes]]
    amplitudes = masks @ walsh.T
    intensities = amplitudes * amplitudes
    assert intensities[0, 0] == size**2 and not intensities[0, 1:].any()
    radicals = [0] * size
    for beta in range(1, size):
        candidates = [u for u in range(1, size) if mul[beta, cubes[u]] == 1]
        assert len(candidates) == 1
        u = radicals[beta] = candidates[0]
        assert np.array_equal(intensities[beta], 2 * size * trace[mul[:, u]])

    # Distinct pair syndromes imply orthogonality of the products of two
    # columns in the sign array indexed by (beta,j). Each such column is a
    # nontrivial character. A separate global sign cancels odd moments.
    syndromes = {(a ^ b, cubes[a] ^ cubes[b]) for a, b in combinations(range(size), 2)}
    assert len(syndromes) == size * (size - 1) // 2
    if n == 3:
        sign_array = (masks[:, None, :] * walsh[None, :, :]).reshape(size**2, size)
        pairs = np.column_stack([sign_array[:, a] * sign_array[:, b]
                                 for a, b in combinations(range(size), 2)])
        assert (pairs.sum(axis=0) == 0).all()
        assert np.array_equal(pairs.T @ pairs, size**2 * np.eye(pairs.shape[1]))

        # Average over all sign contexts. For any two different cubic
        # masks the common-sign and opposite-sign groups have size N/2.
        # Their Rademacher sums A,B give E TV = 2 E|A| E|B| / N.
        signs = np.array([[1 - 2 * ((assignment >> i) & 1)
                           for i in range(size)] for assignment in range(1 << size)])
        scaled_laws = np.array([((signs * mask) @ walsh.T)**2 for mask in masks])
        short_sign_sums = signs[:1 << (size // 2), :size // 2].sum(axis=1)
        expected_tv = 2 * (np.abs(short_sign_sums).mean()**2) / size
        for a, b in combinations(range(size), 2):
            tv = np.abs(scaled_laws[a] - scaled_laws[b]).sum(axis=1) / (2 * size**2)
            assert np.array_equal(tv.mean(), expected_tv)
        print(f"n=3  all {size*(size-1)//2} pairs, all {len(signs)} inputs: "
              f"mean TV={expected_tv:.6f}")

    # Draw an invertible teacher-map L for a new episode.
    teacher = []
    while len(teacher) < n:
        proposal = rng.randrange(1, size)
        if len(row_reduce(teacher + [proposal], n)) > len(teacher):
            teacher.append(proposal)

    learned = []
    samples_per_column = []
    for i in range(n):
        beta = apply_linear(teacher, 1 << i)
        supported = np.flatnonzero(intensities[beta]).tolist()
        rows = []
        while len(row_reduce(rows, n)) < n:
            rows.append(rng.choice(supported))
        samples_per_column.append(len(rows))
        # Solve Tr(j u)=1 for u. Enumerating all u here enables a tiny
        # independent check against the trace matrix. Gaussian elimination
        # in a trace-dual basis solves these equations in polynomial time.
        consistent = [u for u in range(1, size)
                      if all(trace[mul[j, u]] == 1 for j in rows)]
        assert len(consistent) == 1
        u = consistent[0]
        recovered = next(t for t in range(1, size) if mul[t, cubes[u]] == 1)
        learned.append(recovered)
    assert learned == teacher

    held_out = [q for q in range(1, size) if q & (q - 1)]
    for q in held_out:
        context = np.array([rng.choice((-1, 1)) for _ in range(size)])
        a = apply_linear(learned, q)
        b = apply_linear(teacher, q)
        # Compare composing the learned basis phases with a direct teacher formula.
        composed = np.prod([masks[learned[i]] for i in range(n) if q >> i & 1], axis=0)
        assert np.array_equal(composed, 1 - 2 * trace[mul[b, cubes]])
        assert np.array_equal((walsh @ (composed * context))**2,
                              (walsh @ (masks[b] * context))**2)
    # Random prompts, designed queries. The learner computes scores from the
    # published sign input and sampled label, without seeing the teacher weights.
    nonflat_used = 6 * n
    for column in teacher:
        likelihoods = [1] * size
        for _ in range(nonflat_used):
            context = np.array([rng.choice((-1, 1)) for _ in range(size)])
            weights = (walsh @ (masks[column] * context))**2
            label = rng.choices(range(size), weights=weights.tolist())[0]
            z = np.empty(size, dtype=np.int64)
            z[cubes] = context * walsh[label]
            factors = (walsh @ z)**2
            assert np.array_equal(factors, (masks @ (context * walsh[label]))**2)
            likelihoods = [a * int(b) for a, b in zip(likelihoods, factors)]
        best_value = max(likelihoods[1:])
        assert [a for a in range(1, size) if likelihoods[a] == best_value] == [column]
    print(f"n={n}  masks={size}  distinct_pair_syndromes={len(syndromes)}  "
          f"calibration_tokens={sum(samples_per_column)}  "
          f"tokens_by_column={samples_per_column}  held_out_queries={len(held_out)}  nonflat_tokens={n*nonflat_used}")


if __name__ == "__main__":
    for field_degree in IRREDUCIBLE:
        verify(field_degree)
