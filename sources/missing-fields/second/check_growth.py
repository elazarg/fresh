"""Local certificates for graph_growth.md. Run from any directory."""
from itertools import combinations

import networkx as nx

from check import matchings, thresholds


def all_matchings():
    for size in range(4):
        for used in combinations(range(7), 2 * size):
            yield from matchings(used)


def root_sides(graph, root):
    for mask in range(1, 127):
        side = {i for i in graph if mask >> i & 1}
        if (root in side and nx.is_connected(graph.subgraph(side))
                and nx.is_connected(graph.subgraph(set(graph) - side))):
            yield side


def check_local(graph, root):
    sides = list(root_sides(graph, root))
    count = 0
    exceptions = {}
    for matching in all_matchings():
        count += 1
        used = {i for pair in matching for i in pair}
        exposed = {tuple(sorted(side - used)) for side in sides
                   if all((i in side) != (j in side) for i, j in matching)}
        minimum = min(map(len, exposed))
        assert minimum <= 2
        if root == 0 and minimum == 2:
            alternatives = sorted(i for i in range(1, 7) if (0, i) in exposed)
            assert len(alternatives) >= 2
            exceptions[matching] = alternatives
    assert count == 232
    print(f'Root {root} has exposure at most two on all {count} local matchings.')
    if root == 0:
        assert len(exceptions) == 6
        for matching, alternatives in exceptions.items():
            print(' ', matching, 'can expose 0 with any one of', alternatives)


def check_kernel(graph):
    assert thresholds(graph) == (2, [0, 0, 1])
    # This partition works for an attached experiment with either root.
    blocks = ((0, 6), (1, 3, 4, 5), (2,))
    assert all(nx.is_connected(graph.subgraph(block)) for block in blocks)
    for root in (0, 2):
        values = {v: i for i, block in enumerate(blocks) for v in block}
        x = [(values[v] - values[root]) % 3 for v in range(7)]
        a = (x[0] - x[3]) * (x[2] - x[5]) * (x[4] - x[6])
        b = (x[1] - x[4]) * (x[2] - x[3]) * (x[5] - x[6])
        assert x[root] == 0 and a - b and x[1] * a - x[0] * b
    print('The two-block kernel has one dimension in degrees 3 and 4,')
    print('and the attached experiment detects both homogeneous generators.')


if __name__ == '__main__':
    piece = nx.cycle_graph([0, 1, 2, 3, 5, 4, 6])
    piece.add_edges_from([(0, 3), (1, 4)])
    assert nx.is_planar(piece) and piece.degree(2) == 2 and max(dict(piece.degree()).values()) == 3
    for vertex in (0, 2):
        check_local(piece, vertex)
    check_kernel(piece)
