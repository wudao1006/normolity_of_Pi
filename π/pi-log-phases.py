#!/usr/bin/env python3
"""Exact phase groups of initial logarithmic sums. Standard library only."""

from fractions import Fraction as F
from math import comb, gcd, lcm, prod
from pathlib import Path
from runpy import run_path

check = run_path(str(Path(__file__).with_name("pi-log-bands-audit.py")))["check"]


def valuation(n, p):
    a = 0
    while n % p == 0:
        a += 1
        n //= p
    return a


def generators(n, g):
    h = n//g
    check(g >= 4 and h >= 1 and 2*h <= g, "gap")
    primes = bytearray([1])*(h+1)
    for p in range(2, h+1):
        if not primes[p]:
            continue
        primes[2*p::p] = bytes(h//p-1)
        if p == 2:
            continue
        power, maximum, best = 1, 0, 0
        while p*power <= h:
            power *= p
            order = power if p != 5 else power//5**min(n % power, valuation(power, 5))
            if order > maximum:
                maximum, best = order, power
        if maximum == 1:
            continue
        t, r = divmod(n, best)
        phase = F((-1)**(best//2+r)*10**r*comb(best-1, r), best) % 1
        check(phase.denominator == maximum, ("order", p, best))
        yield t, phase


def weights(data, target):
    """Unique weights modulo the individual orders for a desired change in phase."""
    size = prod(v.denominator for _, v in data)
    goal = target*size
    check(goal.denominator == 1, "outside attainable group")
    result = []
    for t, value in data:
        d = value.denominator
        unit = value.numerator*(size//d)
        check(gcd(unit, d) == 1, "CRT unit")
        result.append((t, goal.numerator*pow(unit, -1, d) % d))
    return result


def expansion(n, t, extra):
    """Evaluate all contributing powers of i*x^t*(1-10*x) by the binomial theorem."""
    terms = {}
    for k in range(1, (n+extra)//t+1, 2):
        for j in range(min(n+extra-k*t, k)+1):
            i = k*t+j
            terms[i] = terms.get(i, 0) + F((-1)**(k//2+j)*comb(k, j)*10**j, k)
    total = sum(a*10**(n-k) for k, a in terms.items() if k <= n)
    yield total
    for k in range(n+1, n+extra+1):
        if k in terms:
            total += terms[k]/10**(k-n)
        yield total


def verify(n, g):
    h = n//g
    data = list(generators(n, g))
    size = prod(v.denominator for _, v in data)
    # Independent 5-adic upper bound from the two simultaneous denominator constraints.
    k = lcm(*range(1, h+1))
    odd = k//(k & -k)
    a = max([0]+[valuation(gcd(j, k), 5)+j-n for j in range(g, n+1)])
    check(size == odd//5**(valuation(odd, 5)-a), ("size", n, g))
    for t, phase in data:
        values = list(expansion(n, t, g-h))
        check(values[0] % 1 == phase and all(v == 0 for v in values[h:]), ("reunion", n, t))
    gregory = sum(F(4*(-1)**(j//2)*pow(10, n, j), j) for j in range(1, h+1, 2)) % 1
    for target in (F(0), F(1, size), F(size//2, size), F(size-1, size)):
        result = weights(data, target-gregory)
        delta = sum(w*v for (_, w), (_, v) in zip(result, data, strict=True))
        check((gregory+delta-target) % 1 == 0, ("CRT", n, target))
    return size, gregory, weights(data, -gregory)


def main():
    for h in range(1, 41):
        g = max(2*h, 4)
        for r in range(g):
            verify(h*g+r, g)
    print("Verified all n = gH+r, 1<=H<=40, g=max(4,2H), 0<=r<g.")
    for n, g in ((761, 54), (2000, 103), (2001, 103)):
        size, initial, change = verify(n, g)
        print(f"n={n}, g={g}, group={size}, initial={initial}, zeroing weights={change}")


if __name__ == "__main__":
    main()
