#!/usr/bin/env python3
"""Exact certificates and deterministic digit access for pi-distant-nine.md."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product
from math import factorial, prod


DIGITS = range(10)
SIGNS = (-1, 0, 1)
KERNELS = tuple(tuple(map(int, row)) for row in
                ("1754931577", "9439714453", "8763447985"))
WIDTH = 10


def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def weight(g, u, limit=None):
    out = [0] * (len(g) + len(u) - 1)
    for i, a in enumerate(u):
        if a:
            for j, b in enumerate(g):
                out[i + j] += a * b
    return sum(x % 10 != 0 for x in out[:limit])


def check_kernel(g):
    require(len(g) == WIDTH and all(x % 10 for x in g), g)
    short = []
    count = 0
    for length in range(1, WIDTH - 1):
        weights = [weight(g, (1,) + tail)
                   for tail in product(SIGNS, repeat=length - 1)
                   if not tail or tail[-1]]
        count += len(weights)
        short.append(min(weights))
    ends = [min(weight(h, (1,) + tail, WIDTH - 1)
                for tail in product(SIGNS, repeat=WIDTH - 2))
            for h in (g, g[::-1])]
    require(count == 2187 and min(short) >= WIDTH and sum(ends) >= WIDTH,
            (g, count, short, ends))
    print(f"{''.join(map(str, g))}: short={short}, ends={ends}, "
          f"cases={count}+2*{3**(WIDTH - 2)}")


def check_gap(g):
    """Can a nonzero state give eight consecutive zero outputs?"""
    require(g[0] == 1, g)
    runs = Counter()
    for state in product(SIGNS, repeat=WIDTH - 1):
        if not any(state):
            continue
        for length in range(8):
            x = -sum(a * b for a, b in zip(state, g[:0:-1])) % 10
            if x not in (0, 1, 9):
                runs[length] += 1
                break
            state = state[1:] + (-1 if x == 9 else x,)
        else:
            raise ArithmeticError(("eight zeros", state))
    require(sum(runs.values()) == 3**9 - 1 and max(runs) == 7, runs)
    print(f"A: {sum(runs.values())} nonzero states, longest zero run={max(runs)}")


def check_common_subsets():
    totals = [sum(g) % 10 for g in KERNELS]
    require(all(totals), totals)
    for g in KERNELS:
        require(max(Counter(g).values()) < 8, g)
    count = 0
    for mask in range(1, 1 << WIDTH):
        support = [i for i in range(WIDTH) if mask & (1 << i)]
        require(any(sum(g[i] for i in support) % 10 for g in KERNELS),
                ("common zero sum", support))
        count += 1
    print(f"B: totals={totals}, no common zero sum among {count} nonempty subsets")


def average(coeffs):
    # Zero coefficients use no image; the other labels are exchangeable.
    return permutation_mean(tuple(sorted(x % 10 for x in coeffs if x % 10)))


@lru_cache(maxsize=None)
def permutation_mean(b):
    if not b:
        return Fraction(1)
    values = (average(b[:j] + (x + b[-1],) + b[j + 1:-1])
              for j, x in enumerate(b[:-1]))
    return -sum(values, Fraction(0)) / (11 - len(b))


def check_average():
    # Independently average over injections and the four primitive tenth roots.
    for b in [(), (3,), (3, 7), (5, 5, 5), (1, 2, 3, 4), (4, 7, 0, 1)]:
        total = count = 0
        for images in permutations(DIGITS, len(b)):
            h = sum(a * x for a, x in zip(b, images))
            # Sum the five odd powers, then remove the fifth power.
            total += (-1)**h * (5 * (h % 5 == 0) - 1)
            count += 1
        require(average(b) == Fraction(total, 4 * count), ("mean", b))


def bad_digits(context, w):
    """The middle digit of this (2k-1)-tuple is the only free position."""
    k = len(w)
    require(len(context) == 2 * k - 1, context)
    return {w[i] for i in range(k)
            if all(context[k - 1 + j - i] == x
                   for j, x in enumerate(w) if j != i)}


class Construction:
    """A uses independent permutations; B shares one permutation and one row."""

    def __init__(self, w, shared=False):
        self.w = tuple(w)
        if len(w) != WIDTH or not all(x in DIGITS for x in w):
            raise ValueError("expected ten decimal digits")
        if shared and len(set(w)) != 1:
            raise ValueError("construction B requires a constant target")
        self.shared = shared
        self.rows = KERNELS if shared else KERNELS[:1]
        self.guard = next(x for x in DIGITS if x not in (w[0], w[-1]))

    @lru_cache(maxsize=2048)
    def probability(self, word):
        """Expand (2) exactly; exponential in the number of overlapping windows."""
        m = len(word)
        if m < WIDTH:
            return Fraction(1, 10**m)
        total = Fraction(0)
        for g in self.rows:
            for u in product(SIGNS, repeat=m - WIDTH + 1):
                groups = [[0] * 10 for _ in range(1 if self.shared else m)]
                for n, sign in enumerate(u):
                    if not sign:
                        continue
                    for i, coeff in enumerate(g):
                        j = n + i
                        b = groups[0 if self.shared else j]
                        b[word[j]] += sign * coeff
                        b[self.w[i]] -= sign * coeff
                total += Fraction(-1, 2)**sum(map(abs, u)) * prod(map(average, groups))
        return total / (10**m * len(self.rows))

    def denominator(self, m):
        choices = len(self.rows) * factorial(10)**(1 if self.shared else m)
        return 10**m * 2**(m - WIDTH + 1) * choices

    def round_length(self, m):
        return (m + WIDTH) * self.denominator(m)

    def repeats(self, m):
        length = self.round_length(m)
        return (m * self.round_length(m + 1) + length - 1) // length

    @lru_cache(maxsize=256)
    def word_at(self, m, rank):
        """Unrank a zero-based group in a round, without storing the list."""
        scale = self.denominator(m)
        require(0 <= rank < scale, (m, rank))
        prefix = ()
        for _ in range(m):
            for x in DIGITS:
                candidate = prefix + (x,)
                count = scale * self.probability(candidate)
                require(count >= 0 and count.denominator == 1, (candidate, count))
                if rank < count:
                    prefix = candidate
                    break
                rank -= count.numerator
            else:
                raise ArithmeticError(("rank overflow", prefix, rank))
        return prefix

    def digit_at(self, position):
        """One-based position in the computable base sequence, before free choices."""
        if position < 1:
            raise ValueError("positions start at one")
        offset = position - 1
        m = WIDTH
        while True:
            length = self.round_length(m)
            stage = self.repeats(m) * length
            if offset < stage:
                rank, index = divmod(offset % length, m + WIDTH)
                return self.guard if index >= m else self.word_at(m, rank)[index]
            offset -= stage
            m += 1

    def square_pair(self, j):
        if j < 5:
            raise ValueError("use squares starting at 5**2")
        context = tuple(self.digit_at(j*j + t) for t in range(1 - WIDTH, WIDTH))
        bad = bad_digits(context, self.w)
        require(len(bad) <= 2, (context, bad))
        blocked = bad | {context[WIDTH - 1]}
        return next((a, a + 1) for a in range(0, 10, 2)
                    if blocked.isdisjoint((a, a + 1)))


def check_laws(model):
    p, w = model.probability, model.w
    require(p(w) == 0, w)
    if model.shared:
        for clock in (tuple(DIGITS), (0, 1, 9, 2, 6, 4, 8, 7, 3, 5)):
            for positions in ((0,) * WIDTH, tuple(DIGITS), (7, 1, 7, 3, 3) * 2):
                orbit = [tuple(clock[(x + h) % 10] for x in positions) for h in DIGITS]
                require(sum(map(p, orbit)) == Fraction(1, 10**9), orbit)
                require(all(p(v) > 0 for v in orbit if v != w), orbit)
    else:
        for h in range(WIDTH + 1):
            v = tuple((x + (i < h)) % 10 for i, x in enumerate(w))
            require(p(v) == (1 - Fraction(-1, 9)**h) / 10**10, (h, v))
    for v in (w[:-1], w, tuple(DIGITS), w + (2,), (1,) + tuple(DIGITS)):
        for extensions in ([(x,) + v for x in DIGITS], [v + (x,) for x in DIGITS]):
            require(sum(map(p, extensions)) == p(v), ("marginal", v))
            scale = model.denominator(len(v) + 1)
            for z in extensions:
                count = scale * p(z)
                require(count >= 0 and count.denominator == 1, (z, count))


def check_splices(model):
    w = model.w
    length = model.round_length(WIDTH)
    stage = length * model.repeats(WIDTH)
    require(stage - length < WIDTH * model.round_length(WIDTH + 1) <= stage, stage)
    first = (0,) * WIDTH if w != (0,) * WIDTH else (0,) * (WIDTH - 1) + (1,)
    count = model.denominator(WIDTH) * model.probability(first)
    require(model.word_at(WIDTH, count.numerator - 1) == first, first)
    require(model.word_at(WIDTH, count.numerator) > first, first)
    for cut in (WIDTH, 2 * WIDTH, length, stage, stage + WIDTH + 1):
        strip = tuple(model.digit_at(cut + i) for i in range(1 - WIDTH, WIDTH + 1))
        require(all(strip[i:i + WIDTH] != w for i in range(WIDTH + 1)), (cut, strip))
    require(tuple(model.digit_at(length + i) for i in range(1, WIDTH + 1)) == first,
            "round start")
    require(tuple(model.digit_at(stage + i) for i in range(1, WIDTH + 2))
            == model.word_at(WIDTH + 1, 0), "stage start")
    for j in range(5, 25):
        pair = model.square_pair(j)
        require(pair[1] == pair[0] + 1 and model.digit_at(j*j) not in pair, pair)
        for x in pair:
            strip = tuple(x if not t else model.digit_at(j*j + t)
                          for t in range(1 - WIDTH, WIDTH))
            require(all(strip[i:i + WIDTH] != w for i in range(WIDTH)), (j, x))
    print(f"{'B' if model.shared else 'A'}: exact marginals, ranks, joins, 20 squares OK")


def check_bad_digits():
    peak = 0
    for w in product(range(3), repeat=3):
        for side in product(range(3), repeat=4):
            middle = side[:2] + (0,) + side[2:]
            actual = set()
            for x in range(3):
                test = side[:2] + (x,) + side[2:]
                if any(test[i:i + 3] == w for i in range(3)):
                    actual.add(x)
            require(bad_digits(middle, w) == actual, (middle, w, actual))
            peak = max(peak, len(actual))
    require(peak == 2, peak)
    print(f"ternary local replacements: {3**7} cases, max bad digits={peak}")


if __name__ == "__main__":
    for kernel in KERNELS:
        check_kernel(kernel)
    check_gap(KERNELS[0])
    check_common_subsets()
    check_average()
    for example in (Construction(tuple(map(int, "5918289042"))),
                    Construction((0,) * WIDTH, shared=True)):
        check_laws(example)
        check_splices(example)
    check_bad_digits()
