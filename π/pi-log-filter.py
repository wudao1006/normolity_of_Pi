#!/usr/bin/env python3
"""Exact finite checks for pi-log-filter.md. No digit input or floating point."""

from fractions import Fraction as F
from itertools import accumulate
from math import comb, factorial, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path


def sibling(name):
    return run_path(str(Path(__file__).with_name(name)))


audit = sibling("pi-log-bands-audit.py")
check, dot, mul, powers = (audit[name] for name in ("check", "dot", "mul", "powers"))
pi_bounds = sibling("pi-machin-certificate.py")["pi_bounds"]

ROOTS = ((1, 3), (3, 1), (-1, 3), (-3, 1), (0, 2), (2, 2))
U = (2, 1, 0, 0, 0, 0)
V = (-27, 8, -7, 36, -7, 36)
OTHER = tuple(2*v-u for u, v in zip(U, V, strict=True))
P = (10000, -56, 1)
NORMAL = sum(P)
N, M, S = 761, 1464, 44
TARGET = 9999998372


def identities():
    a, b, c, d, e, f = ((10-x, y) for x, y in ROOTS)
    check(mul(mul(a, a), b) == (450, 450), "pi/4")
    check(mul(a, b) == (60, 30) and mul(c, e) == (104, 52), "first angle relation")
    check(mul(d, f) == (102, 34), "second angle relation")
    r = (1, 1, -1, 0, -1, 0)
    t = (-1, 0, 0, 1, 0, 1)
    check(tuple(x+7*y+36*z for x, y, z in zip(U, r, t, strict=True)) == V, "weights")
    check(NORMAL == 9945 and sum(map(abs, V[:4])) == 78 and V[4:] == (-7, 36),
          "normalization and tail weights")
    for j, root in enumerate(ROOTS):
        norm = dot(root, root)
        check(norm == (10, 10, 10, 10, 4, 8)[j] and 9*norm < 100, ("modulus", j))
        x, y = list(powers(root, 4))[-1]
        w = (F(10000*x, x*x+y*y), F(-10000*y, x*x+y*y))
        if j < 4:
            check(w[0] == 28 and abs(w[1]) == 96 and dot(w, w) == P[0], ("root", j))
        else:
            check(w == ((625, 0), (F(-625, 4), 0))[j-4], ("fast root", j))
            majorant = sum(abs(coef)*abs(w[0])**i for i, coef in enumerate(P))
            check(majorant < NORMAL*(44, F(87, 20))[j-4], ("fast bound", j))


def direct_heads(limit):
    """Reference path: Gaussian powers and complete, unscaled rational sums."""
    heads = {v: [F(0)] for v in (U, OTHER, V)}
    series = [powers(z, limit) for z in ROOTS]
    for k, row in enumerate(zip(*series, strict=True)):
        if not k:
            continue
        imag = [y for _, y in row]
        for v, sums in heads.items():
            sums.append(sums[-1] + F(4*dot(v, imag), k*10**k))
    check([[(a[k]-a[k-1])*k*10**k for k in (1, 2)] for a in heads.values()]
          == [[28, 72], [-28, -72], [0, 0]], "initial cancellation")
    return heads


def coefficients(limit):
    """Integer path: each imaginary part satisfies a second-order recurrence."""
    prev = [0]*len(ROOTS)
    curr = [b for _, b in ROOTS]
    result = [0]
    for _ in range(limit):
        result.append(4*dot(V, curr))
        prev, curr = curr, [2*a*y-(a*a+b*b)*x
                            for (a, b), x, y in zip(ROOTS, prev, curr, strict=True)]
    check(result[1:5] == [0, 0, 9552, -3072], "initial coefficients")
    return result


