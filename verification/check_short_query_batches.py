#!/usr/bin/env python3
"""Finite exact checks of the deduplicated batch-score proof for GF(8)."""

from fractions import Fraction
from itertools import product
from math import comb
from random import Random


N = 8


def multiply(a, b):
    """Multiply modulo X^3+X+1."""
    result = 0
    while b:
        if b & 1:
            result ^= a
        a <<= 1
        if a & N:
            a ^= 0b1011
        b >>= 1
    return result


def trace(a):
    a_squared = multiply(a, a)
    value = a ^ a_squared ^ multiply(a_squared, a_squared)
    assert value in (0, 1)
    return value


def make_rows():
    cubes = [multiply(multiply(i, i), i) for i in range(N)]
    return [
        [
            [(-1) ** trace(multiply(q, cube) ^ multiply(j, i))
             for i, cube in enumerate(cubes)]
            for j in range(N)
        ]
        for q in range(N)
    ]


def row_dot(x, row):
    return sum(a * b for a, b in zip(x, row))


def check_design(rows):
    rng = Random(691)
    for _ in range(100):
        u = [rng.randint(-5, 5) for _ in range(N)]
        squared_norm = sum(a * a for a in u)
        fourths = sum(a ** 4 for a in u)
        # Rows here are integral, before division by sqrt(N).
        overlaps = [[row_dot(u, v) for v in basis] for basis in rows]
        assert sum(z ** 4 for vec in overlaps for z in vec) == (
            N * N * (3 * squared_norm ** 2 - 2 * fourths)
        )
        for k in (1, 2, 4, 8):
            # Choosing the largest coefficients bounds every distinct-list table.
            topsum = sum(sum(sorted((z*z for z in vec), reverse=True)[:k])
                         for vec in overlaps)
            assert topsum ** 2 <= 3 * k * N ** 3 * squared_norm ** 2


def check_scores(rows):
    counts = {k: Fraction() for k in (1, 2, 3, 8)}
    collision_sum = Fraction()
    for x in product((-1, 1), repeat=N):
        for basis in rows:
            dots = [row_dot(x, v) for v in basis]
            prob = [Fraction(z*z, N*N) for z in dots]
            score = [min(Fraction(z*z, N), 32) for z in dots]
            assert sum(prob) == 1
            collision = sum(p*p for p in prob)
            collision_sum += collision
            single = sum(p*s for p, s in zip(prob, score))
            for k in counts:
                dedup = sum(s * (1 - (1-p)**k) for p, s in zip(prob, score)) / k
                assert 0 <= single - dedup <= Fraction(32*comb(k, 2), k) * collision
                counts[k] += dedup

            # Explicitly enumerate independent pairs in addition to the
            # occupancy formula. Zero-probability tokens can be skipped.
            supported = [j for j, p in enumerate(prob) if p]
            pair_direct = sum(
                prob[i]*prob[j] *
                (score[i] if i == j else score[i]+score[j]) / 2
                for i in supported for j in supported
            )
            pair_formula = sum(s*(1-(1-p)**2) for p, s in zip(prob, score)) / 2
            assert pair_direct == pair_formula

    cases = (1 << N) * N
    assert collision_sum / cases == (3-Fraction(2, N)) / N
    assert counts[1] / cases == 3-Fraction(2, N)
    for k, total in counts.items():
        print(f"k={k}: exact mean clipped, deduplicated score = {total/cases}")


if __name__ == "__main__":
    rows = make_rows()
    check_design(rows)
    check_scores(rows)
    print("All exact arithmetic checks passed.")
