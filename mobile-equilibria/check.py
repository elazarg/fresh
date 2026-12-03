"""Reproduce the fixed-equilibrium thresholds and the three-site example."""

from itertools import combinations, combinations_with_replacement

import numpy as np


def check_fixed():
    equilibria = [
        np.full(3, 1 / 3),
        np.array([1, 4, 4]) / 9,
        np.array([1, 2, 4, 8]) / 15,
        np.full(8, 1 / 8),
    ]
    for pi in equilibria:
        u = np.sqrt(pi)
        projection = np.eye(len(pi)) - np.outer(u, u)
        pair_bounds = []
        for i, j in combinations(range(len(pi)), 2):
            x, y = projection[:, i], projection[:, j]
            form = (np.outer(x, y) + np.outer(y, x)) / 2
            values, vectors = np.linalg.eigh(form)
            w = vectors[:, 0]
            assert abs(u @ w) < 1e-12
            boundary = -u[i] * u[j] / (w[i] * w[j])
            formula = 2 / (1 + np.sqrt((1 - pi[i]) * (1 - pi[j]) / (pi[i] * pi[j])))
            np.testing.assert_allclose(boundary, formula, atol=1e-12, rtol=0)
            assert u[i] * u[j] + (boundary - 0.001) * w[i] * w[j] > 0
            assert u[i] * u[j] + (boundary + 0.001) * w[i] * w[j] < 0
            np.testing.assert_allclose(values[0], w[i] * w[j], atol=1e-12, rtol=0)
            pair_bounds.append(boundary)
        threshold = min(pair_bounds)
        uniform_bound = 2 / len(pi)
        if np.all(pi == pi[0]):
            np.testing.assert_allclose(threshold, uniform_bound, atol=1e-12, rtol=0)
        else:
            assert threshold < uniform_bound
        print(f"Fixed equilibrium {pi}: threshold {threshold:.8f}")


def two_particle_generator(q):
    """Aggregate labeled two-particle states by sorting the pair of sites."""
    pairs = list(combinations_with_replacement(range(len(q)), 2))
    indices = {pair: index for index, pair in enumerate(pairs)}
    generator = np.zeros((len(pairs), len(pairs)))
    for index, pair in enumerate(pairs):
        for walker, site in enumerate(pair):
            for destination in range(len(q)):
                if destination == site:
                    continue
                following = list(pair)
                following[walker] = destination
                target = indices[tuple(sorted(following))]
                generator[index, target] += q[site, destination]
                generator[index, index] -= q[site, destination]
    return generator


def check_moving():
    e = np.array([1, -1, 0]) / np.sqrt(2)
    g = np.array([1, 1, -2]) / np.sqrt(6)
    first = previous = starting_rates = None
    smallest_rate = np.inf
    for theta in np.linspace(0, np.pi, 721):
        v = np.cos(theta) * e + np.sin(theta) * g
        r = np.hypot(v, 0.01)
        pi = r / r.sum()
        f = v / r
        s = pi @ f**2
        q = pi * (1 + 0.9 * np.outer(f, f) / s)
        np.fill_diagonal(q, 0)
        off_diagonal = q[~np.eye(3, dtype=bool)]
        smallest_rate = min(smallest_rate, off_diagonal.min())
        np.fill_diagonal(q, -q.sum(axis=1))

        balance = pi[:, None] * q
        np.testing.assert_allclose(balance, balance.T, atol=1e-12, rtol=0)
        np.testing.assert_allclose(pi @ q, 0, atol=1e-12, rtol=0)
        root = np.sqrt(pi)
        rates, modes = np.linalg.eigh(-root[:, None] * q / root)
        np.testing.assert_allclose(rates, [0, 0.1, 1], atol=1e-12, rtol=0)

        direction = modes[:, 1]
        if first is None:
            first, starting_rates = direction, q.copy()
        else:
            overlap = previous @ direction
            assert abs(overlap) > 0.99
            if overlap < 0:
                direction = -direction
        previous = direction

        gas_rates = np.sort(np.linalg.eigvals(-two_particle_generator(q)))
        np.testing.assert_allclose(gas_rates, [0, 0.1, 0.2, 1, 1.1, 2], atol=1e-12, rtol=0)

    assert smallest_rate > 0
    np.testing.assert_allclose(q, starting_rates, atol=1e-12, rtol=0)
    np.testing.assert_allclose(previous, -first, atol=1e-12, rtol=0)
    print(f"Moving equilibrium: least sampled rate {smallest_rate:.8f}, slow line reversed")
    print("Two walkers: occupation rates 0, 0.1, 0.2, 1, 1.1, 2 along the loop")


if __name__ == "__main__":
    check_fixed()
    check_moving()
