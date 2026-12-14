"""FC71. Enumerate group graphs, spare locations and the central reverse steps."""
from itertools import combinations, product

import networkx as nx

from check_bounded_obstructions import both_spares, predecessors


def check_path():
    total = 0
    extra = 8
    # Each internal block has two edges. Name slot zero is their intersection.
    # A spare aimed at a block can occupy any of its three slots.
    for count in range(7):
        for choice in combinations(range(1, 7), count):
            if any(b-a < 3 for a, b in combinations(choice, 2)):
                continue
            targets = {i: {j for j in (i-3, i+3) if 0 <= j <= 7} for i in choice}
            if any(len(t) != 1 for t in targets.values()):
                continue
            total += 1

            def rows(i):
                left = {(i-1, 0), (i-1, 1)}
                right = {(i+1, 0), (i+1, 2)}
                if i in (0, 7):
                    # End groups must have an outside entry. A second outside
                    # entry can be represented by any unused extra slot.
                    hit = left if i else right
                    for x in hit:
                        row = frozenset((x, (extra, 0)))
                        yield row
                        for v in product(range(9), range(3)):
                            yield row | {v}
                elif i in targets:
                    block, = targets[i]
                    for u, v, j in product(left, right, range(3)):
                        yield frozenset((u, v, (block, j)))
                else:
                    for u, v in product(left, right):
                        row = frozenset((u, v))
                        yield row
                        for z in left | right:
                            yield row | {z}

            possibilities = [set(rows(i)) for i in range(8)]
            for i in (3, 4):
                if i in targets:
                    continue
                level = {(i-1, i+1)}
                for _ in range(4):
                    earlier = set()
                    for u, v in level:
                        for a, b in product(possibilities[u], possibilities[v]):
                            for x, y in predecessors(a, b):
                                earlier.add(tuple(sorted((x[0], y[0]))))
                    assert all(extra not in pair and pair[0] != pair[1] for pair in earlier)
                    level = earlier
                assert not level
    assert total
    print(total, "surviving type assignments on the path. No central route continues")


def seven_edges():
    # Connected simple graphs with 7 edges have at most 8 vertices.
    # At 8 vertices they are trees, otherwise use the graph atlas.
    graphs = [g for g in nx.graph_atlas_g() if g.size() == 7 and nx.is_connected(g)]
    graphs.extend(nx.nonisomorphic_trees(8))
    subcubic = 0
    remaining = 0
    for g in graphs:
        if max(dict(g.degree()).values()) > 3:
            continue
        subcubic += 1
        branching = {i for i, d in g.degree() if d == 3}
        leaves = {i for i, d in g.degree() if d == 1}
        internal = set(g) - leaves
        twos = sorted(internal - branching)
        for bits in range(1 << len(twos)):
            spare = {i for j, i in enumerate(twos) if bits >> j & 1}
            bnodes = branching | spare
            if any(nx.shortest_path_length(g, i, j) < 3
                   for i, j in combinations(bnodes, 2)):
                continue
            free = 2*len(leaves)
            allowed = True
            for p in bnodes:
                needed = set()
                for q in set(g[p]) & internal:
                    r, = set(g[q]) - {p}
                    if r not in leaves:
                        other, = set(g[r]) - {q}
                        if other not in g[p]:
                            needed.add(other)
                if len(needed) > int(p in spare) or p in needed:
                    allowed = False
                if p in spare and not needed:
                    free += 1
            if allowed and free >= 3:
                assert nx.is_isomorphic(g, nx.path_graph(8))
                remaining += 1
    assert remaining
    print(len(graphs), "connected seven-edge graphs,", subcubic,
          "subcubic. Only the path reaches the reverse test")


if __name__ == "__main__":
    both_spares()
    seven_edges()
    check_path()
