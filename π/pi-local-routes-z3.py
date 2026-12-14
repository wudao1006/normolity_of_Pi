#!/usr/bin/env python3
"""Integer implications in pi-local-routes.md; does not assume any digits of pi."""

from z3 import Abs, And, If, Ints, Not, Or, Solver, sat, unsat


k, E, A, K = Ints("k E A K")
BASE = [A >= 2, E >= 0, E <= A, k >= 800*A, K == k-E]


def check(label, assumptions, conclusion):
    s = Solver()
    s.add(*BASE, *assumptions)
    if s.check() != sat:
        raise AssertionError(f"vacuous hypotheses: {label}")
    s.add(Not(conclusion))
    result = s.check()
    if result != unsat:
        raise AssertionError((label, s.model() if result == sat else result))
    print("checked:", label)


def separated(x, y, xx, yy):
    diff = Abs((y-x)-(yy-xx))
    return Or(diff == 0, And(diff + Abs(x-xx) >= K, diff + Abs(y-yy) >= K))


def transitions():
    t, u, v, b, c, e, d, J, j, jp, H = Ints("t u v b c e d J j jp H")
    G, Z = Ints("G Z")
    cut = [K <= t, K <= u, G > 0, Z >= 0, Z == G+u-t, G+u <= 2*K+A, Or(G >= K, Z >= K)]
    check("cut and next window", cut, And(G+u >= 2*K, Or(t <= K+A, u <= K+A)))
    check("short to short", cut + [t <= K+A, u <= K+A, d >= G, d <= G+u-K],
          And(Abs(t-d) <= 12*A, d >= K-A))
    middle = [
        K <= t, t <= K+A, K <= v, v <= K+A, u > K+A,
        b >= 1, c >= b, c-b <= u-K, J == b+u, 2*K <= J, J <= 2*K+A,
        e-c >= K, e-c+v <= 2*K+A, d >= e, d-e <= v-K,
        j == c+u, jp == e+v, H == jp-j, H >= 0,
    ]
    check("middle bounds", middle, And(c <= K+A, b < K, Abs(H-b) <= A, d <= c+K+2*A))
    internal = middle + [b > 5*A, b <= K-11*A]
    l, h, x, xp = Ints("l h x xp")
    y, yp = d+v+h, jp-l
    copies = internal + [
        l >= 1, h >= 1, l+h <= A, x >= 1, x < d, xp >= 1, xp < c,
        separated(d, d+v, x, y), separated(c, j, x, y), separated(c, j, xp, yp),
    ]
    check("sources before the turn", copies,
          And(y-yp <= 2*A, yp > j, x <= K-3*A, xp <= K-4*A))
    check("no jump across the turn", copies + [separated(xp, yp, x, y)],
          And(x-xp == y-yp, x-h >= 1, x-h < J))
    check("middle copy continues", internal + [d >= J, 1 <= h, h <= A],
          And(d-u >= b, d-u+h <= c, d-u < J))
    large = middle + [b > K-11*A]
    check("large b links", large, And(Abs(t-c) <= 12*A, Abs(u-(d-c)) <= 12*A,
                                     Abs(u-K) <= 12*A))
    small = middle + [b <= 5*A]
    lo = If(b+t >= c+H, b+t, c+H)
    hi = If(t <= c, t+k, c+k)
    check("overlap of two backward copies", small + [c > 8*A], hi-lo > Abs(t-v)+E)
    check("merged length", small + [t == v, t+k-c-H <= u-t+E], c >= K-A)
    check("small c link", small + [c <= 8*A], Abs(t-d) <= 12*A)
    check("large c links", small + [c >= K-A],
          And(Abs(u-d) <= 12*A, Abs(u-t-K) <= 12*A))


def cores():
    L, s = k-41*A, 53*A
    steps = Ints("d0 d1 d2 d3")
    shift = [sum(steps[:i]) for i in range(4)]
    check("common interval", [Abs(a) <= 12*A for a in steps],
          And(*[x + 5*A + L <= y+k for x in shift for y in shift]))
    i, j, alpha, beta, j2, alpha2, beta2 = Ints("i j alpha beta j2 alpha2 beta2")
    low, high = s+E+1, k-s-24*A-E-1

    def collision(end, first, second):
        delta = end-i
        return [low <= i, i < end, end <= high, 0 <= first, first <= s,
                0 <= second, second <= s, i <= delta+E,
                k-end-second <= delta+second-first+E, 2*(delta-first) <= L+E]

    data = collision(j, alpha, beta)
    check("central overlap", data, And(j-i > alpha, 2*i <= L+E, j-i-alpha > s+E))
    data += collision(j2, alpha2, beta2)
    theta, theta2 = j-i-alpha, j2-i-alpha2
    check("uniqueness of a lost phase", data + [
        Or(j == j2, i <= Abs(j-j2)+E),
        Or(theta == theta2, If(theta < theta2, theta, theta2) <= Abs(theta-theta2)+E),
    ], And(j == j2, alpha == alpha2))
    check("final count", [], And(low <= high, L > 2*s+E,
                                  6*(high-low+1)-(L+E) > 2*(2*K+A-2)))


if __name__ == "__main__":
    transitions()
    cores()
