"""Exact finite certificates for pi-atan-pade.md. Run with Python 3.9+."""

from math import comb
from typing import NamedTuple


DIGITS = 70
MOD = 10**DIGITS
START = 2 * DIGITS
LIMIT = 10**12
SEPARATION = 10**60


def require(ok, context):
    if not ok:
        raise ArithmeticError(context)


def prefix():
    """Greedy steps by Gaussian-integer rotations. S is measured before u."""
    A = B = 1
    S = 0
    support = []
    for u in range(1, START + 1):
        X = 10**u
        c = 0
        while X * B > A:
            A, B = X * A + B, X * B - A
            c += 1
        require(0 < X * B < A and c <= 9, ("greedy", u, c))
        if c:
            support.append((u, c, S))
            S += c * u
        if u == DIGITS - 1:
            snapshot = (A % MOD, B % MOD)

    require(support[:2] == [(1, 7, 0), (2, 8, 7)], "first two terms")
    require(support[4] == (5, 2, 72), "fifth term")
    require(len(support) == 124 and support[-1] == (140, 2, 47680), "anchor")
    for (u, _, S), (v, d, _) in zip(support[1:], support[2:]):
        require(v <= min(2 * S - 11, 2 * S - 2 * u), ("small gap", u))
        require(d * v <= 18 * S - 105, ("small recurrence", u))
    return support, snapshot


# Polynomial coefficients are in ascending order, including trailing zeros.
def product(x, y):
    out = [0] * (len(x) + len(y) - 1)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            out[i + j] += a * b
    return out


def combine(x, y, a, b):
    require(len(x) == len(y), "polynomial lengths")
    return [a * u + b * v for u, v in zip(x, y)]


class Row(NamedTuple):
    F: list
    H: list
    q0: int
    p0: int


def lambert(c):
    """Build t^k Q_k(1/t), t^k P_k(1/t) and verify both identities."""
    R = [comb(c, j) * (-1)**(j // 2) if j % 2 == 0 else 0 for j in range(c + 1)]
    I = [comb(c, j) * (-1)**(j // 2) if j % 2 else 0 for j in range(c + 1)]
    q = [[1], [1, 0]]
    p = [[0], [0, c]]
    for k in range(2, c + 1):
        for seq in (q, p):
            seq.append(combine(seq[-1] + [0], [0, 0] + seq[-2],
                               2 * k - 1, (k - 1)**2 - c**2))
    rows = []
    for k in range(c + 1):
        diff = combine(product(q[k], I), product(p[k], R), 1, -1)
        H = combine(product(q[k], R), product(p[k], I), 1, 1)
        require(not any(diff[:2 * k + 1]), ("order of vanishing", c, k))
        F = diff[2 * k + 1:]
        require(not any(F[1::2]) and not any(H[1::2]), ("parity", c, k))
        require(H[0] > 0 and (F[0] > 0 if k < c else not any(F)),
                ("leading coefficient", c, k))
        require(max(sum(map(abs, F)), 9 * sum(map(abs, H))) <= LIMIT,
                ("coefficient norm", c, k))
        # Append zeros so that indices 0 and 2 are always available.
        rows.append(Row(F + [0] * 3, H + [0] * 3, q[k][-1], p[k][-1]))
    return rows


def residues(tables, snapshot):
    """Check all capped exponents, both signs of delta, and rotations mod 10^70."""
    counts = {}
    minima = {}
    powers = [10**j for j in range(DIGITS + 1)]

    def check(name, value):
        distance = min(value % MOD, (-value) % MOD)
        require(distance > SEPARATION, (name, c, k, distance))
        counts[name] = counts.get(name, 0) + 1
        minima[name] = min(distance, minima.get(name, MOD))

    A0, B0 = snapshot
    for c, rows in enumerate(tables, 1):
        for A, B in ((A0, B0), (-B0, A0)):
            D = [(B * row.q0 - A * row.p0) % MOD for row in rows]
            for k, value in enumerate(D):
                check("D", value)
                if k == 0:
                    continue
                left, right = rows[k - 1], rows[k]
                for d in range(1, 10):
                    for sign in (1, -1):
                        # The two rows in the table defining U,V,a,b,h,g.
                        if sign == 1:
                            U, V = D[k - 1], D[k]
                            a, b = left.F[0], d * left.H[0]
                            h, g = d * right.H[0], right.F[0]
                            a2, h2 = left.F[2], d * right.H[2]
                        else:
                            U, V = D[k], D[k - 1]
                            a, b = d * right.H[0], right.F[0]
                            h, g = left.F[0], d * left.H[0]
                            a2, h2 = d * right.H[2], left.F[2]
                        C = h * a2 - a * h2
                        for z in powers:
                            if g:
                                check("J", (h * z + g) * U)
                            else:
                                check("E", h * U - a * z * V)
                            if k < c:
                                check("K", g * z * U - b * V)
                                check("M+", C * g * z * U + b * b * h * V)
                                check("M-", C * g * U + b * b * h * z * V)
    require(sum(counts.values()) == 391176, "residue coverage")
    for name in ("D", "E", "J", "K", "M+", "M-"):
        print(f"{name:2}  {counts[name]:6} checks, min distance = {minima[name]}")


def block_certificates():
    """Coefficient comparisons for (17), (18) and the interior of each block."""
    # In the branch w <= 2 S_1 - 2 v, the available bounds are
    # v <= 2 S, w <= 2 S + u, 2 v + w <= 2 S + 18 u.
    for length, base, w_coeff, weights in (
        (3, 12, 108, (72, 90, 18)),
        (5, 258, 1188, (1722, 888, 300)),
    ):
        x, y, z = weights
        require(min(weights) >= 0 and x + 2 * z == 9 * base and y + z == w_coeff,
                ("block decomposition", length))
        s_coeff = base + 2 * (x + y + z)
        u_coeff = 9 * base + y + 18 * z
        require(s_coeff <= 6 * 4**length and u_coeff <= 9 * 4**length,
                ("block estimate", length))
    # Consecutive exceptions give 24 S_1 + 63 v + 54 w.
    require(24 + 2 * (63 + 54) <= 6 * 4**3 and
            24 * 9 + 54 <= 9 * 4**3, "two exceptions")
    for i, (s, u) in enumerate(((0, 1), (2, 0), (2, 1), (38, 18), (74, 36))):
        require(9 * s <= 6 * 4**i and u <= 4**i, ("within block", i))


def lower_bound(N, support):
    """Certified bound for N >= 1, without floating-point logarithms."""
    if N < 1:
        raise ValueError("N must be positive")
    u, _, S = support[-1]
    if N < u:
        return sum(m <= N for m, _, _ in support)
    ratio = (9 * N) // (6 * S + 9 * u)
    return len(support) + max(0, (ratio.bit_length() - 1) // 2)


def main():
    support, snapshot = prefix()
    print(f"prefix: {len(support)} terms, last (u,c,S) = {support[-1]}")
    tables = [lambert(c) for c in range(1, 10)]
    print(f"Lambert: {sum(map(len, tables))} polynomial pairs")
    residues(tables, snapshot)
    block_certificates()
    for k in (6, 100, 1000):
        print(f"L(10^{k}) >= {lower_bound(10**k, support)}")
    print("All certificates passed.")


if __name__ == "__main__":
    main()
