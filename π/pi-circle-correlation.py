#!/usr/bin/env python3
"""Exact checks for rotation-invariant path counts in Z[X]/Phi_10(X)."""

from itertools import product
from random import Random


def deck(counts, order):
    return tuple(sum(counts[i] * term(counts, i, shifts) for i in range(10))
                 for shifts in product(range(10), repeat=order-1))


def term(counts, i, shifts):
    result = 1
    for h in shifts:
        result *= counts[(i+h) % 10]
    return result


def reduce_poly(coeffs):
    c = list(coeffs)
    for i in range(len(c)-1, 3, -1):
        for j, sign in enumerate((-1, 1, -1, 1)):
            c[i-4+j] += sign*c[i]
    return tuple(c[:4])


def mul(*factors):
    result = (1, 0, 0, 0)
    for factor in factors:
        c = [0]*7
        for i, a in enumerate(result):
            for j, b in enumerate(factor):
                c[i+j] += a*b
        result = reduce_poly(c)
    return result


def transform(counts):
    for h in range(10):
        c = [0]*10
        for a, n in enumerate(counts):
            c[a*h % 10] += n
        yield reduce_poly(c)


def check(counts):
    f = list(transform(counts))
    a = mul(f[1], f[1], f[1], f[7])
    a3 = mul(f[3], f[3], f[3], f[1])
    assert mul(a, a, a, a3) == mul(*([f[1]]*10 + [f[3], f[7]]*3))
    b = mul(f[2], f[2], f[6])
    b2 = mul(f[4], f[4], f[2])
    assert mul(b, b, b2) == mul(*([f[2]]*5 + [f[4], f[6]]*2))


if __name__ == "__main__":
    missing = (0, 4, 7, 3, 4, 8, 4, 1, 5, 4)
    full = (1, 1, 6, 4, 2, 7, 7, 2, 4, 6)
    for order in (1, 2, 3):
        assert deck(missing, order) == deck(full, order)
    assert min(missing) == 0 < min(full)
    print("Fourth diagonal:", *(sum(n**4 for n in row) for row in (missing, full)))
    rng = Random(10)
    for _ in range(500):
        row = [rng.randrange(100) for _ in range(10)]
        check(row)
        check(row[:5]*2)
        check(row[:2]*5)
    print("Orders 1-3 agree; 1500 exact cyclotomic identity checks passed")
