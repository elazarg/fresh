"""Check the staircase directly and the small exceptions to the subcubic theorem."""

from collections import Counter
from itertools import combinations, product

import networkx as nx
import sympy as sp
import z3


def strip(layers):
    sizes = [4] + [2] * (layers - 2) + [4]
    blocks = [[(i, j) for j in range(n)] for i, n in enumerate(sizes)]
    graph = nx.Graph()
    for cap, first_pair in ((blocks[0], blocks[1]), (blocks[-1], blocks[-2])):
        graph.add_edges_from(combinations(cap, 2))
        graph.add_edges_from((v, first_pair[j // 2]) for j, v in enumerate(cap))
    for left, right in zip(blocks[1:-2], blocks[2:-1]):
        graph.add_edges_from(product(left, right))
    return graph


def check_strip(layers):
    graph = strip(layers)
    assert len(graph) == 2 * layers + 4 and set(dict(graph.degree).values()) == {4}
    z = {(i, j): z3.Int(f"x_{i}_{j}") for i, j in graph}
    constraints = [z[0, 0] == 0]
    for v in graph:
        residual = sum(z[v] - z[u] for u in graph[v])
        constraints += [residual >= -1, residual <= 1]
    solver = z3.Solver()
    solver.add(*constraints)
    for slope in (-1, 0, 1):
        ramp = {v: v[0] * slope for v in graph}
        assert all(abs(sum(ramp[v] - ramp[u] for u in graph[v])) <= 1 for v in graph)
        solver.add(z3.Or([z[v] != value for v, value in ramp.items()]))
    assert solver.check() == z3.unsat
    print(f"{layers} layers, {len(graph)} vertices, exactly 3 normalized fields")


def check_small_graphs():
    counts = Counter()
    for graph in nx.graph_atlas_g():
        n = len(graph)
        if n < 2 or max(dict(graph.degree).values()) > 3 or not nx.is_connected(graph):
            continue
        counts["connected"] += 1
        for bits in product((0, 1), repeat=n - 1):
            if any(bits):
                cut = (0,) + bits
                if all(sum(cut[u] != cut[v] for u in graph[v]) <= 1 for v in graph):
                    break
        else:
            counts["no matching cut"] += 1
            # Pin the last height to zero. Test every possible imbalance vector.
            reduced = sp.Matrix(n - 1, n - 1, lambda i, j:
                                graph.degree[i] if i == j else -int(graph.has_edge(i, j)))
            det = int(reduced.det())
            rows = [list(map(int, row)) for row in reduced.adjugate().tolist()]
            for imbalance in product((-1, 0, 1), repeat=n - 1):
                if any(imbalance) and abs(sum(imbalance)) <= 1:
                    assert any(sum(x * y for x, y in zip(row, imbalance)) % det
                               for row in rows)
    assert counts == {"connected": 112, "no matching cut": 8}
    print("112 subcubic connected atlas graphs, all 8 without a matching cut are rigid")


if __name__ == "__main__":
    check_small_graphs()
    for m in (4, 5, 8):
        check_strip(m)
