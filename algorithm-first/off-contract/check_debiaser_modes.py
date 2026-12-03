"""Check finite-cadence fits and construct their physical birth–death generators."""
from fractions import Fraction
import numpy as np


def jacobi(points, weights, size):
    """Compress multiplication by x to orthonormal polynomials of degree < size."""
    weights = np.asarray(weights)
    vector = np.sqrt(weights / weights.sum())
    basis = []
    for i in range(size):
        basis.append(vector)
        if i + 1 < size:
            vector = points * vector
            for column in basis:
                vector -= (column @ vector) * column
            vector /= np.linalg.norm(vector)
    matrix = np.column_stack(basis)
    return matrix.T @ (points[:, None] * matrix)


def physical_generator(nodes, correlation_weights):
    p = (1 - np.sqrt(1 - 4 * np.sum(correlation_weights))) / 2
    kappa = np.r_[0, -np.log(nodes)]
    masses = np.r_[p, correlation_weights / p]
    matrix = jacobi(kappa, masses, len(kappa))
    signs = (-1.) ** np.arange(len(kappa))
    matrix *= np.outer(signs, signs)
    _, eigvec = np.linalg.eigh(matrix)
    ground = eigvec[:, 0]
    ground *= np.sign(ground[0])
    assert np.all(ground > 0)
    Q = -matrix * ground[None, :] / ground[:, None]
    np.testing.assert_allclose(Q.sum(axis=1), 0, atol=1e-10)
    assert np.min(np.diag(Q, 1)) > 0 and np.min(np.diag(Q, -1)) > 0
    assert np.max(np.abs(np.triu(Q, 2))) < 1e-10
    return Q, ground ** 2


def endpoint_changes(Q, steady, lag):
    """Half the stationary endpoint mismatch probability under the generated chain."""
    root = np.sqrt(steady)
    sym = Q * root[:, None] / root[None, :]
    values, vectors = np.linalg.eigh(sym)
    return steady[0] * (1 - np.sum(vectors[0] ** 2 * np.exp(lag * values)))


def checks():
    F = Fraction
    source = [(F(1, 4), F(2, 100)), (F(1, 2), F(5, 100)), (F(3, 4), F(2, 100))]
    smaller = [(F(1, 3), F(9, 200)), (F(2, 3), F(9, 200))]
    def yields(measure, lag):
        return sum(b * (1 - x ** lag) / (1 - x) for x, b in measure)
    gap = [yields(source, j) - yields(smaller, j) for j in range(1, 6)]
    assert gap == [0, 0, 0, 0, F(1, 11520)]

    cases = 0
    for n in range(2, 9):
        nodes = np.linspace(.1, .9, n)
        weights = .2 * np.arange(1, n + 1) / sum(range(1, n + 1))
        increment_mass = weights * (1 - nodes)
        for m in range(1, n + 1):
            y, vectors = np.linalg.eigh(jacobi(nodes, increment_mass, m))
            b = increment_mass.sum() * vectors[0] ** 2
            v = b / (1 - y)
            assert v.sum() <= weights.sum() + 1e-12
            Q, steady = physical_generator(y, v)
            for j in range(1, 2 * m + 2):
                actual = np.sum(weights * (1 - nodes ** j))
                fitted = endpoint_changes(Q, steady, j)
                error = 0
                if j == 2 * m + 1:
                    monic = np.prod(nodes[:, None] - y[None, :], axis=1)
                    error = np.sum(increment_mass * monic ** 2)
                np.testing.assert_allclose(actual - fitted, error, atol=1e-12)
            cases += 1
    print(f'Exact four-count ambiguity and fifth-count gap verified. {cases} generator fits passed.')


if __name__ == '__main__':
    checks()
