#!/usr/bin/env python3
"""Certify all leading affine window determinants using polynomial division."""

import argparse
import hashlib
import subprocess
from itertools import product
from math import isqrt
from pathlib import Path

from flint import arb, ctx, nmod_poly


PRIME = 998244353


def check(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def certified_digits(length):
    script = "process.stdout.write(require('./pi-circle-stream').checkedPrefix(Number(process.argv[1])))"
    digits = subprocess.check_output(["node", "-e", script, str(length)], cwd=Path(__file__).parent)
    check(digits.isdigit() and len(digits) == length, "wrong digit count")
    ctx.dps = length+50
    pi = 16*(arb(1)/5).atan() - 4*(arb(1)/239).atan()
    other = ((pi-3)*10**length).floor().unique_fmpz()
    check(other is not None and str(other).encode() == digits, "independent Machin interval")
    return digits


def compose(u, v):
    a, b, c, d = u
    e, f, g, h = v
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def advance(pair, matrix):
    x, y = pair
    a, b, c, d = matrix
    return a*x+b*y, c*x+d*y


class DegreeDrop(Exception):
    """The first prefix determinant that vanishes modulo the chosen prime."""


def batch(a, b, steps, leading, leaf):
    # A block of s linear quotients and the output leading terms use only
    # the top 2s+2 coefficients, padded to the degree of a.
    skip = a.degree() - (2*steps+1)
    check(skip >= 0 and a.degree() == b.degree()+1, "degree invariant")
    if skip:
        a, b = a.right_shift(skip), b.right_shift(skip)
    if steps <= leaf:
        one, zero = nmod_poly([1], a.modulus()), nmod_poly([], a.modulus())
        p, q, u, v = one, zero, zero, one
        for _ in range(steps):
            quotient, remainder = divmod(a, b)
            if remainder.degree() != b.degree()-1:
                raise DegreeDrop(len(leading))
            leading.append(int(remainder.leading_coefficient()))
            p, q, u, v = u, v, p-quotient*u, q-quotient*v
            a, b = b, remainder
        return p, q, u, v

    half = steps//2
    left = batch(a, b, half, leading, leaf)
    x, y = advance((a, b), left)
    right = batch(x, y, steps-half, leading, leaf)
    return compose(right, left)


def profile(values, prime, leaf=64):
    m = len(values)
    check(m % 2 == 1, "expected 2k-1 differences")
    a = nmod_poly([1], prime).left_shift(m)
    b = nmod_poly([v % prime for v in reversed(values)], prime)
    if b.degree() < m-1:
        raise DegreeDrop(1)
    leading = [1, int(b.leading_coefficient())]
    mat = batch(a, b, m//2, leading, leaf)
    x, y = advance((a, b), mat)
    check(x.degree() == m-m//2 and y.degree() == m-m//2-1, "final degrees")
    check([int(x.leading_coefficient()), int(y.leading_coefficient())] == leading[-2:], "final coefficients")
    p, q, u, v = mat
    check(p*v-q*u == nmod_poly([(-1)**(m//2) % prime], prime), "unimodular transform")
    det = 1
    for k in range(1, len(leading)):
        det = det*leading[k-1]*leading[k]*(1 if k % 2 else -1) % prime
        check(det != 0, ("zero determinant", k))
        yield det


def direct(values, size, prime):
    a = [values[i:i+size] for i in range(size)]
    det = 1
    for j in range(size):
        i = next((i for i in range(j, size) if a[i][j] % prime), None)
        if i is None:
            return 0
        if i != j:
            det = -det
            a[j], a[i] = a[i], a[j]
        det = det*a[j][j] % prime
        inv = pow(a[j][j], -1, prime)
        for row in a[j+1:]:
            mult = row[j]*inv % prime
            for t in range(j, size):
                row[t] = (row[t]-mult*a[j][t]) % prime
    return det


def audit():
    cases = 0
    for prime in (2, 3, 5):
        for seq in product(range(2), repeat=9):
            values = list(seq)
            expected = [direct(values, k, prime) for k in range(1, 6)]
            try:
                got = list(profile(values, prime, leaf=1))
            except DegreeDrop as drop:
                check(0 in expected and drop.args[0] == expected.index(0)+1, (prime, seq, expected))
            else:
                check(got == expected, (prime, seq, expected, got))
            cases += 1
    print("Exhaustive modular profiles:", cases, flush=True)


def certify(digits, prime, offset):
    width = len(digits)//2
    values = [y-x for x, y in zip(digits, digits[1:])]
    digest = hashlib.sha256()
    print(f"Position offset: {offset}, width: {width}", flush=True)
    for k, det in enumerate(profile(values, prime), 1):
        digest.update(det.to_bytes(4, "little"))
        if k <= 30:
            check(det == direct(values, k, prime), ("Gaussian check", k))
        if k in (1, 10, 100, 1000, 10000, 100000, width):
            print(f"k={k}: determinant mod {prime} = {det}")
    check(k == width, "incomplete profile")
    print("Nonzero determinants:", k, "SHA256 (uint32 LE):", digest.hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=500_000)
    parser.add_argument("--prime", type=int, default=PRIME)
    args = parser.parse_args()
    check(args.width >= 1 and 2 <= args.prime < 2**32, "invalid width or modulus")
    check(all(args.prime % i for i in range(2, isqrt(args.prime)+1)), "modulus not prime")
    audit()
    digits = certified_digits(2*args.width)
    print("Decimal digits SHA256:", hashlib.sha256(digits).hexdigest(), flush=True)
    certify(digits, args.prime, 0)
    if args.width > 1:
        certify(digits[1:-1], args.prime, 1)


if __name__ == "__main__":
    main()
