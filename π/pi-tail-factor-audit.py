#!/usr/bin/env python3
"""Exact checks for the tail relations in section 114."""

from itertools import product
from math import gcd


def audit(a: int, b: int, length: int) -> tuple[int, int]:
    size = a + b + length
    labels = list(range(size))
    for i in range(length):
        for j in (i + a, i + a + b):
            old, new = labels[j], labels[i]
            labels = [new if x == old else x for x in labels]

    # Enumerate one binary digit per connected component, not per position.
    roots = sorted(set(labels))
    failures = 0
    for bits in product("01", repeat=len(roots)):
        digits = dict(zip(roots, bits))
        s = "".join(digits[x] for x in labels)
        u, v = int(s[:a]), int(s[a:a+b])
        relation = (10**b - 1) * u == (10**a - 1) * v
        period = gcd(a, b)
        periodic = s[:a+b] == s[:period] * ((a+b) // period)
        assert relation == periodic
        failures += int(not relation)
    return len(roots), failures


def main() -> None:
    for a, b in product(range(1, 11), repeat=2):
        g = gcd(a, b)
        threshold = a + b - g
        assert audit(a, b, threshold) == (g, 0)
        components, failures = audit(a, b, threshold - 1)
        assert components > g and failures > 0
    print("100 gap pairs: threshold and one digit below verified")


if __name__ == "__main__":
    main()
