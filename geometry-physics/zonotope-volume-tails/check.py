"""Exact finite checks for lower tails of random graphical zonotope volume."""
from fractions import Fraction
from itertools import combinations
from random import Random


def tube(layers, variant):
    triangles = [tuple(range(1 + 3*i, 4 + 3*i)) for i in range(layers + 1)]
    edges = list(combinations(triangles[0], 2)) + [(0, v) for v in triangles[0]]
    for previous, current in zip(triangles, triangles[1:]):
        edges.extend(combinations(current, 2))
        edges.extend(zip(previous, current))
    if variant != "original":
        edges.remove((0, triangles[0][0]))
        if variant == "redirected":
            edges.append((0, triangles[-1][0]))
    return 4 + 3*layers, edges


def rank(n, edges):
    parent = list(range(n))
    count = 0
    for a, b in edges:
        while parent[a] != a:
            a = parent[a]
        while parent[b] != b:
            b = parent[b]
        if a != b:
            parent[a] = b
            count += 1
    return count


def critical_edges(layers, variant):
    n, edges = tube(layers, variant)
    size = len(edges)
    full_rank = rank(n, edges)
    lowest = None
    minima = []
    for mask in range(1 << size):
        indices = [i for i in range(size) if mask & (1 << i)]
        deficit = full_rank - rank(n, (edges[i] for i in indices))
        if deficit:
            ratio = Fraction(size - len(indices), deficit)
            if lowest is None or ratio < lowest:
                lowest, minima = ratio, []
            if ratio == lowest:
                minima.append(mask)
    expected = [0]
    if variant == "original":
        expected += [(1 << (6 + 6*j)) - 1 for j in range(layers)]
    assert minima == expected
    assert lowest == Fraction(size, full_rank)
    print(f"L={layers} {variant}: strength {lowest}, critical chain {len(minima)}")


def check_induced_sets(layers):
    for variant in ("original", "redirected"):
        n, edges = tube(layers, variant)
        edge_masks = [(1 << a) | (1 << b) for a, b in edges]
        tight = []
        for mask in range(1, 1 << n):
            if mask.bit_count() == 1:
                continue
            count = sum(mask & pair == pair for pair in edge_masks)
            assert count <= 2 * (mask.bit_count() - 1)
            if count == 2 * (mask.bit_count() - 1):
                tight.append(mask)
        prefixes = [(1 << (4 + 3*j)) - 1 for j in range(layers + 1)]
        assert tight == (prefixes if variant == "original" else prefixes[-1:])
    print(f"L={layers}: all induced vertex sets checked on both graphs")


def compare_basis_minima():
    n, edges = tube(1, "original")
    trees = [subset for subset in combinations(range(len(edges)), n-1)
             if rank(n, (edges[i] for i in subset)) == n-1]
    rng = Random(214)
    for _ in range(50):
        costs = [rng.randrange(30) for _ in edges]  # allow ties
        direct = min(sum(costs[i] for i in tree) for tree in trees)
        prefix = []
        previous = total = 0
        for i in sorted(range(len(edges)), key=costs.__getitem__):
            total += (costs[i] - previous) * (n-1 - rank(n, prefix))
            previous = costs[i]
            prefix.append(edges[i])
        assert total == direct
    print(f"50 cost assignments compared against all {len(trees)} spanning trees")


if __name__ == "__main__":
    for kind in ("original", "deleted", "redirected"):
        critical_edges(1, kind)
    for length in (1, 2, 3):
        check_induced_sets(length)
    compare_basis_minima()
