#!/usr/bin/env python3
"""Finite rational checks for pi-carry-kernel.md."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path


entropy = run_path(str(Path(__file__).with_name("pi-backward-entropy.py")))
require, bounds = entropy["require"], entropy["bounds"]


def thresholds():
    x = F("0.106")
    for t, gap, claimed in ((1, "7.2e-11", "7.2e-11"),
                            (16, "9.0000000080999981e-11", "9.000000008504998e-11")):
        # Exact splitting has only two carry losses, unlike a rational approximation.
        _, bound = bounds(10, 2, 10, t, F(gap))
        require(bound < 1 + x + x*x/2 + x**3/6, "endpoint")
        require(F(gap) + F(gap)**2/2 > F(claimed), "logarithmic lower bound")
        print(f"m={10+t}: gap > {claimed} before endpoint loss")
    a, cap = F("9.000000008100001e-11"), F("9.000000008505002e-11")
    require(0 < a < F(1, 11) and a * (1-a)**10 > F(9, 10**11), "small root bound")
    require(a + a*a/(2*(1-a)) < cap, "logarithmic upper bound")
    require(cap - F(claimed) == F("4e-26"), "threshold width")


def kernel(x, size):
    z = size * (x % 1)
    a = int(z)
    u = z - a
    return {a: u*u/2, (a-1) % size: F(1, 2)+u-u*u, (a-2) % size: (1-u)**2/2}


def triangles(x, size):
    # The diagonal in each small square separates two equal-area triangles.
    # Within each triangle the carry is constant, so centroids integrate exactly.
    den = (x * size).denominator
    counts = Counter()
    for i, j in product(range(den), repeat=2):
        for step in (1, 2):
            a0 = (x * size - F(3*(i+j)+2*step, 3*den)) // 1
            counts[a0 % size] += 1
    return {s: F(v, 2*den**2) for s, v in counts.items()}


def audit(base, length):
    size = base**length
    q = size // base
    tables = []
    for a, tail in product(range(size), (F(0), F(1, 3), F(3, 5))):
        x = (a + tail) / size
        expected, actual = kernel(x, size), triangles(x, size)
        require(all(expected.get(i, 0) == actual.get(i, 0) for i in range(size)), "area")
        if a in (0, 1, size - 1):
            tables.append(actual)
    # Use unequal masses so the conditional checks are not just symmetry checks.
    weights = range(1, len(tables) + 1)
    p = [sum(w * table.get(i, 0) for w, table in zip(weights, tables)) / F(sum(weights))
         for i in range(size)]
    joint = defaultdict(F)
    for s, mass in enumerate(p):
        if mass:
            for a1, a2 in product(range(size), repeat=2):
                joint[((s-a1-a2) % size, a1, a2)] += mass / size**2
    require(sum(joint.values()) == 1, "total mass")
    require(size**3 * sum(t*t for t in joint.values()) == size * sum(t*t for t in p),
            "independent collision")
    contexts = defaultdict(lambda: [F(0)] * base)
    for row, mass in joint.items():
        suffix = tuple(sum(a // base**j % base for a in row) for j in range(length-1))
        b = sum(a // q for a in row) % base
        contexts[suffix][b] += mass
    for suffix, masses in contexts.items():
        carry, v = divmod(sum(y * base**j for j, y in enumerate(suffix)), q)
        normalizer = sum(p[v::q])
        for b in range(base):
            require(masses[b] * normalizer == sum(masses) * p[v + q*((b+carry) % base)],
                    ("conditional table", base, suffix, b))
    print(f"base={base}, m={length}: {3*size} area checks, {len(contexts)} contexts")


def pi_sample(n):
    pi_bounds = run_path(str(Path(__file__).with_name("pi-machin-certificate.py")))["pi_bounds"]
    lower, upper = pi_bounds(n)
    scale = 10**(n + 8)
    x = F(int(scale * lower), scale)
    require(0 < upper - x < F(1, 10**(n+1)), "pi error")
    p = [F(0)] * 100
    for _ in range(n):
        for s, weight in kernel(x, 100).items():
            p[s] += weight / n
        x = (10*x) % 1
    score = 10*sum(sum(w*w for w in p[v::10])/sum(p[v::10])
                   for v in range(10) if sum(p[v::10])) - 1
    beta, bound = bounds(10, 3, 1, 1)
    require(score + (bound - 1)/n < 1-beta, "one-digit certificate")
    print(f"one digit: N={n}, W_2={float(score):.8f}, gap={float(1-beta):.8f}")


if __name__ == "__main__":
    thresholds()
    for radix, m in ((2, 3), (3, 3), (4, 2), (10, 2)):
        audit(radix, m)
    pi_sample(1024)
