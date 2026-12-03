"""Count the degree-five invariant's geometric abscissas by polynomial arithmetic."""

from flint import fq_default_ctx, fq_default_poly_ctx

from check_base_curves import local_coefficient, multiply, power, subspace_polynomial


def count_abscissas():
    field = fq_default_ctx(2, 5, 'a')
    ring = fq_default_poly_ctx(field)
    x = ring.gen()
    target = field.gen()
    total = ring.one()
    for j in range(5):
        # Unique (2^(j+1))-th root of the target invariant.
        z = target ** (2 ** (-(j + 1) % 5))
        fiber = (x**2 + x + 1)**3 - ring(z) * (x**2 + x)**2
        assert fiber.degree() == 6
        assert fiber.gcd(fiber.derivative()).is_one()
        assert fiber.gcd(x**2 + x).is_one()
        assert total.gcd(fiber).is_one()
        total *= fiber
    assert total.degree() == 30
    print("Five disjoint sextics, 30 unbranched abscissas, 60 geometric marked points")


def check_invariant():
    # Use integer coefficients in the fixed F_32 model of the local checker.
    def invariant(coeffs):
        return multiply(power(coeffs[2], 3), power(coeffs[1], 29))

    for a in range(2, 32):
        v, w = power(a, 30), power(a ^ 1, 30)
        polar = subspace_polynomial([0, v, w, v ^ w])
        roots = [t for t in range(32) if local_coefficient(t, polar) == 0]
        loc = subspace_polynomial(roots)
        assert invariant(loc) == power(invariant(polar), 2)
        assert invariant(polar) == invariant(subspace_polynomial([0, 1, a, a ^ 1]))
    print("30 marked abscissas agree with the invariant from local reduction")


if __name__ == '__main__':
    check_invariant()
    count_abscissas()
