#!/usr/bin/env python3
"""Check rational recurrences of ten-position digit clocks and finite windows."""

from collections import Counter
from itertools import permutations, product
from math import gcd


def multiply(f, g):
    out = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i+j] += a*b
    return tuple(out)


def degree(clock):
    sums = [clock[j] + clock[j+5] for j in range(5)]
    diffs = [(-1)**j * (clock[j] - clock[j+5]) for j in range(5)]
    return 1 + 4*(len(set(sums)) > 1) + 4*(len(set(diffs)) > 1)


def recurrence(clock, step):
    order = 10 // gcd(10, step)
    if order == 1:
        return (-1, 1)
    if order == 2:
        return (1, 1) if all(
            clock[i] + clock[i+5] == 9 for i in range(5)) else (-1, 0, 1)
    if order == 5:
        return (-1, 0, 0, 0, 0, 1)
    f = (1, 1)
    if len({clock[j]+clock[j+5] for j in range(5)}) != 1:
        f = multiply(f, (1, 1, 1, 1, 1))
    if len({(-1)**j*(clock[j]-clock[j+5]) for j in range(5)}) != 1:
        f = multiply(f, (1, -1, 1, -1, 1))
    return f


def check_clocks():
    totals = Counter()
    for tail in permutations(range(1, 10)):
        clock = (0,) + tail
        totals[degree(clock)] += 1
    assert totals == {5: 432, 9: 362448}
    print("Clocks with position 0 fixed:", dict(totals))
    for clock in (tuple(range(10)), (0,1,2,3,4,9,8,7,6,5), (0,3,4,7,8,1,2,5,6,9)):
        for step in range(10):
            f = recurrence(clock, step)
            values = {sum(c * clock[(a+j*step) % 10] for j, c in enumerate(f))
                      for a in range(10)}
            assert len(values) == 1
            assert sum(c * 10**j for j, c in enumerate(f)) != 0


def check_plateau():
    cases = 0
    for k in range(2, 6):
        for turns in product(range(2), repeat=3*k-1):
            n = len(turns)
            if len({turns[i:i+k-1] for i in range(n-k+2)}) >= k:
                continue
            # A terminal exception is possible. Charge it to the unused budget.
            assert any(turns[i:end-(j-i)] == turns[j:end]
                       for j in range(1, k) for i in range(j)
                       for end in [n - (k-1-j)])
            cases += 1
    print("Low-complexity binary turn strings:", cases)


if __name__ == "__main__":
    check_clocks()
    check_plateau()
