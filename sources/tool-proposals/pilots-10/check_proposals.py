from itertools import combinations, product
from math import atan, pi, sqrt, tan

import numpy as np

def bracketed_root(function, lo, hi):
    initial_sign = function(lo) > 0
    assert (function(hi) > 0) != initial_sign
    for _ in range(48):
        mid = (lo + hi) / 2
        if (function(mid) > 0) == initial_sign:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def corner_frequency(arcs):
    """First positive periodic eigenfrequency by exact local DtN assembly."""
    contrast = max(a for _, a in arcs) / min(a for _, a in arcs)
    stop = sqrt(contrast) * 1.01
    pieces = []
    for length, a in arcs:
        count = max(1, int(2 * length * stop / pi) + 1)
        pieces.extend([(length / count, a)] * count)

    def second_eigenvalue(alpha):
        matrix = np.zeros((len(pieces), len(pieces)))
        for left, (length, a) in enumerate(pieces):
            right = (left + 1) % len(pieces)
            t = alpha * length
            if alpha == 0:
                diagonal = off_diagonal = a / length
            else:
                diagonal = a * alpha / tan(t)
                off_diagonal = a * alpha / np.sin(t)
            matrix[left, left] += diagonal
            matrix[right, right] += diagonal
            matrix[left, right] -= off_diagonal
            matrix[right, left] -= off_diagonal
        return np.linalg.eigvalsh(matrix)[1]

    return bracketed_root(second_eigenvalue, 0, stop)


def optimized_corner(contrast, fraction):
    def flux_residual(alpha):
        return tan(alpha * pi * fraction / 2) * tan(alpha * pi * (1 - fraction) / 2) - 1 / contrast

    return bracketed_root(flux_residual, 0, 1)


def checkerboard(contrast, fraction, shift=0):
    high = pi * fraction
    low = pi * (1 - fraction)
    return [(high + shift, contrast), (low, 1), (high - shift, contrast), (low, 1)]


def check_corners():
    specimen = (1 + sqrt(2), 1 / 3)
    contrast, fraction = specimen
    assert abs(optimized_corner(contrast, fraction) - 0.75) < 1e-12
    print("Corner exact specimen and one-block value:",
          corner_frequency(checkerboard(*specimen)),
          corner_frequency([(2 * pi * fraction, contrast), (2 * pi * (1 - fraction), 1)]))
    rng = np.random.default_rng(62419)
    case_count = 0
    for contrast, fraction in product((1.03, 2, 5, 20), (0.05, 0.2, 0.5, 0.83, 0.94)):
        alpha = optimized_corner(contrast, fraction)
        assert abs(corner_frequency(checkerboard(contrast, fraction)) - alpha) < 1e-10
        if fraction == 0.5:
            assert abs(alpha - 4 / pi * atan(1 / sqrt(contrast))) < 1e-11
        for runs in range(1, 9):
            for _ in range(4):
                high = 2 * pi * fraction * rng.dirichlet(np.ones(runs))
                low = 2 * pi * (1 - fraction) * rng.dirichlet(np.ones(runs))
                arcs = [arc for a, b in zip(high, low) for arc in [(a, contrast), (b, 1)]]
                assert corner_frequency(arcs) > alpha - 1e-10
                case_count += 1
    print("Randomized corner comparisons:", case_count)
    for width_shift in (0.032, 0.016, 0.008, 0.004, 0.002):
        alpha = corner_frequency(checkerboard(*specimen, shift=width_shift))
        print(f"  width shifts ±{width_shift:g}, quadratic quotient {(alpha - 0.75)/width_shift**2:.8f}")


def use_complex_symbol(gamma):
    nodes, weights = np.polynomial.legendre.leggauss(128)
    samples = 1 + 2 * gamma * np.sin((nodes + 1) * pi / 4)

    def average(f):
        return np.dot(weights, f(samples)) / 2

    start = np.exp(-average(np.log))
    bulk = average(lambda x: 1 / x)
    end = 1 - gamma * start
    return np.array([start, bulk, end])


def finite_leverages(size, gamma):
    # d(z) = sqrt(1-z). Its coefficients follow the binomial recurrence.
    column = np.ones(size)
    for k in range(1, size):
        column[k] = (k - 1.5) / k * column[k - 1]
    lag = np.arange(size)[:, None] - np.arange(size)[None, :]
    difference = np.where(lag >= 0, column[lag], 0)
    regularized = np.eye(size) + gamma * (difference.T @ difference)
    indices = np.array([0, size // 2, size - 1])
    leverage = np.linalg.solve(regularized, np.eye(size)[:, indices])
    return leverage[indices, np.arange(len(indices))]


def check_leverages():
    for gamma in (0.1, 1.0, 10.0):
        limits = use_complex_symbol(gamma)
        assert limits[0] < limits[1] < limits[2]
        print(f"Ridge ratio {gamma:g}, limiting start/bulk/end: {limits}")
        for size in (16, 64, 256, 1024):
            values = finite_leverages(size, gamma)
            assert abs(values[2] - (1 - gamma * values[0])) < 1e-12
            if size == 1024:
                assert max(abs(values - limits)) < 3e-6
            print(f"  N={size:4}: {values}")


def check_graphs():
    for size in (5, 6):
        edges = list(combinations(range(size), 2))
        triangles = list(combinations(range(size), 3))
        four_sets = list(combinations(range(size), 4))
        triangle_free = avoids_rank_two = 0
        for mask in range(1 << len(edges)):
            matrix = np.zeros((size, size), dtype=int)
            for k, (i, j) in enumerate(edges):
                matrix[i, j] = matrix[j, i] = (mask >> k) & 1
            if any(matrix[i, j] and matrix[i, k] and matrix[j, k] for i, j, k in triangles):
                continue
            triangle_free += 1
            def eligible_quad(indices):
                i, j, k, l = indices
                if sum(matrix[u, v] for u, v in combinations(indices, 2)) == 4:
                    return True
                return not (matrix[i, j] and matrix[k, l]
                            or matrix[i, k] and matrix[j, l]
                            or matrix[i, l] and matrix[j, k])

            if not any(eligible_quad(indices) for indices in four_sets):
                avoids_rank_two += 1
        assert avoids_rank_two == (12 if size == 5 else 0)
        print(f"Graphs on {size}: {triangle_free} triangle-free, {avoids_rank_two} without a rank-two-or-less 4-set")


if __name__ == "__main__":
    check_corners()
    check_leverages()
    check_graphs()
