"""Finite geometry and planarity sanity checks for the general grid completion."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations
from pathlib import Path
from random import Random
from runpy import run_path

import networkx as nx


PILOT = run_path(str(Path(__file__).with_name("pilot-knots.py")))


def neighbors(marks, axis):
    buckets = defaultdict(list)
    for p in marks:
        buckets[p[axis]].append(p[1-axis])
    assert all(len(v) == 2 for v in buckets.values())
    return buckets


def transpose(marks):
    return {(y, x) for x, y in marks}


def exterior_detour(marks, extreme):
    """Subdivide the chosen extreme column in a fresh outer strip."""
    columns = neighbors(marks, 0)
    rows = neighbors(marks, 1)
    a, b = sorted(columns[extreme])
    outside = extreme + (-1 if extreme == min(columns) else 1)
    # b is the larger endpoint, and the new row is just above b.
    gaps = [y-b for y in rows if y > b]
    r = b + min([1] + gaps) / 2
    return (marks - {(extreme, a)}) | {(outside, a), (outside, r), (extreme, r)}, (a, r, b)


def rank_marks(marks):
    ranks = [{v: i+1 for i, v in enumerate(sorted({p[a] for p in marks}))}
             for a in range(2)]
    return {(ranks[0][x], ranks[1][y]) for x, y in marks}


def stabilize(marks):
    a, b = min(y for _, y in marks), max(y for _, y in marks)
    columns = neighbors(marks, 0)
    extremes = (min(columns), max(columns))
    chosen = next(x for x in extremes if set(columns[x]) != {a, b})
    marks, triple = exterior_detour(marks, chosen)
    flipped = transpose(marks)
    y_extremes = (min(x for x, _ in flipped), max(x for x, _ in flipped))
    chosen = next(y for y in y_extremes if y not in triple)
    flipped, _ = exterior_detour(flipped, chosen)
    return rank_marks(transpose(flipped))


def row_cycle(marks, column, first):
    cols, rows = neighbors(marks, 0), neighbors(marks, 1)
    x, y = column, first
    pairs = []
    while not pairs or (x, y) != pairs[0]:
        pairs.append((x, y))
        next_col, = set(rows[y]) - {x}
        next_row, = set(cols[next_col]) - {y}
        x, y = next_col, next_row
    assert len(pairs) * 2 == len(marks)
    return pairs


def low_levels(marks):
    cols, rows = neighbors(marks, 0), neighbors(marks, 1)
    n = len(rows)
    order = None
    for extreme in (min(cols), max(cols)):
        for first in cols[extreme]:
            candidate = [y for _, y in row_cycle(marks, extreme, first)]
            y0, y1, last = candidate[0], candidate[1], candidate[-1]
            if y0 < min(y1, last) or y0 > max(y1, last):
                order = candidate
                break
        if order:
            break
    assert order is not None
    below = {a for a, b in zip(order, order[1:]) if a > b}
    above = set(order) - below
    height = {}
    for group, start in ((below, -3*n), (above, -n)):
        height.update({y: start+i for i, y in enumerate(sorted(group, reverse=True))})
    auxiliary = {y: i-n for i, y in enumerate(order)}
    return height, auxiliary, -2*n


def original_diagram(marks):
    """Cyclic decorated Gauss code, with crossing signs from directed sticks."""
    starts = [min(marks)]
    results = []
    cols, rows = neighbors(marks, 0), neighbors(marks, 1)
    crossings = {(x, y) for x in cols for y in rows
                 if min(rows[y]) < x < max(rows[y]) and min(cols[x]) < y < max(cols[x])}
    for start in starts:
        route = row_cycle(marks, *start)
        events = []
        directions = {}
        for i, (x, y) in enumerate(route):
            next_x, next_y = route[(i+1) % len(route)]
            for axis, (lo, hi) in enumerate(((x, next_x), (y, next_y))):
                points = [p for p in crossings if
                          p[1-axis] == (y if axis == 0 else next_x)
                          and min(lo, hi) < p[axis] < max(lo, hi)]
                points.sort(key=lambda p: p[axis], reverse=lo > hi)
                for p in points:
                    directions[p, axis] = 1 if lo < hi else -1
                    events.append((p, axis))
        if not events:
            return ()
        for direction in (events, events[::-1]):
            for i in range(len(direction)):
                names = {}
                code = []
                for p, axis in direction[i:] + direction[:i]:
                    label = names.setdefault(p, len(names))
                    code.append((label, axis, directions[p, 0]*directions[p, 1]))
                results.append(tuple(code))
    return min(results)


def complete(marks):
    rows = neighbors(marks, 1)
    cycle = row_cycle(marks, *min(marks))
    hx, negative_x, high_plane = low_levels(transpose(marks))
    ly, negative_y, low_plane = low_levels(marks)
    marked = {}
    for p in marks:
        x, y = p
        sign = 1 if p in cycle else -1
        new = {
            (x, y, ly[y]): sign,
            (x, y, -hx[x]): -sign,
            (x, negative_y[y], ly[y]): -sign,
            (x, negative_y[y], low_plane): sign,
            (negative_x[x], y, -hx[x]): sign,
            (negative_x[x], y, -high_plane): -sign,
        }
        assert len(new) == 6 and not (marked.keys() & new.keys())
        assert len(rows[y]) == 2
        marked.update(new)
    return marked


def test(marks):
    marks = {(Fraction(x), Fraction(y)) for x, y in marks}
    augmented = stabilize(marks)
    assert original_diagram(marks) == original_diagram(augmented)
    signed = complete(augmented)
    edges, _ = PILOT["verify_graph"](signed)
    assert len(signed) == 6*(len(marks)+4)
    graph = nx.Graph(edges)
    assert nx.check_planarity(graph)[0]


def main():
    count = 0
    random = Random(289)
    for n in range(3, 11):
        orders = list(permutations(range(n))) if n <= 4 else [
            random.sample(range(n), n) for _ in range(12)
        ]
        for order in orders:
            rows = random.sample(range(n), n)
            points = {(order[i], rows[i]) for i in range(n)}
            points |= {(order[(i+1) % n], rows[i]) for i in range(n)}
            test(points)
            count += 1
    print(f'{count} grid lifts preserve the signed Gauss code and have planar, legal completions.')


if __name__ == '__main__':
    main()
