"""Finite checks for elastic collisions in a three-row strip."""
from collections import defaultdict, deque
from itertools import combinations, combinations_with_replacement, product
from math import isqrt


def energy(v):
    x, y = v
    return x*x + y*y


def moments(state):
    return len(state), sum(x for x, _ in state), sum(y for _, y in state), sum(map(energy, state))


def binary_moves(lo, hi):
    velocities = tuple(product(range(lo, hi + 1), range(-1, 2)))
    shells = defaultdict(list)
    for pair in combinations_with_replacement(velocities, 2):
        shells[moments(pair)].append(pair)
    moves = {}
    for pairs in shells.values():
        for pair in pairs:
            others = tuple(other for other in pairs if other != pair)
            if others:
                moves[pair] = others
    return velocities, moves


def neighbors(state, moves):
    for i, j in combinations(range(len(state)), 2):
        for alternative in moves.get((state[i], state[j]), ()):
            remaining = tuple(v for k, v in enumerate(state) if k != i and k != j)
            yield tuple(sorted((*remaining, *alternative)))


def path_length(start, target, moves):
    queue = deque([(start, 0)])
    seen = {start}
    while queue:
        state, steps = queue.popleft()
        if state == target:
            return steps
        for nxt in neighbors(state, moves):
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, steps + 1))
    return None


def triples(d):
    return ((0, 0), (0, 0), (3*d, 0)), ((-d, 0), (2*d, 0), (2*d, 0))


def test_small_catalysts():
    for d in range(1, 5):
        velocities, moves = binary_moves(-d, 3*d)
        a, b = triples(d)
        assert moments(a) == moments(b)
        assert not list(neighbors(a, moves))
        assert not list(neighbors(b, moves))
        lengths = []
        for k in range(1, 3):
            for catalyst in combinations_with_replacement(velocities, k):
                start = tuple(sorted((*a, *catalyst)))
                stop = tuple(sorted((*b, *catalyst)))
                length = path_length(start, stop, moves)
                if length is not None:
                    lengths.append((length, catalyst))
            if lengths:
                print(f"D={d}: minimum {k} catalysts, shortest path {min(lengths)}")
                break
        else:
            print(f"D={d}: no catalyst of size at most two")


def test_frozen_families():
    gadget_count = 7
    _, moves = binary_moves(-3, 15*(gadget_count - 1) + 9)
    a, b = triples(3)
    family = {
        tuple(sorted((x + 15*j, y) for j, choice in enumerate(bits)
                     for x, y in (a if choice == 0 else b)))
        for bits in product((0, 1), repeat=gadget_count)
    }
    assert len(family) == 2**gadget_count
    assert len({moments(state) for state in family}) == 1
    assert all(not list(neighbors(state, moves)) for state in family)
    print(f"{len(family)} frozen configurations share one conservation shell")


def check_large_gap(d, catalyst):
    """Check the envelope certificate using only initial columns and exact integers."""
    a, b = triples(d)
    initial = tuple(sorted((*a, *catalyst)))
    n = len(initial)
    ratio = 8*n*n
    assert d > ratio**n
    columns = sorted({x for x, _ in initial})
    gaps = [right-left for left, right in zip(columns, columns[1:])]
    radius = next(2 * ratio**j for j in range(n)
                  if all(not 2*ratio**j < gap <= 2*ratio**(j+1) for gap in gaps))
    clusters = [[columns[0]]]
    for column, gap in zip(columns[1:], gaps):
        if gap > radius:
            clusters.append([])
        clusters[-1].append(column)
    margin = isqrt(n**3*radius**2) + 1
    intervals = [(cluster[0]-margin, cluster[-1]+margin) for cluster in clusters]
    assert all(right-left < d for left, right in intervals)
    assert all(next_left - right > 2 for (_, right), (next_left, _) in zip(intervals, intervals[1:]))
    for position in (a[0][0], a[-1][0]):
        assert not any(left <= position <= right and left <= b[0][0] <= right
                       for left, right in intervals)


def test_large_gaps():
    from random import Random
    rng = Random(20261126)
    cases = 0
    for k in range(7):
        n = k + 3
        d = (8*n*n)**n + 1
        for _ in range(30):
            catalyst = tuple((rng.randrange(-d, 3*d + 1), rng.randrange(-1, 2)) for _ in range(k))
            check_large_gap(d, catalyst)
            cases += 1
    print(f"{cases} exact large-gap envelope certificates checked")


if __name__ == "__main__":
    test_small_catalysts()
    test_frozen_families()
    test_large_gaps()
