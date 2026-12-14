"""FC58–59 and FC61. Replay full row quotients and enumerate constrained boundary rows."""
from collections import Counter
from itertools import combinations, product

from check_erasure_rate import ternary
from check_local_erasure import Apparatus


def shared(blocks):
    net = Apparatus()
    a, b, c, u, v, x, y, s, t, p, h, k, l, r, ll, rr = net.objects(16)
    net.rows.update({
        a: {u, x, p}, b: {v, x, p}, c: {u, y, p},
        u: {a, s}, v: {a, s, b}, s: {v, x, h},
        x: {a, t}, y: {a, t, c}, t: {u, y, k},
        p: {l, r}, h: {ll, r}, k: {l, rr},
    })
    levels = [[(l, ll)], [(r, rr)]]
    for _ in range(blocks):
        levels = [[q for pair in level for q in ternary(net, pair)] for level in levels]
    net.complete(2)
    for level, cycle in zip(levels, [[(u, v), (a, b)], [(x, y), (a, c)]], strict=True):
        assert len(set(level)) == 3**blocks
        for pair in level:
            for later in range(4):
                got, _ = net.run(pair, 3*blocks+3+later)
                assert got == frozenset(cycle[later % 2])


def row_pool(n):
    return [frozenset(row) for size in range(1, 4)
            for row in combinations(range(n), size)]


def quotient(row, pair):
    return row-pair, bool(row & pair)


def transitions(pool, source):
    # All possible ordered target rows identified by this source.
    buckets = {}
    for row in pool:
        buckets.setdefault(quotient(row, source), []).append(row)
    return [(a, b) for group in buckets.values() for a in group for b in group if a != b]


def path(pool, first, second):
    # Two target pairs sharing the first object.
    options = {}
    for common, leaf in transitions(pool, second):
        options.setdefault(common, []).append(leaf)
    for common, leaf in transitions(pool, first):
        for other in options.get(common, []):
            if other != leaf:
                yield common, leaf, other


def gate(x, y):
    # Necessary for an extra entry. It may still be blocked by other rows.
    return len(x | y) == 3 and len(x ^ y) == 1


def two_paths():
    # X,i,j = 0,1,2 and Y,I,J = 3,4,5. Allow three further names.
    pool = row_pool(9)
    left = list(path(pool, {3, 4}, {3, 5}))
    right = list(path(pool, {0, 1}, {0, 2}))
    counts = Counter()
    for l, r in product(left, right):
        if len(set(l+r)) < 6:
            continue
        if any(not (gate(l[0], l[i]) or gate(r[0], r[i])) for i in (1, 2)):
            continue
        extra = frozenset.union(*l, *r)-set(range(6))
        counts[len(extra)] += 1
        if len(extra) <= 2:
            continue
        assert len(extra) == 3
        for bank, center, i, j in [(l, 3, 4, 5), (r, 0, 1, 2)]:
            outside = bank[0] & extra
            base = outside | {center}
            if len(outside) == 1:
                assert bank == (base, base | {i}, base | {j})
            else:
                assert len(outside) == 2
                assert bank == (base, outside | {i}, outside | {j})
    assert counts[3]
    # A new row introducing name 9 and permitting both predecessors.
    full = row_pool(10)
    for d, i, j in [({7, 8}, 1, 2), ({3, 6}, 4, 5)]:
        targets = [d | {i}, d | {j}]
        solutions = []
        for row in full:
            if 9 not in row:
                continue
            inputs = [[p for p in combinations(range(10), 2)
                       if quotient(row, set(p)) == quotient(t, set(p))] for t in targets]
            if all(inputs):
                assert inputs == [[(i, 9)], [(j, 9)]]
                solutions.append(row)
        assert solutions == [d | {9}]
    return counts


def longer_path():
    # a,b,c,d = 0,1,2,3; the middle edge is paired with 4,5.
    pool = row_pool(9)
    left = {b for a, b in transitions(pool, {2, 3})}
    right = {c for c, d in transitions(pool, {0, 1})}
    possibilities = [(b, c) for b, c in transitions(pool, {4, 5}) if b in left and c in right]
    assert possibilities and all((b | c) <= set(range(6)) for b, c in possibilities)


def one_group():
    # Every potential cycle, allowing all four names of a second group
    # to occur in the rows. Also check sources within this group.
    pool = row_pool(8)
    count = 0
    for (a, b), (c, d) in product(transitions(pool, {2, 3}), transitions(pool, {0, 1})):
        if len({a, b, c, d}) < 4 or not (gate(a, b) or gate(c, d)):
            continue
        if len((a | b | c | d)-set(range(4))) <= 1:
            continue
        count += 1
        for x, y in [(a, c), (b, d)]:
            for p in [{0, 2}, {1, 3}, *map(set, combinations(range(4, 8), 2))]:
                assert quotient(x, p) != quotient(y, p)
    return count


def probes(n):
    pairs = list(combinations(range(n), 2))
    bits = {p: 1 << i for i, p in enumerate(pairs)}
    all_edges = (1 << len(pairs))-1
    cliques = [sum(bits[e] for e in combinations(s, 2)) for s in combinations(range(n), 4)]
    valid = 0
    for omitted in range(all_edges+1):
        tested = all_edges ^ omitted
        actual = len({q & tested for q in cliques}) == len(cliques)
        neighborhoods = [0]*n
        for (a, b), bit in bits.items():
            if bit & omitted:
                neighborhoods[a] |= 1 << b
                neighborhoods[b] |= 1 << a
        predicted = (all((neighborhoods[a] & neighborhoods[b]).bit_count() <= 2 for a, b in pairs)
                     and sum((q & tested) == 0 for q in cliques) <= 1)
        assert actual == predicted
        valid += actual
    return valid


def two_batches(n):
    parts = [range(i, n, 3) for i in range(3)]
    first = [p for group in parts for p in combinations(group, 2)]
    for support in combinations(range(n), 4):
        a = next(x for x, y in first if x in support and y in support)
        recovered = {a}
        for x in range(n):
            if a != x and len({a, x} & set(support)) == 2:
                recovered.add(x)
        assert recovered == set(support)



if __name__ == "__main__":
    print("Six candidate names, successful fixed lists:", probes(6))
    two_batches(21)
    for blocks in range(4):
        shared(blocks)
    longer_path()
    print("Parallel paths by number of external entries:", dict(two_paths()))
    checked = one_group()
    assert checked
    print(f"Shared outputs: both fibers through 3 blocks, {checked} local tables for FC59.")
