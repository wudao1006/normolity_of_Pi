#!/usr/bin/env python3
"""Search and certify the three-cut identity in pi-log-unit.md."""

import argparse
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from runpy import run_path


def sibling(name):
    return run_path(str(Path(__file__).with_name(name)))


audit = sibling("pi-log-bands-audit.py")
mul, powers, dot, check = (audit[name] for name in ("mul", "powers", "dot", "check"))
ROOTS = ((1, 3), (3, 1), (-1, 3), (-3, 1), (2, 1), (0, 2), (-1, 2), (1, 2))
SLOW = (-63, 15, 65, -17)
FAST = (0, 0, 0, 0, 3, 3, -1, 0)
RELATION = (1, 1, -1)


def complete(a, b, c, d):
    e = 3 - a - b - 2*c + d
    return a, b, c, d, e, e+c, b+c-d-1, -d


def search():
    from z3 import Abs, Ints, Optimize, Solver, sat, unsat

    u, v, w, t = Ints("u v w t")
    a, b, c, d = slow = (3*u, 5*v, 13*w, 17*t)
    constraints = [
        -3*u + 13*v - 11*w + 47*t == 0,
        -10*u - 6*v - 42*w - 18*t == 0,
        a - b - c + d < 0,  # Fix the overall sign.
        -u - v - 3*w - t != 0,
    ]
    cost = sum(Abs(x) for x in slow)
    opt = Optimize()
    opt.add(*constraints)
    opt.minimize(cost)
    check(opt.check() == sat, "no solution")
    solution = tuple(opt.model().eval(x).as_long() for x in slow)
    check(solution == SLOW, solution)
    smaller = Solver()
    smaller.add(*constraints, cost < sum(map(abs, solution)))
    check(smaller.check() == unsat, "smaller solution not excluded")
    print("Z3: minimum dominant L1 for this relation:", solution, sum(map(abs, solution)))


def angle(coeffs, target):
    # For negative exponents use conjugates, changing only the positive scale.
    product = (1, 0)
    lo = hi = Fraction(0)
    for c, (a, b) in zip(coeffs, ROOTS, strict=True):
        factor = (10-a, b if c >= 0 else -b)
        for _ in range(abs(c)):
            product = mul(product, factor)
        x = Fraction(b, 10-a)
        lower = x - x**3/3
        terms = (c*lower, c*(lower + x**5/5))
        lo += min(terms)
        hi += max(terms)
    real, imag = product
    check(real > 0 and imag == target*real and -1 < lo <= hi < 1, coeffs)


def leading():
    points = [[0, 0] for _ in RELATION]
    for c, (a, b), sign in zip(SLOW, ROOTS[:4], (1, -1, -1, 1), strict=True):
        t = (a, sign*b)
        check(list(powers(t, 4))[-1] == list(powers((3, -1), 4))[-1], t)
        z = (a-1, -sign*b)
        denom = dot(z, z)
        for point, power in zip(points, powers(t, 2), strict=True):
            for col, value in enumerate(mul(z, power)):
                point[col] += Fraction(sign*c*value, denom)
    check(points == [[8, 4], [-152, 4], [-144, 8]], points)
    for (a, b), (c, d) in combinations(points, 2):
        check(abs(a*d-b*c) == 640, "minor")
    check(all(dot(RELATION, col) == 0 for col in zip(*points)), "kernel")
    return points


def intervals(coeffs, bounds, points, limit):
    check(sum(map(abs, coeffs[:4])) == 160 and sum(map(abs, coeffs[4:])) <= 247,
          "tail constant")
    series = [powers((a, -b), limit) for a, b in ROOTS]
    sums = [Fraction(0)]
    for k, terms in enumerate(zip(*series, strict=True)):
        if k:
            imag = dot(coeffs, (z[1] for z in terms))
            sums.append(sums[-1] - Fraction(4*imag, k*10**k))
    count = 0
    for m, phase in enumerate(powers((3, 1), limit)):
        if m < 4 or m % 4:
            continue
        scale = 10**(m//2)
        lo, hi = (scale*x for x in bounds)
        heads = [scale*sums[m-j] for j in range(3)]
        radius = Fraction(36000, m*m)
        for head, point in zip(heads, points, strict=True):
            center = -4*mul(phase, point)[1]/(m*scale)
            check(center-radius <= lo-head <= hi-head <= center+radius, ("tail", m))
        value = dot(RELATION, heads)
        check(value-3*radius <= lo <= hi <= value+3*radius, ("relation", m))
        count += 1
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--search", action="store_true", help="also solve with Z3")
    if parser.parse_args().search:
        search()
    check(complete(0, 0, 0, 0) == FAST, "fast formula")
    for j in range(4):
        basis = complete(*(int(i == j) for i in range(4)))
        angle(tuple(x-y for x, y in zip(basis, FAST, strict=True)), 0)
    coeffs = complete(*SLOW)
    zero = tuple(x-y for x, y in zip(coeffs, FAST, strict=True))
    angle(FAST, 1)
    angle(coeffs, 1)
    angle(zero, 0)
    points = leading()
    limit = 512
    bounds = sibling("pi-machin-certificate.py")["pi_bounds"](limit//2)
    check(0 < bounds[1]-bounds[0] < Fraction(1, 10**(limit//2+20)), "precision")
    count = intervals(coeffs, bounds, points, limit)
    count += intervals(zero, (0, 0), points, limit)
    print("Exact angles and minors verified; primitive relation:", RELATION)
    print(f"Pi and zero control: {3*count} tails, {count} weighted intervals.")


if __name__ == "__main__":
    main()
