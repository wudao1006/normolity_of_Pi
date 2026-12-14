#!/usr/bin/env python3
"""Exact checks for pi-atan-orbit.md. The large certificate never constructs S_M."""

import argparse
from fractions import Fraction
from functools import cache
from math import gcd, lcm
from pathlib import Path
from runpy import run_path


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def ilog(x, base):
    result = 0
    while x >= base:
        x //= base
        result += 1
    return result


def log_series(x):
    """Bounds for log(x) on [1,2] via 2 atanh((x-1)/(x+1))."""
    require(1 <= x <= 2, "log series outside range")
    z = (x - 1) / (x + 1)
    power = z
    value = Fraction(0)
    for odd in range(1, 51, 2):
        value += 2 * power / odd
        power *= z * z
    return value, value + 2 * power / (51 * (1 - z * z))


@cache
def logs(x):
    shift = x.bit_length() - 1
    lo, hi = log_series(Fraction(x, 2**shift))
    low2, high2 = log_series(Fraction(2))
    return lo + shift * low2, hi + shift * high2


def certificate():
    missing = run_path(str(Path(__file__).with_name("pi-missing-expectation.py")))["Missing"]
    u = 9
    m, n, s = 21**u, 378_967_892_400, 300_000_000_000
    a, f = m + u, ilog(m, 5)
    require((ilog(m, 3), f, ilog(m, 7)) == (24, 17, 14), "local bounds")
    require(logs(12)[1] + (n + 18 + f) * logs(10)[1]
            < logs(m + 2)[0] + (m + 2) * logs(3)[0], "Taylor error")
    require((a - s) * logs(7)[0] > (n + 30) * logs(10)[1], "grid too coarse")
    digits = n * logs(10)[1] // logs(7)[0] + 1
    require((digits - 1) * logs(7)[1] < n * logs(10)[0], "uncertain ceiling")
    model = missing(10)
    low, high = model.bounds(n)
    upper = Fraction("0.00000034804353263")
    require(len(model.counts) == 21 and Fraction("0.00000034804353262") < low <= high < upper,
            "missing word bounds")
    success = (1 - upper) * (1 - Fraction(2, 10**18) - Fraction(1, 10**30))
    require(success > Fraction("0.99999965"), "success proportion")
    print(f"M={m}  A={a}  f={f}  n={n}  s={s}  s_max={a-digits}")
    print(f"Grid success > 99.999965%; Taylor error after shift < 10^-{n+18}.")


def remove(x, prime):
    e = 0
    while x % prime == 0:
        x //= prime
        e += 1
    return e, x


def local_numerator(u, s):
    """Evaluate the reverse 7-adic formula modulo 7^s, allowing full precision."""
    m = 21**u
    a, f, cap = m + u, ilog(m, 5), ilog(m, 7)
    require(1 <= s <= a, "bad local depth")
    modulus = 7**s
    total = 0
    for l in range((m + 1) // 2):
        if 2 * l + u - cap >= s:
            break
        e, unit = remove(m - 2 * l, 7)
        power = 2 * l + u - e
        if power < s:
            total += (-1)**l * 7**power * pow(unit, -1, modulus)
    total *= 4 * (-1)**(m // 2)
    if s > a - cap:
        for j in range(1, m + 1, 2):
            e, unit = remove(j, 7)
            if a - e < s:
                total += 8 * (-1)**(j // 2) * 7**(a - e) * pow(unit * 3**j, -1, modulus)
    return total * 10**f % modulus


def order(modulus):
    value, length = 10 % modulus, 1
    while value != 1:
        value = 10 * value % modulus
        length += 1
    return length


def audit():
    pi_bounds = run_path(str(Path(__file__).with_name("pi-machin-certificate.py")))["pi_bounds"]
    for u in (1, 2):
        m = 21**u
        a, f = m + u, ilog(m, 5)
        approx = sum((-1)**(j // 2) * (Fraction(8, j * 3**j) + Fraction(4, j * 7**j))
                     for j in range(1, m + 1, 2))
        lower, upper = pi_bounds(m)
        error = Fraction(12, (m + 2) * 3**(m + 2))
        for bound in (lower, upper):
            require(0 < (-1)**((m + 1) // 2) * (bound - approx) < error, "tail sign or size")
        z = (approx * 10**f) % 1
        num, den = z.as_integer_ratio()
        e3, rest = remove(den, 3)
        e7, rest = remove(rest, 7)
        require(e3 == e7 == a and gcd(rest, 210) == 1, "reduced denominator")
        j = num * pow(den // 7**a, -1, 7**a) % 7**a
        for s in range(1, a + 1):
            require(j % 7**s == local_numerator(u, s), ("local numerator", u, s))
        print(f"M={m}: checked both valuations and {a} local depths.")
        if u == 1:
            p = lcm(6, 3**(a - 2), order(rest))
            v, _ = remove(p, 7)
            for s in range(a - 4, a + 1):
                stride, size = p * 7**(s - 1 - v), 7**(a - s)
                multiplier = pow(10, stride, den)
                seen = set()
                point = num
                for _ in range(size):
                    seen.add(point)
                    point = point * multiplier % den
                grid = {(num + i * (den // size)) % den for i in range(size)}
                require(point == num and seen == grid, ("orbit", s))
                print(f"s={s}: checked all {size} grid points.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit", action="store_true")
    args = parser.parse_args()
    certificate()
    if args.audit:
        audit()
