#!/usr/bin/env python3
"""Search for mixed-stride Gaussian log formulas, with exact angular bookkeeping."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import factorial, gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path


audit = run_path(str(Path(__file__).with_name("pi-log-bands-audit.py")))
check, mul, powers = (audit[key] for key in ("check", "mul", "powers"))
pi_bounds = run_path(str(Path(__file__).with_name("pi-machin-certificate.py")))["pi_bounds"]


@cache
def split(p):
    if p > 10000:
        from sympy import sqrt_mod

        a, b = p, int(sqrt_mod(-1, p))
        while b*b > p:
            a, b = b, a % b
        c = isqrt(p - b*b)
        check(b*b + c*c == p, ("sum of squares", p))
        return max(b, c), min(b, c)
    for b in range(1, isqrt(p // 2) + 1):
        a = isqrt(p - b*b)
        if a*a + b*b == p:
            return a, b
    raise ArithmeticError(("not a split prime", p))


@cache
def angle(x, y):
    """arg(x+iy) in (-pi,pi], as integral multiples of pi/4 and prime angles."""
    from sympy import factorint

    factor = gcd(x, y)
    x, y = x // factor, y // factor
    norm = x*x + y*y
    row = Counter()
    factors = factorint(norm)
    for p in sorted(int(p) for p, v in factors.items() for _ in range(v)):
        a, b = split(p)
        if (x*a + y*b) % p:
            b = -b
        q, r = mul((x, y), (a, -b))
        check(q % p == r % p == 0, "Gaussian division")
        q, r = q // p, r // p
        check(mul((q, r), (a, b)) == (x, y), "Gaussian product")
        # Division rotates by at most pi/4. Only a crossing of the negative axis wraps.
        if x < 0 and q < 0:
            row[1] += 8 * (int(y >= 0) - int(r >= 0))
        row[1 if p == 2 else p] += 1 if b > 0 else -1
        x, y = q, r
    row[1] += {(1, 0): 0, (0, 1): 2, (-1, 0): 4, (0, -1): -2}[x, y]
    return {p: v for p, v in row.items() if v}


@cache
def candidates(depth, bound):
    data = {}
    for j in range(1, depth+1):
        step = 2**(j // 2)
        limit = int(bound**j) // step**2
        for x in range(-isqrt(limit), isqrt(limit)+1):
            for y in range(1, isqrt(limit - x*x) + 1):
                a, b = step*x, step*y
                if j % 2 and (x + y) % 2:
                    continue
                data[j, a, b] = angle(10**j-a, b)
    # A prime angle occurring in just one column forces its weight to vanish.
    while True:
        seen = Counter(p for row in data.values() for p in row if p != 1)
        keep = {key: row for key, row in data.items() if all(p == 1 or seen[p] > 1 for p in row)}
        if len(keep) == len(data):
            return keep
        data = keep


def series(points, length):
    for (j, a, b), weight in points.items():
        for k, (_, imag) in enumerate(powers((a, b), length // j)):
            if k:
                yield k*j, 4*j*weight*imag


def solve(depth, bound, first):
    from sympy import Matrix

    data = candidates(depth, bound)
    if not data:
        return None
    rows = [[col.get(p, 0) for col in data.values()] + [int(p == 1)]
            for p in sorted({1}.union(*data.values()))]
    moments = [[0]*(len(data)+1) for _ in range(first-1)]
    for i, point in enumerate(data):
        for k, value in series({point: 1}, first-1):
            moments[k-1][i] = value
    mat, pivots = Matrix(rows + moments).rref()
    if len(data) in pivots:
        return None
    keys = list(data)
    nonzero = {keys[col]: F(mat[i, -1]) for i, col in enumerate(pivots) if mat[i, -1]}
    scale = lcm(*(v.denominator for v in nonzero.values()))
    return scale, {key: int(scale*v) for key, v in nonzero.items()}


def witness(scale, points, first):
    angles, moments = Counter(), Counter()
    for (j, a, b), w in points.items():
        z = (a, b)
        for _ in range(j):
            x, y = mul(z, (1, -1))
            check(x % 2 == y % 2 == 0, "ramified factor")
            z = x // 2, y // 2
        check(1 <= j <= 6 and b > 0 and a*a+b*b <= 6**j, "point")
        for p, v in angle(10**j-a, b).items():
            angles[p] += w*v
    check(scale > 0 and all(not v for p, v in angles.items() if p != 1)
          and angles[1] == scale, "angular identity")
    for k, value in series(points, first):
        moments[k] += value
    check(all(moments[k] == 0 for k in range(1, first)) and moments[first], "order")


def rates():
    # Raise 10^rate to the powers 6 and 117 respectively.
    check(F(10)**-114 < (10**6*F(6, 100)**5)**1000 < F(10)**-108, "tail rate")
    e_upper = sum(F(1, factorial(j)) for j in range(13)) + F(1, 12*factorial(12))
    check((5**78*e_upper**5)**200 < 10**(97*117), "modulus rate")


def verify(n, scale, points, first):
    weight = sum(map(abs, points.values()))
    m = n | 1
    radius = F(16*weight*10**n, 3*scale)*F(6, 100)**((m+1)//2)
    while radius >= F(1, 10**15):
        m += 2
        radius *= F(6, 100)
    check(n+2-(m+1)//2 >= m.bit_length()-1, "power of two")
    level = m//first
    common = lcm(*range(1, level+1))
    odd = common//(common & -common)
    modulus = scale*5**(m-n)*odd
    c = [0]*(m+1)
    for k, value in series(points, m):
        c[k] += value
    residue = 0
    for k in range(1, m+1):
        check(c[k] % 2**(k//2+2) == 0 and (common*c[k]) % k == 0, ("valuation", k))
        term, rem = divmod((modulus//scale)*c[k]*10**max(n-k, 0), k*10**max(k-n, 0))
        check(rem == 0, ("division", k))
        residue = (residue+term) % modulus
    # Independent recurrence for each imaginary part, then sum as a rational.
    direct = F(0)
    for (j, a, b), w in points.items():
        prev, curr = 0, b
        for t in range(1, m//j+1):
            direct += F(4*w*curr, t*10**(t*j))
            prev, curr = curr, 2*a*curr-(a*a+b*b)*prev
    x = 10**n*direct/scale
    check(x % 1 == F(residue, modulus), "modular cross-check")
    lower, upper = pi_bounds((n+100)*3//4)
    check(x-radius < 10**n*lower < 10**n*upper < x+radius, "Machin cross-check")
    block = 10**10*residue//modulus
    check(F(block, 10**10) < x%1-radius and x%1+radius < F(block+1, 10**10), "digit cell")
    print(f"n={n}, M={m}, level={level}, digits D/reduced = "
          f"{len(str(modulus))}/{len(str(x.denominator))}, "
          f"residue prefix={10**18*residue//modulus:018d}, "
          f"floor(10^19 E)={10**19*radius//1}, block={block:010d}")


def main():
    first = 39
    scale, points = solve(6, 6, first)
    witness(scale, points, first)
    check(solve(6, 6, first+1) is None, "claimed maximum")
    rates()
    print(f"g={first}, {len(candidates(6, 6))} surviving columns, "
          f"{len(points)} nonzero weights, T={scale}")
    for n in (761, 2000):
        verify(n, scale, points, first)


if __name__ == "__main__":
    main()
