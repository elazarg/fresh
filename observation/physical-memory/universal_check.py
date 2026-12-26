#!/usr/bin/env python3
"""Exact finite graph step of UNIVERSAL.md. The surface construction is a proof on paper."""
from itertools import combinations


def orders(n):
    """Each transitive order with the prescribed linear extension, once."""
    past = []

    def extend():
        i = len(past)
        if i == n:
            yield tuple(past)
            return
        for mask in range(1 << i):
            if any(mask & (1 << j) and earlier & ~mask for j, earlier in enumerate(past)):
                continue
            past.append(mask)
            yield from extend()
            past.pop()

    yield from extend()


def check(past):
    n = len(past)
    scale = 2*n
    distance = [[0]*n for _ in range(n)]
    pairs = list(combinations(range(n), 2))
    for i, j in pairs:
        edge = scale*(j-i)-1 if past[j] & (1 << i) else 2*n*scale
        distance[i][j] = distance[j][i] = edge
    for row in distance:
        for i, other in enumerate(distance):
            step = row[i]
            for j, cost in enumerate(row):
                if step+cost < other[j]:
                    other[j] = step+cost
    for i, j in pairs:
        gap = scale*(j-i)-distance[i][j]
        if past[j] & (1 << i):
            assert gap >= 1
        else:
            assert gap < -scale
        # Even independent distance errors of half a unit keep all signs.
        assert (2*gap-1 > 0) == (2*gap+1 > 0) == bool(past[j] & (1 << i))


if __name__ == '__main__':
    total = 0
    for n, expected in enumerate((1, 2, 7, 40, 357, 4824), 1):
        count = 0
        for order in orders(n):
            check(order)
            count += 1
        assert count == expected
        total += count
    print(f'{total} topologically numbered orders through six events: all strict margins survive')
