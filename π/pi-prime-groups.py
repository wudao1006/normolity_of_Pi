#!/usr/bin/env python3
"""Finite arithmetic and overlap checks for pi-prime-groups.md."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd
from pathlib import Path
from runpy import run_path


helpers = run_path(str(Path(__file__).with_name("pi-prime-collisions.py")))
cells, pairs, require = (helpers[key] for key in ("cells", "pairs", "require"))


def all_splits(m, n, r):
    q = 10
    approx = sum((-1)**(j // 2) * (Fraction(8, j * 3**j) + Fraction(4, j * 7**j))
                 for j in range(1, m + 1, 2))
    lo, hi = run_path(str(Path(__file__).with_name("pi-machin-certificate.py")))["pi_bounds"](n + 5)
    require(q * 10**n * max(abs(lo - approx), abs(hi - approx)) < 1, "precision")
    actual = list(cells(lo, q, n))
    require(actual == list(cells(hi, q, n)), "ambiguous pi")
    band = helpers["primes"](max(18, m // 3 + 1), m)
    parts = [helpers["component"](p) for p in band]
    fixed = approx - sum(parts)
    require(all((21 * x.numerator - 68 * (-1)**(p // 2)) % p == 0
                for p, x in zip(band, parts)), "small frequency congruence")
    seen = 0
    for assignment in product(range(r + 1), repeat=len(parts)):
        groups = [fixed] + [Fraction(0)] * r
        for i, part in zip(assignment, parts):
            groups[i] += part
        require(sum(groups) == approx, "sum changed")
        require(all(gcd(x.denominator, y.denominator) == 1
                    for x, y in combinations(groups, 2)), "shared factor")
        rows = list(zip(*(cells(x, q, n) for x in groups)))
        coupled = [(a, *row[1:]) for a, row in zip(actual, rows)]
        joint_count, coupled_count = pairs(rows), pairs(coupled)
        require(max(joint_count, coupled_count) <= (r + 3) * min(joint_count, coupled_count),
                "collision comparison")
        require(q**r * coupled_count >= pairs(actual), "splitting inequality")
        seen += 1
    print(f"M={m}, r={r}: {seen} assignments checked for {len(parts)} primes.")


def overlap(length, n):
    # Enumerate one independent binary string; multiple coordinates tensorize.
    words = list(product(range(2), repeat=n + length - 1))
    rows = [[w[i:i+length] for i in range(n)] for w in words]
    events = {}
    q = 2**length
    for i, j in combinations(range(n), 2):
        mask = sum((row[i] == row[j]) << t for t, row in enumerate(rows))
        require(mask.bit_count() * q == len(words), ("overlap", i, j))
        events[i, j] = mask
    isolated = 0
    for left, right in product(events, repeat=2):
        indices = left + right
        if any(all(i == j or abs(a - b) >= length for j, b in enumerate(indices))
               for i, a in enumerate(indices)):
            hits = (events[left] & events[right]).bit_count()
            require(hits * q**2 == len(words), ("isolated", left, right))
            isolated += 1
    labels = [i % 3 for i in range(n)]
    count = sum(pairs(zip(labels, row)) for row in rows)
    require(q * count == len(words) * ((q - 1) * n + pairs(labels)), "diagonal correction")
    print(f"L={length}: {len(words)} strings, {isolated} isolated pair pairs checked.")


if __name__ == "__main__":
    all_splits(51, 15, 2)
    for length in range(1, 5):
        overlap(length, 9)
