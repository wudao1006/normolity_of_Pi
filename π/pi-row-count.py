#!/usr/bin/env python3
"""Exact checks for pi-row-count.md. No digit files or floating point."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def determinant(rows):
    """Fraction-free elimination with row pivoting, independent of (4)."""
    a = [list(row) for row in rows]
    n = len(a)
    sign = previous = 1
    for j in range(n - 1):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            sign = -sign
        for i in range(j + 1, n):
            for k in range(j + 1, n):
                value = a[j][j] * a[i][k] - a[i][j] * a[j][k]
                a[i][k], remainder = divmod(value, previous)
                check(remainder == 0, ("determinant division", j, i, k))
        previous = a[j][j]
    return sign * a[-1][-1]


def audit_intersections(limit):
    u = [0, 1]
    for _ in range(2, limit):
        u.append(u[-1] - 100 * u[-2])
    check(all(t % 100 == 1 for t in u[1:]), "nonzero slopes")
    pairs = triples = 0
    for r in range(2, limit + 1):
        f = [[0] * j + [10, -1, 10] + [0] * (r-j-3) for j in range(r-2)]
        grid = [[100 * (i == j) for j in range(r)] for i in range(r)]
        q = 10**(r+2)
        delta = {}
        for i, j in combinations(range(r), 2):
            d = determinant(f + [grid[i], grid[j]])
            check(d == 10**(r+3-j+i) * u[j-i], ("pair", r, i, j))
            delta[i, j] = d
            pairs += 1

        rounding = 0
        for i, j, k in combinations(range(r), 3):
            label = (r, i, j, k)
            p = f + [grid[i], grid[j], grid[k]]
            cof = [(-1)**(r+h) * determinant(p[:h] + p[h+1:]) for h in range(r+1)]
            check(cof[-3:] == [delta[j, k], -delta[i, k], delta[i, j]], label)
            check(all(sum(c * row[t] for c, row in zip(cof, p)) == 0
                      for t in range(r)), ("left kernel", label))
            g = gcd(*cof)
            rounding += g
            a, b = j-i, k-j
            common = gcd(*cof[-3:])
            check(common == 10**(r+3-a-b) * gcd(u[a], u[b], u[a+b]),
                  ("decimal factors", label))
            check(common % g == 0 and 399 * (g * 10**max(a, b))**2 <= 400 * q**2,
                  ("local rounding", label))
            # Expanding the extra column must give 100 E, not E or 1000 E.
            column = [0] * (r-2) + [100 * 10**t for t in (i, j, k)]
            det = determinant([row + [c] for row, c in zip(p, column)])
            e = 10**i * delta[j, k] - 10**j * delta[i, k] + 10**k * delta[i, j]
            check(det == 100 * e, ("moving slice", label))
            if r == 3:
                # For x in [0, 2/100000] both endpoints count, giving three levels.
                check(g == 10000 and det == 100000 * g, "closed endpoints")
                check(g + Fraction(2, 100000) * abs(det) == 3 * g, "one extra level")
            triples += 1
        check(399 * (81 * rounding)**2 <= 400 * (11 * q * r)**2, ("sum", r))
        if r == 4:
            audit_degenerate_slice(sum(map(abs, delta.values())), rounding)
    print(f"r=2..{limit}: {pairs} pair determinants, {triples} triple cofactor vectors.")


def audit_degenerate_slice(pair_count, triple_bound):
    """Count open cells at x=0 independently of the multiple-vertex formula."""
    # The middle two columns of F_4 are invertible mod 100. Each pair of
    # outer grid indices gives a unique fourfold vertex.
    check(gcd(-99, 100) == 1, "middle columns")
    fourfold = 100**2
    # Missing an inner coordinate forces it onto the grid. Missing an outer
    # one gives ten lifts for every grid solution of the other row.
    triple_count = 2 * fourfold + 2 * 10 * 100**2
    check(triple_count == triple_bound, "triple multiplicity at x=0")
    check((pair_count, triple_count) == (4190000, 220000), "vertex multiplicities")

    # The four column directions give all edge normals of F_4 [0,1]^4.
    # Test strict support inequalities using extrema over the 16 corners.
    corners = [(10*a-b+10*c, 10*b-c+10*d) for a, b, c, d in product(range(2), repeat=4)]
    strips = []
    for p, q in [(0, 1), (10, 1), (1, 10), (1, 0)]:
        values = [p*h + q*k for h, k in corners]
        strips.append((p, q, min(values), max(values)))
    interior = sum(all(lo < p*h + q*k < hi for p, q, lo, hi in strips)
                   for h, k in product(range(-1, 21), repeat=2))
    check(interior == 398, "open cell projection")
    check(interior * 100**2 == pair_count - triple_count + fourfold, "Euler correction")
    print(f"r=4, x=0: {interior * 100**2} faces, including the fourfold correction.")


def audit_word(base, word, length):
    """Count avoiding strings by longest suffix equal to a proper prefix."""
    k = len(word)
    transitions = []
    for state in range(k):
        targets = []
        for digit in range(base):
            tail = word[:state] + (digit,)
            if tail != word:
                targets.append(max(j for j in range(len(tail)+1)
                                   if tail[len(tail)-j:] == word[:j]))
        transitions.append(targets)

    counts = [1] + [0] * (k-1)
    avoid = [1]
    for m in range(1, length+1):
        new = [0] * k
        for count, targets in zip(counts, transitions):
            for target in targets:
                new[target] += count
        counts = new
        avoid.append(sum(counts))
        if m < k:
            check(avoid[m] == base**m, ("short word", word, m))
            continue
        # R_m = base^m sigma_m. Clear all denominators in the overlap argument.
        previous = sum(avoid[m-k:m])
        current = sum(avoid[m-k+1:m+1])
        check(base * previous - current >= avoid[m-k], ("overlap", word, m))
        check(base**k * avoid[m-k] >= (base-1) * previous, ("decay", word, m))
        check(current * base**(k-1) >= avoid[m] * sum(base**i for i in range(k)),
              ("normalization", word, m))


def audit_overlap():
    for word in product(range(2), repeat=10):
        audit_word(2, word, 35)
    # Include the two extremes of self-overlap and intermediate periods.
    for period in range(1, 11):
        audit_word(10, tuple(j % period for j in range(10)), 100)
    print("Overlap: all 1024 binary words of length 10 and 10 decimal periods.")


def atan_bounds(q, terms):
    partial = sum(Fraction((-1)**j, (2*j+1) * q**(2*j+1)) for j in range(terms))
    other = partial + Fraction((-1)**terms, (2*terms+1) * q**(2*terms+1))
    return min(partial, other), max(partial, other)


def audit_constants():
    a, b = atan_bounds(5, 16)
    c, d = atan_bounds(239, 16)
    pi_lo, pi_hi = 16*a - 4*d, 16*b - 4*c
    s_lo, s_hi = Fraction("0.998749217771908"), Fraction("0.998749217771909")
    check(3 < pi_lo < pi_hi < 4, "Machin interval")
    check(s_lo**2 < Fraction(399, 400) < s_hi**2, "sine enclosure")
    check(Fraction(2, 10) / (1-Fraction(1, 10))**2 - Fraction(1, 9)
          == Fraction(11, 81), "sum of rounding weights")
    # For lambda >= 1 and r >= 1, the saved amount divided by r is
    # at least 100/(9*pi). This absorbs 11/81 before rounding c(1).
    check(100 / (9*pi_hi) > Fraction(11, 81), "finite-r correction")
    factor = 100 / (pi_lo * s_lo)
    check(factor * Fraction(109, 9) < Fraction("385.991432") < 386, "c(1)")
    check(factor * Fraction(10009, 9 * 10**5) < Fraction("0.35444"), "c(100)/10^5")
    lower = (1 - 1 / (4*s_lo**2)) / 4 - Fraction(11, 162)
    check(100 * lower > 11, "lower bound at r=2")
    print("All r>=2: c(1) < 385.991432 < 386; c(100)/10^5 < 0.35444.")


def exp_negative_upper(t):
    check(t > 0, "positive Taylor argument")
    term = total = Fraction(1)
    for j in range(1, 241):
        term *= t / j
        total += term
    return 1 / total


def audit_thresholds():
    for r, upper, lower in [
        (591_000_000_000, "0.9831", "1.017"),
        (600_000_000_000, "0.45076", "2.218"),
        (1_000_000_000_000, "2.905e-16", "3.44e15"),
    ]:
        m = r - 5
        check(r - (m+3) == 2, "rescaled interval length")
        t = Fraction(9, 10**11) * (m-9)
        bound = Fraction("0.35444") * r**2 * exp_negative_upper(t)
        check(bound < Fraction(upper) < 1, ("support", r))
        check(Fraction(upper) * Fraction(lower) < 1, ("collision", r))
        print(f"r={r}: support fraction < {upper}, normalized collision > {lower}.")


if __name__ == "__main__":
    audit_intersections(10)
    audit_overlap()
    audit_constants()
    audit_thresholds()
