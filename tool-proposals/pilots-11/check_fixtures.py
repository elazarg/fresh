"""Exact independent checks for the catenoid, six-cycle, and jump fixtures."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product


def catenoid_heat_coefficients():
    """Invert the normal coordinates as Taylor series of total degree six."""
    degree = 6
    one = {(0, 0): Fraction(1)}
    radius_increment = {(1, 0): Fraction(1)}
    height = {(0, 1): Fraction(1)}

    def add(*polynomials):
        result = defaultdict(Fraction)
        for polynomial in polynomials:
            for monomial, coefficient in polynomial.items():
                result[monomial] += coefficient
        return dict(result)

    def scale(polynomial, scalar):
        return {monomial: scalar * coefficient for monomial, coefficient in polynomial.items()}

    def multiply(left, right):
        result = defaultdict(Fraction)
        for (i, j), coefficient in left.items():
            for (k, ell), other in right.items():
                monomial = i + k, j + ell
                if sum(monomial) <= degree:
                    result[monomial] += coefficient * other
        return dict(result)

    def parallel_distance(v):
        square = multiply(v, v)
        fourth = multiply(square, square)
        sixth = multiply(square, fourth)
        cosh = add(one, scale(square, Fraction(1, 2)),
                   scale(fourth, Fraction(1, 24)), scale(sixth, Fraction(1, 720)))
        distance = multiply(add(one, radius_increment, scale(cosh, -1)), cosh)
        tanh = add(v, scale(multiply(v, square), Fraction(-1, 3)),
                   scale(multiply(v, fourth), Fraction(2, 15)))
        return distance, tanh

    v = height
    for _ in range(degree):
        distance, tanh = parallel_distance(v)
        v = add(height, multiply(distance, tanh))
    distance, _ = parallel_distance(v)

    def derivative(polynomial, coordinate):
        exponents = (1, 0) if coordinate == 0 else (0, 1)
        return {
            (i - exponents[0], j - exponents[1]): (i, j)[coordinate] * coefficient
            for (i, j), coefficient in polynomial.items() if (i, j)[coordinate]
        }

    reciprocal_radius = {(i, 0): Fraction((-1)**i) for i in range(degree + 1)}

    def laplacian(polynomial):
        radial = derivative(polynomial, 0)
        return add(derivative(radial, 0), multiply(reciprocal_radius, radial),
                   derivative(derivative(polynomial, 1), 1))

    coefficients = []
    for _ in range(4):
        coefficients.append(distance.get((0, 0), 0))
        distance = laplacian(distance)
    return coefficients


def graph_loss_excess():
    """Enumerate all survival patterns with the same labeled edges."""
    straight = [(0, 2), (2, 3), (3, 1), (0, 4), (4, 5), (5, 1)]
    crossed = [(0, 2), (2, 3), (3, 1), (1, 4), (4, 5), (5, 0)]
    demands = [0, 0, 1, -1, 1, -1]

    def loss(edges, survives):
        components = [{v} for v in range(len(demands))]
        for (u, v), present in zip(edges, survives):
            if present:
                left = next(component for component in components if u in component)
                right = next(component for component in components if v in component)
                if left is not right:
                    left.update(right)
                    components.remove(right)
        return sum(max(0, sum(demands[v] for v in component)) for component in components)

    excess_by_size = Counter()
    for survives in product((False, True), repeat=6):
        excess = loss(straight, survives) - loss(crossed, survives)
        assert excess >= 0
        if excess:
            excess_by_size[sum(survives)] += excess
    return excess_by_size


def jump_front(a, b):
    """Compute initial location, gap derivative, and speed rationally."""
    front = a*b/(a+b)

    def tent(h, x):
        return max(0, h-abs(x))/(2*h*h)

    def g(x):
        return max(tent(a, x), tent(b, x))

    def generator(h):
        return (g(front+h) + g(front-h) - 2*g(front))/(2*h*h)

    gap = generator(a)-generator(b)
    return front, gap, gap/(1/(2*a*a)-1/(2*b*b))


def main():
    assert catenoid_heat_coefficients() == [0, 0, 0, 32]
    assert graph_loss_excess() == {2: 2, 3: 4, 4: 2}
    assert jump_front(Fraction(1), Fraction(2)) == (
        Fraction(2, 3), Fraction(5, 96), Fraction(5, 36))
    assert jump_front(Fraction(1, 2), Fraction(2)) == (
        Fraction(2, 5), Fraction(179, 160), Fraction(179, 300))
    print("Exact catenoid, six-cycle, and jump-front fixtures passed.")


if __name__ == "__main__":
    main()
