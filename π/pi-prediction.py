#!/usr/bin/env python3
"""Finite checks for the correct-run argument in pi-prediction.md."""

from itertools import product


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def run_states(next_state, initial, length):
    path = [initial]
    for _ in range(length):
        path.append(next_state[path[-1]])
    return path


def decimal_test(digits, skip, period, reverse):
    # Use an interior point of the decimal cylinder with a nonzero prefix.
    seq = digits[::-1] if reverse else digits
    a, numerator = 3, 271
    for digit in seq:
        numerator = 10*numerator + digit
    numerator = 7*numerator + 3
    denominator = 7 * 10**(a + len(seq))
    u = a if reverse else a + skip
    multiplier = 10**u * (10**period - 1)
    residue = multiplier * numerator % denominator
    common = len(seq) - skip - period
    require(min(residue, denominator - residue) * 10**common < denominator,
            ("tail separation", seq, reverse, period))


def audit(size):
    length = 5*size + 2
    visits = cylinders = 0
    # Until the first error only the transition at the preferred digit matters.
    for step in product(range(size), repeat=size):
        for initial in range(size):
            path = run_states(step, initial, length)
            period = next(p for p in range(1, size+1) if path[size+p] == path[size])
            require(path[size:-period] == path[size+period:], "cycle")
            for last in range(size, length+1):
                count = path[:last].count(path[last])
                require(count >= (last-size)//size, ("visits", step, initial, last))
                visits += 1
            for preferred in product((0, 9), repeat=size):
                digits = [preferred[state] for state in path[:-1]]
                for reverse in (True, False):
                    decimal_test(digits, size, period, reverse)
                    cylinders += 1
    print(f"states={size}: {visits} return counts, {cylinders} decimal cylinders")


if __name__ == "__main__":
    for states in range(1, 5):
        audit(states)