def valuations(c, limit):
    primes = [p for p in range(3, limit+1, 2)
              if all(p % d for d in range(3, isqrt(p)+1, 2))]
    common = lcm(*range(1, limit//3+1))
    for k in range(1, limit+1):
        check(c[k] % 2**(k//2+2) == 0, ("2-adic", k))
    for p in primes:  # Includes 5, before the separate powers of 10 are applied.
        sign = 1 if p % 4 == 1 else -1
        for k in range(p, limit+1, p):
            power = p
            while k % (power*p) == 0:
                power *= p
            check((c[k]-sign*c[k//p]) % power == 0, ("Frobenius", p, k))
            check(common*c[k] % power == 0, ("odd denominator", p, k))
    return primes


def filter_weights(s):
    # Compare convolution with the coefficient recurrence from P W' = s P' W.
    direct = [1]
    for _ in range(s):
        row = [0]*(len(direct)+2)
        for j, a in enumerate(direct):
            for i, b in enumerate(P):
                row[j+i] += a*b
        direct = row
    weights = [10000**s]
    for j in range(2*s):
        prev = weights[j-1] if j else 0
        num = 56*(j-s)*weights[j] + (2*s-j+1)*prev
        value, rem = divmod(num, 10000*(j+1))
        check(rem == 0, ("weight recurrence", s, j))
        weights.append(value)
    check(weights == direct and sum(weights) == NORMAL**s, ("filter", s))
    for j, a in enumerate(weights):
        check(a % 10**(4*max(s-j, 0)) == 0, ("weight valuation", s, j))
    return weights


def residue(c, n, m, s, weights):
    check(m//2-2*s <= n <= m-4*s, "denominator range")
    common = lcm(*range(1, m//3+1))
    if n+2-m//2+2*s >= m.bit_length()-1:
        common //= common & -common
    scale = common * 5**(m-4*s-n)
    modulus = scale * NORMAL**s
    prefix = list(accumulate(weights))
    total = 0
    for k in range(1, m+1):
        a = prefix[min(2*s, (m-k)//4)]
        num = scale*c[k]*a*10**max(n-k, 0)
        term, rem = divmod(num, k*10**max(k-n, 0))
        check(rem == 0, ("term integrality", n, m, s, k))
        total = (total+term) % modulus
    return total, modulus


def error(n, m, s):
    check(m % 8 == 0 and 0 <= 8*s < m, "cut range")
    h = m-8*s
    integral = sum(F((-1)**j*comb(s, j), h+8*j+1) for j in range(s+1))
    beta = F(8**s*factorial(s), prod(h+1+8*j for j in range(s+1)))
    check(0 < integral == beta <= F(1, (h+1)*comb(m//8, s)), ("beta", m, s))
    return F(2*10**n, (h+1)*10**(m//2)) * (
        78*F(10000, NORMAL)**s/comb(m//8, s)
        + 36*F(4, 5)**(m//2)*F(87, 20)**s + 7*F(2, 5)**(m//2)*44**s)


def verify(heads, c, bounds, n, m, s):
    weights = filter_weights(s)
    values = {v: 10**n*dot(weights, (a[m-4*j] for j in range(2*s+1)))/NORMAL**s
              for v, a in heads.items()}
    x = values[V]
    check(2*x == values[U]+values[OTHER], "linear combination")
    r, d = residue(c, n, m, s, weights)
    check(x % 1 == F(r, d) and d % x.denominator == 0, ("residue", n, m, s))
    radius = error(n, m, s)
    lo, hi = bounds
    check(x-radius < 10**n*lo < 10**n*hi < x+radius, ("Machin", n, m, s))
    return values, r, d, radius


def rates():
    # Each interval encloses 10**(100*rate). Compare by raising to power 1000.
    factors = (10**4*F(10000, NORMAL)**5*F(5**5*19**19, 24**24),
               10**4*F(4, 5)**96*F(87, 20)**5,
               10**4*F(2, 5)**96*44**5)
    e_lo = sum(F(1, factorial(j)) for j in range(13))
    e_hi = e_lo + F(1, 12*factorial(12))
    base = NORMAL**5 * 5**72
    intervals = [(a, a) for a in factors] + [(base*e_lo**64, base*e_hi**64)]
    lower = (-1322, -2111, -25985, 98108)
    for (lo, hi), a in zip(intervals, lower, strict=True):
        check(F(10)**a < lo**1000 <= hi**1000 < F(10)**(a+1), ("rate", a))
    print("Rate intervals in units of 1/100000:", [(a, a+1) for a in lower])


def main():
    identities()
    rates()
    heads = direct_heads(M)
    c = coefficients(M)
    primes = valuations(c, M)
    bounds = pi_bounds(600)
    cases = 0
    for m in range(8, 129, 8):
        for s in range(m//8):
            verify(heads, c, bounds, m//2-2*s, m, s)
            cases += 1
    print(f"Angles, roots, valuations through {M}; {cases} small filters verified.")

    values, r, d, radius = verify(heads, c, bounds, N, M, S)
    window = [p for p in primes if M//2 < p <= M-8*S]
    check(len(window) == 57, "prime window")
    for v, x in values.items():
        check(all((x.denominator % p == 0) == (v != V) for p in window), "prime support")
        check((x % 1)*10**10 // 1 == TARGET, ("filtered digits", v))
        for j in range(2*S+1):
            raw = 10**N*heads[v][M-4*j]
            check((raw % 1)*10**10 // 1 != TARGET, ("unfiltered hit", v, j))
    sizes = [len(str(x.denominator)) for x in values.values()]
    check(sizes == [1172, 1171, 751] and len(str(d)) == 755, "denominator sizes")
    check(10**18*r//d == 999999837297804519, "fractional prefix")
    check(F(4695, 10**18) < radius < F(4696, 10**18), "error enclosure")
    # Compare both endpoints in the same lift, before taking any digit residue.
    check(F(TARGET, 10**10) < F(r, d)-radius
          and F(r, d)+radius < F(TARGET+1, 10**10), "target cell")
    print(f"n={N}, M={M}, s={S}: no raw hits at {2*S+1} cuts per formula.")
    print(f"Reduced denominator digits (u, u', v): {sizes}; {len(window)} primes removed.")
    print(f"floor(10^18 * {{R}}) = {10**18*r//d}; error < 4696/10^18.")
    print(f"Certified pi decimal positions {N+1}..{N+10}: {TARGET:010d}")


if __name__ == "__main__":
    main()
