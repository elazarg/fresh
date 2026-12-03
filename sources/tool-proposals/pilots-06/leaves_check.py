#!/usr/bin/env python3
"""Exhaustive checks for cancel/carry fibers, using ordered binary trees."""
from collections import defaultdict, deque
from functools import cache
import argparse


@cache
def trees(a, b):
    if a == b:
        return (a,)
    return tuple((left, right) for i in range(a, b)
                 for left in trees(a, i) for right in trees(i + 1, b))


@cache
def evaluate(tree):
    if isinstance(tree, int):
        return (), tree
    left, a = evaluate(tree[0])
    right, b = evaluate(tree[1])
    pairs = left + right
    if a is not None and b is not None:
        return tuple(sorted(pairs + ((a, b),))), None
    return tuple(sorted(pairs)), a if a is not None else b


def rotations(tree):
    if isinstance(tree, int):
        return
    left, right = tree
    if isinstance(left, tuple):
        yield left[0], (left[1], right)
    if isinstance(right, tuple):
        yield (left, right[0]), right[1]
    for new_left in rotations(left):
        yield new_left, right
    for new_right in rotations(right):
        yield left, new_right


def matching_neighbors(matching):
    for i, first in enumerate(matching):
        for second in matching[i + 1:]:
            a, b, c, d = sorted(first + second)
            replacement = ((a, d), (b, c)) if (a, b) in (first, second) else ((a, b), (c, d))
            new = tuple(sorted((set(matching) - {first, second}) | set(replacement)))
            if not any(p < r < q < s for p, q in new for r, s in new):
                yield new


def distances(sources, graph):
    queue = deque(sources)
    result = dict.fromkeys(queue, 0)
    while queue:
        vertex = queue.popleft()
        for neighbor in graph[vertex]:
            if neighbor not in result:
                result[neighbor] = result[vertex] + 1
                queue.append(neighbor)
    return result


def matching_of(tree, root_leaf):
    pairs, carry = evaluate(tree)
    if root_leaf is None:
        return pairs
    return tuple(sorted(pairs + ((carry, root_leaf),)))


def audit(n, diameter=False, cyclic=False):
    root_leaf = n if cyclic else None
    last_leaf = n - 1 if cyclic else n
    fibers = defaultdict(list)
    for tree in trees(1, last_leaf):
        fibers[matching_of(tree, root_leaf)].append(tree)
    max_local = 0
    max_fixed = 0
    max_router = 0
    max_diameter = 0
    local_example = fixed_example = router_example = None
    for matching, vertices in fibers.items():
        silent = {}
        portals = defaultdict(set)
        for tree in vertices:
            silent[tree] = []
            for new in rotations(tree):
                target = matching_of(new, root_leaf)
                if target == matching:
                    silent[tree].append(new)
                else:
                    portals[target].add(tree)
        assert len(distances(vertices[:1], silent)) == len(vertices)
        assert set(portals) == set(matching_neighbors(matching))
        if diameter:
            max_diameter = max(max_diameter, *(max(distances([t], silent).values()) for t in vertices))
        cost_by_target = {p: distances(v, silent) for p, v in portals.items()}
        for target, cost in cost_by_target.items():
            far = max(cost, key=cost.get)
            if cost[far] > max_fixed:
                max_fixed, fixed_example = cost[far], (matching, target, far)
            for source, starts in portals.items():
                local = min(cost[t] for t in starts)
                if local > max_local:
                    max_local, local_example = local, (source, matching, target)
                fixed = max(cost[t] for t in starts)
                if fixed > max_router:
                    max_router, router_example = fixed, (source, matching, target)
    print(f"{n=} {cyclic=} trees={sum(map(len, fibers.values()))} matchings={len(fibers)} "
          f"largest={max(map(len, fibers.values()))} {max_local=} {max_fixed=} {max_router=} "
          f"diameter={max_diameter if diameter else '-'}", flush=True)
    if not cyclic:
        print("  witnesses:", local_example, fixed_example, router_example, flush=True)
    return max_local


def diagonals(tree):
    if isinstance(tree, int):
        return set(), tree - 1, tree
    left, start, _ = diagonals(tree[0])
    right, _, end = diagonals(tree[1])
    return left | right | {(start, end)}, start, end


def four_flip_witness():
    middle = ((1, 2), (3, 4), (5, 6), (7, 8))
    incoming = ((1, 6), (2, 5), (3, 4), (7, 8))
    outgoing = ((1, 2), (3, 8), (4, 7), (5, 6))
    first = set()
    second = set()
    silent = {}
    for tree in trees(1, 8):
        if matching_of(tree, None) != middle:
            continue
        moves = [(new, matching_of(new, None)) for new in rotations(tree)]
        silent[tree] = [new for new, image in moves if image == middle]
        if any(image == incoming for _, image in moves):
            first.add(tree)
        if any(image == outgoing for _, image in moves):
            second.add(tree)
    from_first = distances(first, silent)
    from_second = distances(second, silent)
    distance = min(from_first[tree] for tree in second)
    first_diagonals = [diagonals(tree)[0] - {(0, 8)} for tree in first]
    second_diagonals = [diagonals(tree)[0] - {(0, 8)} for tree in second]
    overlap = max(len(left & right) for left in first_diagonals for right in second_diagonals)
    assert (len(first), len(second), overlap, distance) == (14, 14, 3, 4)
    tree = next(tree for tree in silent if tree in first and from_second[tree] == distance)
    print(f"eight-leaf witness: {len(first)} by {len(second)} representatives, {overlap=}, {distance=}")
    while True:
        print(" ", sorted(diagonals(tree)[0] - {(0, 8)}))
        if tree in second:
            break
        tree = next(new for new in silent[tree] if from_second[new] == from_second[tree] - 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("limit", nargs="?", type=int, default=10)
    for n in range(2, parser.parse_args().limit + 1, 2):
        audit(n, diameter=n <= 8)
    for n, expected in ((4, 0), (6, 0), (8, 4)):
        assert audit(n, cyclic=True) == expected
    four_flip_witness()
