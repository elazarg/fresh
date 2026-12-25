#!/usr/bin/env python3
"""Finite checks of LINE.md, distinct from the operation search in line_check.py."""
from itertools import combinations, permutations, product

from laws_check import dim2


def check_pair_tests():
    # Search for two linear extensions directly, without using the interval proof.
    for name, n, edges, expected in [
        ("path", 3, [(0, 1), (1, 2)], True),
        ("triangle", 3, [(0, 1), (1, 2), (0, 2)], False),
        ("branch", 4, [(0, 1), (0, 2), (0, 3)], False),
    ]:
        order = {(v, n+k) for k, edge in enumerate(edges) for v in edge}
        assert dim2(n+len(edges), order) == expected
        print(f"{name}: {len(order)} reaches on {n+len(edges)} events, line = {expected}")


def listener_orders(n, less):
    """Enumerate possible families of listener views with one fixed anchor.

    A listener sees a downset of the original experiment. On an unrelated
    pair it must be possible to separate at least one way. Seeing the pair
    separately both ways gives the triangle together with the top mark.
    """
    down = [mask for mask in range(1, (1 << n)-1)
            if all(not mask >> j & 1 or mask >> i & 1 for i, j in less)]
    pairs = [(i, j) for i, j in combinations(range(n), 2) if (i, j) not in less]
    found = set()
    for mask in range(1 << len(down)):
        sets = [s for j, s in enumerate(down) if mask >> j & 1]
        seen = [sum(1 << k for k, s in enumerate(sets) if s >> i & 1) for i in range(n)]
        if any(seen[i] == seen[j] for i, j in pairs):
            continue
        if any(seen[i] & ~seen[j] and seen[j] & ~seen[i] for i, j in pairs):
            continue
        # Natural order breaks ties, since less was topologically labelled.
        order = tuple(sorted(range(n), key=lambda i: -seen[i].bit_count()))
        assert all(order.index(i) < order.index(j) for i, j in less)
        found.add(order)
    return found


def check_recovery():
    n = 4
    possible = list(combinations(range(n), 2))
    count, accepted = 0, 0
    for mask in range(1 << len(possible)):
        less = {edge for j, edge in enumerate(possible) if mask >> j & 1}
        if any((a, c) not in less for a, b in less for d, c in less if b == d):
            continue
        orders = listener_orders(n, less)
        count += 1
        for x, y in product(orders, repeat=2):
            # Same strict inclusion on an unrelated pair would force the branch.
            if any(x.index(i) < x.index(j) and y.index(i) < y.index(j)
                   for i, j in permutations(range(n), 2)
                   if (i, j) not in less and (j, i) not in less):
                continue
            joint = {(i, j) for i, j in permutations(range(n), 2)
                     if x.index(i) < x.index(j) and y.index(i) < y.index(j)}
            assert joint == less
            accepted += 1
    assert count == 40 and accepted
    print(f"Recovery: {count} orders on four topologically numbered marks, {accepted} pairs of lists")


def lt(p, q):
    return p[0] < q[0] and p[1] < q[1]


def check_ranks():
    # Construct the two successive In between witnesses using null coordinates.
    trials = 0
    for n in range(1, 8):
        far = 10*n + 20
        left = [(4*i, -far+i) for i in range(n+1)]
        right = [(-far+j, 4*j) for j in range(n+1)]
        top = (2*far, 2*far)
        for perm in permutations(range(n)):
            points = []
            for i, j in enumerate(perm):
                b, p = (far+j, 4*j+2), (4*i+1, 4*j+1)
                assert lt(left[-1], b) and lt(b, top)
                assert lt(right[j], b) and not lt(right[j+1], b)
                assert lt(right[j], p) and lt(p, b)
                assert lt(left[i], p) and not lt(left[i+1], p)
                assert [lt(x, p) for x in left] == [k <= i for k in range(n+1)]
                assert [lt(x, p) for x in right] == [k <= j for k in range(n+1)]
                points.append(p)
            for i, j in permutations(range(n), 2):
                assert lt(points[i], points[j]) == (i < j and perm[i] < perm[j])
            trials += 1
    print(f"Ranks: {trials} permutations through size seven")


if __name__ == "__main__":
    check_pair_tests()
    check_recovery()
    check_ranks()
