#!/usr/bin/env python3
"""Exact ranks for the real and imaginary moment rows of the log tails."""

import argparse
from fractions import Fraction
from math import comb


def multiply(z, w):
    x, y = z
    u, v = w
    return x * u - y * v, x * v + y * u


def moments(z, size):
    # D=t*d/dt. Apply D^p to (zt-1)f=1, then evaluate at t=1.
    x, y = z
    norm = (x - 1)**2 + y**2
    inverse = Fraction(x - 1, norm), Fraction(-y, norm)
    base = []
    for p in range(size + 1):
        lower = tuple(sum(comb(p, k) * base[k][i] for k in range(p)) for i in (0, 1))
        u, v = multiply(z, lower)
        base.append(multiply(inverse, (int(p == 0) - u, -v)))
        row = [base[-1]]
        power = (1, 0)
        # (zt)^(j+1)/(zt-1) - (zt)^j/(zt-1) = (zt)^j.
        for j in range(size - 1):
            row.append(tuple(row[-1][i] + j**p * power[i] for i in (0, 1)))
            power = multiply(z, power)
        yield row


def rank_profile(size):
    pivots = {}
    determinant = Fraction(1)
    rows = []
    for p, (a, b) in enumerate(zip(moments((1, 3), size), moments((3, -1), size),
                                    strict=True)):
        for i, sign in [(1, -1), (0, 1)]:
            row = [sign * (2 * u[i] - v[i]) for u, v in zip(a, b, strict=True)]
            rows.append(row)
            for col, pivot in pivots.items():
                factor = row[col]
                row = [x - factor * y for x, y in zip(row, pivot, strict=True)]
            col = next((j for j, value in enumerate(row) if value), None)
            if col is not None:
                determinant *= row[col] * (-1)**sum(j > col for j in pivots)
                pivots[col] = [x / row[col] for x in row]
        if len(pivots) == size:
            if size == 4:
                h = (50, -42, 9, -2)
                values = [sum(x * y for x, y in zip(row, h, strict=True)) for row in rows]
                if determinant != 680 or values != [0, 0, Fraction(38, 5), Fraction(1502, 15)]:
                    raise ArithmeticError((determinant, values))
            return p
    raise ArithmeticError(("insufficient rank", size))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-dimension", type=int, default=16)
    args = parser.parse_args()
    if args.max_dimension < 1:
        parser.error("dimension must be positive")
    for size in range(1, args.max_dimension + 1):
        print(f"r={size:2d}  first full rank B={rank_profile(size)}")


if __name__ == "__main__":
    main()
