#!/usr/bin/env python3
"""Finite checks for pi-coverage-complexity.md. No digits of pi are used."""

from itertools import product


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def circuit_digit(index, p, q, predicate):
    """Zero-based indexing; p universal bits and q existential bits."""
    k = p + 2
    slot, pos = divmod(index, 2*k)
    if pos >= k:
        return "0"
    number, y = divmod(slot, 1 << q)
    word = str(number).zfill(k)
    middle = word[1:-1]
    if word[0] == word[-1] == "1" and set(middle) <= {"0", "1"}:
        if not predicate(int(middle, 2), y):
            return "0"
    return word[pos]


def check_reduction():
    p = q = 1
    k = p + 2
    size = 2*k * 10**k * 2**q
    universe = {"".join(w) for w in product("0123456789", repeat=k)}
    for truth in range(16):
        def predicate(x, y):
            return (truth >> (2*x+y)) & 1

        stream = "".join(circuit_digit(i, p, q, predicate) for i in range(size))
        seen = {stream[i:i+k] for i in range(size-k+1)}
        missing = {f"1{x}1" for x in range(2) if not any(predicate(x, y) for y in range(2))}
        check(universe-seen == missing, (truth, missing, universe-seen))
    print("All 16 two-input predicates: exact missing sets, including cross-slot windows.")


def digit(n):
    """One-based random access to the explicit delayed normal decimal."""
    if n <= 0:
        raise ValueError("positions start at 1")
    m = n.bit_length()-1
    t = max(0, m.bit_length()-4)
    block, pos = divmod(n-(1 << m), t+1)
    if not pos:
        return 0
    return block // 10**(t-pos) % 10


def first_cover(k):
    return (1 << (1 << (k+3))) + (k+1)*10**k - 1


def check_delay():
    for k in range(1, 5):
        start = 1 << (1 << (k+3))
        end = first_cover(k)
        stream = "".join(str(digit(n)) for n in range(start-k, end+2))
        cycle = "".join("0" + str(i).zfill(k) for i in range(10**k))
        check(stream[k:] == cycle+"0", ("cycle", k))
        check(stream.index("9"*k) == len(stream)-1-k, ("last", k))
        check(len({stream[i:i+k] for i in range(k, len(stream)-k)}) == 10**k, k)
    end = first_cover(10)
    check([digit(end-j) for j in range(-1, 11)] == [0]+[9]*10+[0], "ten nines")
    print(f"First four cycles checked. Ten-digit threshold: {end.bit_length()} bits.")


if __name__ == "__main__":
    check_reduction()
    check_delay()
