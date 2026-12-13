"""Finite independent checks for the two-vertex layers and the degree-three argument."""
from itertools import combinations, product
from math import comb

import networkx as nx

from check import partitions


def layered_graph(length):
    graph = nx.Graph()
    for j in range(2, 2*length, 2):
        graph.add_edges_from(product((j-2, j-1), (j, j+1)))
    return graph


def determinant(bits):
    (x, y, z) = [(bits[j]+bits[j+1], bits[j]*bits[j+1]) for j in range(0, 6, 2)]
    return (y[0]-x[0])*(z[1]-x[1]) - (z[0]-x[0])*(y[1]-x[1])


def insert(basis, vector):
    # Binary independence implies independence over the rationals.
    while vector:
        pivot = vector.bit_length()
        if pivot not in basis:
            basis[pivot] = vector
            break
        vector ^= basis[pivot]


def check_ranks(length, predicted):
    graph = layered_graph(length)
    n = len(graph)
    assert nx.is_planar(graph) and max(dict(graph.degree).values()) <= 4
    connected = {block for size in range(1, n+1) for block in combinations(range(n), size)
                 if nx.is_connected(graph.subgraph(block))}
    subsets = [list(combinations(range(n), d)) for d in range(1, length+1)]
    bases = [{} for _ in subsets]
    tested = 0
    for parts in partitions(tuple(range(n))):
        if len(parts) > predicted or not all(block in connected for block in parts):
            continue
        tested += 1
        labels = {v: i for i, block in enumerate(parts) for v in block}
        if len(parts) < predicted:
            # A nonzero determinant requires no block common to its three rows.
            active = [{labels[i], labels[i+1]} for i in range(0, n, 2)]
            assert (any(len(s) == 1 for s in active[::4]) or
                    any(set.intersection(*active[i:i+3]) for i in range(1, length-2, 4)))
        for columns, basis in zip(subsets, bases):
            if len(basis) == len(columns):
                continue
            rows = {}
            for j, subset in enumerate(columns):
                key = tuple(sorted(labels[i] for i in subset))
                rows[key] = rows.get(key, 0) | (1 << j)
            for row in rows.values():
                insert(basis, row)
    assert all(len(basis) == comb(n, i) for i, basis in enumerate(bases, 1))
    print(f"RG5: {length} layers, {tested} connected partitions, full ranks at {predicted} blocks")


def close(graph, initial):
    selected = set(initial)
    assert all(len(set(graph[v]) - selected) <= 1 for v in selected)
    while True:
        forced = [v for v in graph if v not in selected and len(set(graph[v]) & selected) >= 2]
        if not forced:
            break
        selected.add(min(forced))
    assert len(selected) <= 2*len(initial)
    distance = nx.multi_source_dijkstra_path_length(graph, initial, weight=None)
    assert all(2**distance[v] <= len(initial) for v in selected)
    edges = list(nx.edge_boundary(graph, selected))
    assert len(set(v for edge in edges for v in edge)) == 2*len(edges)
    return len(selected) - len(initial)


def check_boundary():
    checked = expanded = 0
    for graph in nx.graph_atlas_g():
        if len(graph) < 5 or max(dict(graph.degree).values()) > 3 or not nx.is_connected(graph):
            continue
        low = [v for v in graph if graph.degree(v) <= 2]
        seeds = nx.cycle_basis(graph)
        seeds.extend(nx.shortest_path(graph, u, v) for u, v in combinations(low, 2))
        assert seeds
        for seed in seeds:
            checked += 1
            expanded += close(graph, seed) > 0
    assert expanded
    print(f"RG6: {checked} boundaries, {expanded} required expansion")


if __name__ == "__main__":
    corners = list(product((0, 1), repeat=6))
    assert {determinant(bits) for bits in corners} == {-1, 0, 1}
    for a, b, c in product(range(4), repeat=3):
        assert determinant((7, a, b, 7, 7, c)) == 0
    for layers, blocks in [(2, 2), (3, 2), (4, 3), (5, 4)]:
        check_ranks(layers, blocks)
    check_boundary()
