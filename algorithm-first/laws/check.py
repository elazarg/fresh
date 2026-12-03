"""Exhaustive checks of the one-AND wiring criterion and width separator."""

from itertools import product
from math import factorial, prod


def wiring_ok(wires):
    for taps in wires:
        if taps is None:
            continue
        left, right = taps
        ltaps, rtaps = wires[left], wires[right]
        if ltaps is None or rtaps is None:
            if ltaps != rtaps:
                return False
        elif (ltaps[0], ltaps[1], right) != (left, rtaps[0], rtaps[1]):
            return False
    return True


def compose(wires, x, y):
    result = x ^ y
    for k, taps in enumerate(wires):
        if taps is not None:
            left, right = taps
            result ^= ((x >> left) & (y >> right) & 1) << k
    return result


def table(wires):
    states = range(1 << len(wires))
    return [[compose(wires, x, y) for y in states] for x in states]


def associative(mul):
    return all(mul[xy][z] == mul[x][yz]
               for x, row in enumerate(mul)
               for y, xy in enumerate(row)
               for z, yz in enumerate(mul[y]))


def folded(mul, a, b, word):
    state = 0
    for letter in word:
        state = mul[state][a if letter == 'a' else b]
    return state


def compositions(n, count):
    if count == 1:
        yield (n,)
    else:
        for k in range(n + 1):
            for tail in compositions(n - k, count - 1):
                yield (k, *tail)


def count_structurally(n):
    count = 0
    for g in range(n + 1):
        for counts in compositions(n - g, 2 + 2*g):
            i, t, *arms = counts
            options = i*i + sum((1+a)*(1+b) for a, b in zip(arms[::2], arms[1::2]))
            labellings = factorial(n) // (factorial(g) * prod(factorial(s) for s in counts))
            count += labellings * options**t
    return count


def matrix_product(x, y):
    rows = []
    for row in x:
        value = 0
        for j, other in enumerate(y):
            if row & (1 << j):
                value ^= other
        rows.append(value)
    return tuple(rows)


def middle_periods(d):
    width = d + 2
    identity = tuple(1 << i for i in range(width))
    variable = [(i, j) for i in range(width - 1) for j in range(1, width)]
    periods = set()
    for entries in product(range(2), repeat=len(variable)):
        mat = list(identity)
        for entry, (i, j) in zip(entries, variable):
            mat[i] ^= entry << j
        seen = {}
        state = identity
        while state not in seen:
            seen[state] = len(seen)
            state = matrix_product(state, mat)
        periods.add(len(seen) - seen[state])
    return periods


def transvection_order():
    identity = (1, 2, 4)
    generators = []
    for i, j in product(range(3), repeat=2):
        if i != j:
            rows = list(identity)
            rows[i] ^= 1 << j
            generators.append(tuple(rows))
    group = {identity}
    todo = [identity]
    while todo:
        x = todo.pop()
        for y in generators:
            z = matrix_product(x, y)
            if z not in group:
                group.add(z)
                todo.append(z)
    return len(group)


def main():
    lhs, rhs = 'abaaba', 'aaabba'
    for n, expected in enumerate((2, 12, 104, 1160), 1):
        choices = [None, *product(range(n), repeat=2)]
        accepted = 0
        for wires in product(choices, repeat=n):
            ok = wiring_ok(wires)
            accepted += ok
            if n <= 3:
                mul = table(wires)
                assert ok == associative(mul)
                if ok:
                    for a, b in product(range(len(mul)), repeat=2):
                        assert folded(mul, a, b, lhs) == folded(mul, a, b, rhs)
        assert expected == accepted == count_structurally(n)
        print(f'{n} bits: {accepted} associative out of {len(choices)**n}')
    # Coordinates l, z, r, k in this order.
    t1 = table(((0, 1), (1, 1), (1, 2), (0, 2)))
    assert associative(t1)
    a, b = 0b0010, 0b0101
    assert folded(t1, a, b, lhs) ^ folded(t1, a, b, rhs) == 0b1000
    print('Six-letter identity holds through 3 bits and fails on T_1.')
    print('Structural counts through 8 bits:', [count_structurally(n) for n in range(1, 9)])
    for d, expected in enumerate(({1, 2}, {1, 2, 4}, {1, 2, 3, 4, 6})):
        periods = middle_periods(d)
        assert periods == expected
        print(f"T_{d} eventual periods: {sorted(periods)}")
    assert transvection_order() == 168
    print("The six binary 3-by-3 transvections generate 168 matrices.")


if __name__ == '__main__':
    main()
