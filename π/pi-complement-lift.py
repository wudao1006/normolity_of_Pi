#!/usr/bin/env python3
"""Exact decimal word transfer for powers of 2 and 5."""

import argparse
from fractions import Fraction
from math import gcd


def transfer(k, length, base, m):
    """Return the universal guarantee, or a word witnessing its failure."""
    b = 10 // base
    q, size, d = 10**k, 10**length, b**m
    if d * (q - 1) > size:
        return False, 0
    g = gcd(size, d)
    h, u = d // g, size // g
    v = q // gcd(q, u)
    if size * h * v >= d * q * (h * v + v - 1):
        return True, None
    if v == 1:
        return False, 1
    w = pow(u // gcd(q, u), -1, v)
    while w % 10 in (0, 9):
        w += v
    return False, w


def first_failure(k, length, base):
    m = 0
    while transfer(k, length, base, m)[0]:
        m += 1
    zero = m
    while (10 // base)**zero * (10**k - 1) <= 10**length:
        zero += 1
    return m, zero


def direct_cells(q, size, d):
    """Which words are forced by the whole image of at least one cell?"""
    hits = set()
    for r in range(size):
        left = d * r * q // size
        if d * (r + 1) * q <= (left + 1) * size:
            hits.add(left % q)
    return hits


def direct_avoidance(k, size, base, m, missing):
    # Sample actual input decimals: all safe prefixes followed by (1)^infty
    # or (8)^infty. Choose enough extra places to fit even narrow overlaps.
    target = f"{missing:0{k}d}"
    q = 10**k
    d = (10 // base)**m
    hits = set()
    unit = 10 * q * (size // gcd(size, d * q))
    for digits in range(unit):
        for tail in (1, 8):
            z = Fraction(9 * digits + tail, 9 * unit)
            text = f"{digits:0{len(str(unit)) - 1}d}" + str(tail) * k
            if target in text:
                continue
            for i in range(d):
                prefix = 0
                for j in range(m):
                    place = 10**j
                    digit = next(c for c in range(10)
                                 if str(c) != target[0] and (prefix + c * place - i)
                                 % ((10 // base)**(j + 1)) == 0)
                    prefix += digit * place
                if m and target in f"{prefix:0{m}d}" + text:
                    raise ArithmeticError("unsafe prefix")
                value = base**m * (prefix + z) / 10**m
                hits.add(int(size * value) % size)
        if len(hits) == size:
            return True
    return False


def audit():
    grids = examples = 0
    for base in (2, 5):
        for k in (1, 2, 3):
            for length in range(1, 5):
                size, q = 10**length, 10**k
                for m in range(13):
                    d = (10 // base)**m
                    ok, w = transfer(k, length, base, m)
                    cells = direct_cells(q, size, d)
                    if ok != (len(cells) == q) or w in cells:
                        raise ArithmeticError(("grid", base, k, length, m))
                    grids += 1
                    if not ok and k <= 2 and length <= 3 and d <= 125:
                        if not direct_avoidance(k, size, base, m, w):
                            raise ArithmeticError(("avoidance", base, k, length, m, w))
                        examples += 1
    if first_failure(10, 20, 2) != (14, 15):
        raise ArithmeticError("twenty-digit boundary")
    ratio = Fraction(10**10, 5**14)
    if ratio != Fraction(1024, 625) or int(2 * ratio) + 2 <= 3 * ratio:
        raise ArithmeticError("word 2")
    print(f"Verified {grids} complete grids and {examples} explicit avoidance cases.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--k", type=int, default=10)
    parser.add_argument("--length", type=int, default=20)
    parser.add_argument("--audit", action="store_true")
    args = parser.parse_args()
    if min(args.k, args.length) < 1:
        parser.error("lengths must be positive")
    for base in (2, 5):
        m, zero = first_failure(args.k, args.length, base)
        w = transfer(args.k, args.length, base, m)[1]
        print(f"base={base} first_failure={m} missing={w:0{args.k}d} first_zero_failure={zero}")
    if args.audit:
        audit()


if __name__ == "__main__":
    main()
