"""Exact characteristic polynomials from the squared hoppings of a path."""
from fractions import Fraction
from math import prod


def characteristic_value(squares, x):
    # Continuant of xI-H, H in its original alternating site order.
    before, value = 1, x
    for s in squares:
        before, value = value, x * value - s * before
    return value


def check_seven():
    p = [Fraction(k, 18) for k in (8, 1, 1, 8)]
    loc = [0, Fraction(9, 2), Fraction(21, 2), 15]
    squares = [Fraction(5, 3), Fraction(40, 3), Fraction(21, 2)]
    squares += squares[::-1]
    mean = sum(w * x for w, x in zip(p, loc))
    var = sum(w * (x - mean) ** 2 for w, x in zip(p, loc))
    assert sum(squares) == var == 51
    for i in range(3):
        length = loc[i+1] - loc[i]
        assert length ** 2 == 1 / p[i] + 1 / p[i+1]
        c = squares[2*i] * p[i]
        assert c == squares[2*i+1] * p[i+1]
        assert c * length == sum(p[j] * (mean-loc[j]) for j in range(i+1))
    for x in range(8):
        assert characteristic_value(squares, x) == x * prod(x*x-u for u in (1,15,35))


def check_uniform():
    # With uniform p the optimal a_i^2=b_i^2=(i+1)(m-i) give
    # g^2=2 and the squared positive energies k(k+1), 1 <= k <= m.
    for m in range(1, 17):
        squares = [s for i in range(m) for s in [(i+1)*(m-i)] * 2]
        var = Fraction((m+1)*m*(m+2), 6)
        assert sum(squares) == 2 * var
        for x in range(2*m+2):
            assert characteristic_value(squares, x) == x * prod(
                x*x-k*(k+1) for k in range(1, m+1)
            )


if __name__ == "__main__":
    check_seven()
    check_uniform()
    print("Exact characteristic polynomials verified for the seven-site design and 16 uniform profiles.")
