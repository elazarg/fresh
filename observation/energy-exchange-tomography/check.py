"""Check the design and reconstruction using exact rational arithmetic."""

from fractions import Fraction
from random import Random


def diagonals(a, b):
    return [a - 1, *range(a, a + b - 1, a)]


def shell_edges(a, b, diagonal):
    return [(i, diagonal - i) for i in range(a) if 0 <= diagonal - i < b]


def check_shell_distance(a, b):
    # Fix the last vertex outside the cut to visit every bipartition exactly once.
    edges = [(i, a + j, i + j) for i in range(a) for j in range(b)]
    distance = a + b
    for cut in range(1, 1 << (a + b - 1)):
        colors = {color for i, j, color in edges if ((cut >> i) ^ (cut >> j)) & 1}
        distance = min(distance, len(colors))
    assert distance == (a - 1 if a == b and a >= 2 else a)


def check_design(a, b):
    selected = diagonals(a, b)
    assert len(selected) == (a + b - 2) // a + 1
    edges = [edge for diagonal in selected for edge in shell_edges(a, b, diagonal)]
    assert len(edges) == a + b - 1
    parents = list(range(a + b))

    def root(vertex):
        while parents[vertex] != vertex:
            vertex = parents[vertex]
        return vertex

    for i, j in edges:
        assert root(i) != root(a + j)
        parents[root(i)] = root(a + j)
    assert len({root(vertex) for vertex in range(a + b)}) == 1


def mean(energies, weights, price_factor):
    # A rational value z specifies the real price log(z).
    tilted = [weight * price_factor**energy for energy, weight in zip(energies, weights)]
    return Fraction(sum(energy * weight for energy, weight in zip(energies, tilted)), sum(tilted))


def recover_shell(energies, observations):
    size = len(energies)
    assert len(observations) == size - 1
    matrix = [
        [(energy - observed) * price_factor**energy for energy in energies] + [Fraction(0)]
        for price_factor, observed in observations
    ]
    matrix.append([Fraction(1)] * (size + 1))
    for column in range(size):
        pivot = next(row for row in range(column, size) if matrix[row][column])
        matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
        matrix[column] = [entry / matrix[column][column] for entry in matrix[column]]
        for row in range(size):
            if row != column:
                multiplier = matrix[row][column]
                matrix[row] = [
                    value - multiplier * pivot_value
                    for value, pivot_value in zip(matrix[row], matrix[column])
                ]
    return [row[-1] for row in matrix]


def check_recovery(weights_a, weights_b):
    a = len(weights_a) - 1
    b = len(weights_b) - 1
    adjacency = [[] for _ in range(a + b)]
    for diagonal in diagonals(a, b):
        total = diagonal + 1
        energies = list(range(max(0, total - b), min(a, total) + 1))
        weights = [weights_a[i] * weights_b[total - i] for i in energies]
        observations = [(z, mean(energies, weights, z)) for z in range(1, len(energies))]
        recovered = recover_shell(energies, observations)
        for position, (i, j) in enumerate(shell_edges(a, b, diagonal)):
            ratio = recovered[position + 1] / recovered[position]
            adjacency[i].append((a + j, 1 / ratio))
            adjacency[a + j].append((i, ratio))

    increments = {0: Fraction(1)}
    pending = [0]
    while pending:
        vertex = pending.pop()
        for neighbor, multiplier in adjacency[vertex]:
            if neighbor not in increments:
                increments[neighbor] = increments[vertex] * multiplier
                pending.append(neighbor)

    expected = [
        Fraction(upper, lower)
        for weights in (weights_a, weights_b)
        for lower, upper in zip(weights, weights[1:])
    ]
    assert [increments[i] for i in range(a + b)] == [ratio / expected[0] for ratio in expected]


def main():
    cut_count = 0
    for a in range(1, 8):
        for b in range(a, 9):
            check_shell_distance(a, b)
            cut_count += 1

    grid_count = 0
    for a in range(1, 45):
        for b in range(a, 85):
            check_design(a, b)
            grid_count += 1

    random = Random(20261126)
    for size in range(2, 12):
        for _ in range(30):
            energies = sorted(random.sample(range(31), size))
            weights = [random.randint(1, 97) for _ in energies]
            observations = [(z, mean(energies, weights, z)) for z in random.sample(range(1, 41), size - 1)]
            assert recover_shell(energies, observations) == [Fraction(w, sum(weights)) for w in weights]

    recovery_count = 0
    for a in range(1, 9):
        for b in range(a, 13):
            weights_a = [random.randint(1, 97) for _ in range(a + 1)]
            weights_b = [random.randint(1, 97) for _ in range(b + 1)]
            check_recovery(weights_a, weights_b)
            recovery_count += 1

    print(f"{grid_count} grid designs, 300 single-shell inversions, {recovery_count} joint recoveries, "
          f"and exhaustive shell-distance checks on {cut_count} grids passed.")


if __name__ == "__main__":
    main()
