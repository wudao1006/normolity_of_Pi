#!/usr/bin/env python3
"""Verify the unit-threshold degree for single-arc Fourier tests, without sampling pi."""

import argparse
import runpy
from fractions import Fraction
from math import comb
from pathlib import Path

pi_bounds = runpy.run_path(str(Path(__file__).with_name("pi-machin-certificate.py")))["pi_bounds"]


def tangent_square_bounds(cells):
    # x <= tan x <= x/(1-x^2/2); round outward to keep denominators small.
    lo, hi = (v / (2*cells) for v in pi_bounds(18))
    scale = 10**42
    return (Fraction(int(lo**2 * scale), scale),
            Fraction(int((hi/(1-hi**2/2))**2 * scale) + 1, scale))


def energy_bounds(m, low, high):
    # Twice the nonconstant part has terms binom(m,j)*binom(m+j-1,j-1)*s^j.
    lower = upper = Fraction(1)
    a, b = m*low, m*high
    for j in range(1, m+1):
        lower += a
        upper += b
        ratio = Fraction((m-j)*(m+j), j*(j+1))
        a *= low*ratio
        b *= high*ratio
        # Successive ratios decrease, so a geometric tail is an upper bound.
        if high*ratio < 1 and b < Fraction(1, 10**10):
            return lower/2, (upper + b/(1-high*ratio))/2
    raise AssertionError("unreachable")


def certify(windows):
    if not 1 <= windows <= 10**20:
        raise ValueError("expected between 1 and 10^20 windows")
    bounds = tangent_square_bounds(10**10)
    left, right = 0, 1
    while energy_bounds(right, *bounds)[0] <= windows:
        left, right = right, 2*right
    while left+1 < right:
        mid = (left+right)//2
        if energy_bounds(mid, *bounds)[0] > windows:
            right = mid
        else:
            left = mid
    prev = energy_bounds(left, *bounds)[1]
    now = energy_bounds(right, *bounds)[0]
    assert now > windows
    print(f"N={windows} m={right} E(m)>{int(now*1000)}/1000")
    print(f"E(m-1)+1<{int((prev+1)*1000)+1}/1000")
    if prev + 1 >= windows:
        print("Sufficiency only; minimality not certified by these bounds.")
    else:
        print("Minimal for the unit threshold over arbitrary measures on a closed arc.")


def audit():
    # Direct coefficient recurrence for e^(im*t/2) T_m(u cos(t/2)).
    for u in [Fraction(1), Fraction(7, 6), Fraction(5, 3)]:
        before, current = [Fraction(1)], [u/2, u/2]
        for m in range(1, 41):
            norm = sum(c*c for c in current)
            exact = (1 + sum(comb(m,j)*comb(m+j-1,j-1)*(u*u-1)**j
                             for j in range(1, m+1))) / 2
            lo, hi = energy_bounds(m, u*u-1, u*u-1)
            assert lo <= exact == norm <= hi
            after = [u*(a+b)-c for a,b,c in zip([0]+current, current+[0], [0]+before+[0])]
            before, current = current, after
    print("120 direct coefficient and tail comparisons passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("windows", type=int, nargs="?", default=241641121048-9)
    parser.add_argument("--audit", action="store_true")
    args = parser.parse_args()
    if args.audit:
        audit()
    certify(args.windows)
