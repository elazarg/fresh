"""Construct counterexamples with k-chromatic factors for k = 5, 6.

The lower bounds on chi(W(s,k)) come from the theorem cited in NOTES.md.
The check of chi(H) = k and the product coloring are computational.
"""
from functools import cache, reduce
from itertools import permutations, product
from operator import or_

import z3


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def wide_graph(s, k):
    vertices = [x for x in product(range(s+1), repeat=k)
                if x.count(0) == 1 and 1 in x]
    index = {x: i for i, x in enumerate(vertices)}
    steps = [[b for b in range(s+1) if abs(a-b) == 1 or a == b == s]
             for a in range(s+1)]
    graph = [sum(1 << index[y] for y in product(*(steps[a] for a in x))
                 if y in index) for x in vertices]
    classes = [sum(1 << j for j, x in enumerate(vertices) if x[i] == 0)
               for i in range(k)]
    return graph, classes


def check_simple(graph):
    for i, row in enumerate(graph):
        assert not row >> i & 1
        for j in bits(row):
            assert graph[j] >> i & 1


def candidate_maps(graph, classes, s, q):
    """Represent each map as q masks of color classes."""
    @cache
    def neighbors(mask):
        result = 0
        for i in bits(mask):
            result |= graph[i]
        return result

    all_vertices = (1 << len(graph)) - 1
    layers = [classes]
    for _ in range(s-1):
        layers.append(list(map(neighbors, layers[-1])))
    for layer in layers:
        assert all(not x & neighbors(x) for x in layer)

    maps = {}

    def add(*entries):
        # Earlier entries have priority on overlapping sets.
        uncovered = all_vertices
        f = [0]*q
        for color, region in entries:
            f[color] |= uncovered & region
            uncovered &= ~region
        assert not uncovered
        maps[tuple(f)] = None

    for i in range(q):
        add((i, all_vertices))

    if q == 4:
        seven_step_maps(add, classes, layers, all_vertices)
    else:
        five_step_maps(add, classes, layers, all_vertices)

    # Cross-inequality in the exponential graph. Each map is a partition.
    functions = list(maps)
    adj = [0]*len(functions)
    for i, f in enumerate(functions):
        nf = tuple(map(neighbors, f))
        assert any(x & y for x, y in zip(nf, f))
        for j, g in enumerate(functions[:i]):
            if all(not x & y for x, y in zip(nf, g)):
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return functions, adj


def seven_step_maps(add, classes, layers, all_vertices):
    groups = [classes[0] | classes[1], classes[2] | classes[3], classes[4]]
    for labels in ('120', '123', '310', '312', '320'):
        add(*zip(map(int, labels), groups))

    for i, j in ((0, 1), (2, 3), (4, 4)):
        for a, b in permutations(range(4), 2):
            for layer in layers[1:3]:
                add((a, layer[i] | layer[j]), (b, all_vertices))
        if i != j:
            for a, b, c in permutations(range(4), 3):
                for layer in layers[2:]:
                    add((a, layer[i]), (b, layer[j]), (c, all_vertices))
    for x in layers[3]:
        for a, b in permutations(range(4), 2):
            add((a, x), (b, all_vertices))


def five_step_maps(add, classes, layers, all_vertices):
    pairs = [(0, 1), (2, 3), (4, 5)]
    groups = [classes[i] | classes[j] for i, j in pairs]
    for labels in permutations(range(5), 3):
        add(*zip(labels, groups))
    for i, j in pairs:
        for a, b, c in permutations(range(5), 3):
            add((a, layers[1][i]), (b, layers[1][j]), (c, all_vertices))
    for x in layers[2]:
        for a, b in permutations(range(5), 2):
            add((a, x), (b, all_vertices))


def color_solver(adj, q):
    """For each induced subgraph containing the constants, fix their colors."""
    constants = (1 << q) - 1
    assert all((adj[i] & constants) == (constants ^ (1 << i)) for i in range(q))
    solver = z3.Solver()
    # A vertex cannot use the color of a neighboring constant.
    color = [{c: z3.Bool(f'v{i}c{c}') for c in range(q) if not (row >> c) & 1}
             for i, row in enumerate(adj)]
    used = [z3.Bool(f'used{i}') for i in range(len(adj))]
    for i, row in enumerate(adj):
        solver.add(z3.Implies(used[i], z3.Or(*color[i].values())))
        if i < q:
            solver.add(color[i][i])
        for j in bits(row & ((1 << i) - 1)):
            for c in color[i].keys() & color[j].keys():
                solver.add(z3.Or(z3.Not(color[i][c]), z3.Not(color[j][c])))

    def coloring(mask, *, witness=False):
        assert mask & constants == constants
        verdict = solver.check(*(used[i] for i in bits(mask)))
        assert verdict in (z3.sat, z3.unsat)
        if not witness:
            return verdict == z3.sat
        assert verdict == z3.sat
        model = solver.model()
        # Choosing any true color works. Adjacency forbids sharing it.
        return {i: next(c for c, var in color[i].items() if z3.is_true(model[var]))
                for i in bits(mask)}

    return coloring


