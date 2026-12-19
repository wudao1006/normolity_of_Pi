#!/usr/bin/env python3
"""Skip to the terminal coefficients of a pi formula after a Leibniz correction."""

from fractions import Fraction as F
from math import isqrt, lcm
from pathlib import Path
from runpy import run_path

from flint import fmpz_poly as Poly


ladder = run_path(str(Path(__file__).with_name("pi-log-ladder.py")))
check = ladder["check"]


def polynomials(g, multiple):
    q, y, weight = 10**g, 10**g, 1
    while y:
        v = multiple*((isqrt(q*q*(q*q+y*y))-q*q)//(y*multiple))
        a = q*(q*q-v*v+2*y*v)
        b = y*(q*q-v*v)-2*q*q*v
        s = q**4//a
        s -= (s-q) % multiple
        check(0 <= 2*v < y and 0 <= b < 3*multiple*q*q and 0 < s <= q, "angle")
        c = q % multiple if weight == 1 else 0
        u, ru = divmod(q**4-s*a, multiple)
        w, rw = divmod(s*b-c*q**3, multiple)
        check(ru == rw == 0 and max(abs(u), abs(w)) < 3*q**3, "remainder")
        sign = 1 if w >= 0 else -1
        w = abs(w)
        coeff = {}
        for k in range(4*g, g-1, -1):
            u, r = divmod(u, 10)
            w, i = divmod(w, 10)
            pair = multiple*r, sign*multiple*i+(c if k == g else 0)
            if any(pair):
                coeff[k] = pair
        check(u == w == 0, "expansion")
        yield weight, coeff
        weight *= 2
        y = v
    check(weight <= 2*q, "weights")


def jump(coeff, n, length):
    """Coefficients n through n+length-1 of Im(P'/(1-P))."""
    if not coeff:
        return 0, [0]*length
    top = max(coeff)
    a, b = (Poly([coeff.get(j, (0, 0))[part] for j in range(top+1)]) for part in (0, 1))
    num = (1-a)*b.derivative()+a.derivative()*b
    den = (1-a)**2 + b*b
    d = den.degree()
    check(den[0] == 1 and num.degree() < d, "proper fraction")
    char = Poly([den[d-j] for j in range(d+1)])
    rev = Poly([num[d-1-j] for j in range(d)])
    size = d+length-1
    # At infinity rev/char = sum_{k>=1} Im(u_k) x^(-k).
    seed = rev.left_shift(size)//char
    remainder = Poly([1])
    for bit in bin(n)[2:]:
        remainder = (remainder*remainder).left_shift(int(bit)) % char
    conv = seed*remainder
    return size, [int(conv[size-1-j]) for j in range(length)]


def gregory(common, order):
    return 4*sum((1 if t % 4 == 1 else -1)*(common//t) for t in range(1, order+1, 2))


def certify(n, g, h=15, width=10, audit=False):
    check(n > 0 and g >= 4 and h >= 0 and width > 0, "parameters")
    order = n//g
    multiple = lcm(*range(1, order+1))
    ell = len(str(38*g*multiple-1))
    check(4*ell <= 3*g, "increase g")
    m = ((n+g+h+2)*g-1)//(g-ell)
    common = lcm(*range(1, m//g+1))
    length = m-n
    modulus = common*10**length
    correction = (gregory(common, order)*pow(10, m, modulus)) % modulus
    total, head, direct = correction, 0, 0
    largest, count = 0, 0
    for weight, coeff in polynomials(g, multiple):
        count += 1
        size, values = jump(coeff, n, length)
        largest = max(largest, size)
        tail = 0
        for k, im in enumerate(values, n+1):
            term, rem = divmod(common*im, k)
            check(rem == 0, ("suffix", k))
            tail = (10*tail+term) % modulus
        total = (total+4*weight*tail) % modulus
        if audit:
            full = 0
            for k, im in ladder["log_derivative"](coeff, g, m):
                term, rem = divmod(common*im, k)
                check(rem == 0, ("direct", k))
                full = (10*full+term) % modulus
                if k == n:
                    head = (head+4*weight*full*10**length) % modulus
                if k > n:
                    check(im == values[k-n-1], ("jump", k))
            direct = (direct+4*weight*full) % modulus
    if audit:
        check(head == correction and direct == total, "Leibniz correction")
    unit = 10**width
    block, offset = divmod(unit*total, modulus)
    if min(offset, modulus-offset)*10**h <= unit*modulus:
        block = None
    return block, total, modulus, (count, order, multiple, ell, m, largest)


def main():
    bounds = run_path(str(Path(__file__).with_name("pi-machin-certificate.py")))["pi_bounds"]
    lo, hi = bounds(1550)
    for n, g, audit in ((32, 12, True), (120, 20, True), (761, 54, True), (2000, 103, False)):
        block, r, d, params = certify(n, g, audit=audit)
        count, order, multiple, ell, m, largest = params
        x, radius = F(r, d), F(1, 10**15)
        check(block is not None and 10**n*lo//1 == 10**n*hi//1, "window")
        check(x-radius < (10**n*lo) % 1 < (10**n*hi) % 1 < x+radius, "Machin")
        print(f"n={n}, g={g}, H={order}, K={multiple}, ell={ell}, M={m}, "
              f"polys={count}, seed<={largest}, gap={max(0, n-largest)}, "
              f"digits(D)={len(str(d))}, block={block:010d}, direct audit={audit}")


if __name__ == "__main__":
    main()
