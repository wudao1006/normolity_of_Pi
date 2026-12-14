#!/usr/bin/env python3
"""Exact finite checks for pi-prime-collisions.md, not an asymptotic test."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def primes(start, end):
    return [p for p in range(start, end + 1)
            if all(p % j for j in range(2, isqrt(p) + 1))]


def component(p):
    sign = (-1)**(p // 2)
    return Fraction((68 * sign * pow(21, -1, p)) % p, p)


def cells(x, q, n):
    a, d = x.as_integer_ratio()
    residue = a % d
    for _ in range(n):
        yield q * residue // d
        residue = 10 * residue % d


def pairs(rows):
    return sum(count**2 for count in Counter(rows).values())


def audit(m, q, r):
    n = m // 3
    approx = sum((-1)**(j // 2) * (Fraction(8, j * 3**j) + Fraction(4, j * 7**j))
                 for j in range(1, m + 1, 2))
    pi_bounds = run_path(str(Path(__file__).with_name("pi-machin-certificate.py")))["pi_bounds"]
    lo, hi = pi_bounds(n + 10)
    require(q * 10**n * max(abs(lo - approx), abs(hi - approx)) < 1, "Taylor precision")
    actual = list(cells(lo, q, n))
    require(actual == list(cells(hi, q, n)) and (hi - lo) * q * 10**n < 1,
            "uncertain pi cells")

    band = primes(max(n + 1, 18), m)
    for p in band:
        part = component(p)
        require(part.denominator == p and (approx - part).denominator % p, ("projection", p))
    require(len(band) >= r, "empty sample")
    # Spread the example over the band without selecting by collision statistics.
    chosen = [band[(2 * i + 1) * len(band) // (2 * r)] for i in range(r)]
    parts = [component(p) for p in chosen]
    remainder = (approx - sum(parts)) % 1
    require(all(gcd(p, remainder.denominator) == 1 for p in chosen), "residual denominator")
    rational = [remainder, *parts]
    removed = approx - sum(rational)
    require(removed.denominator == 1, "nonintegral shift")
    rows = list(zip(*(cells(x, q, n) for x in rational)))
    ab = []
    carries = set()
    for j, (a, row) in enumerate(zip(actual, rows)):
        scale = q * 10**j
        floors = [int(scale * x) for x in rational]
        require(tuple(x % q for x in floors) == row, ("modular recurrence", j))
        carry = int(scale * lo) - removed.numerator * scale - sum(floors)
        require(-1 <= carry <= r + 1 and (sum(row) + carry) % q == a, ("carry", j))
        carries.add(carry)
        ab.append((a, *row[1:]))
    joint, coupled = pairs(rows), pairs(ab)
    require(max(joint, coupled) <= (r + 3) * min(joint, coupled), "collision factors")
    require(len(set(rows)) <= (r + 3) * q**r * len(set(actual)), "joint support")
    require(joint * (r + 3) * q**r * len(set(actual)) >= n**2, "collision floor")
    direct = n + 2 * sum(all(x == y for x, y in zip(left, right))
                         for left, right in combinations(rows, 2))
    require(direct == joint, "ordered modular pairs")
    print(f"M={m}, N={n}, Q={q}: {len(band)} primes checked, sample={chosen}")
    print(f"  carries={sorted(carries)}, pairs(D)={joint}, pairs(A,B)={coupled}, pairs(A)={pairs(actual)}")


def avoidance():
    # The generating-function comparison works in every alphabet size.
    checked = 0
    for base in (2, 3, 10):
        for k in range(1, 4):
            size = k + (2 if base == 10 else 5)
            alphabet = range(base)
            hits = Counter()
            for word in product(alphabet, repeat=size):
                hits.update({word[j:j+k] for j in range(size - k + 1)})
            counts = [base**j for j in range(k)]
            for _ in range(k, size + 1):
                counts.append((base - 1) * sum(counts[-k:]))
            require(base**size - hits[(0,) * k] == counts[-1], "constant word recurrence")
            require(all(base**size - hits[w] <= counts[-1] for w in product(alphabet, repeat=k)),
                    "extremal overlap")
            checked += base**k
    print(f"Checked avoidance counts for {checked} forbidden words.")


if __name__ == "__main__":
    audit(301, 10, 1)
    audit(999, 10, 2)
    audit(1201, 100, 3)
    avoidance()
