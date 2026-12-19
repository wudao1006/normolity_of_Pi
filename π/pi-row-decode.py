#!/usr/bin/env python3
"""Exact grid ambiguity and finite pi decoding checks for pi-row-decode.md."""

from fractions import Fraction
from math import floor
from pathlib import Path
from runpy import run_path


rows = run_path(str(Path(__file__).with_name("pi-decimal-rows.py")))
F, check, heads, pi_bounds, sibling = (rows[k] for k in ("F", "check", "heads", "pi_bounds", "sibling"))
factor = sibling("pi-periodic-target.py")["factor"]
G = (-100, 20, -101, 10)


def apply(coeffs, seq, i):
    return sum(f * seq[i+j] for j, f in enumerate(coeffs))


def grid_solution(q, rhs):
    """Solve G*C = rhs modulo q by one prime factor at a time."""
    c = [0] * (len(rhs)+3)
    modulus = 1
    for p, power in factor(q).items():
        pivot = max(j for j, f in enumerate(G) if f % p)
        inv = pow(G[pivot], -1, p)
        for _ in range(power):
            for i, target in enumerate(rhs):
                delta, remainder = divmod(target - apply(G, c, i), modulus)
                check(remainder == 0, ("lift", p, i))
                c[i+pivot] += modulus * (inv * delta % p)
            modulus *= p
    check(modulus == q, "factorization")
    return c


def audit_grids(r):
    check(sum(abs(x) for x in G) == 231, "G norm")
    check(tuple(a-10*b for a, b in zip((0, *F), (*F, 0))) == G, "G expansion")
    for q in range(1, 230):
        eps = [Fraction(1 if i % 2 == 0 else 230, 231) for i in range(r)]
        rhs = [-apply(G, eps, i) for i in range(r-3)]
        check(all(t.denominator == 1 for t in rhs), ("residual", q))
        cells = grid_solution(q, list(map(int, rhs)))
        v = [(c+e)/q for c, e in zip(cells, eps)]
        other = [x + Fraction((-1)**i, 231) for i, x in enumerate(v)]
        for seq in (v, other):
            check(all(c < q*y < c+1 for c, y in zip(cells, seq)), ("open cells", q))
            check(all(apply(G, seq, i) % 1 == 0 for i in range(r-3)), ("recurrence", q))
        check(apply(F, other, 0) - apply(F, v, 0) == Fraction(1, 11), ("gap", q))
    check(len({j % 230 for j in range(-200, 30)}) == 230, "unique carry")


def tau(m, d):
    return 10**d * (Fraction(1267, 135*m*m) + 84 * Fraction(2, 5)**m / (2*m+1))


def decode(cells, k, error):
    """Return a certified word, or None if a decimal boundary is too close."""
    m = len(cells) - 3
    check(1 <= k <= m + 1 and error < Fraction(23, 2200), "unsafe precision")
    p = [Fraction(2*c+1, 600) for c in cells]
    carry = 0
    for i in range(m):
        carry = 10*carry + round(apply(G, p, i))
    scale = Fraction(10**k, 10**m)
    scaled = scale * (apply(F, p, m) - carry)
    radius = scale * (Fraction(7, 200) + error)
    if not radius < scaled % 1 < 1 - radius:
        return None
    return floor(scaled) % 10**k


def audit_pi(first=300, count=256, k=10, d=2, extra_columns=5):
    limit = first + count + k + extra_columns
    lo, hi = pi_bounds(limit)
    check(tau(first, d) < Fraction(23, 2200), "initial precision")
    cells = []
    for h, _, _ in heads(limit, True):
        x = h * 10**d
        c = floor(100*x) % 100
        extra = (floor(300*x) - 3*c) % 100
        check(extra in range(3) and 3*c+extra == floor(300*x) % 300, "ternary digit")
        cells.append(3*c+extra)
    for extra in range(extra_columns+1):
        verified = []
        for m in range(first, first+count):
            word = decode(cells[m-1:m+k+1+extra], k, tau(m, d))
            if word is None:
                continue
            scale = 10**(m+d+3+k)
            check(floor(scale*lo) == floor(scale*hi), ("reference", m))
            check(word == floor(scale*lo) % 10**k, ("mismatch", m))
            verified.append((m+d+4, f"{word:0{k}d}"))
        print(f"Pi, {k} digits from {k+2+extra} columns: {len(verified)}/{count} certified.")
        if not extra and verified:
            print("First certified (position, word):", verified[0])


def main():
    audit_grids(64)
    print("Ambiguities: 1..229 cells, 64 columns each; 230 distinct carry residues.")
    audit_pi()


if __name__ == "__main__":
    main()
