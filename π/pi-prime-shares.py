#!/usr/bin/env python3
"""Check exact decimal shares of two arctangent cutoffs using only integers and rationals."""

from fractions import Fraction
from itertools import combinations, product
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


base = Path(__file__).parent
helpers = run_path(str(base / "pi-prime-collisions.py"))
primes, component, require = (helpers[key] for key in ("primes", "component", "require"))
pi_bounds = run_path(str(base / "pi-machin-certificate.py"))["pi_bounds"]


def partial(m):
    return sum((-1)**(j // 2) * (Fraction(8, j * 3**j) + Fraction(4, j * 7**j))
               for j in range(1, m + 1, 2))


def groups(m, r, q):
    available = primes(max(18, m // 3 + 1), m)
    threshold = 4 * r * q
    for _ in range(r):
        size = next(k for k in range(1, len(available) + 1)
                    if prod(available[-k:]) >= threshold)
        group = available[:size]
        for i in reversed(range(size)):
            if prod(group) >= threshold:
                break
            group[i] = available[len(available) - size + i]
        require(threshold <= prod(group) < 3 * threshold, "prime band too short")
        yield group
        available = [p for p in available if p not in group]


def audit(n, r, m, exhaustive=True):
    q = 10**n
    short = (m // 3 - 1) // 2 * 2 + 1
    s, t = partial(short), partial(m)
    band = list(groups(m, r, q))
    moduli = list(map(prod, band))
    period = prod(moduli)
    error = Fraction(24 * period, (short + 2) * 3**(short + 2))
    lo, hi = pi_bounds(short + 5)
    require(max(abs(s - lo), abs(s - hi), abs(t - lo), abs(t - hi)) * 2 * period
            < error, "arctangent error")
    require(q * error < Fraction(1, 100), "insufficient slack")
    digit = floor(q * s)
    require(digit == floor(q * lo) == floor(q * hi), "prefix mismatch")
    require(floor(q * (s - error)) == floor(q * (s + error)) == digit,
            "prefix too close to boundary")
    carry = int(q * s - digit < Fraction(1, 2))
    offset = Fraction(1 + 4 * carry, 8 * r)

    weights = []
    for ps, d in zip(band, moduli):
        a = d * sum(component(p) for p in ps)
        require(a.denominator == 1 and gcd(a.numerator, d) == 1, "nonunit grid")
        require(gcd((t - s - a / d).denominator, d) == 1, "wrong prime residues")
        # A prescribed grid numerator h fixes c = h/a modulo d.
        weights.append(period // d * pow(a.numerator * (period // d), -1, d))

    if exhaustive and period <= 10000:
        grids = {tuple(floor(d * ((c * sum(component(p) for p in ps)) % 1))
                       for ps, d in zip(band, moduli)) for c in range(period)}
        require(len(grids) == period, "full CRT orbit")

    projections = [set() for _ in range(r + 1)]
    coefficients = set()
    alphabet = range(q) if exhaustive else (0, 1, q // 2, q - 1)
    for words in product(alphabet, repeat=r):
        numerators = [ceil(d * (w + offset) / q) for d, w in zip(moduli, words)]
        c = sum(h * v for h, v in zip(numerators, weights)) % period
        require(c not in coefficients, "repeated coefficient")
        coefficients.add(c)
        u = s + c * (t - s)
        parts = [(c * sum(component(p) for p in ps)) % 1 for ps in band]
        require([d * x for x, d in zip(parts, moduli)] == numerators, "CRT inversion")
        parts.insert(0, u - sum(parts))
        require(all(gcd(x.denominator, y.denominator) == 1
                    for x, y in combinations(parts, 2)), "denominator collision")
        row = tuple(floor(q * x) % q for x in parts)
        require(row[1:] == words and (sum(row) + carry - digit) % q == 0, "decoding")
        for i, seen in enumerate(projections):
            seen.add(row[:i] + row[i+1:])
    require(all(len(seen) == len(alphabet)**r for seen in projections), "projection")
    label = "exhaustive" if exhaustive else "sampled"
    print(f"N={n}, r={r}, cutoffs={short},{m}, P={period}, carry={carry}: "
          f"{len(coefficients)} rows ({label}), {r+1} projections OK")


if __name__ == "__main__":
    for case in [(1, 1, 55), (1, 2, 89), (1, 3, 137), (2, 1, 55),
                 (2, 2, 63), (3, 1, 67), (4, 1, 69)]:
        audit(*case)
    audit(10, 2, 213, exhaustive=False)
