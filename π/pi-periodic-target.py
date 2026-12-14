#!/usr/bin/env python3
"""Certify a short rational orbit covering every decimal word of a fixed length."""

import argparse
from math import gcd, isqrt, prod


def factor(n):
    factors = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        factors[n] = 1
    return factors


def full_period(k):
    q = 10**k
    # This option is a bounded search, not an assumption on primitive roots.
    for p in range(q + 1, q + 10001, 2):
        if pow(10, p - 1, p) != 1:
            continue
        factors = factor(p - 1)
        residues = {l: pow(10, (p - 1) // l, p) for l in factors}
        if 1 not in residues.values():
            return p, factors, residues
    raise ArithmeticError("No full-period witness in this range; use the power of 3 construction.")


def ternary_target(k):
    p = 9
    while p <= 9 * 10**k:
        p *= 3
    return p, p // 9


def position(p, period, j, k, word):
    """Find a zero-based shift reaching the word without expanding the period."""
    q = 10**k
    step = 1 if period == p - 1 else 9
    r = word * p // q + 1
    r += (j - r) % step
    if not word * p < q * r < (word + 1) * p:
        raise ArithmeticError("empty cell")
    width = isqrt(period - 1) + 1
    baby = {}
    value = j
    for v in range(width):
        baby.setdefault(value, v)
        value = 10 * value % p
    inverse = pow(10, -width, p)
    value = r
    for u in range(width):
        if value in baby:
            t = u * width + baby[value]
            if t < period and j * pow(10, t, p) % p == r:
                return t, r
        value = value * inverse % p
    raise ArithmeticError("discrete logarithm not found")


def audit():
    cells = intervals = 0
    for k in (1, 2, 3):
        p, factors, residues = full_period(k)
        if prod(l**e for l, e in factors.items()) != p - 1 or 1 in residues.values():
            raise ArithmeticError("order")
        for p, period in ((p, p - 1), ternary_target(k)):
            for j in range(1, min(p, 12)):
                if gcd(j, p) != 1:
                    continue
                orbit = [j]
                for _ in range(period - 1):
                    orbit.append(10 * orbit[-1] % p)
                if len(set(orbit)) != period or 10 * orbit[-1] % p != j:
                    raise ArithmeticError("period")
                for w in range(10**k):
                    t, r = position(p, period, j, k, w)
                    if orbit[t] != r or r * 10**k // p != w:
                        raise ArithmeticError("word")
                    cells += 1
                # Check both ends of the entire half-open input cell.
                c = period + k - 1
                for base in (2, 5):
                    for m in range(16):
                        d = base**m
                        for extra in (m, len(str(p * d - 1))):
                            scale = 10**extra
                            left = j * 10**c * scale // p
                            target = d * j * 10**c // p
                            if not (target * scale <= d * left
                                    and d * (left + 1) <= (target + 1) * scale):
                                raise ArithmeticError(("carry", p, j, d))
                            intervals += 1
    print(f"Verified {cells} word locations and {intervals} lift intervals.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("k", type=int, nargs="?", default=10)
    parser.add_argument("--word")
    parser.add_argument("--numerator", type=int, default=1)
    parser.add_argument("--ternary", action="store_true")
    parser.add_argument("--audit", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.k <= 12:
        parser.error("use 1 <= k <= 12 for the finite checks")
    if args.ternary:
        p, period = ternary_target(args.k)
    else:
        p, factors, residues = full_period(args.k)
        period = p - 1
        print(f"factors={factors} power_residues={residues} final={pow(10, period, p)}")
    j = args.numerator
    if not 0 < j < p or gcd(j, p) != 1:
        parser.error("numerator must be positive, below p and coprime to p")
    print(f"p={p} period={period} digits={period + args.k - 1}")
    if args.word is not None:
        w = args.word
        if not w.isascii() or not w.isdigit() or len(w) != args.k:
            parser.error("word must contain exactly k decimal digits")
        t, r = position(p, period, j, args.k, int(w))
        print(f"{j}/{p}: word={w} starts_at={t + 1} residue={r}")
    if args.audit:
        audit()


if __name__ == "__main__":
    main()
