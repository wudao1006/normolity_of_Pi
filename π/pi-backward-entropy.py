#!/usr/bin/env python3
"""Rational certificates and small exhaustive tests for pi-backward-entropy.md."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def bounds(base, d, k, t, gap=None):
    m, width = k + t, base**t - d
    require(width > 0, "not enough guard digits")
    p = F(width, base**m)
    rho = [F(1 + (width - 1) // base**(m-j), base**j) for j in range(m)]
    if gap is None:
        gap = p / sum(rho)
    beta = 1 - gap
    bound = sum(a / beta**j for j, a in enumerate(rho))
    require(0 < beta < 1 and gap * bound * beta**(m-1) <= p, ("bad discount", k, t))
    return beta, bound


def ten_digits():
    x = F("0.106")
    for t, gap in ((1, "6.3e-11"), (2, "8.73e-11"), (4, "8.9973e-11"),
                   (10, "9.0000000054e-11")):
        _, bound = bounds(10, 3, 10, t, F(gap))
        require(bound < 1 + x + x*x/2 + x**3/6, "endpoint bound")
        print(f"t={t}: delta={gap}, log B < {x}")


def audit_states(base, d, k, t):
    m = k + t
    beta, bound = bounds(base, d, k, t)
    alphabet = range(d * (base - 1) + 1)
    checked = 0
    for word, sign in product(range(base**k), (0, 1)):
        start = word * base**t + sign

        def forbidden(row):
            value = sum(a * base**j for j, a in enumerate(reversed(row))) % base**m
            return start <= value < start + base**t - d

        def weight(context):
            total = bound
            for j in range(1, m):
                hits = sum(forbidden(prefix + context[:m-j])
                           for prefix in product(range(base), repeat=j))
                total -= F(hits, base**j) / beta**j
            return total

        weights = {c: weight(c) for c in product(alphabet, repeat=m-1)}
        for c, h in weights.items():
            require(1 <= h <= bound, ("weight", c))
            row = sum(weights[(b,) + c[:-1]] for b in range(base) if not forbidden((b,) + c))
            require(row <= base * beta * h, ("transition", c))
            for y in alphabet:
                b = y % base
                require(weights[(b,) + c[:-1]] == weights[(y,) + c[:-1]], "leading column")
                require(forbidden((b,) + c) == forbidden((y,) + c), "forbidden column")
            checked += 1
        for s in range(start, start + base**t - d):
            for carry in range(-sign, d + 1 - sign):
                require((s + carry) // base**t == word, "wrong forced word")
    print(f"base={base}, d={d}, k={k}, t={t}: {checked} states checked")


def variance(columns, length):
    groups = {}
    for n in range(len(columns) - length + 1):
        suffix = tuple(columns[n+1:n+length])
        groups.setdefault(suffix, Counter())[columns[n] % 10] += 1
    total = sum(F(sum(v*v for v in row.values()), row.total()) for row in groups.values())
    return 10 * total / (len(columns) - length + 1) - 1


def pi_example():
    # Enclose the actual arctangent sum on an integer grid. Only the two
    # selected prime fractions and the residual need their first N+1 digits.
    helpers = run_path(str(Path(__file__).with_name("pi-prime-collisions.py")))
    n, m = 8192, 17201
    k, t = 1, 1
    length = k + t
    digits = n + length - 1
    radix = 10**digits
    require(12 * radix < (m + 2) * 3**(m+2), "Taylor precision")
    scale = radix * 10**40
    band = helpers["primes"](m // 3 + 1, m)
    primes = [band[len(band) // 3], band[2 * len(band) // 3]]
    parts = [helpers["component"](p) for p in primes]
    lower = 0
    for base, numerator in ((3, 8), (7, 4)):
        power = base
        for j in range(1, m+1, 2):
            lower += (-1)**(j // 2) * numerator * scale // (j * power)
            power *= base**2
    a, b = F(lower, scale) - sum(parts), F(lower + m + 1, scale) - sum(parts)
    require(int(a * radix) == int(b * radix) and a > 0, "ambiguous residual prefix")
    columns = [sum(row) for row in zip(*(helpers["cells"](x, 10, digits) for x in [a, *parts]))]
    value = variance(columns, length)
    beta, bound = bounds(10, 3, k, t)
    # log B <= B - 1
    require(value + (bound - 1)/n < 1 - beta, "sample did not pass")
    print(f"one-digit certificate: N={n}, M={m}, primes={primes}, V={float(value):.7f}, "
          f"gap={float(1-beta):.7f}")


if __name__ == "__main__":
    ten_digits()
    audit_states(2, 3, 2, 2)
    audit_states(3, 2, 2, 1)
    audit_states(4, 2, 1, 2)
    pi_example()
