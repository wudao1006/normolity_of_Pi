#!/usr/bin/env python3
"""Exact interval checks for the shifted paperfolding argument in section 104."""

from fractions import Fraction
from math import factorial, lcm


def digit(i: int) -> int:
    return int((i // (i & -i)) % 4 == 1)


def kernel(rows: list[list[int]]) -> list[int]:
    # Fraction-free echelon elimination with one free variable.
    mat = [row[:] for row in rows]
    pivots = []
    for j in range(len(mat[0])):
        i = len(pivots)
        pivot = next((r for r in range(i, len(mat)) if mat[r][j]), None)
        if pivot is None:
            continue
        mat[i], mat[pivot] = mat[pivot], mat[i]
        for r in range(i + 1, len(mat)):
            mat[r] = [mat[i][j] * x - mat[r][j] * y for x, y in zip(mat[r], mat[i])]
        pivots.append(j)
    free = next(j for j in range(len(mat[0])) if j not in pivots)
    v = [Fraction(0)] * len(mat[0])
    v[free] = Fraction(1)
    for j, row in reversed(list(zip(pivots, mat))):
        v[j] = -sum(x * y for x, y in zip(row, v)) / row[j]
    scale = lcm(*(q.denominator for q in v))
    return [int(q * scale) for q in v]


def audit(s: int, n: int, w: int) -> tuple[int, int]:
    B = 10**w
    K = factorial(n + 1)
    D = B**2 - 1
    assert B > 2 * K + 1
    rows = [[digit(s + i + j) for j in range(n + 1)] for i in range(1, n + 6)]
    coeff = kernel(rows[:n])
    assert max(map(abs, coeff)) <= factorial(n)
    res = [sum(x * y for x, y in zip(row, coeff)) for row in rows]
    assert not any(res[:n]) and any(res[n:])
    Q = sum(c * B**j for j, c in enumerate(coeff))
    P = sum(c * digit(s + i) * B**(j - i)
            for j, c in enumerate(coeff) for i in range(1, j + 1))
    assert 1 <= abs(Q) <= K * B**n
    length = 2 * n + 12
    F = sum(Fraction(digit(s + i), B**i) for i in range(1, length + 1))
    A = sum(digit(s * w + i) * 10**(2 * w - i)
            for i in range(1, 2 * w + 1) if i % w)
    prefix = sum(digit(s * w + i) * 10**(length * w - i)
                 for i in range(1, length * w + 1))
    assert (F + Fraction(A, D)) * B**length == prefix + Fraction(A, D)
    tails = [F, F + Fraction(1, B**length * (B - 1))]
    errors = [Q * f - P for f in tails]
    assert errors[0] * errors[1] > 0
    assert all(Fraction(1, 2 * B**(n + 5)) <= abs(e) <= Fraction(2 * K, B**(n + 1))
               for e in errors)
    # Force equality with the comparison fraction outside the small-M regime.
    M = abs(D * Q)
    p = (A * Q + D * P) * (1 if Q > 0 else -1)
    assert M * (A * Q + D * P) == p * D * Q
    for f, error in zip(tails, errors):
        value = M * (Fraction(A, D) + f)
        assert round(value) == p
        assert abs(value - p) == M * abs(error / Q)
        assert abs(value - p) >= Fraction(M, 2 * K * B**(2 * n + 5))
    counts = [0, 0]
    for m in (1, 7, B**(n - 4)):
        for r in range(w):
            M = m * 10**r
            vals = [M * (Fraction(A, D) + f) for f in tails]
            p = round(vals[0])
            assert p == round(vals[1])
            delta = M * (A * Q + D * P) - p * D * Q
            counts[int(delta == 0)] += 1
            for value, error in zip(vals, errors):
                assert abs(M * D * error) < Fraction(1, 2)
                assert D * Q * (value - p) == delta + M * D * error
                bound = (Fraction(1, 2 * D * abs(Q)) if delta else
                         Fraction(m, 2 * K * B**(2 * n + 5)))
                assert abs(value - p) >= bound
    return tuple(counts)


if __name__ == "__main__":
    samples = [audit(s, n, 8) for s in range(128) for n in range(5, 9)]
    print("intervals:", len(samples), "nonzero/zero determinants:", tuple(map(sum, zip(*samples))))
    print("separate forced zero-determinant identities:", len(samples))
