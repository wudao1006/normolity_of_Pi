#!/usr/bin/env python3
"""Certify decimal windows of pi using a ladder of rational half-angle approximations."""

from fractions import Fraction as F
from math import isqrt, lcm
from pathlib import Path
from runpy import run_path

check = run_path(str(Path(__file__).with_name("pi-log-bands-audit.py")))["check"]


def ladder(g):
    """Yield weight, P with 1-P(1/10) a positive multiple of conjugate(Z)."""
    q = 10**g
    y, weight = q, 1
    while y:
        v = (isqrt(q*q*(q*q+y*y))-q*q)//y
        check(0 <= 2*v <= y, "halving")
        # Compare tan(2 atan(v/q)) with y/q on both sides of v.
        check(2*v*q*q <= y*(q*q-v*v) and 2*(v+1)*q*q > y*(q*q-(v+1)**2), "rounding")
        a = q*(q*q-v*v+2*y*v)
        b = y*(q*q-v*v)-2*q*q*v
        s = q**4//a
        real, imag = q**4-s*a, s*b
        check(q**3 <= a <= 3*q**3 and s > 0, "real normalization")
        check(0 <= real < 3*q**3 and 0 <= imag < 3*q**3, "leading zeros")
        coeff = {}
        for k in range(4*g, g-1, -1):
            real, r = divmod(real, 10)
            imag, i = divmod(imag, 10)
            if r or i:
                coeff[k] = (r, i)
        check(real == imag == 0, "polynomial degree")
        yield weight, coeff
        weight *= 2
        y = v
    check(weight <= 2*q, "weight sum")


def parameters(n, g, h):
    check(n >= 0 and g >= 4 and h >= 0, "parameters")
    ell = len(str(36*g-1))
    check(4*ell <= 3*g, "growth")
    m = ((n+g+h+2)*g-1)//(g-ell)
    common = lcm(*range(1, m//g+1))
    return m, common


def log_derivative(coeff, g, m):
    """k [x^k] -log(1-P), via x P'/(1-P) and a circular buffer."""
    size = 4*g+1
    span = [(j, a, b) for j, (a, b) in sorted(coeff.items())]
    real, imag = [0]*size, [0]*size
    for k in range(1, m+1):
        u, v = coeff.get(k, (0, 0))
        u, v = k*u, k*v
        for j, a, b in span:
            if j > k-g:
                break
            idx = (k-j) % size
            x, y = real[idx], imag[idx]
            u += a*x-b*y
            v += a*y+b*x
        real[k % size], imag[k % size] = u, v
        yield k, v


def certify(n, g, h, width):
    """Compute the residue by Horner evaluation, without a prefix or an input value of pi."""
    m, common = parameters(n, g, h)
    modulus = common*10**(m-n)
    total, count = 0, 0
    for weight, coeff in ladder(g):
        count += 1
        value = 0
        for k, im in log_derivative(coeff, g, m):
            term, rem = divmod(common*im, k)
            check(rem == 0, ("exact quotient", g, k))
            value = (10*value+term) % modulus
        total = (total+4*weight*value) % modulus
    unit = 10**width
    block = unit*total//modulus
    margin = min(unit*total-block*modulus, (block+1)*modulus-unit*total)
    if margin*10**h <= unit*modulus:
        block = None
    return block, total, modulus, count


def audit_small(g, m):
    """Independently expand P^h/h as rational coefficients."""
    for _, coeff in ladder(g):
        sums = [F(0)]*(m+1)
        power = {0: (1, 0)}
        for h in range(1, m//g+1):
            nxt = {}
            for k, (x, y) in power.items():
                for j, (a, b) in coeff.items():
                    if k+j <= m:
                        u, v = nxt.get(k+j, (0, 0))
                        nxt[k+j] = u+a*x-b*y, v+a*y+b*x
            power = nxt
            for k, (_, im) in power.items():
                sums[k] += F(im, h)
        for k, im in log_derivative(coeff, g, m):
            check(im == k*sums[k], ("direct expansion", g, k))


def main():
    for g in (4, 5, 6, 7):
        audit_small(g, 8*g)
    print("Independent power expansions checked at g=4..7, M=8g.")
    # A separate rational Machin enclosure is used only for cross-checks.
    bounds = run_path(str(Path(__file__).with_name("pi-machin-certificate.py")))["pi_bounds"]
    lo, hi = bounds(1550)
    for n in (0, 50, 761, 2000):
        h, width = 15, 10
        g = max(4, isqrt((n+h)*(n+h).bit_length()//3))
        m, common = parameters(n, g, h)
        block, r, d, count = certify(n, g, h, width)
        check(block is not None, ("ambiguous", n))
        x, radius = F(r, d), F(1, 10**h)
        check(x-radius < (10**n*lo) % 1 < (10**n*hi) % 1 < x+radius, "Machin")
        check(10**n*lo//1 == 10**n*hi//1, "Machin integer part")
        print(f"n={n}, g={g}, M={m}, steps={count}, level={m//g}, "
              f"LCM digits={len(str(common))}, modulus digits={len(str(d))}, "
              f"residue prefix={10**18*r//d:018d}, block={block:010d}")


if __name__ == "__main__":
    main()
