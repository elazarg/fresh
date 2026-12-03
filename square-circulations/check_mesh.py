"""Integer capacity checks on the dual of a subdivided cubical sphere."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations

import networkx as nx


def dual_mesh(m):
    incident = defaultdict(list)
    for axis in range(3):
        for side in (0, m):
            for row in range(m):
                for col in range(m):
                    corners = []
                    for u, v in ((0, 0), (0, 1), (1, 1), (1, 0)):
                        point = [row + u, col + v]
                        point.insert(axis, side)
                        corners.append(tuple(point))
                    tile = (axis, side, row, col)
                    for i, vertex in enumerate(corners):
                        edge = tuple(sorted((vertex, corners[(i+1) % 4])))
                        incident[edge].append(tile)
    assert all(len(cells) == 2 for cells in incident.values())
    graph = nx.Graph()
    graph.add_edges_from(incident.values())
    assert len(graph) == 6 * m*m and set(dict(graph.degree).values()) == {4}
    return graph


def routed_flux(graph, sink, capacity, supply=4):
    # Scale the ordinary face flux to an integer supply.
    channels = graph.to_directed()
    for _, _, data in channels.edges(data=True):
        data['capacity'] = capacity * data.get('multiplicity', 1)
    for tile in graph:
        if tile != sink:
            channels.add_edge('supply', tile, capacity=supply)
    value, flow = nx.maximum_flow(channels, 'supply', sink)
    if value == supply * (len(graph)-1):
        for tile in graph:
            balance = sum(flow[tile][other] - flow[other][tile] for other in graph[tile])
            assert balance == (supply if tile != sink else -value)
    return value


def check(m):
    graph = dual_mesh(m)
    n = len(graph)
    if m == 1:
        expansion = min(Fraction(sum(1 for _ in nx.edge_boundary(graph, subset)), len(subset))
                        for size in range(1, n//2+1) for subset in combinations(graph, size))
        assert expansion == 2
    for row, col in {(0, 0), (0, m//2), (m//2, m//2)}:
        sink = (0, 0, row, col)
        assert routed_flux(graph, sink, n-1) == 4*(n-1)
        assert routed_flux(graph, sink, n-2) < 4*(n-1)
    for sink in {(0, 0, 0, 0), (0, 0, m//2, m//2)}:
        for neighbor in graph[sink]:
            # Adjacent square faces may share a third neighbor at a cube corner.
            # Keep parallel boundary edges by accumulating their capacities.
            punctured = nx.Graph()
            for u, v in graph.edges:
                u = sink if u == neighbor else u
                v = sink if v == neighbor else v
                if u != v:
                    old = punctured.get_edge_data(u, v, default={}).get('multiplicity', 0)
                    punctured.add_edge(u, v, multiplicity=old+1)
            assert punctured.degree(sink, weight='multiplicity') == 6
            assert routed_flux(punctured, sink, n-2, supply=6) == 6*(n-2)
            assert routed_flux(punctured, sink, n-3, supply=6) < 6*(n-2)
    print(f'{n} tiles, face threshold {Fraction(360, n)} degrees, '
          f'optimal edge error {Fraction(90*(n-1), n)} degrees, '
          f'after one erased comparison {Fraction(60*(n-2), n)} degrees')


if __name__ == '__main__':
    for subdivisions in (1, 2, 3, 5, 10):
        check(subdivisions)
