#!/usr/bin/env python3
"""Integer certificate and small exhaustive checks for pi-target-bound.md."""

from fractions import Fraction
from itertools import permutations, product
from math import ceil, factorial


def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def certificate():
    # Keep the ordered threshold pairs, including both orientations.
    levels = [(a, b) for a, b in product(range(1, 5), repeat=2)
              if a + b <= 4 or (a + b == 5 and min(a, b) == 1)]
    require(len(levels) == 8 and set(levels) == {(b, a) for a, b in levels}, levels)
    g = [sum(a <= i for a, b in levels) for i in range(10)]
    for x, y in product(range(10), repeat=2):
        require(x*y >= g[x] + g[y] - len(levels), ("threshold", x, y))

    f = [2*i + 3*g[i] for i in range(10)]
    cap = 54
    # A cell (i,j) belongs to the rectangle at u exactly when
    # f[i] <= u and f[j] <= cap-1-u.
    size = [sum(v <= u for v in f) for u in range(cap)]
    area = sum(a*b for a, b in zip(size, reversed(size)))
    weights = [[max(0, cap-x-y) for y in f] for x in f]
    for i, j in product(range(10), repeat=2):
        count = sum(i < size[u] and j < size[cap-1-u] for u in range(cap))
        require(weights[i][j] == count, ("layer", i, j))
    require(area == sum(map(sum, weights)) == 604, area)
    print("g =", g, " f =", f)
    print("row sums =", list(map(sum, weights)), " area =", area)

    n = 10**9
    # 4D+3P >= slope*M-area*10^7. Use the 10- and 11-cycle inequalities.
    slope = cap - 3*len(levels)
    require(11*slope > 3, "coefficient of Z")
    lhs = 11*(4 + 10*slope) + 3*110
    rhs = 11*(10*slope*n - area*10**7) + 3*(100*n-10)
    bound = (rhs + lhs-1)//lhs
    require(lhs*(bound-1) < rhs <= lhs*bound, ("rounding", bound))
    print(f"{lhs} D >= {rhs}, lower bound {bound:,}, gain {bound-960325204:,}")
    print("slack at D-1 and D =", lhs*(bound-1)-rhs, lhs*bound-rhs)


def audit_grids():
    # Row/column renaming sends the first cell to 0.
    n = 3
    count = 0
    for tail in permutations(range(1, n*n)):
        row = [0]*n
        col = [n-1]*n
        hist = [[0]*n for _ in range(n)]
        for w in (0, *tail):
            i, j = divmod(w, n)
            hist[row[i]][col[j]] += 1
            row[i] += 1
            col[j] -= 1
        for i in range(n):
            for j in range(n):
                if i:
                    hist[i][j] += hist[i-1][j]
                if j:
                    hist[i][j] += hist[i][j-1]
                if i and j:
                    hist[i][j] -= hist[i-1][j-1]
                require(hist[i][j] <= (i+1)*(j+1), ("rank", tail, i, j))
        count += 1
    require(count*n*n == factorial(n*n), count)
    print(f"3x3 orders: {count:,} with first cell fixed, covering {count*n*n:,}")


# The following certificate is independent of the coefficient search.
def log_lower(w):
    """Lower bound for ln(w) for w >= 1. Only w*ln(w) uses w=0."""
    if w == 0:
        return 0
    t = Fraction(w-1, w+1)
    return 2*sum(t**j/j for j in range(1, 160, 2))


def exp_lower(t):
    require(t > 0, ("exp argument", t))
    term = total = Fraction(1)
    for j in range(1, 100):
        term = term*t/j
        total += term
    return total


def entropy_certificate():
    s = 10**8
    a, b, cap = 601166078, 161970070, 4610968550
    x, y, u, v = -515114964, 1787810754, 2220009624, 826134834
    d = [-352403156, 200000000, 494316660, 787732346, 1079943036,
         1370458318, 1658407780, 1942000915, 2216421546, 2447689867]
    g = [0, 4, 6, 7] + [8]*6
    f = [a*i + b*g[i] - d[i] for i in range(10)]
    require(d == sorted(d) and f == sorted(f) and f[0] >= 0, (d, f))
    require(min(a, b, cap, s, u, v) > 0, "signs")
    area = sum(max(0, cap-i-j) for i in f for j in f)
    # The layer sizes change only at the two kinds of breakpoints.
    cuts = sorted({0, cap, *f, *(cap-t for t in f)})
    require(cuts[0] == 0 and cuts[-1] == cap, cuts)
    by_layers = sum((r-l)*sum(t <= l for t in f)*sum(t < cap-l for t in f)
                    for l, r in zip(cuts, cuts[1:]))
    require(area == by_layers == 46422216508, ("area", area, by_layers))

    minimum = None
    cases = endpoints = 0
    for k in range(11):
        w = 10-k
        entropy = s*w*log_lower(w)
        for m in range(w+1):
            cases += 1
            penalty = sum(min(d[i+j] + d[k-1-i+m-j] for j in range(m+1))
                          for i in range(k))
            # The local inequality is affine in the number of white inversions.
            for inv in sorted({m*(m+1)//2, m*w}):
                endpoints += 1
                lhs = penalty + a*(inv-k*(k-1)//2) + entropy
                rhs = x*k + y + v*m + Fraction(u*inv, max(1, w))
                require(lhs >= rhs, ("context", k, m, inv, lhs-rhs))
                minimum = min(minimum, lhs-rhs) if minimum is not None else lhs-rhs
    print(f"entropy certificate: area {area}, {cases} contexts, "
          f"{endpoints} endpoints, minimum slack {minimum}")

    n = 10**9
    slope = cap - 8*b + x
    require(11*slope > 100*b, ("extra cycles", slope))
    h0 = Fraction(197720723, 10**8)
    tangent = (Fraction(u, 9) + Fraction(v, 8))*exp_lower(9*h0-1)

    def endpoint_slack(deleted, h):
        constant = (slope*(10*n-10*deleted) + y*(n//10) - area*(n//100)
                    - a*deleted - Fraction(b*(110*deleted-100*n+10), 11))
        return constant + tangent*(1+9*(h-h0)) - s*(10*deleted-9*n)*h

    # For h = 0, 3, find the largest integer D ruled out at both ends.
    largest = []
    for h in (0, 3):
        intercept = endpoint_slack(0, h)
        step = intercept-endpoint_slack(1, h)
        require(step > 0, ("slope", h))
        largest.append(ceil(intercept/step)-1)
    bound = min(largest)+1
    margins = [endpoint_slack(bound-1, h) for h in (0, 3)]
    require(min(margins) > 0 and bound < 45*(n//10), margins)
    print("tangent margins at D-1 (floors) =", [v//1 for v in margins])
    print(f"entropy lower bound {bound:,}, gain {bound-960325204:,}")


if __name__ == "__main__":
    certificate()
    audit_grids()
    entropy_certificate()
