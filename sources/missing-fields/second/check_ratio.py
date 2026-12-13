"""Finite checks supplementing the hand proof in ratio.md."""
from itertools import combinations, product

import networkx as nx


def polynomial(x, z, a, b, y):
    return (x-a)*(y-b) + (x-y)*(b-z)


def piece_check():
    piece = nx.complete_bipartite_graph(2, 3)
    terminals = {2, 3}

    def private(p):
        return [c for v in set(p)
                for c in nx.connected_components(piece.subgraph(i for i in piece if p[i] == v))
                if c.isdisjoint(terminals)]

    # A connected partition with no private blocks uses at most two labels.
    rooted = [p for p in product(range(2), repeat=5) if not private(p)]
    assert len(rooted) == 14
    assert all(polynomial(*p) == 0 for p in rooted)
    corners = list(product(range(2), repeat=5))
    assert {polynomial(*p) for p in corners} == {-1, 0, 1}
    assert [p for p in corners if len(private(p)) > 1] == [(0, 0, 1, 1, 1), (1, 1, 0, 0, 0)]
    assert all(not private(p) for p in corners if p[0] != p[1] and p[2] != p[3])
    print('Piece: 14 rooted corners, 30 corners attainable with one private block.')


def family(t):
    graph = nx.Graph()
    forced = [('h', 'k')]
    for i in range(t):
        x, z, a, b, y = range(5*i, 5*i+5)
        graph.add_edges_from(product((x, z), (a, b, y)))
        graph.add_edges_from(product(('h', 'k'), (a, b)))
        forced.extend([(x, z), (a, b)])
    return graph, forced


def maximum_matchings(vertices):
    if len(vertices) < 2:
        yield ()
        return
    if len(vertices) % 2:
        yield from maximum_matchings(vertices[1:])
    for i in range(1, len(vertices)):
        for rest in maximum_matchings(vertices[1:i] + vertices[i+1:]):
            yield ((vertices[0], vertices[i]),) + rest


def family_check():
    for t in (1, 2, 3, 10):
        graph, forced = family(t)
        assert nx.is_planar(graph) and nx.diameter(graph) <= 6
        assert nx.is_biconnected(graph)
        if t > 2:
            continue
        count = 0
        for m in maximum_matchings(tuple(graph)):
            demand = nx.Graph()
            demand.add_nodes_from(graph)
            demand.add_edges_from(forced)
            demand.add_edges_from(m)
            color = nx.bipartite.color(demand)
            assert all(color[u] != color[v] for u, v in m)
            assert all(nx.is_connected(graph.subgraph(v for v in graph if color[v] == i))
                       for i in (0, 1))
            count += 1
        print(f'{t} pieces: connected bipartitions verified for {count} maximum matchings.')


if __name__ == '__main__':
    piece_check()
    family_check()
