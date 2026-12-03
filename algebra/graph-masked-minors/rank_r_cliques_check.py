"""Check normalizations and clique witnesses for the graph-restricted double-skew space."""

from itertools import combinations

import numpy as np


def edges(n):
    return list(combinations(range(n), 2))


def minor_table(x):
    return np.array([
        [x[i, a] * x[j, b] - x[i, b] * x[j, a] for a, b in edges(x.shape[1])]
        for i, j in edges(x.shape[0])
    ])


def skew(n, i, j):
    matrix = np.zeros((n, n))
    matrix[i, j] = 1
    matrix[j, i] = -1
    return matrix


def graphs_on_four():
    pairs = edges(4)
    for mask in range(1, 1 << len(pairs)):
        indices = [i for i in range(len(pairs)) if mask & (1 << i)]
        allowed = {pairs[i] for i in indices}
        clique = max(
            (vertices for size in range(2, 5) for vertices in combinations(range(4), size)
             if set(combinations(vertices, 2)) <= allowed),
            key=len,
        )
        yield indices, clique


def check_graphs(rng):
    graphs = list(graphs_on_four())
    samples = []
    for _ in range(16):
        x = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
        samples.append(abs(minor_table(x / np.linalg.norm(x))) ** 2)
    for rows, row_clique in graphs:
        for cols, col_clique in graphs:
            t = min(len(row_clique), len(col_clique))
            expected = (t - 1) / (2 * t)
            support = np.ix_(rows, cols)
            x = np.zeros((4, 4))
            x[list(row_clique[:t]), list(col_clique[:t])] = 1 / np.sqrt(t)
            np.testing.assert_allclose(np.sum(abs(minor_table(x)[support]) ** 2), expected)
            assert all(table[support].sum() <= expected + 1e-12 for table in samples)
    return len(graphs) ** 2


def check_coordinates(rng, u, v):
    x = rng.normal(size=(u, v)) + 1j * rng.normal(size=(u, v))
    x /= np.linalg.norm(x)
    minors = minor_table(x)
    p = np.linalg.svd(x, compute_uv=False) ** 2
    np.testing.assert_allclose(np.sum(abs(minors) ** 2), (1 - p @ p) / 2)
    z = x.ravel()
    for row, (i, j) in enumerate(edges(u)):
        for col, (a, b) in enumerate(edges(v)):
            basis_matrix = np.kron(skew(u, i, j), skew(v, a, b)) / 2
            np.testing.assert_allclose(z @ basis_matrix @ z, minors[row, col], atol=1e-13)
    # Check attainment directly in the original matrix-norm definition.
    m = min(u, v)
    operator = sum(np.kron(skew(u, i, j), skew(v, i, j)) for i, j in edges(m))
    singular_values = np.linalg.svd(operator / np.linalg.norm(operator), compute_uv=False)
    np.testing.assert_allclose(singular_values[0] ** 2, (m - 1) / (2 * m))
    edge_operator = np.kron(skew(u, 0, 1), skew(v, 0, 1)) / 2
    mass = np.cumsum(np.linalg.svd(edge_operator, compute_uv=False) ** 2)
    np.testing.assert_allclose(mass[1:], np.minimum(np.arange(2, u * v + 1), 4) / 4)


def check_partial_traces():
    for rank in range(1, 9):
        c = np.kron(np.eye(rank), [[0, 1], [0, 0]])
        tensor = c.reshape(rank, 2, rank, 2)
        left = tensor.trace(axis1=0, axis2=2)
        right = tensor.trace(axis1=1, axis2=3)
        np.testing.assert_equal(np.linalg.matrix_rank(c), rank)
        np.testing.assert_equal(np.sum(left ** 2) + np.sum(right ** 2), rank ** 2)
        np.testing.assert_equal(rank * np.sum(c ** 2) + c.trace() ** 2 / rank, rank ** 2)


if __name__ == "__main__":
    rng = np.random.default_rng(8312)
    for dimensions in [(2, 2), (3, 5), (5, 3), (4, 4), (6, 6)]:
        check_coordinates(rng, *dimensions)
    count = check_graphs(rng)
    check_partial_traces()
    print(f"Checked {count} graph pairs, five ambient dimensions, and eight partial-trace witnesses.")
