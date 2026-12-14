#!/usr/bin/env python3
"""Certified first moment for missing words in a uniform decimal string."""

import argparse
from fractions import Fraction
from functools import cache


def overlap_counts(k: int) -> dict[int, int]:
    # Count words satisfying at least the requested equalities.
    counts = []
    for mask in range(1 << (k - 1)):
        labels = list(range(k))
        for d in range(1, k):
            if mask & (1 << (d - 1)):
                for i in range(k - d):
                    a, b = labels[i], labels[i + d]
                    labels = [a if x == b else x for x in labels]
        counts.append(10 ** len(set(labels)))
    # Boolean lattice inversion gives the exact overlap set.
    for i in range(k - 1):
        bit = 1 << i
        for mask in range(len(counts)):
            if not mask & bit:
                counts[mask] -= counts[mask | bit]
    assert min(counts) >= 0 and sum(counts) == 10**k
    return {i: c for i, c in enumerate(counts) if c}


class Missing:
    def __init__(self, k: int, precision: int = 60):
        self.k = k
        self.unit = 10**max(k, precision)
        self.counts = overlap_counts(k)

    def recurrence(self, mask: int) -> tuple[int, ...]:
        c = [1] + [(mask >> i) & 1 for i in range(self.k - 1)] + [0]
        return tuple((10 * c[i - 1] - c[i] - int(i == self.k)) *
                     (self.unit // 10**i) for i in range(1, self.k + 1))

    def multiply(self, a, b, coefficients):
        # Interval polynomials modulo the characteristic polynomial.
        k, u = self.k, self.unit
        lo, hi = [0] * (2*k-1), [0] * (2*k-1)
        for i, (l, h) in enumerate(a):
            for j, (x, y) in enumerate(b):
                products = l*x, l*y, h*x, h*y
                lo[i+j] += min(products)
                hi[i+j] += max(products)
        for i in range(2*k-2, k-1, -1):
            for d, c in enumerate(coefficients, 1):
                x, y = lo[i] * c, hi[i] * c
                lo[i-d] += min(x, y) // u
                hi[i-d] -= -max(x, y) // u
        return tuple((lo[i] // u, -(-hi[i] // u)) for i in range(k))

    @cache
    def power(self, mask: int, n: int):
        if n < self.k:
            return tuple((self.unit,)*2 if i == n else (0, 0) for i in range(self.k))
        half = self.power(mask, n // 2)
        coeff = self.recurrence(mask)
        value = self.multiply(half, half, coeff)
        if n % 2:
            value = self.multiply(value, self.power(mask, 1), coeff)
        return value

    def bounds(self, n: int) -> tuple[Fraction, Fraction]:
        lo = hi = 0
        for mask, count in self.counts.items():
            for x, y in self.power(mask, n):
                lo += count * x
                hi += count * y
        return Fraction(lo, self.unit), Fraction(hi, self.unit)

    def threshold(self, target: Fraction) -> int:
        def below(n):
            low, high = self.bounds(n)
            if low < target <= high:
                raise ArithmeticError("increase fixed-point precision")
            return high < target
        lo, hi = 0, self.k
        while not below(hi):
            lo, hi = hi, 2 * hi
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if below(mid):
                hi = mid
            else:
                lo = mid
        return hi


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("k", type=int, choices=range(2, 15), nargs="?", default=10)
    parser.add_argument("--target", type=Fraction, default=Fraction(1, 2))
    args = parser.parse_args()
    if not 0 < args.target < 1:
        parser.error("target must be between zero and one")
    model = Missing(args.k)
    n = model.threshold(args.target)
    print(f"classes={len(model.counts)} threshold={n}")
    for size in (n - 1, n):
        lower, upper = model.bounds(size)
        print(f"n={size} lower={lower} upper={upper}")
