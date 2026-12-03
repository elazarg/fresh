"""Finite certificates for the swap-rule classification. Python standard library."""

from collections import deque
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product


def gate(arcs, x, y):
    return (y, x) if (x, y) in arcs else (x, y)


def directed_cograph(arcs, vertices):
    @lru_cache(None)
    def decompose(block):
        if len(block) < 2:
            return True
        for size in range(1, len(block)):
            for left in combinations(block, size):
                if block[0] not in left:
                    continue
                right = tuple(v for v in block if v not in left)
                pattern = {((a, b) in arcs, (b, a) in arcs) for a in left for b in right}
                if len(pattern) == 1 and decompose(left) and decompose(right):
                    return True
        return False

    return decompose(tuple(vertices))


def canonical(arcs, n):
    return min(tuple(sorted((p[a], p[b]) for a, b in arcs)) for p in permutations(range(n)))


def census(n):
    pairs = tuple(permutations(range(n), 2))
    obstructions = set()
    cographs = 0
    orders = 0
    universal_orders = 0
    for mask in range(1 << len(pairs)):
        arcs = frozenset(e for i, e in enumerate(pairs) if mask >> i & 1)
        is_cograph = directed_cograph(arcs, range(n))
        cographs += is_cograph
        transitive = all((a, d) in arcs for a, b in arcs for c, d in arcs if b == c)
        if transitive:  # the relation is already irreflexive by construction
            orders += 1
            universal_orders += not is_cograph
        if not is_cograph and all(directed_cograph(arcs, v) for v in combinations(range(n), n-1)):
            obstructions.add(canonical(arcs, n))
    return cographs, orders, universal_orders, sorted(obstructions)


def witness(arcs, n):
    codes = list(permutations(range(n), 2))
    next_codes = {}
    split = False
    for s in codes:
        next_codes[s] = set()
        for c in range(n):
            for side in (0, 1):
                pair = list(zip(*(gate(arcs, v, c) if side == 0 else gate(arcs, c, v) for v in s)))
                live = [q for q in pair if q[0] != q[1]]
                split |= len(live) == 2
                next_codes[s].update(live)
    for s in codes:
        reach = {s}
        todo = [s]
        for current in todo:
            for t in next_codes[current] - reach:
                todo.append(t)
                reach.add(t)
        assert len(reach) == len(codes)
    assert split
    for left, right in product(codes, repeat=2):
        truth_tables = zip(*(gate(arcs, x, y) for x, y in product(left, right)))
        for wire, (a, b, c, d) in enumerate(truth_tables):
            if a == b == c and a != d:
                return left, right, wire
    raise AssertionError("missing conjunction")


N = frozenset({(0, 2), (1, 2), (1, 3)})


def apply_wire_gate(state, i, j):
    new = list(state)
    new[i], new[j] = zip(*(gate(N, a, b) for a, b in zip(state[i], state[j])))
    return tuple(new)


def check_small_gadgets():
    copy = [(0, 4), (1, 0), (2, 1), (4, 3)]
    negate = [(0, 4), (1, 0), (0, 3), (2, 3)]
    for gates, outputs, target in ((copy, (2, 3), (1, 2)), (negate, (2,), (2, 1))):
        state = ((1, 2), (0, 0), (1, 1), (2, 2), (3, 3))
        for i, j in gates:
            state = apply_wire_gate(state, i, j)
        assert all(state[i] == target for i in outputs)

    # States are multisets of paired wire values across the two input runs.
    # Wire relabelling preserves the ability to perform all later gates.
    for code in combinations(range(4), 2):
        todo = deque(tuple(sorted((code,) + tuple((c, c) for c in constants)))
                     for constants in combinations_with_replacement(range(4), 3))
        seen = set(todo)
        while todo:
            state = todo.popleft()
            assert state.count(code) <= 1 and code[::-1] not in state
            for i, j in permutations(range(4), 2):
                new = tuple(sorted(apply_wire_gate(state, i, j)))
                if new not in seen:
                    seen.add(new)
                    todo.append(new)


if __name__ == '__main__':
    for n in (3, 4):
        count, posets, universal_posets, minimal = census(n)
        assert (len(minimal), posets, universal_posets) == ((5, 19, 0) if n == 3 else (3, 219, 24))
        print(f"{n} letters: {count} directed cographs, {universal_posets}/{posets} universal labelled orders")
        for arcs in minimal:
            print("  arcs", arcs, "AND (codes, output)", witness(arcs, n))
    check_small_gadgets()
    print("N copy/NOT gadgets verified, four-wire search exhausted")
