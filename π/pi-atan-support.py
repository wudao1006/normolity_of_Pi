#!/usr/bin/env python3
"""Exact finite identities in the support proof. No asymptotic tests."""

from collections import Counter, defaultdict
from math import gcd, lcm
from pathlib import Path
from runpy import run_path

audit = run_path(str(Path(__file__).with_name("pi-atan-shadow-audit.py")))
check = audit["check"]


def gaussian_prefix(size):
    digits = audit["greedy"](size)[0]
    a, b = 1, 1
    points = []
    for m, c in enumerate(digits[1:], 1):
        q = 10**m
        for _ in range(c):
            check(q*b > a, ("before subtracting", m))
            a, b = q*a+b, q*b-a
        check(0 < q*b < a and a % 10 in (1, 9) and b % 10 in (1, 9),
              ("residual and units", m))
        if c:
            points.append((m, c, a, b))

    count = 0
    for i, (_, _, a, b) in enumerate(points):
        u, v = 1, 0
        for m, c, next_a, next_b in points[i+1:i+6]:
            q = 10**m
            for _ in range(c):
                u, v = q*u-v, q*v+u
            # U+iV is scaled by the common decimal denominator.
            check((a*u+b*v, b*u-a*v) == (next_a, next_b), ("tail determinant", i, m))
            count += 1
    print(f"Gaussian prefix of length {size}, {count} tail products verified.")
    print("First 35 weights:", "".join(map(str, digits[1:36])))


def chi(n):
    return (0, 1, 0, -1)[n % 4]


def product(factors):
    # P(z)=prod (1+i*b*z^m)^a with b=beta^m. Integer coefficient pairs.
    p = [(1, 0)]
    for m, a, beta in factors:
        b = beta**m
        for _ in range(a):
            last = len(p)
            p.extend([(0, 0)]*m)
            for j in range(last-1, -1, -1):
                x, y = p[j]
                u, v = p[j+m]
                p[j+m] = u-b*y, v+b*x
    return p


def derivative_check(factors, limit):
    p = product(factors)
    # Q=conj(P); compute PQ and z(P'Q-PQ')/(2i) directly.
    pq = Counter()
    numerator = Counter()
    for j, (a, b) in enumerate(p):
        for k, (c, d) in enumerate(p):
            pq[j+k] += a*c+b*d
            numerator[j+k] += j*(b*c-a*d)
    expected = Counter()
    for m, a, beta in factors:
        for n in range(m, limit+1, m):
            expected[n] += m*a*chi(n//m)*beta**n
    for n in range(1, limit+1):
        check(numerator[n] == sum(value*expected[n-j] for j, value in pq.items() if j < n),
              ("formal logarithmic derivative", n))
    return expected


def inversion_check(factors, limit, expected):
    groups = defaultdict(Counter)
    actual = Counter()
    for m, a, beta in factors:
        actual[m] += m*a
        for n in range(m, limit+1, m):
            groups[n][beta] += m*a*chi(n//m)
    mu = [0]*(limit+1)
    mu[1] = 1
    for d in range(1, limit+1):
        for n in range(2*d, limit+1, d):
            mu[n] -= mu[d]
    for n in range(1, limit+1):
        restored = sum(mu[d]*chi(d)*sum(groups[n//d].values())
                       for d in range(1, n+1) if n % d == 0)
        check(restored == actual[n], ("inversion", n))
        check(sum(v*beta**n for beta, v in groups[n].items()) == expected[n],
              ("grouped coefficients", n))
    degrees = 2*sum(m*a for m, a, _ in factors)
    for v in range(1, limit+1):
        h = {m//gcd(m, v) for m, _, _ in factors}
        step = 4*lcm(*h)
        for k in range(1, degrees+len(groups[v])+1):
            t = 1+step*k
            check(chi(t) == 1 and all((v*t % m == 0) == (v % m == 0) for m, _, _ in factors),
                  ("divisibility filter", v, k))
        check(2*sum(abs(a) for a in groups[v].values()) <= degrees, ("total bound", v))


if __name__ == "__main__":
    gaussian_prefix(64)
    # Include repeated degrees, repeated bases and collisions in both.
    sample = [(1, 2, 1), (2, 1, 2), (3, 1, 1), (3, 2, 3),
              (3, 1, 3), (5, 3, 1), (6, 1, 2), (9, 1, 3), (11, 1, 2)]
    limit = 256
    inversion_check(sample, limit, derivative_check(sample, limit))
    print(f"Formal derivative, divisibility filter and inversion verified to degree {limit}.")