def can_extend(adj, left, allowed):
    """Independent exhaustive search. allowed[c] is the set still eligible for c."""
    while left:
        any_color = one_color = 0
        for eligible in allowed:
            one_color = (one_color & ~eligible) | (eligible & ~any_color)
            any_color |= eligible
        if left & ~any_color:
            return False
        forced = left & one_color
        if not forced:
            break
        v = next(bits(forced))
        left ^= 1 << v
        allowed = [a & ~adj[v] if (a >> v) & 1 else a for a in allowed]
    if not left:
        return True

    # Give priority to initial assignments in the seven-step example.
    v = min(bits(left), key=lambda i: (i >= 9, -(left & adj[i]).bit_count()))
    for c, eligible in enumerate(allowed):
        if eligible >> v & 1:
            updated = allowed.copy()
            updated[c] &= ~adj[v]
            if can_extend(adj, left ^ (1 << v), updated):
                return True
    return False


def example(k=5):
    """Return adjacency masks for G and H, and the color classes of each h."""
    s = {5: 4, 6: 3}[k]
    q = k - 1
    constants = (1 << q) - 1
    graph, classes = wide_graph(s, k)
    check_simple(graph)
    functions, adj = candidate_maps(graph, classes, s, q)
    check_simple(adj)
    coloring = color_solver(adj, q)
    active = (1 << len(adj)) - 1
    assert not coloring(active)
    # Retain the constants. Delete the other vertices when possible.
    for i in reversed(range(q, len(adj))):
        if not coloring(active ^ (1 << i)):
            active ^= 1 << i
    assert not coloring(active)
    if k == 5:
        assert not can_extend(adj, active & ~constants, [active & ~adj[i] for i in range(q)])
    i = next(bits(active & ~constants))
    colors = coloring(active ^ (1 << i), witness=True)
    colors[i] = q
    for u in bits(active):
        assert 0 <= colors[u] < k
        assert all(colors[u] != colors[v] for v in bits(adj[u] & active))

    # Direct check of evaluation coloring, batching H neighbors into bit sets.
    # rows[x][a] contains the H vertices h with h(x) = a.
    rows = [[0]*q for _ in graph]
    for h in bits(active):
        for a, region in enumerate(functions[h]):
            for x in bits(region):
                rows[x][a] |= 1 << h
    for x, row in enumerate(rows):
        assert sum(m.bit_count() for m in row) == active.bit_count()
        assert reduce(or_, row) == active
        for a, m in enumerate(row):
            forbidden = 0
            for h in bits(m):
                forbidden |= adj[h]
            assert all(not forbidden & rows[y][a] for y in bits(graph[x]))
    edges_g = sum(m.bit_count() for m in graph)//2
    edges_h = sum((adj[h] & active).bit_count() for h in bits(active))//2
    expected = {5: (875, 3430, 104, 657), 6: (1266, 9375, 182, 1744)}
    assert (len(graph), edges_g, active.bit_count(), edges_h) == expected[k]
    print(f'W({s},{k}) has {len(graph)} vertices and {edges_g} edges. '
          f'The zero coordinate separates every {2*s-1}-step walk.')
    print(f'H has {active.bit_count()} vertices and {edges_h} edges. '
          f'{q} colors impossible, {k} verified.')
    print(f'Evaluation verified on all {2*edges_g*edges_h} product edges.')
    vertices = list(bits(active))
    index = {h: i for i, h in enumerate(vertices)}
    partner = [sum(1 << index[j] for j in bits(adj[h] & active)) for h in vertices]
    return graph, partner, [functions[h] for h in vertices]


if __name__ == '__main__':
    from classify import Shores, solve_orders

    for k in (5, 6):
        graph, partner, maps = example(k)
        # Only a subfamily is needed for a negative order certificate.
        shores = Shores(graph)
        covers = [shores.minimize(f) for f in maps]
        assert all(shores.live(a) and shores.minimize(a) == a for a in covers)
        test = solve_orders(shores, k-1, covers)
        assert not test.passed and len(test.covers) == len(partner)
        print(f'Order obstruction confirmed on {len(test.covers)} minimal covers.')
