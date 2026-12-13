"""Finite checks for the second MSC survey. Run from any directory."""
from collections import defaultdict
from functools import cache
from itertools import combinations, product
from math import comb

import networkx as nx
from flint import fmpq, fmpq_poly, fmpz_mat


def partitions(vertices):
    """All set partitions, adding the last vertex to one block or its own."""
    if not vertices:
        yield ()
        return
    v = vertices[-1]
    for parts in partitions(vertices[:-1]):
        yield parts + ((v,),)
        for i, block in enumerate(parts):
            yield parts[:i] + (block + (v,),) + parts[i + 1:]


def matchings(vertices):
    if len(vertices) < 2:
        yield ()
        return
    if len(vertices) % 2:
        yield from matchings(vertices[1:])
    for i in range(1, len(vertices)):
        for rest in matchings(vertices[1:i] + vertices[i + 1:]):
            yield ((vertices[0], vertices[i]),) + rest


@cache
def region_data(n):
    vertices = tuple(range(n))
    pairs = list(matchings(vertices))
    result = []
    for parts in sorted(partitions(vertices), key=len):
        label = {v: i for i, block in enumerate(parts) for v in block}
        separated = {j for j, m in enumerate(pairs)
                     if all(label[u] != label[v] for u, v in m)}
        rows = []
        for d in range(1, n // 2 + 1):
            fibers = defaultdict(list)
            for i, subset in enumerate(combinations(vertices, d)):
                fibers[tuple(sorted(label[v] for v in subset))].append(i)
            rows.append([[int(i in fiber) for i in range(comb(n, d))]
                         for fiber in fibers.values()])
        result.append((parts, separated, rows))
    return set(range(len(pairs))), result


def thresholds(graph):
    n = len(graph)
    pairs, data = region_data(n)
    todo = pairs.copy()
    equations = [[] for _ in range(n // 2)]
    connected = {}
    for r in range(1, n + 1):
        for parts, separated, rows in data:
            if len(parts) != r:
                continue
            for block in parts:
                if block not in connected:
                    connected[block] = len(block) == 1 or nx.is_connected(graph.subgraph(block))
            if all(connected[b] for b in parts):
                todo.difference_update(separated)
                for eqs, new in zip(equations, rows):
                    eqs.extend(new)
        if not todo:
            bound = r
            break
    ranks = [fmpz_mat(eqs).rank() for eqs in equations]
    return bound, [comb(n, d) - rank for d, rank in enumerate(ranks, 1)]


def check_regions():
    counts = defaultdict(int)
    for graph in nx.graph_atlas_g():
        if 1 <= len(graph) <= 6 and nx.is_connected(graph):
            bound, nullities = thresholds(graph)
            assert not any(nullities)
            if nx.is_tree(graph):
                assert bound == len(graph) // 2 + 1
            counts[len(graph)] += 1
    assert dict(counts) == dict(enumerate([1, 1, 2, 6, 21, 112], 1))
    graph = nx.cycle_graph([0, 1, 2, 3, 5, 4, 6])
    graph.add_edges_from([(0, 3), (1, 4)])
    assert thresholds(graph) == (2, [0, 0, 1])
    pairs = [((0, 3), (2, 5), (4, 6)), ((1, 4), (2, 3), (5, 6))]
    observed = set()
    values = set()
    for p in product(range(2), repeat=7):
        a, b = [(p[i] - p[j]) * (p[k] - p[l]) * (p[u] - p[v])
                for (i, j), (k, l), (u, v) in pairs]
        values.add(a - b)
        if a or b:
            blocks = [{i for i in graph if p[i] == bit} for bit in range(2)]
            if all(nx.is_connected(graph.subgraph(block)) for block in blocks):
                assert a == b
                observed.add(tuple(sorted(next(block for block in blocks if 0 in block))))
    assert values == {-1, 0, 1} and observed == {(0, 1, 2, 6)}
    print("RG: 143 connected graphs through order 6, first failure at 7, cubic nullity 1")


def split_monic(poly, d):
    """Recover a possible monic degree-d right factor by coefficient comparison."""
    x = fmpq_poly([0, 1])
    h = poly.degree() // d
    inner = x**d
    for k in range(1, d):
        inner += x**(d-k) * ((poly - inner**h)[poly.degree()-k] / h)
    remainder = poly
    for i in reversed(range(h + 1)):
        remainder -= inner**i * remainder[i*d]
    return not remainder


def history_lengths(stages):
    """Check indecomposability and recover the atomic paths of a power-of-two chain."""
    m = len(stages)
    legal = set()
    for i, stage in enumerate(stages):
        d = stage.degree()
        assert d in (2, 4, 8) and stage[0] == 0 and stage(1) == 1
        for power in range(1, d.bit_length()-1):
            assert not split_monic(stage / stage[d], 2**power)
        p = fmpq_poly([0, 1])
        for j in range(i+1, m+1):
            p = p(stages[j-1])
            coeffs = p.coeffs()[1:]
            if min(coeffs) >= 0:
                assert min(coeffs) > 0
                legal.add((i, j))

    paths = [[] for _ in range(m+1)]
    paths[0].append(0)
    for j in range(1, m+1):
        for i in range(j):
            if (i, j) in legal and not any(
                (i, k) in legal and (k, j) in legal for k in range(i+1, j)
            ):
                paths[j].extend(length+1 for length in paths[i])
    return sorted(paths[m]), legal


def check_histories():
    for heights, expected in [([0, 3, 1, 2, 4], [2, 3]),
                              ([0, 3, 4, 1, 2, 5], [3, 3]),
                              ([0, 3, 2, 1, 4], [2, 2, 2])]:
        a = fmpq(1, 3)
        stages = []
        for i in range(1, len(heights)):
            q = a**(i+1) * (heights[i] - heights[i-1]) / 100
            stages.append(fmpq_poly([0, a, q, a-q, a]))
        lengths, legal = history_lengths(stages)
        assert lengths == expected
        assert legal == {(i, j) for i, j in combinations(range(len(heights)), 2)
                         if heights[i] < heights[j]}

    # Smaller explicit witness for the three distinct lengths.
    a = fmpq_poly([0, 1, 1]) / 2
    b = fmpq_poly([0, 1000, 1000, -1, 1000, 1000, 1000, 1000, 1000]) / 6999
    u = fmpq_poly([0, 1, 99]) / 100
    v = fmpq_poly([0, 10000, 10000, -1, 10000, 10000, 10000, 10000, 1000000]) / 1059999
    c = fmpq_poly([0, 1, 9999]) / 10000
    assert history_lengths([a, b, u, v, c, c, a])[0] == [2, 3, 5]
    print("BR: exact history multisets {2,3}, {3,3}, {2,2,2} and {2,3,5}")



def check_generations():
    x = fmpq_poly([0, 1])
    a = (x + x**2) / 2

    def full(poly):
        return (poly[0] == 0 and poly(1) == 1
                and all(poly[i] > 0 for i in range(1, poly.degree() + 1)))

    for n in (1, 2, 3):
        m = 2**n
        eps = fmpq(1, 2**(8*m))
        tau = eps**2
        v = fmpq_poly([0, 1, 1, -eps, 1, 1, 1, 1, 1])
        assert not any(split_monic(v, d) for d in (2, 4))
        b = v / (7 - eps)
        c = tau*x + (1 - tau)*x**2
        h = x
        assert full(a(b))
        for i in range(n + 1):
            assert b(h)[3 * 2**i] < 0
            if i < n:
                h = c(h)
        tail = b(h(a))
        p = a(tail)
        assert full(tail) and full(p) and p.degree() == 32*m
        assert p == a(b)(h)(a)
    print("BR: exact signs, normalization, forbidden splits and both histories for n=1,2,3")


def check_binary_extras():
    from itertools import combinations_with_replacement

    def identifiable(base, extras):
        weights = base + extras
        fibers = defaultdict(list)
        for bits in product(range(2), repeat=len(weights)):
            if any(bits):
                fibers[sum(a*b for a, b in zip(bits, weights))].append(bits)
        return all(len(rows) == 1 or fmpz_mat(rows).rank() == len(rows) for rows in fibers.values())

    count = 0
    for k in range(1, 6):
        base = tuple(1 << i for i in range(k))
        for size in range(4):
            for extras in combinations_with_replacement(range(1, base[-1]+1), size):
                expected = size <= 1 or (size == 2 and len({a & -a for a in extras}) == 1)
                assert identifiable(base, extras) == expected
                count += 1
    print(f"CT3: {count} binary schedules with up to three extra weights")



def check_coalitions():
    weights = (10001, 10010, 9989, 10100, 11000, 8900, 9899, 8990, 11111)

    def weight(x):
        return sum(a*b for a, b in zip(weights, x))

    assert all(sum(weights[3*i:3*i+3]) == sum(weights[i::3]) == 30000
               for i in range(3))
    supports = {frozenset(i for i, v in enumerate(x) if v)
                for x in product((-1, 0, 1), repeat=9) if any(x) and weight(x) == 0}
    assert sorted(map(len, supports)) == [4]*9 + [6]*6
    assert all(a & b for a, b in combinations(supports, 2))
    fibers = defaultdict(list)
    for x in product((0, 1), repeat=9):
        if any(x):
            fibers[weight(x)].append(x)
    deficient = {}
    for s, vectors in fibers.items():
        rank = fmpz_mat(vectors).rank()
        if rank < len(vectors):
            deficient[s] = len(vectors), rank
    assert deficient == {30000: (6, 5), 60000: (6, 5)}
    print("CT: 15 intersecting collision supports, two deficient sums of nullity 1")


@cache
def energy(t, k):
    if t == 0:
        return 0
    m = 1 << (t.bit_length()-1)
    r = t - m
    return energy(r, k) + sum(comb(k, j) * m**(k-j-1) * r**j for j in range(0, k, 2))


def rejection_count(n, t, k):
    count = 0 if k % 2 else energy(t, k)
    bias = (n-2*t)**k - (-2*t)**k + n*(-2)**k * count
    numerator = n**k - bias
    assert numerator % (2*n) == 0
    return numerator // (2*n)


def check_barriers():
    # A bit mask of the test's inputs keeps only their odd multiplicities.
    n = 8
    for k in range(3, 7):
        tests = defaultdict(int)
        for inputs in product(range(n), repeat=k-1):
            last = mask = 0
            for x in inputs:
                last ^= x
                mask ^= 1 << x
            tests[mask ^ (1 << last)] += 1

        def actual(word):
            return sum(freq for mask, freq in tests.items() if (mask & word).bit_count() % 2)

        for t in range(n//2+1):
            best = min(actual(word) for word in range(1 << n) if word.bit_count() == t)
            assert actual(((1 << t)-1) << (n//2)) == best == rejection_count(n, t, k)
    for d, first in [(4, 3), (6, 13), (8, 53), (12, 845), (16, 13515)]:
        n = 2**d
        profile = [rejection_count(n, t, 4) for t in range(n//2+1)]
        assert profile.index(max(profile)) == first
        print(f"XB: k=4, d={d}, first maximum at {first}, barrier {max(profile)/n**3:.10f}")
    assert 39662*n**3 < 100000*max(profile)
    assert 100000*(max(profile)+4*n**2) < 39670*n**3


if __name__ == "__main__":
    check_generations()
    check_histories()
    check_regions()
    check_barriers()
    check_coalitions()
    check_binary_extras()
