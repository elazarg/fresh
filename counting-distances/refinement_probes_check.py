"""Exact finite checks for refinement-probes.md. Run with Python 3."""

from collections import Counter
from itertools import combinations, permutations, product


def hard(distance, x, y, observers):
    return sum(distance[x][z] != distance[y][z] for z in observers)


def check_metric(distance):
    vertices = range(len(distance))
    for x, y in product(vertices, repeat=2):
        assert distance[x][y] == distance[y][x]
        assert (distance[x][y] > 0) if x != y else distance[x][y] == 0
    for x, y, z in product(vertices, repeat=3):
        assert distance[x][y] <= distance[x][z] + distance[z][y]


def through(colors, x, y):
    return Counter((colors[x][z], colors[z][y]) for z in range(len(colors)))


def check_symmetric_probes(colors):
    n = len(colors)
    vertices = range(n)
    k = max(max(row) for row in colors)
    palette = (0, *(2**k + 2**i for i in range(k)))
    distance = [[palette[c] for c in row] for row in colors]
    check_metric(distance)
    histograms = [Counter(row) for row in colors]
    gap_squares = {
        (a, b): (palette[a] - palette[b])**2
        for a, b in combinations(range(k + 1), 2)
    }
    assert len(set(gap_squares.values())) == len(gap_squares)
    base = n + 1
    exponent = max(gap_squares.values())
    merges = {
        (a, b): [[palette[a if c == b else c] for c in row] for row in colors]
        for a, b in combinations(range(1, k + 1), 2)
    }
    for merged in merges.values():
        check_metric(merged)

    for x, y in product(vertices, repeat=2):
        direct = through(colors, x, y)
        baseline = hard(distance, x, y, vertices)
        recovered = {
            (a, b): baseline - hard(merged, x, y, vertices)
            for (a, b), merged in merges.items()
        }
        recovered.update({
            (0, a): 2 * (x != y and colors[x][y] == a)
            for a in range(1, k + 1)
        })

        # The integer numerator of n(1-R) with denominator base**exponent.
        numerator = sum(
            base ** (exponent - (distance[x][z] - distance[y][z])**2)
            for z in vertices
        )
        for pair, power in gap_squares.items():
            a, b = pair
            digit = numerator // base ** (exponent - power) % base
            assert digit == recovered[pair] == direct[a, b] + direct[b, a]

        for a in range(k + 1):
            incident = sum(count for pair, count in recovered.items() if a in pair)
            assert histograms[x][a] + histograms[y][a] - incident == 2 * direct[a, a]


def check_layered_probes(colors, symmetric):
    n = len(colors)
    vertices = range(n)
    labels = sorted({c for row in colors for c in row})
    alpha = {c: 4 * len(labels) + i for i, c in enumerate(labels)}
    fresh = 6 * len(labels)
    targets = range(n, 2 * n)
    observers = targets if symmetric else range(2 * n, 3 * n)
    size = 2 * n if symmetric else 3 * n
    direct = {(x, y): through(colors, x, y) for x, y in product(vertices, repeat=2)}
    for a, b in product(labels, repeat=2):
        beta = {c: 5 * len(labels) + i for i, c in enumerate(labels)}
        beta[b] = alpha[a]
        distance = [[0 if x == y else fresh for y in range(size)] for x in range(size)]

        for x, z in product(vertices, repeat=2):
            distance[x][observers[z]] = distance[observers[z]][x] = alpha[colors[x][z]]
        for z, y in product(vertices, repeat=2):
            if not symmetric or z != y:
                distance[observers[z]][targets[y]] = distance[targets[y]][observers[z]] = (
                    beta[colors[z][y]]
                )
        check_metric(distance)
        for x, y in product(vertices, repeat=2):
            correction = symmetric and colors[x][y] == a and colors[y][y] == b
            readout = hard(distance, x, targets[y], observers)
            assert n - readout + correction == direct[x, y][a, b]
            if symmetric:
                assert hard(distance, x, targets[y], vertices) == n


def compose(a, b):
    return tuple(a[i] for i in b)


def check_homogeneous_separation():
    group = list(permutations(range(3)))
    inverse = {a: tuple(a.index(i) for i in range(3)) for a in group}
    orbits = sorted({min(a, inverse[a]) for a in group})
    colors = [
        [orbits.index(min(g, inverse[g])) for y in group for g in [compose(inverse[x], y)]]
        for x in group
    ]
    e, s, t = group[0], (1, 0, 2), (0, 2, 1)
    x, y, y_reversed = map(group.index, (e, compose(s, t), compose(t, s)))
    a, b = (colors[x][group.index(g)] for g in (s, t))
    assert colors[x][y] == colors[x][y_reversed]
    assert through(colors, x, y)[a, b] == 1
    assert through(colors, x, y_reversed)[a, b] == 0

    by_color = {}
    for i, j in product(range(len(group)), repeat=2):
        unordered = Counter()
        for pair, count in through(colors, i, j).items():
            unordered[tuple(sorted(pair))] += count
        assert unordered == by_color.setdefault(colors[i][j], unordered)
    return colors


if __name__ == "__main__":
    symmetric_colors = [
        [0, 1, 2, 3, 1],
        [1, 0, 1, 2, 1],
        [2, 1, 0, 1, 3],
        [3, 2, 1, 0, 2],
        [1, 1, 3, 2, 0],
    ]
    check_symmetric_probes(symmetric_colors)
    check_layered_probes(symmetric_colors, symmetric=True)
    split_diagonal = [[4 + x % 2 if x == y else c for y, c in enumerate(row)]
                      for x, row in enumerate(symmetric_colors)]
    check_layered_probes(split_diagonal, symmetric=True)
    check_layered_probes([[0, 1, 2], [3, 0, 2], [1, 1, 0]], symmetric=False)

    group_colors = check_homogeneous_separation()
    check_symmetric_probes(group_colors)
    print("Exact merge, radix, layered and S3 separation checks passed.")
