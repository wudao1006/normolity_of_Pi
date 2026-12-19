#!/usr/bin/env python3
"""Certify finite inputs to pi-shadow-rate.md using only integer/rational arithmetic."""

from fractions import Fraction
from math import isqrt, lcm, prod


def check(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def angle(scale, q):
    """Return center and error radius for scale*atan(1/q)."""
    power = scale // q
    step = q * q
    center = 0
    j = 1
    while (term := power // j):
        center += term if j % 4 == 1 else -term
        power //= step
        j += 2
    # Each retained term costs <1, as does the entire alternating remainder.
    return center, (j + 1) // 2


def greedy(n):
    """Use atan(1/2)+atan(1/3)=pi/4, independently of the Machin audit."""
    precision = n + 24
    scale = 10**precision
    half, e2 = angle(scale, 2)
    third, e3 = angle(scale, 3)
    center, error = half + third, e2 + e3
    pi, radius = 4 * center, 4 * error
    weights = [0]
    unit, den = scale, 1
    for d in range(1, n + 1):
        unit //= 10
        if 3 * d <= precision:
            den *= 10
            alpha, uncertainty = angle(scale, den)
        else:
            alpha, uncertainty = unit, 1
        c = center // alpha
        check(0 <= c <= 9, ("coefficient", d))
        center -= c * alpha
        error += c * uncertainty
        check(0 <= center - error and center + error < alpha - uncertainty,
              ("uncertified greedy step", d))
        weights.append(c)
    return weights, pi, radius, scale


def chi(j):
    return (0, 1, 0, -1)[j % 4]


def mod_distance(a, n):
    """Numerator of the distance from a/n to the nearest integer."""
    return min(a % n, -a % n)


def numerators(c):
    """Compute b and independently undo its convolution by triangular elimination."""
    size = len(c)
    b = [0] * size
    for d in range(1, size):
        for j in range(1, (size - 1) // d + 1, 2):
            b[d * j] += d * c[d] * chi(j)
    residual = b.copy()
    for d in range(1, size):
        check(residual[d] == d * c[d], ("inverse", d))
        for m in range(3 * d, size, 2 * d):
            residual[m] -= residual[d] if (m // d) % 4 == 1 else -residual[d]
    return b


def table(c, b, pi, radius, scale):
    expected = {100: [87, 85, 99, 10], 1000: [906, 884, 995, 99],
                10000: [8988, 6931, 9921, 1022]}
    common = lcm(*range(1, len(c), 2))
    y = 0
    counts = [0] * 4
    for n in range(1, len(c)):
        increment, rem = divmod(4 * b[n] * common, n)
        check(rem == 0, ("phase denominator", n))
        y = (10 * y + increment) % common
        scale //= 10
        x = pi % scale
        check((x - radius) * 10 // scale == (x + radius) * 10 // scale,
              ("ambiguous decimal", n))
        gap = abs(y * scale - x * common)
        distance = min(gap, scale * common - gap)
        margin = 242 * distance - scale * common
        check(abs(margin) > 242 * radius * common, ("distance boundary", n))
        counts[0] += c[n] != 0
        counts[1] += 22 * mod_distance(4 * b[n], n) > n
        counts[2] += margin > 0
        counts[3] += 10 * y // common == 10 * x // scale
        if n in expected:
            check(counts == expected[n], ("table", n, counts))
            print(f"N={n}  nonzero, jump, distance, match = {counts}")


def density_inputs(b, primes):
    check(all(b[1:]), "zero starting numerator")
    cutoff = 100
    small = [p for p in primes if p <= cutoff]
    smooth = [False] * len(b)
    smooth[1] = True
    for p in small:
        for k in range(p, len(b), p):
            if smooth[k // p]:
                smooth[k] = True
    starts = [s for s in range(1, len(b)) if smooth[s]]
    base = prod(Fraction(p - 1, p) for p in small)
    mass = base * sum(Fraction(1, s) for s in starts)
    check(len(starts) == 3716 and mass > Fraction(91961, 100000), "smooth mass")
    check(base > Fraction(12, 100) and 955 * base > 110, "odd pairs")
    check(88 * mass > 80 and 44 * mass > 40, "all pairs")
    print(f"All {len(b) - 1} b_s nonzero, {len(starts)} smooth starts, "
          f"floor(10^12 U) = {10**12 * mass // 1}")
    rough = prod(Fraction(p - 1, p) for p in primes)
    check(rough - Fraction(90, 10000) > Fraction(1, 20), "two-digit obstruction")
    check(18 / (5000 * rough) < Fraction(6, 100), "large prime tail")
    check(10**12 * 3**8 * 20**60 < 11**33 * 10**60, "one-digit obstruction")


def valuation_layers(c, b, primes):
    """Probe the first nonzero coefficient at each positive p-adic valuation."""
    tested = 0
    for p in primes:
        if p > 5000:
            break
        power = p
        while power < len(c):
            for m in range(power, len(c), power):
                if not c[m] or (m // power) % p == 0:
                    continue
                q = 11 if p in (3, 5) else (3 if c[m] % 3 else 5)
                n = q * m
                if n >= len(c):
                    break
                ell = lcm(*range(1, q + 1, 2))
                pv = 4 * p * (b[n] - chi(p) * b[n // p])
                check((p + 1) * ell <= 75000 and mod_distance(pv, n) * ell >= n,
                      ("valuation layer", m, p, q))
                tested += 1
                break
            power *= p
    return tested


def signed_examples(primes, limit):
    c = [0] + [(d * d + 7 * d + d // 5) % 19 - 9 for d in range(1, limit + 1)]
    b = numerators(c)
    pairs = lifted = 0
    for p in primes[1:]:
        for m in range(1, limit // p + 1):
            n = m * p
            check((b[n] - chi(p) * b[m]) % p == 0, ("prime congruence", m, p))
            pairs += 1
            if p > m and p > 8 * abs(b[m]):
                check(mod_distance(4 * b[n], n) >= 4 * abs(b[m]),
                      ("lift", m, p))
                lifted += 1
    layers = valuation_layers(c, b, primes)
    print(f"Signed sample: {pairs} prime congruences, {lifted} large-prime lifts, "
          f"{layers} valuation layers.")


def main():
    limit = 10000
    primes = [p for p in range(2, limit + 1)
              if all(p % d for d in range(2, isqrt(p) + 1))]
    c, pi, radius, scale = greedy(limit)
    b = numerators(c)
    density_inputs(b, primes)
    signed_examples(primes, limit)
    table(c, b, pi, radius, scale)


if __name__ == "__main__":
    main()
