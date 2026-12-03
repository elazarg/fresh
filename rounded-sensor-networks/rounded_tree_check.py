"""Check silent integer potentials on the physical graph and terminal congruences."""

from itertools import combinations, product

import networkx as nx
import z3


def make_network(depth, bridge_length=1):
    graph = nx.Graph()
    base_edges = []
    ideal_height = {}
    width = 2**depth
    # Heap indexing gives siblings 2*p and 2*p+1.
    for side, sign in (("left", 1), ("right", -1)):
        root = (side, 1)
        ideal_height[root] = bridge_length * width if sign == 1 else 0
        for parent in range(1, width):
            left, right = 2 * parent, 2 * parent + 1
            base_edges.extend([((side, parent), (side, left)),
                               ((side, parent), (side, right)),
                               ((side, left), (side, right))])
            descendants = width >> (left.bit_length() - 1)
            for child in (left, right):
                ideal_height[side, child] = ideal_height[side, parent] + sign * descendants
    stations = [("left", 1)]
    for i in range(1, bridge_length):
        station = ("bridge", i)
        ideal_height[station] = (bridge_length - i) * width
        stations.append(station)
    stations.append(("right", 1))
    base_edges.extend(zip(stations, stations[1:]))

    field = {(site, j): height for site, height in ideal_height.items() for j in range(2)}
    for left, right in base_edges:
        graph.add_edges_from(((left, j), (right, k)) for j, k in product(range(2), repeat=2))
    for side, sign in (("left", 1), ("right", -1)):
        for leaf in range(width, 2 * width):
            site = (side, leaf)
            cap = [(side, leaf, j) for j in range(4)]
            graph.add_edges_from(combinations(cap, 2))
            for j, v in enumerate(cap):
                graph.add_edge(v, (site, j // 2))
                field[v] = ideal_height[site] + sign
    return graph, field, ((stations[0], 0), (stations[1], 0))


def check_graph(depth, length, solve):
    graph, field, edge = make_network(depth, length)
    width = 2**depth
    assert len(graph) == 16 * width - 4 + 2 * (length - 1)
    assert max(dict(graph.degree).values()) <= 8 and nx.is_connected(graph)
    assert graph.has_edge(*edge) and abs(field[edge[0]] - field[edge[1]]) == width
    assert max(field.values()) - min(field.values()) == (length + 2) * width
    assert max(abs(sum(field[v] - field[u] for u in graph[v])) for v in graph) == 1
    if solve:
        solver = z3.Solver()
        z = {v: z3.Int(f"h{index}") for index, v in enumerate(graph)}
        anchor = next(iter(graph))
        solver.add(z[anchor] == 0)
        for v in graph:
            imbalance = sum(z[v] - z[u] for u in graph[v])
            solver.add(imbalance >= -1, imbalance <= 1)
        for sign in (-1, 0, 1):
            solver.add(z3.Or([z[v] != sign * (field[v] - field[anchor]) for v in graph]))
        assert solver.check() == z3.unsat
    print(f"depth {depth}, bridge {length}, vertices {len(graph)}, "
          f"jump {width}, span {(length + 2) * width}, "
          f"{'complete integer check' if solve else 'explicit field checked'}")


def check_boundary(depth):
    width = 2**depth
    valid = []
    for charges in product((-1, 0, 1), repeat=2 * width):
        if sum(charges) != 0:
            continue
        totals = charges
        while len(totals) > 2:
            siblings = list(zip(totals[::2], totals[1::2]))
            if any((a - b) % 3 for a, b in siblings):
                break
            totals = [a + b for a, b in siblings]
        else:
            valid.append(charges)
    assert valid == [(s,) * width + (-s,) * width for s in (-1, 0, 1)]


if __name__ == "__main__":
    for h in (1, 2):
        check_boundary(h)
    for h, length in ((1, 1), (1, 3), (2, 1)):
        check_graph(h, length, solve=True)
    for h, length in ((4, 16), (10, 1)):
        check_graph(h, length, solve=False)
