"""FC62. Enumerate row pairs and the branch cases in the induced path argument."""
from collections import defaultdict
from itertools import combinations, product


def predecessors(a, b):
    # Compute actual equality of rows after identification.
    if a == b:
        return set()
    possible = set()
    for x, y in combinations(a | b, 2):
        if {x if z == y else z for z in a} == {x if z == y else z for z in b}:
            possible.add(frozenset((x, y)))
    return possible


def options(i):
    # Each compulsory hit is on one fixed two-name partner edge.
    # Use 3 slots per block so neighboring edges may intersect in one name.
    left = {(i-1, 0), (i-1, 1)}
    right = {(i+1, 0), (i+1, 2)}
    extra = {(j, k) for j in range(-5, 6) if abs(i-j) != 1 for k in range(3)}
    result = defaultdict(set)
    for l, r in product(left, right):
        base = frozenset((l, r))
        result["A"].add(base)
        for a in left | right:
            result["A"].add(base | {a})
        for b in extra:
            result["B"].add(base | {b})
    return result


def table():
    count = 0
    for u, v in [(-1, 1), (-2, 2), (-3, 3)]:
        left, right = options(u), options(v)
        for l, r in product("AB", repeat=2):
            got = set()
            for a, b in product(left[l], right[r]):
                count += 1
                for x, y in predecessors(a, b):
                    got.add(tuple(sorted((x[0], y[0]))))
            if v == 1:
                if l+r != "BB":
                    want = {(-2, 2)}
                    if r == "B":
                        want.add((0, 2))
                    if l == "B":
                        want.add((-2, 0))
                    assert got == want
            elif l+r == "BB":
                assert got == set(product((u-1, u+1), (v-1, v+1)))
            else:
                assert not got
    print(count, "row pairs checked against the reverse step table")


def both_spares():
    # For a B component its two entries outside the center are fixed
    # along the partner edge. Four symbols cover every equality pattern.
    count = 0
    for left, right in product(combinations(range(4), 2), repeat=2):
        for a, b in product(range(2), repeat=2):
            x, xx = [frozenset((*left, z)) for z in (4, 5)[::1-2*a]]
            y, yy = [frozenset((*right, z)) for z in (4, 6)[::1-2*b]]
            if len({x, xx, y, yy}) < 4:
                continue
            assert not (predecessors(xx, y) and predecessors(x, yy))
            count += 1
    assert count == 120
    print(count, "distinct four-row configurations with two outside entries passed")


def chain():
    # Independently build the display graph of every 13-answer path.
    short = 13
    feasible = 0
    for same in product((0, 1), repeat=11):
        edges = []
        for i in range(13):
            a, b = i, i+1
            c, d = 14+2*i, 15+2*i
            if 0 < i < 12 and same[i-1]:
                edges.extend([(a, b), (c, d)])
            else:
                edges.extend([(a, c), (b, d)])
        incident = defaultdict(set)
        for e, pair in enumerate(edges):
            for x in pair:
                incident[x].add(e)
        todo = set(range(26))
        comps = []
        while todo:
            stack = [todo.pop()]
            group = set(stack)
            while stack:
                for x in edges[stack.pop()]:
                    for e in incident[x] & todo:
                        todo.remove(e)
                        group.add(e)
                        stack.append(e)
            comps.append(group)
        for group in comps:
            assert len({x for e in group for x in edges[e ^ 1]}) == 2*len(group)
        if max(map(len, comps)) > 3:
            continue
        owner = {e: j for j, group in enumerate(comps) for e in group}
        if any(len(comps[owner[e]]) == len(comps[owner[e+1]]) == 3
               for e in range(0, 26, 2)):
            continue
        feasible += 1
        links = sum(not z for z in same)+2
        assert links >= 9
        short = min(short, links)
    assert short == 9
    print("Among 2048 paths,", feasible, "pass first constraints. Minimum links", short)


if __name__ == "__main__":
    table()
    both_spares()
    chain()
