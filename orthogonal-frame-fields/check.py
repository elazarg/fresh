"""Check frame defects by exact arithmetic in Q(sqrt(2))."""

from fractions import Fraction
from itertools import product


ZERO = (Fraction(0), Fraction(0))
ONE = (Fraction(1), Fraction(0))
ROOT = (Fraction(0), Fraction(1))


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def neg(x):
    return -x[0], -x[1]


def mul(x, y):
    a, b = x
    c, d = y
    return a * c + 2 * b * d, a * d + b * c


def inv(x):
    a, b = x
    norm = a * a - 2 * b * b
    return a / norm, -b / norm


def evaluate(point):
    x, y = point
    return x[0] ** 2 + 2 * y[1] ** 2


def dot(u, v):
    return add(mul(u[0], v[0]), mul(u[1], v[1]))


def defect(slope, x, y):
    u = x, mul(slope, x)
    v = neg(mul(slope, y)), y
    assert dot(u, v) == ZERO
    total = tuple(add(a, b) for a, b in zip(u, v))
    return evaluate(total) - evaluate(u) - evaluate(v)


def diagnostic(slope):
    # The balancing scalar for B1 is slope / sqrt(2).
    ratio = mul(slope, inv(ROOT))
    if ratio[1] == 0:
        return ZERO, ONE
    x = inv((Fraction(0), ratio[1]))
    return x, inv(ROOT)


def check_frames():
    values = tuple(product(map(Fraction, range(-2, 3)), repeat=2))
    candidates = tuple(
        product((Fraction(-3, 2), Fraction(-1), Fraction(0), Fraction(1), Fraction(3, 2)),
                repeat=2)
    )
    visited = 0
    for slope in candidates:
        if slope == ZERO:
            continue
        accepted = slope[0] == 0
        perpendicular = neg(inv(slope))
        assert (perpendicular[0] == 0) == accepted
        for reference in (ROOT, (Fraction(0), Fraction(3, 2))):
            assert (mul(slope, inv(reference))[1] == 0) == accepted
        if accepted:
            for x, y in product(values, repeat=2):
                assert defect(slope, x, y) == 0
                assert defect(perpendicular, x, y) == 0
                visited += 2
        else:
            x, y = diagnostic(slope)
            assert defect(slope, x, y) == 2
            x, y = diagnostic(perpendicular)
            assert defect(perpendicular, x, y) == 2
            visited += 2

    assert defect(ONE, ONE, ONE) == -2
    print(f"Verified {visited:,} exact orthogonal defects and the 45-degree failure.")


if __name__ == "__main__":
    check_frames()
