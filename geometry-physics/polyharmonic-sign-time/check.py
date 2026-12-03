"""Check the graph certificates and the triangular-prism sign-time asymptotic."""

from itertools import combinations

import mpmath as mp
import sympy as sp


def laplacian(n, edges):
    result = sp.zeros(n)
    for i, j in edges:
        result[i, i] += 1
        result[j, j] += 1
        result[i, j] -= 1
        result[j, i] -= 1
    return result


def polynomial(matrix, symbol):
    return matrix.charpoly(symbol).as_expr()


def check_switched_pair():
    a = set(combinations(range(3, 7), 2))
    a.update((i, j) for i, row in enumerate(((3, 4, 5), (3, 4, 6), (3, 5, 6))) for j in row)
    b = set(combinations((0, 1, 2, 4, 5, 6), 2)) | {(i, 3) for i in range(3)}
    x = sp.Symbol("x")
    assert sp.expand(polynomial(laplacian(7, a), x) - x*(x-7)*(x-5)*(x*x-9*x+17)**2) == 0
    assert sp.expand(polynomial(laplacian(7, b), x) - x*(x-7)**3*(x-6)**2*(x-3)) == 0
    shifted_b = {(i + 7, j + 7) for i, j in b}
    original = laplacian(14, a | shifted_b | {(i, i + 7) for i in range(7)})

    switch_set = (0, 1, 2, 10)
    assert all(original[i, i] == 4 for i in switch_set)
    assert all(not original[i, j] for i, j in combinations(switch_set, 2))
    switch = sp.eye(14)
    for i in switch_set:
        for j in switch_set:
            switch[i, j] = sp.Rational(1, 2) - int(i == j)
    assert switch * switch == sp.eye(14)
    modified = switch * original * switch
    assert all(modified[i, j] in (0, -1) for i, j in combinations(range(14), 2))
    assert modified.diagonal() == original.diagonal()
    assert modified * sp.ones(14, 1) == sp.zeros(14, 1)
    assert polynomial(original, x) == polynomial(modified, x)

    eig = sp.Matrix([1] * 7 + [-1] * 7)
    assert original * eig == 2 * eig
    eig_new = switch * eig
    assert tuple(eig_new[i] for i in switch_set) == (0, 0, 0, 2)
    assert modified * eig_new == 2 * eig_new
    assert min((sp.ones(14) + eig_new * eig_new.T) / 14) == sp.Rational(-1, 14)

    # Factorization checks that the second nonzero eigenvalue is a double root
    # isolated in (3, 7/2), in agreement with the layer argument.
    main = x**3 - 18*x*x + 102*x - 182
    other = x**3 - 18*x*x + 102*x - 179
    expected = x*(x-2)*(x-8)**3*main*other**2
    assert sp.expand(polynomial(original, x) - expected) == 0
    assert sp.Poly(other, x).count_roots(2, sp.Rational(7, 2)) == 1
    assert sp.Poly(main, x).count_roots(2, sp.Rational(7, 2)) == 0
    print("Exact Laplacian switching and first-eigenprojection certificates passed.")


def check_prism_projections():
    edges = set(combinations(range(3), 2))
    edges |= set(combinations(range(3, 6), 2))
    edges |= {(i, i + 3) for i in range(3)}
    prism = laplacian(6, edges)
    eigenvalues = (0, 2, 3, 5)
    projections = []
    for eigenvalue in eigenvalues:
        projection = sp.eye(6)
        for other in eigenvalues:
            if other != eigenvalue:
                projection = projection * (prism - other * sp.eye(6)) / (eigenvalue - other)
        assert projection * projection == projection
        assert prism * projection == eigenvalue * projection
        projections.append(projection)

    cumulative = sp.zeros(6)
    for index, projection in enumerate(projections):
        cumulative += projection
        negatives = {(i, j) for i, j in combinations(range(6), 2) if cumulative[i, j] < 0}
        expected = {(i, j + 3) for i in range(3) for j in range(3) if i != j}
        assert negatives == (expected if index == 2 else set())
    assert tuple(p[0, 4] for p in projections) == tuple(sp.Rational(s, 6) for s in (1, -1, -1, 1))


def check_prism_times():
    mp.mp.dps = 75
    a = mp.log(mp.mpf(3) / 2)
    errors = []
    for order in (32, 64, 128, 256):
        small_rate = (mp.mpf(2) / 3) ** order
        big_rate = (mp.mpf(5) / 3) ** order
        prediction = order * a - mp.log(order) - mp.log(a)

        def sign_at(s):
            return -mp.expm1(-small_rate * s) * mp.exp(s) - 1 + mp.exp(-(big_rate - 1) * s)

        low, high = prediction - 1, prediction + 1
        assert sign_at(low) < 0 < sign_at(high)
        for _ in range(100):
            mid = (low + high) / 2
            if sign_at(mid) < 0:
                low = mid
            else:
                high = mid
        error = abs((low + high) / 2 - prediction)
        errors.append(error)
    assert all(previous > later for previous, later in zip(errors, errors[1:]))
    assert errors[-1] < mp.mpf("0.06")
    print("Exact prism eigenspaces and high-order time bracketing passed.")


if __name__ == "__main__":
    check_switched_pair()
    check_prism_projections()
    check_prism_times()
