#!/usr/bin/env python3
"""Construct a positive integer arctangent series and prescribe its diagonal phases."""

from fractions import Fraction as F
from math import lcm, isqrt
from pathlib import Path
from runpy import run_path

bounds = run_path(str(Path(__file__).with_name("pi-machin-certificate.py")))
pi_bounds = bounds["pi_bounds"]
check = run_path(str(Path(__file__).with_name("pi-log-bands-audit.py")))["check"]


def odd_lcm(k):
    return lcm(*range(1, k+1, 2))


def schedule(cap):
    """The example uses a fixed cap, so the coefficients remain bounded."""
    maximum = odd_lcm(cap)
    levels = [(j, odd_lcm(j)) for j in range(1, cap+1, 2)]

    def level(d):
        budget = min(1 << min(d-1, maximum.bit_length()), maximum)
        return max(j for j, cost in levels if cost <= budget), budget

    return level


def atan_bounds(d, scale):
    """Integer enclosure of scale * atan(10^-d) by alternating terms."""
    lo = hi = 0
    for j in range(1, scale.bit_length()+2, 2):
        term = scale//(j*10**(d*j))
        if j % 4 == 1:
            lo, hi = lo+term, hi+term+1
        else:
            lo, hi = lo-term-1, hi-term
        if not term:
            return lo, hi
    raise ArithmeticError("angle")


def prime(p):
    return p >= 2 and all(p % k for k in range(2, isqrt(p)+1))


def prescribe(limit, cap, digit):
    level = schedule(cap)
    end = limit*level(limit)[0]
    # At clock n use only odd j, paired with d=n/j.
    factors = [[] for _ in range(end+1)]
    for j in range(3, end+1, 2):
        for n in range(j, end+1, j):
            factors[n].append(j)
    coeff = [0]*(end+1)
    scale = 10**(limit+25)
    lo, hi = pi_bounds(limit+30)
    lower, upper = scale*lo//4, scale*hi//4+1
    phase, done = F(0), 0
    planned = {}
    for n, divs in enumerate(factors):
        if not n:
            continue
        phase = (10*phase+sum(F(4*(-1)**(j//2)*coeff[n//j], j) for j in divs)) % 1
        options = [p for p in divs if 10 < p <= cap and prime(p) and p <= level(n//p)[0]]
        if options:
            p = max(options)
            d, step = n//p, odd_lcm(p-2)
            check(d > done, ("already final", n, d))
            unit = 4*(-1)**(p//2)*step
            target = digit(n)
            # Put the new phase in [target/10, target/10 + 1/p).
            shift = -((p*(phase-F(target, 10)))//1)
            k = shift*pow(unit, -1, p) % p
            coeff[d] += k*step
            phase = (phase+F(unit*k, p)) % 1
            check(10*phase//1 == target, ("prescription", n))
        if n <= limit:
            planned[n] = (phase, bool(options), len(options))
        d = done+1
        level_d, budget = level(d)
        if n != d*level_d:
            continue
        modulus = odd_lcm(level_d)
        a, b = atan_bounds(d, scale)
        q = F(lower, b)
        check(0 < a <= b and 0 <= F(upper, a)-q < 1, ("angle precision", d))
        value = coeff[d]+modulus*((q-budget-coeff[d])//modulus)
        check(1 <= value < 30*budget, ("coefficient", d))
        coeff[d] = value
        lower -= value*b
        upper -= value*a
        check(budget*b <= lower <= upper < 3*budget*a, ("remainder", d))
        done = d
    check(done == limit, "unfinished")
    # Recompute every diagonal from final coefficients using the opposite loop order.
    terms = [F(0)]*(limit+1)
    for d in range(1, limit+1):
        for j in range(1, limit//d+1, 2):
            terms[d*j] += F(4*(-1)**(j//2)*coeff[d], j)
    actual = F(0)
    chosen = []
    for n in range(1, limit+1):
        actual = (10*actual+terms[n]) % 1
        expected, controlled, count = planned[n]
        check(actual == expected, ("old phase changed", n))
        if controlled:
            check(10*actual//1 == digit(n), ("readout", n))
            chosen.append(n)
    print(f"cap={cap}, c[1..{limit}] in [{min(coeff[1:limit+1])}, {max(coeff[1:limit+1])}], "
          f"first={chosen[0]}, last={chosen[-1]}, controlled={len(chosen)}, "
          f"multiple options={sum(t[2] > 1 for t in planned.values())}, "
          f"final angle error < {3*level(limit)[1]} * 10^-{limit}")
    return chosen


if __name__ == "__main__":
    a = prescribe(520, 13, lambda _: 0)
    b = prescribe(520, 13, lambda n: (7*n+3) % 10)
    check(a == b, "target-independent positions")
