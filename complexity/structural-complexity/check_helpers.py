"""Finite checks for DT64–68. Run directly or through research/track.py."""
from collections import defaultdict
from itertools import combinations, product
from check_exclusion import cost, covers


def parity():
    # The two logical bits can be on separate devices. A goal set is
    # the set of pairs on which one named output is correct.
    families = list(covers(frozenset(range(4))))
    base = []
    for p in (1, 2, 3):
        rows = list(range(1 << (2*p)))
        parts = [frozenset(x for x in rows if x >> j & 1) for j in range(2*p)]
        labels = [((x >> p).bit_count() % 2)*2 + (x & ((1 << p)-1)).bit_count() % 2
                  for x in rows]
        for i, family in enumerate(families):
            goals = tuple(frozenset(x for x in rows if labels[x] in g) for g in family)
            optimum = cost(parts, goals)
            if p == 1:
                base.append(optimum)
            assert optimum == p*base[i]
    print(len(base), "joint relations at each of three parity block sizes.")


def virtual():
    # Enumerate paired depth-two adaptive helper strategies. Retain
    # exactly pairs that agree on the promise, as two private A paths
    # for a common label must. The missing all-zero string is the majority.
    n = 5
    legal = [1 << i for i in range(n)]
    outputs = defaultdict(set)
    for root, left, right in product(range(n), repeat=3):
        for truth in range(16):
            def run(z):
                a = z >> root & 1
                b = z >> (right if a else left) & 1
                return truth >> (2*a+b) & 1

            outputs[tuple(map(run, legal))].add(run(0))
    assert all(len(results) == 1 for results in outputs.values())
    # At four positions the two paths can jointly exhaust the promise.
    # Test for a one in the first half, or for no one in the second.
    first = lambda z: bool(z & 3)
    second = lambda z: not (z & 12)
    assert all(first(z) == second(z) for z in legal[:4]) and first(0) != second(0)
    print(len(outputs), "common functions with a unique majority extension.")


def vectors():
    # On one-hot helpers, rows read two bits and take their OR. Simulate
    # whole vectors on sampled positions. A transcript can retain any
    # subset of a single output class. Test the largest such subset.
    n = 9
    rows = [sum(1 << a for a in p) for p in combinations(range(n), 2)]
    checked = 0
    for sample in combinations(range(n), 7):
        positions = sum(1 << i for i in sample)
        groups = defaultdict(int)
        for row in rows:
            groups[row & positions] |= row
        for signature, disagreement in groups.items():
            assert signature.bit_count() <= 2
            assert disagreement.bit_count() < n/2
            checked += 1
    # The two sampling error estimates, with e rounded up to three.
    for t, d in product(range(1, 17), (1, 4, 16, 64)):
        k = 4*(t+1)
        m = 64*(d+t+1)
        assert 3*2**(t+1) < 2**k and 2**(d+k+1)*3**m < 4**m
    print(checked, "sampled output classes with fewer than half the helpers unsettled.")


def cubes():
    # A row selects two positions and one arbitrary Boolean gate on them.
    # All 16 gates. Each leaf fixes those two helper bits. Take a base
    # helper equal to the actual answer on read bits and otherwise zero.
    n = 4
    checked = 0
    for gate in range(16):
        pairs = list(combinations(range(n), 2))

        def value(row, z):
            i, j = pairs[row]
            return gate >> (2*(z >> i & 1)+(z >> j & 1)) & 1

        leaves = [(r, z, (1 << i) | (1 << j), value(r, z))
                  for r, (i, j) in enumerate(pairs) for z in range(1 << n)
                  if z & ~((1 << i) | (1 << j)) == 0]
        for actual, z in product(range(len(pairs)), range(1 << n)):
            live = set(range(len(pairs)))
            read = 0

            def active():
                return [(r, v, mask, c) for r, v, mask, c in leaves
                        if r in live and not ((v ^ z) & mask & read)]

            for _ in range(6):
                colors = {c for *_, c in active()}
                if len(colors) == 1:
                    assert colors == {value(actual, z)}
                    break
                base = read & z
                c = value(actual, base)
                live = {r for r in live if value(r, base) == c}
                before = read
                opposite = [leaf for leaf in active() if leaf[-1] != c]
                for r, v, mask, _ in opposite:
                    changed = (base ^ v) & mask
                    assert changed and not changed & before
                    assert value(r, base ^ changed) != c
                # Maximal set of disjoint changes as a small sample.
                seen = 0
                for r, v, mask, _ in opposite:
                    changed = (base ^ v) & mask
                    if changed & seen:
                        continue
                    seen |= changed
                    alt = base ^ changed
                    live = {i for i in live if value(i, alt) == value(actual, alt)}
                for r, v, mask, _ in opposite:
                    if r in live:
                        changed = (base ^ v) & mask
                        read |= changed & -changed
                assert all((mask & ~read).bit_count() < (mask & ~before).bit_count()
                           for _, _, mask, col in active() if col != c)
            else:
                raise AssertionError("opposite leaf count did not fall")
            checked += 1
    print(checked, "cube runs with frozen bases and decreasing unread counts.")


def bit_encoding():
    # Encode whole vectors, including multiple possible non-base colors.
    words = set()
    for values in product(range(3), repeat=6):
        changes = [(i, c) for i, c in enumerate(values) if c != values[0]]
        if len(changes) > 3:
            continue
        encoded = (values[0], *changes, *([(0, 0)]*(3-len(changes))))
        assert encoded not in words
        words.add(encoded)
    for t, p, width in product(range(1, 32), (0, 1, 100), (0, 1, 100)):
        k = 4*(t+1)
        limit = 64*(2+t+(width+1)*p*(t+k*(t+2)))
        m = 1 << (limit**2).bit_length()
        r = t+k*(m.bit_length()+t)
        assert m >= 64*(2+t+(width+1)*p*r)
    print(len(words), "distinct canonical encodings and 279 sample budgets.")


def conflicts():
    # Private variant 0 reads positions 0,1. Variant 1 reads 1,2.
    # Compare the pair test with uniqueness on the entire relaxed domain.
    count = changed = 0
    for f, g in product(range(16), repeat=2):
        left = [(v, f >> v & 1) for v in range(4)]
        right = [(v << 1, g >> v & 1) for v in range(4)]
        bad = [x | y for x, c in left for y, d in right
               if c != d and not ((x ^ y) & 2)]
        allowed = [z for z in range(8) if z not in bad]
        for chosen in range(1, 1 << len(allowed)):
            promise = {z for j, z in enumerate(allowed) if chosen >> j & 1}
            for keep in range(8):
                core = {z & keep for z in promise}
                pair_test = all(v & keep not in core for v in bad)
                relaxed = [z for z in range(8) if z & keep in core]
                unique = all((f >> (z & 3) & 1) == (g >> (z >> 1) & 1)
                             for z in relaxed)
                assert unique == pair_test
                count += 1
                changed += not unique
    assert 0 < changed < count
    print(count, "promise projections including", changed, "losses of uniqueness.")


if __name__ == "__main__":
    parity()
    virtual()
    vectors()
    cubes()
    bit_encoding()
    conflicts()
