#!/usr/bin/env python3
"""Check J04 on small labeled graphs using only the Python standard library."""

from itertools import combinations, permutations
from random import Random


def burn(edges, order, survivor_count):
    """Return the surviving edges and the original pivot diagonal bit mask."""
    edges = set(edges)
    diagonal = sum(1 << v for v in order)
    for v in order:
        incident = {edge for edge in edges if v in edge}
        neighbors = sorted(a if b == v else b for a, b in incident)
        for w in neighbors:
            if w >= survivor_count:
                diagonal ^= 1 << w
        edges.difference_update(incident)
        edges.symmetric_difference_update(combinations(neighbors, 2))
    return frozenset(edges), diagonal >> survivor_count


def rows_for(edges, vertices, diagonal=0):
    rows = [(diagonal >> i & 1) << i for i in range(len(vertices))]
    indices = {v: i for i, v in enumerate(vertices)}
    for u, v in edges:
        if u in indices and v in indices:
            i, j = indices[u], indices[v]
            rows[i] ^= 1 << j
            rows[j] ^= 1 << i
    return rows


def inverse(rows):
    """Ordinary row elimination, allowing row swaps."""
    size = len(rows)
    augmented = [row | (1 << (size + i)) for i, row in enumerate(rows)]
    for col in range(size):
        pivot = next((i for i in range(col, size) if augmented[i] >> col & 1), None)
        if pivot is None:
            return None
        augmented[col], augmented[pivot] = augmented[pivot], augmented[col]
        for i in range(size):
            if i != col and augmented[i] >> col & 1:
                augmented[i] ^= augmented[col]
    return [row >> size for row in augmented]


def components(rows):
    remaining = set(range(len(rows)))
    while remaining:
        frontier = [remaining.pop()]
        component = 0
        while frontier:
            v = frontier.pop()
            component |= 1 << v
            neighbors = {u for u in remaining if rows[v] >> u & 1}
            remaining.difference_update(neighbors)
            frontier.extend(neighbors)
        yield component


def schur_edges(edges, survivors, burners, inv):
    boundary = [
        sum(1 << j for j, t in enumerate(burners) if (s, t) in edges)
        for s in survivors
    ]
    output = set()
    for u, v in combinations(survivors, 2):
        product = 0
        for j, row in enumerate(inv):
            if boundary[u] >> j & 1:
                product ^= row
        correction = (product & boundary[v]).bit_count() % 2
        if ((u, v) in edges) ^ correction:
            output.add((u, v))
    return frozenset(output)


def check_host(edges, n, k):
    survivors = range(k)
    burners = tuple(range(k, n))
    observed = {}
    for order in permutations(burners):
        ash, diagonal = burn(edges, order, k)
        assert observed.setdefault(diagonal, ash) == ash
        for length in range(1, len(order) + 1):
            prefix = order[:length]
            restricted = sum((diagonal >> (v - k) & 1) << i
                             for i, v in enumerate(prefix))
            assert inverse(rows_for(edges, prefix, restricted)) is not None

    rows = rows_for(edges, burners)
    burner_components = tuple(components(rows))
    predicted = {}
    for diagonal in range(1 << len(burners)):
        if any(not diagonal & part for part in burner_components):
            continue
        inv = inverse(rows_for(edges, burners, diagonal))
        if inv is not None:
            predicted[diagonal] = schur_edges(edges, survivors, burners, inv)
    assert predicted == observed, (edges, n, k, predicted, observed)


def graph_from_mask(possible, mask):
    return frozenset(edge for i, edge in enumerate(possible) if mask >> i & 1)


def check_universal(k):
    pairs = tuple(combinations(range(k), 2))
    edges = set()
    gadgets = []
    for i, (a, b) in enumerate(pairs):
        x, y = k + 2 * i, k + 2 * i + 1
        gadgets.append((x, y))
        edges.update(((a, x), (a, y), (x, y), (b, y)))

    size = k + 2 * len(pairs)
    assert tuple(components(rows_for(edges, range(size)))) == ((1 << size) - 1,)
    for mask in range(1 << len(pairs)):
        order = []
        for i, (x, y) in enumerate(gadgets):
            order.extend((y, x) if mask >> i & 1 else (x, y))
        assert burn(edges, order, k)[0] == graph_from_mask(pairs, mask)
    return 1 << len(pairs)


def main():
    # Include the empty graph and the cases where only one diagonal test passes.
    check_host(frozenset(), 0, 0)
    adjacent_burners = frozenset({(0, 1)})
    check_host(adjacent_burners, 2, 0)
    assert inverse(rows_for(adjacent_burners, (0, 1), 0)) is not None
    assert inverse(rows_for(adjacent_burners, (0, 1), 3)) is None
    assert {burn(adjacent_burners, order, 0)[1]
            for order in permutations((0, 1))} == {1, 2}

    exhaustive = 0
    for n in range(1, 6):
        possible = tuple(combinations(range(n), 2))
        for mask in range(1 << len(possible)):
            edges = graph_from_mask(possible, mask)
            for k in range(1, n + 1):
                check_host(edges, n, k)
                exhaustive += 1

    rng = Random(41704)
    for sample in range(120):
        n = 6 + sample % 2
        possible = tuple(combinations(range(n), 2))
        edges = graph_from_mask(possible, rng.getrandbits(len(possible)))
        check_host(edges, n, rng.randrange(1, n + 1))

    targets = sum(check_universal(k) for k in range(1, 6))
    print(f"Passed: {exhaustive} exhaustive host/survivor cases through 5 vertices,"
          f" 120 seeded cases on 6–7 vertices, {targets} gadget targets, and edge cases.")


if __name__ == "__main__":
    main()
