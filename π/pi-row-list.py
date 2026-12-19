#!/usr/bin/env python3
"""List compatible words for the exact two-row model, using strict rational inequalities."""

import argparse
from fractions import Fraction
from itertools import product
from math import ceil, floor, gcd, lcm
from pathlib import Path
from runpy import run_path


rows = run_path(str(Path(__file__).with_name("pi-row-decode.py")))
F, apply, check = (rows[k] for k in ("F", "apply", "check"))


def integers(expr):
    scale = lcm(*(a.denominator for a in expr))
    return tuple(int(a*scale) for a in expr)


def feasible(forms):
    """Eliminate the first variable, keeping all inequalities strictly positive."""
    while len(forms[0]) > 2:
        pos, neg, rest = [], [], set()
        for row in forms:
            if row[0] > 0:
                pos.append(row)
            elif row[0] < 0:
                neg.append(row)
            else:
                rest.add(row[1:])
        for p in pos:
            for n in neg:
                reduced = tuple(p[0]*y-n[0]*x for x, y in zip(p[1:], n[1:]))
                if not any(reduced[:-1]):
                    if reduced[-1] <= 0:
                        return False
                    continue
                divisor = gcd(*reduced)
                rest.add(tuple(x//divisor for x in reduced))
        forms = list(rest)
    # The final variable is the decimal remainder t in (0,1).
    lo, hi = 0, 1
    for a, b in forms:
        if a > 0:
            lo = max(lo, Fraction(-b, a))
        elif a < 0:
            hi = min(hi, Fraction(-b, a))
        elif b <= 0:
            return False
        if lo >= hi:
            return False
    return True


def compatible(cells, word):
    m = len(cells)-3
    branches = []
    for i in range(m+1):
        f = apply(F, cells, i)
        d = Fraction(100, 10**(m-i))
        low = floor((f-1-d*(word+1))/100) + 1
        high = ceil((f+20-d*word)/100)
        if low >= high:
            return False
        branches.append([(d, d*word+100*z-f) for z in range(low, high)])
    for path in product(*branches):
        # Affine coefficients of epsilon_i in (epsilon_0, epsilon_1, t, 1).
        a, b = (1, 0, 0, 0), (0, 1, 0, 0)
        variables = [a, b, (0, 0, 1, 0)]
        for d, offset in path:
            a, b = b, tuple(Fraction(y-10*x+v, 10) for x, y, v in zip(a, b, (0, 0, d, offset)))
            variables.append(b)
        forms = []
        for x, y, t, c in variables:
            forms.extend((integers((x, y, t, c)), integers((-x, -y, -t, 1-c))))
        if feasible(forms):
            return True
    return False


def candidates(cells):
    words = [0]
    for r in range(4, len(cells)+1):
        prefix = cells[:r]
        words = [10*w+d for w in words for d in range(10) if compatible(prefix, 10*w+d)]
    return words


def audit_z3(samples):
    from z3 import Real, Solver, ToInt, sat, unsat

    tested = 0
    for cells in samples:
        m = len(cells)-3
        x = Real("x")
        v = [Real(f"v{i}") for i in range(len(cells))]
        solver = Solver()
        for c, value in zip(cells, v):
            solver.add(c < 100*value, 100*value < c+1)
        for i in range(m+1):
            z = apply(F, v, i) - 10**i*x
            solver.add(z == ToInt(z))
        expected = set(candidates(cells))
        for w in range(10**m):
            solver.push()
            solver.add(w < 10**m*x, 10**m*x < w+1)
            verdict = solver.check()
            check(verdict in (sat, unsat) and (verdict == sat) == (w in expected), (cells, w, verdict))
            solver.pop()
            tested += 1
    print("Z3 comparisons against the original equations:", tested)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cells", type=int, nargs="*", help="one integer in 0..99 per column")
    parser.add_argument("--z3", action="store_true", help="check small examples with z3-solver")
    args = parser.parse_args()
    if args.cells:
        if len(args.cells) < 4 or not all(0 <= c < 100 for c in args.cells):
            parser.error("expected at least four grid numbers, each in 0..99")
        digits = len(args.cells)-3
        print(" ".join(f"{w:0{digits}d}" for w in candidates(args.cells)))
        return
    samples = [(c,)*5 for c in (0, 1, 4, 50, 99)]
    samples.extend([(0, 99, 0, 99, 0), (31, 41, 59, 26, 53), (27, 18, 28, 18, 28)])
    for cells in samples:
        found = candidates(cells)
        check(found == [i for i in range(100) if compatible(cells, i)], ("pruning", cells))
        print(cells, " ".join(f"{w:02d}" for w in found))
    for r in range(4, 13):
        words = candidates([1]*r)
        check(all(j*(10**(r-3)-1)//9 in words for j in (2, 3)), ("constant paths", r))
    print("Constant-path ambiguity verified for 4..12 columns.")
    if args.z3:
        audit_z3(samples + [(11, 7, 42, 19, 89, 3), (1,)*6])


if __name__ == "__main__":
    main()
