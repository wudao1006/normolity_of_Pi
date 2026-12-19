#!/usr/bin/env python3
"""Rational interval and carry checks for pi-decimal-rows.md."""

from fractions import Fraction
from itertools import product
from math import floor
from pathlib import Path
from runpy import run_path


def sibling(name):
    return run_path(str(Path(__file__).with_name(name)))


check = sibling("pi-log-bands-audit.py")["check"]
pi_bounds = sibling("pi-machin-certificate.py")["pi_bounds"]
F = (10, -1, 10)


def heads(limit, with_pi):
    """Set d=0; increasing d just scales both sides of (1), (2) by 10**d."""
    a, b = 2, 1
    total = Fraction(0)
    for m in range(1, limit + 1):
        total += Fraction(b, m * 100**m)
        if with_pi:
            j = 2*m - 1
            total += (-1)**(m-1) * (Fraction(16, j * 5**j) - Fraction(4, j * 239**j))
        center = -Fraction(a, m * 10**m)
        bound = Fraction(20, 81*m*m) + 4 * Fraction(2, 5)**m / (2*m + 1)
        yield 10**m * total, center, bound
        a, b = b, b - 100*a


def audit_tails(limit, with_pi):
    lo, hi = pi_bounds(limit) if with_pi else (0, 0)
    rows = list(heads(limit, with_pi))
    for m, (h, center, bound) in enumerate(rows, 1):
        check(center-bound <= 10**m*lo-h <= 10**m*hi-h <= center+bound, ("tail", m))
        if m + 2 > limit:
            continue
        value = radius = frozen = 0
        for j, f in enumerate(F):
            head, main, error = rows[m-1+j]
            fixed = main * (m+j) / m
            frozen += f * fixed
            value += f * head
            radius += abs(f) * (abs(main-fixed) + error)
        check(frozen == 0, ("rotation", m))
        check(value-radius <= 10**(m+3)*lo <= 10**(m+3)*hi <= value+radius, ("F", m))


def backward(terminal, symbols):
    w, u, v = terminal
    for digit, branch in reversed(symbols):
        w, u, v = (digit+w)/10, ((digit+w)/10 + u + branch)/10 - v, u
        yield floor(100*u) % 100


def decode(terminal, codes):
    w, u, v = terminal
    result = []
    for code in codes:
        carry = floor(w + 10*u - 100*v)
        branch, digit = divmod((code - carry) % 100, 10)
        result.append((digit, branch))
        w = (digit + w)/10
        u, v = (w + u + branch)/10 - v, u
    return tuple(reversed(result))


def audit_branches():
    digits = range(10)
    terminals = [
        (0, 0, 0),
        (Fraction(1, 10), Fraction(99, 100), Fraction(1, 2)),
        (Fraction(2, 7), Fraction(3, 11), Fraction(4, 13)),
    ]
    for state in terminals:
        terminal = tuple(map(Fraction, state))
        seen = set()
        for i, j, k, l in product(digits, repeat=4):
            pairs = ((i, j), (k, l))
            codes = tuple(backward(terminal, pairs))
            check(decode(terminal, codes) == pairs, ("carry", pairs))
            seen.add(codes)
        check(len(seen) == 100**2, ("inverse branches", terminal))
    return len(terminals) * 100**2


def main():
    limit = 256
    for with_pi in (False, True):
        audit_tails(limit, with_pi)
    print(f"Pi and zero: {2*limit} tails, {2*(limit-2)} three-column intervals.")
    print(f"Exact two-column carry round trips: {audit_branches()}.")


if __name__ == "__main__":
    main()
