#!/usr/bin/env python3
"""Certified prefix statistics for the actual greedy arctangent expansion of pi/4."""

from argparse import ArgumentParser
from fractions import Fraction
from math import lcm
from pathlib import Path
from runpy import run_path
from subprocess import check_output


check = run_path(str(Path(__file__).with_name("pi-log-bands-audit.py")))["check"]


def angle(den, scale):
    """Lower/upper integers enclosing scale*atan(1/den), using alternating terms."""
    z = scale//den
    step = den*den
    lo = hi = 0
    j = 1
    while True:
        term = z//j
        if j % 4 == 1:
            lo += term
            hi += term+1
        else:
            lo -= term+1
            hi -= term
        if not term:
            return lo, hi
        z //= step
        j += 2


def greedy(n):
    prec = n+24
    scale = 10**prec
    a, b = angle(5, scale)
    c, d = angle(239, scale)
    low, high = 4*a-d, 4*b-c
    pi = 4*low, 4*high
    digits = [0]
    unit, base = scale, 1
    for k in range(1, n+1):
        unit //= 10
        if 3*k <= prec:
            base *= 10
            left, right = angle(base, scale)
        else:
            left, right = unit-1, unit
        value = low//right
        check(0 <= value == high//left <= 9, ("ambiguous coefficient", k))
        low -= value*right
        high -= value*left
        check(0 <= low <= high < left, ("angular residual", k))
        digits.append(value)
    return digits, pi, scale


def tangent_check(digits, size):
    a, b, t = 1, 1, 1
    for k in range(1, size+1):
        t *= 10
        for _ in range(digits[k]):
            check(a*t >= b, ("tangent subtraction", k))
            a, b = a*t-b, b*t+a
        check(0 <= a*t < b, ("tangent stop", k))


def cross_check(pi_low, pi_high, scale, n):
    source = 'process.stdout.write(require("./pi-circle-stream").checkedPrefix(Number(process.argv[1])))'
    stream = check_output(["node", "-e", source, str(n+1)], cwd=Path(__file__).parent)
    prefix = 3
    for x in stream:
        prefix = 10*prefix+(x-48)
    check(len(stream) == n+1 and pi_low//(scale//10**(n+1)) == prefix
          == pi_high//(scale//10**(n+1)), "Chudnovsky prefix")
    print(f"Checked {n+1} decimal digits against the independent Chudnovsky prefix.")


def direct(digits, m):
    return sum(Fraction(4*(-1)**(j//2)*digits[d]*10**(m-d*j), j)
               for d in range(1, m+1) for j in range(1, m//d+1, 2)) % 1


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--cross", action="store_true", help="also check pi via Node and Chudnovsky")
    args = parser.parse_args()
    n = 10000
    digits, (lo, hi), scale = greedy(n)
    tangent_check(digits, 128)
    if args.cross:
        cross_check(lo, hi, scale, n)
    print("First 35 greedy coefficients:", "".join(str(x) for x in digits[1:36]))
    # numerator[m] = m*a_m, so every operation below uses integer arithmetic.
    numerator = [0]*(n+1)
    for d in range(1, n+1):
        step = 4*d*digits[d]
        for j in range(1, n//d+1, 2):
            numerator[d*j] += step if j % 4 == 1 else -step
    common = lcm(*range(1, n+1, 2))
    phase = nonzero = jump = far = match = 0
    for m in range(1, n+1):
        nonzero += digits[m] > 0
        v, rem = divmod(common*numerator[m], m)
        check(rem == 0, ("logarithmic denominator", m))
        phase = (10*phase+v) % common
        if m <= 128:
            check(direct(digits, m) == Fraction(phase, common), ("direct expansion", m))
        jump += 22*min(v % common, -v % common) > common
        scale //= 10
        check(lo//scale == hi//scale and (10*lo)//scale == (10*hi)//scale,
              ("ambiguous pi digit", m))
        x0, x1 = lo % scale, hi % scale
        match += 10*phase//common == 10*x0//scale
        den = scale*common
        delta = (phase*scale-x0*common) % den
        distance = 242*min(delta, den-delta)
        uncertainty = 242*(x1-x0)*common
        check(abs(distance-den) > uncertainty, ("distance threshold", m))
        far += distance > den
        if m in (100, 1000, n):
            print(f"N={m}: nonzero={nonzero}, shift error > 1/22: {jump}, "
                  f"distance > 1/242: {far}, same next digit: {match}")


if __name__ == "__main__":
    main()
