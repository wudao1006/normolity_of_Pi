#!/usr/bin/env python3
"""Certified coverage of the first k fractional digits of u*pi, 1 <= u <= N."""

import argparse
import runpy
from fractions import Fraction
from math import lcm
from pathlib import Path

pi_bounds = runpy.run_path(str(Path(__file__).with_name("pi-machin-certificate.py")))["pi_bounds"]


def floor_sum(n: int, x: Fraction) -> int:
    """Sum floor(i*x) for 1 <= i <= n by transposing the lattice triangle."""
    return affine_floor_sum(n + 1, x, Fraction(0))


def affine_floor_sum(n: int, x: Fraction, offset: Fraction) -> int:
    """Sum floor(i*x + offset) for 0 <= i < n, including signed offsets."""
    m = lcm(x.denominator, offset.denominator)
    a = x.numerator * (m // x.denominator)
    b = offset.numerator * (m // offset.denominator)
    total = 0
    while True:
        q, a = divmod(a, m)
        total += q * n * (n - 1) // 2
        q, b = divmod(b, m)
        total += q * n
        n, b = divmod(a * n + b, m)
        if not n:
            return total
        a, m = m, a


def covered(n: int, cells: int, x: Fraction) -> int:
    if not n:
        return 0
    if n >= x.denominator:
        return min(x.denominator, cells)
    # Adjacent fractions p/q < x < r/s of order n, batching mediants.
    p = int(x)
    r, q, s = p + 1, 1, 1
    while q + s <= n:
        left = x.numerator * q - p * x.denominator
        right = r * x.denominator - x.numerator * s
        if left > right:
            t = min((n - q) // s, (left - 1) // right)
            p, q = p + t * r, q + t * s
        else:
            t = min((n - s) // q, (right - 1) // left)
            r, s = r + t * p, s + t * q
    assert q * r - s * p == 1 and q + s > n

    def contribution(lo: int, hi: int, shift: int, turns: int) -> int:
        if lo > hi:
            return 0
        size = hi - lo + 1
        y = cells * x
        if shift * y - cells * turns >= 1:
            return size
        return (floor_sum(hi + shift, y) - floor_sum(lo - 1 + shift, y)
                - floor_sum(hi, y) + floor_sum(lo - 1, y) - size * cells * turns)

    return (contribution(1, n - q, q, p)
            + contribution(n - q + 1, s, q - s, p - r)
            + contribution(s + 1, n, -s, -r))


def certify(k: int, limit: int | None = None) -> tuple[int, int, int, int]:
    cells, terms = 10**k, 2 * k + 8
    while True:
        lo, hi = pi_bounds(terms)
        n = limit or cells
        if limit is None:
            while n < lo.denominator and covered(n, cells, lo) < cells:
                n *= 2
        # Equality certifies every individual floor, since all differences are nonnegative.
        if n < lo.denominator and floor_sum(n, cells * lo) == floor_sum(n, cells * hi):
            break
        terms *= 2
    if limit is None:
        low = cells - 1
        while low + 1 < n:
            mid = (low + n) // 2
            if covered(mid, cells, lo) == cells:
                n = mid
            else:
                low = mid
    return n, covered(n, cells, lo), covered(n - 1, cells, lo), int(n * cells * lo) % cells


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("digits", type=int)
    parser.add_argument("--limit", type=int, help="count for this N instead of finding the minimum")
    args = parser.parse_args()
    if args.digits < 1 or (args.limit is not None and args.limit < 1):
        parser.error("digits and limit must be positive")
    n, count, previous, word = certify(args.digits, args.limit)
    print(f"N={n} covered={count} previous={previous} word_at_N={word:0{args.digits}d}")


if __name__ == "__main__":
    main()
