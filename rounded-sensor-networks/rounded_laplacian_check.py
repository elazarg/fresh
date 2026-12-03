"""Check small cases of the rounded Laplacian construction."""

from itertools import combinations


def build_graph(k, layer_count):
    width = 2 * k - 1
    sizes = [k * width] + [width] * (layer_count - 2) + [k * width]
    neighbors = [set() for _ in range(sum(sizes))]
    layers = []
    start = 0

    def edge(u, v):
        assert u != v and v not in neighbors[u]
        neighbors[u].add(v)
        neighbors[v].add(u)

    for size in sizes:
        layer = list(range(start, start + size))
        layers.append(layer)
        for u, v in combinations(layer, 2):
            edge(u, v)
        start += size

    for end, interior in [(layers[0], layers[1]), (layers[-1], layers[-2])]:
        for index, u in enumerate(end):
            edge(u, interior[index % width])

    for left, right in zip(layers[1:-2], layers[2:-1]):
        for index, u in enumerate(left):
            for offset in range(k):
                edge(u, right[(index + offset) % width])
    return neighbors, layers


def labelings(neighbors, floor, ceiling, residual_bound):
    """Enumerate labels in [floor, ceiling] with a zero at vertex 0."""
    count = len(neighbors)
    values = [None] * count
    missing = [len(row) for row in neighbors]
    subtotal = [0] * count

    def feasible(vertex):
        label = values[vertex]
        if label is None:
            return True
        partial = len(neighbors[vertex]) * label - subtotal[vertex]
        low = partial - missing[vertex] * ceiling
        high = partial - missing[vertex] * floor
        return low <= residual_bound and high >= -residual_bound

    def visit(vertex):
        if vertex == count:
            yield tuple(values)
            return

        for label in (0,) if vertex == 0 else range(floor, ceiling + 1):
            values[vertex] = label
            for neighbor in neighbors[vertex]:
                missing[neighbor] -= 1
                subtotal[neighbor] += label
            if feasible(vertex) and all(map(feasible, neighbors[vertex])):
                yield from visit(vertex + 1)
            for neighbor in neighbors[vertex]:
                missing[neighbor] += 1
                subtotal[neighbor] -= label
        values[vertex] = None

    return visit(0)


def check(k, layer_count):
    neighbors, layers = build_graph(k, layer_count)
    layer_ids = [index for index, layer in enumerate(layers) for _ in layer]
    if k == 2:
        assert all(len(row) == 6 for row in neighbors)

    ceiling = layer_count
    forward = tuple(layer_ids)
    backward = tuple(-index for index in layer_ids)
    zero = (0,) * len(neighbors)
    assert set(labelings(neighbors, -ceiling, ceiling, 1)) == {
        zero, forward, backward
    }

    # A cut and its complement give equal residual norms.
    assert set(labelings(neighbors, 0, 1, k - 1)) == {zero}
    assert any(any(labels) for labels in labelings(neighbors, 0, 1, k))
    print(f"k={k}, m={layer_count}, vertices={len(neighbors)} passed")


if __name__ == "__main__":
    for parameters in [(2, 3), (2, 4), (2, 5), (3, 3)]:
        check(*parameters)
