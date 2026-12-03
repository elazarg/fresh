"""Cross-check exact tree-pair counts on small rooted simple graphs."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from math import factorial, prod


def trees(n, edges):
    for subset in combinations(edges, n - 1):
        parent = {0: -1}
        queue = [0]
        for u in queue:
            for a, b in subset:
                v = b if u == a else a if u == b else -1
                if v >= 0 and v not in parent:
                    parent[v] = u
                    queue.append(v)
        if len(parent) == n:
            yield tuple(parent[i] for i in range(1, n))


def arcs_of(edges):
    return tuple(arc for u, v in edges for arc in ((u, v), (v, u)))


def enumerate_tours(n, edges):
    arcs = arcs_of(edges)
    outgoing = defaultdict(list)
    for i, (u, v) in enumerate(arcs):
        outgoing[u].append((i, v))
    result = Counter()
    full = (1 << len(arcs)) - 1

    def walk(u, used, route):
        if used == full:
            assert u == 0
            first, last = {}, {}
            for a, b in zip(route, route[1:]):
                first.setdefault(b, a)
                last[a] = b
            result[tuple(first[v] for v in range(1, n)),
                   tuple(last[v] for v in range(1, n))] += 1
            return
        for i, v in outgoing[u]:
            if not used & (1 << i):
                walk(v, used | (1 << i), route + (v,))

    walk(0, 0, (0,))
    return result


def precedence(edges, first, last):
    arcs = arcs_of(edges)
    index = {arc: i for i, arc in enumerate(arcs)}
    prerequisites = [0] * len(arcs)

    def before(a, b):
        prerequisites[index[b]] |= 1 << index[a]

    for v, (p, q) in enumerate(zip(first, last), 1):
        entry, exit = (p, v), (v, q)
        for a in arcs:
            if a[1] == v:
                if a != entry:
                    before(entry, a)
                before(a, exit)
            if a[0] == v:
                before(entry, a)
                if a != exit:
                    before(a, exit)
    return arcs, prerequisites


def acyclic(prerequisites):
    used = 0
    for _ in prerequisites:
        for i, required in enumerate(prerequisites):
            bit = 1 << i
            if not used & bit and required & used == required:
                used |= bit
                break
        else:
            return False
    return True


def count_pair(edges, first, last):
    arcs, prerequisites = precedence(edges, first, last)
    outgoing = defaultdict(list)
    for i, (u, v) in enumerate(arcs):
        outgoing[u].append((1 << i, v, prerequisites[i]))
    full = (1 << len(arcs)) - 1

    @cache
    def count(used, u):
        if used == full:
            return int(u == 0)
        return sum(count(used | bit, v) for bit, v, required in outgoing[u]
                   if not used & bit and required & used == required)

    return count(0, 0)


def underlying(parents):
    return {tuple(sorted((v, p))) for v, p in enumerate(parents, 1)}


def check(n, edges):
    spanning = list(trees(n, edges))
    counts = enumerate_tours(n, edges)
    margin = 1 if n == 1 else factorial(sum(0 in e for e in edges)) * prod(
        factorial(sum(v in e for e in edges) - 1) for v in range(1, n))
    assert sum(counts.values()) == len(spanning) * margin
    polynomial = Counter()
    acyclic_zeros = []
    for first in spanning:
        assert sum(counts[first, last] for last in spanning) == margin
        for last in spanning:
            count = counts[first, last]
            assert count == counts[last, first] == count_pair(edges, first, last)
            if count:
                polynomial[len(underlying(first) & underlying(last))] += count
            elif acyclic(precedence(edges, first, last)[1]):
                acyclic_zeros.append((first, last))
    return counts, dict(sorted(polynomial.items())), acyclic_zeros


def main():
    for n in range(3, 7):
        cycle = tuple((u, (u + 1) % n) for u in range(n))
        counts, polynomial, zeros = check(n, cycle)
        deletion_order = {
            frozenset(tuple(sorted(edge)) for j, edge in enumerate(cycle) if i != j): i
            for i in range(n)
        }
        spanning = list(trees(n, cycle))
        for first in spanning:
            for last in spanning:
                i = deletion_order[frozenset(underlying(first))]
                j = deletion_order[frozenset(underlying(last))]
                expected = abs(i - j) == 1 or i == j and i in (0, n - 1)
                assert counts[first, last] == expected
        print(f"C{n}: {polynomial}; acyclic zeros: {len(zeros)}")
        if n == 3:
            for first, last in counts:
                print(first, last, counts[first, last])
    complete = tuple(combinations(range(4), 2))
    counts, polynomial, zeros = check(4, complete)
    assert polynomial == {0: 72, 1: 396, 2: 252, 3: 48}
    assert len(counts) == 150 and len(zeros) == 16
    print(f"K4: {polynomial}; support: {len(counts)}; acyclic zeros: {len(zeros)}")
    print("K4 acyclic zero example:", next(iter(zeros), None))
    for n in range(1, 5):
        possible = list(combinations(range(n), 2))
        for m in range(n - 1, len(possible) + 1):
            for edges in combinations(possible, m):
                if list(trees(n, edges)):
                    check(n, edges)
    print("All connected labeled simple graphs on at most four vertices checked.")

    triangle = ((0, 1), (0, 2), (1, 2))
    for u in (0, 1):
        # A singleton far side. Test insertion at the root and at a nonroot.
        smaller = enumerate_tours(3, triangle)
        larger = enumerate_tours(4, triangle + ((u, 3),))
        expected = Counter({(f + (u,), l + (u,)): (2 + (u == 0)) * count
                            for (f, l), count in smaller.items()})
        assert larger == expected
    far_triangle = ((1, 2), (1, 3), (2, 3))
    # A singleton root side. The bridge excursion has exactly one slot.
    assert enumerate_tours(4, ((0, 1),) + far_triangle) == Counter({
        ((0,) + tuple(v + 1 for v in f), (0,) + tuple(v + 1 for v in l)): count
        for (f, l), count in enumerate_tours(3, triangle).items()
    })
    print("Bridge insertion checks passed.")


if __name__ == "__main__":
    main()
