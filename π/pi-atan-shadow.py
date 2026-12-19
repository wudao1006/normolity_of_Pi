#!/usr/bin/env python3
"""Integer and rational checks for the bounded arctangent weight criterion."""

from fractions import Fraction as F
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

check = run_path(str(Path(__file__).with_name("pi-log-bands-audit.py")))["check"]


def rough_bound():
    limit = 100000
    prime = bytearray([1])*(limit+1)
    for p in range(2, isqrt(limit)+1):
        if prime[p]:
            prime[p*p::p] = bytes((limit-p*p)//p+1)
    scale = 10**12
    lower = scale
    for p in range(2, limit+1):
        if prime[p]:
            lower = lower*(p-1)//p
    remainder = lower - 864*(scale//limit)
    check(25*remainder > scale, "rough density")
    print(f"At scale {scale}, lower bound {lower}, after exclusions {remainder}.")


def divisors(n):
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            yield d
            if d*d != n:
                yield n//d


def chi(j):
    if j % 2 == 0:
        return 0
    return 1 if j % 4 == 1 else -1


def test_gap():
    p, bound = 101, 9
    prime = 10000019
    check(sorted(divisors(prime)) == [1, prime], "prime")
    u = prime**2
    factors = (1, prime, u)
    tail = sum(F(1, j) for j in factors if j > 1)
    tested = 0
    for d in range(1, p):
        q = p*d
        check(gcd(q, u) == 1, "coprime")
        envelope = 4*bound*sum(F(1, j) for j in divisors(q))*tail
        check(2*q*envelope < 1, "tail")
        for c in range(-bound, bound+1):
            if not c:
                continue

            def weight(k):
                if k == d*u:
                    return c
                if k % u == 0 and d % (k//u) == 0:
                    return 0
                return ((k+c) % (2*bound+1))-bound

            main = sum(F(4*chi(j)*weight(q*u//j), j) for j in divisors(q))
            actual = sum(F(4*chi(j*t)*weight(q*u//(j*t)), j*t)
                         for j in divisors(q) for t in factors)
            check((q*main).denominator == 1 and (q*main) % p == (4*chi(p)*d*c) % p != 0,
                  "distinguished prime")
            check(abs(actual-main) <= envelope and min(actual % 1, -actual % 1) > F(1, 2*q),
                  "distance")
            tested += 1
    print(f"{tested} signed examples with a nonzero minimal divisor checked.")


def check_rough_moments():
    # The CRT calculation in a finite model, with powers of 2 and 3 capped.
    modulus = (2**3)*(3**2)*5*7*11
    samples = [n for n in range(1, modulus+1) if all(n % p for p in (5, 7, 11))]
    check(F(len(samples), modulus) == prod(F(p-1, p) for p in (5, 7, 11)), "gap frequency")
    for t in (2, 4, 8, 3, 9):
        check(sum(n % t == 0 for n in samples)*t == len(samples), "conditional moment")


if __name__ == "__main__":
    rough_bound()
    check_rough_moments()
    test_gap()
