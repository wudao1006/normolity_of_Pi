#!/usr/bin/env python3
"""Exact finite checks for the cutoff, inversion and adjacent 89-adic layers."""

from fractions import Fraction
from itertools import product
from math import isqrt, prod
from random import Random

Q = 89


def require(value, detail):
    if not value:
        raise ArithmeticError(detail)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def chi(n):
    return (0, 1, 0, -1)[n % 4]


def coefficient(c, n):
    return sum((Fraction(4*v*chi(n//d), n//d) for d, v in c.items() if n % d == 0),
               Fraction())


def constants():
    limit = 5000
    primes = [p for p in range(2, limit+1) if prime(p)]
    euler = prod(Fraction(p, p-1) for p in primes)
    cap = Fraction(76, 5)
    require(euler < cap and Q in primes and chi(Q) == 1, "Euler cutoff")
    require(Fraction(1, 15)-18*cap/limit > Fraction(1, Q+1) > Fraction(11, 1000),
            "target margin")
    require(4-18*cap/Q > Fraction(9, 10) and 36+18*cap/Q < Fraction(Q, 2), "fold")
    require(4-Fraction(36, Q-1) > cap/(Q+1), "inversion margin")
    for c in range(-9, 10):
        if not c:
            continue
        r = 3 if c % 3 else 5
        for other in range(-9, 10):
            value = Fraction(4*chi(r)*c, r)
            if r == 5:
                value -= Fraction(4*other, 3)
            require(min(value % 1, -value % 1) >= Fraction(1, 15), (c, other))
    print(f"{len(primes)} primes, floor(10^12 M(5000)) = {int(euler*10**12)}")


def finite_cases():
    rng = Random(20261220)
    small = (2, 3, 5, 7, 11)
    divisors = [(prod(p for p, flag in zip(small, bits) if flag), (-1)**sum(bits))
                for bits in product((0, 1), repeat=len(small))]
    base = prod(small)
    choices = list(range(-9, 0)) + list(range(1, 10))
    for e in range(1, 9):
        m = Q**e * base
        c = {base//d*Q**j: rng.choice(choices) for d, _ in divisors for j in range(e+1)}
        left = 4*sum(Fraction(c[m//Q**j], Q**j) for j in range(e+1))
        right = sum(Fraction(mu*chi(d), d)*coefficient(c, m//d) for d, mu in divisors)
        require(left == right, ("inversion", e))
        for k in range(1, 5):
            require(coefficient(c, m*Q**k) == coefficient(c, m)/Q**k, ("higher layers", e, k))

        # Make m the first index of its layer, then start the next layer
        # at the same cofactor, a larger one, or leave it empty.
        for d, _ in divisors:
            if d != 1:
                c.pop(m//d)
        for first in (base, base+1, None):
            upper = {} if first is None else {first*Q**(e+1): rng.choice(choices)}
            for value in choices:
                sample = {**c, **upper, m: value}
                a = coefficient(sample, m)
                require(a == 4*value+coefficient(sample, m//Q)/Q, ("first layer", e, value))
                b = coefficient(sample, m*Q)
                require(b == 4*sample.get(m*Q, 0)+a/Q, ("second layer", e, value))
                require(max(min(a % 1, -a % 1), min(b % 1, -b % 1)) >= Fraction(1, Q+1),
                        ("jump", e, first, value))
    print("8 inversions, 32 higher-layer equalities, 432 adjacent-layer pairs verified.")


if __name__ == "__main__":
    constants()
    finite_cases()
