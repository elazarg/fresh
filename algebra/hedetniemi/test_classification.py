"""Small independent checks for the neighborhood-cover characterization."""
from itertools import product

import networkx as nx

from classify import (Shores, adjacency_masks, below, classify, order_test,
                      strict_inclusions)


def brute_minima(shores, q):
    """Reference calculation via all actual labelings, only for tiny graphs."""
    profiles = set()
    for word in product(range(q), repeat=len(shores.rows)):
        parts = [0]*q
        for i, c in enumerate(word):
            parts[c] |= 1 << i
        a = tuple(map(shores.close, parts))
        if shores.live(a):
            profiles.add(a)
    # Every cover contains the closure of some labeling. Compare without
    # calling either the private-part rule or the closed-set enumerator.
    return {a for a in profiles if not any(b != a and below(b, a) for b in profiles)}


def check_small():
    seen = 0
    for graph in nx.graph_atlas_g():
        if not 1 <= len(graph) <= 5:
            continue
        rows = adjacency_masks(graph)
        shores = Shores(rows)
        assert shores.all_shores() == {shores.close(i) for i in range(1 << len(rows))}
        for q in (1, 2, 3):
            seen += 1
            expected = brute_minima(shores, q)
            test = order_test(rows, q)
            assert set(test.covers) == expected
            assert set(shores.by_intersections(q)) == expected
            assert all(shores.minimize(a) == a for a in expected)
            assert set(strict_inclusions(test.elements, q)) == {
                (i, j) for i, a in enumerate(test.elements)
                for j, b in enumerate(test.elements) if i != j and below(a, b)
            }
            # At these thresholds persistence is equivalent to chi > q.
            colorable = any(all(word[x] != word[y] for x, y in graph.edges)
                            for word in product(range(q), repeat=len(rows)))
            assert test.passed != colorable
    print(f'Checked covers and order decisions on {seen} graph/threshold pairs.')


def check_examples():
    for graph, count in (
        (nx.complete_graph(5), 4),
        (nx.complement(nx.cycle_graph(9)), 76),
        (nx.line_graph(nx.complete_graph(5)), 244),
        (nx.complement(nx.line_graph(nx.complete_graph(7))), 2524),
        (nx.mycielskian(nx.complete_graph(4)), 16),
        (nx.complete_multipartite_graph(5, 5, 5, 5, 5), 4),
    ):
        rows = adjacency_masks(graph)
        test = order_test(rows, 4)
        assert len(test.covers) == count and test.passed
        print(f'n={len(graph)}. {count} minimal live covers, {len(test.elements)} order elements.')
    assert classify(nx.empty_graph(0)) == (0, True)
    assert classify(nx.empty_graph(4)) == (1, True)
    assert classify(nx.complete_graph(5)) == (5, True)
    assert classify(nx.complement(nx.cycle_graph(9))) == (5, True)
    padded = nx.disjoint_union(nx.complete_graph(5), nx.path_graph(6))
    padded.add_edge(0, 6)
    assert classify(padded) == (5, True)


def check_deletions():
    """Check the deletion theorem's chromatic condition by direct set cover."""
    tested = retained = 0
    for missing in nx.graph_atlas_g():
        m = len(missing)
        if not 5 <= m <= 7:
            continue
        tested += 1
        allowed = (max(dict(missing.degree()).values()) <= 2 and
                   all(len(cycle) >= 5 for cycle in nx.cycle_basis(missing)))
        retained += int(allowed)
        edges = list(nx.complement(missing).edges)
        # A color is a pairwise-intersecting set of pairs. Enumerate maximal
        # ones as cliques so the test does not assume the star/triangle proof.
        touch = nx.Graph()
        touch.add_nodes_from(range(len(edges)))
        for i, (a, b) in enumerate(edges):
            for j, pair in enumerate(edges[:i]):
                if a in pair or b in pair:
                    touch.add_edge(i, j)
        classes = [sum(1 << x for x in clique) for clique in nx.find_cliques(touch)]

        def cover(left, budget):
            if not left:
                return True
            if not budget:
                return False
            first = left & -left
            return any(cover(left & ~part, budget-1) for part in classes if first & part)

        assert cover((1 << len(edges)) - 1, m-3) != allowed
    print(f'Checked {tested} deletion graphs, of which {retained} retain chromatic number.')


if __name__ == '__main__':
    check_small()
    check_examples()
    check_deletions()
