"""Exact checks for the exit law on a path, including synthesis and folding."""
from sympy import Matrix, Poly, Rational, Symbol, eye, zeros


X = Symbol("x")
HALF = Rational(1, 2)


def path_laplacian(n):
    lap = zeros(n)
    for j in range(n - 1):
        lap[j, j] += 1
        lap[j + 1, j + 1] += 1
        lap[j, j + 1] -= 1
        lap[j + 1, j] -= 1
    return lap


def endpoint_polynomials(lap):
    """The j-th cofactor is x^j times the trailing continuant after j."""
    n = lap.rows
    trailing = [None] * n + [Poly(1, X), Poly(0, X)]
    for j in reversed(range(n)):
        trailing[j] = (Poly(1 + X * lap[j, j], X) * trailing[j + 1]
                       - Poly(X**2, X) * trailing[j + 2])
    basis = [Poly(X**j, X) * trailing[j + 1] for j in range(n)]
    return trailing[0], basis


def check_synthesis(n):
    lap = path_laplacian(n)
    den, basis = endpoint_polynomials(lap)
    coeffs = Matrix(n, n, lambda k, j: basis[j].nth(k))
    # Solve for exit weights for all monomials 1,x,...,x^(n-1) at once.
    weights = coeffs.inv()
    assert den.degree() == n - 1
    for x in [Rational(1, 3), 1, 3, 7]:
        system = eye(n) + x * lap
        first_row = system.inv()[0, :]
        assert den.eval(x) == system.det()
        assert den.eval(x) * first_row * weights == Matrix([[x**j for j in range(n)]])
    return lap


def check_folding(lap):
    n = lap.rows
    for t in (Rational(1, 6), Rational(2, 3), Rational(9, 10)):
        x = t / (1 - t)**2
        terms = Matrix([t**j + t**(2*n - 1 - j) for j in range(n)])
        assert (eye(n) + x * lap) * terms / sum(terms) == eye(n)[:, 0]


def check_example():
    den, basis = endpoint_polynomials(path_laplacian(3))
    exits = [Rational(a, 14) for a in (8, 1, 13)]
    num = sum(((a - HALF) * p for a, p in zip(exits, basis)), Poly(0, X))
    assert 14 * num == Poly(X**2 - 3*X + 1, X, domain=num.domain)
    assert den == Poly((1 + X) * (1 + 3*X), X)


def check_visible_trips():
    # On 1024 sites, only [1,32) is red. Integrate the two reflected intervals.
    n = 1024
    def red(t):
        direct = t - t**32
        reflected = t**(2*n - 32) - t**(2*n - 1)
        return (direct + reflected) / (1 - t**(2*n))

    assert red(Rational(1, 128)) < Rational(1, 4)
    assert red(Rational(7, 8)) > Rational(3, 4)
    assert red(Rational(255, 256)) < Rational(1, 4)


if __name__ == "__main__":
    for size in range(1, 10):
        check_folding(check_synthesis(size))
    check_example()
    check_visible_trips()
    print("Path sizes 1–9: all monomial syntheses and folded exit laws agree.")
    print("Quadratic fair settings and two fixed-margin trips verified exactly.")
