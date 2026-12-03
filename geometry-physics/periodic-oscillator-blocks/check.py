"""Check identical switching statistics and exact Floquet classification."""

from collections import Counter
from fractions import Fraction
from math import acosh, exp, isclose, log, pi, sqrt


I = ((1, 0), (0, 1))
A0 = ((1, 1), (-1, 1))
B0 = ((0, 1), (-9, 0))
DURATION_UNITS = {"A": 3, "B": 2}  # Each unit is pi/12 seconds.


def multiply(left, right):
    return tuple(
        tuple(sum(a * b for a, b in zip(row, column)) for column in zip(*right))
        for row in left
    )


def integer_product(word):
    matrix = I
    for mode in word:
        matrix = multiply(matrix, A0 if mode == "A" else B0)
    return matrix


def words(k, m):
    spacer = "A" * (8 * ((k + 7) // 8))
    h = "AB" * m
    g = ("AA" + "AB" + "A" * 6) * m
    h_inverse = ("BBB" + "A" * 7) * m
    g_inverse = ("AA" + "BBB" + "A" * 7 + "A" * 6) * m
    stable = spacer.join(("A", h, h_inverse, g, g_inverse, ""))
    unstable = spacer.join(("A", h, g, h_inverse, g_inverse, ""))
    return stable, unstable


def cyclic_counts(word, length):
    wrapped = word + word[:length - 1]
    return Counter(wrapped[i:i + length] for i in range(len(word)))


def phase_grid_records(word, duration):
    # Exact grid check with a common fractional offset from each gridpoint.
    phase_word = "".join(mode * DURATION_UNITS[mode] for mode in reversed(word))
    return cyclic_counts(phase_word, duration)


def exact_trace_squared(word, matrix):
    return Fraction(
        (matrix[0][0] + matrix[1][1]) ** 2,
        2 ** word.count("A") * 3 ** (2 * word.count("B")),
    )


def amplitude_exponent(trace_squared, duration_units):
    half_log_squared = (log(trace_squared.numerator) - log(trace_squared.denominator)) / 2
    # acosh(trace/2) is log(rho) for a determinant-one hyperbolic matrix.
    if half_log_squared < 300:
        log_rho = acosh(exp(half_log_squared) / 2)
    else:
        log_rho = half_log_squared + log((1 + sqrt(1 - 4 * exp(-2 * half_log_squared))) / 2)
    return log_rho / (duration_units * pi / 12)


def verify_pair(k, m):
    stable, unstable = words(k, m)
    for length in range(1, k + 1):
        assert cyclic_counts(stable, length) == cyclic_counts(unstable, length)
        assert cyclic_counts(stable[::-1], length) == cyclic_counts(unstable[::-1], length)
    assert Counter(stable) == Counter(unstable)
    assert stable.count("A") == 32 * m + 1 + 40 * ((k + 7) // 8)
    assert stable.count("B") == 8 * m
    duration = sum(DURATION_UNITS[mode] for mode in stable)
    if k > 1:
        assert phase_grid_records(stable, 2 * (k - 1)) == phase_grid_records(unstable, 2 * (k - 1))

    stable_matrix = integer_product(stable)
    scale = 2 ** ((stable.count("A") - 1) // 2) * 3 ** stable.count("B")
    assert stable_matrix == tuple(tuple(scale * x for x in row) for row in A0)
    assert exact_trace_squared(stable, stable_matrix) == 2

    unstable_matrix = integer_product(unstable)
    trace_squared = exact_trace_squared(unstable, unstable_matrix)
    assert trace_squared > 4
    return trace_squared, duration


if __name__ == "__main__":
    eigenvalue = (10 / (3 * sqrt(2)) + sqrt((10 / (3 * sqrt(2))) ** 2 - 4)) / 2
    limiting_exponent = 3 * log(eigenvalue) / (7 * pi)
    small_trace, small_duration = verify_pair(1, 1)
    assert small_duration == 235
    assert isclose(sqrt(float(small_trace)), 29.3492962759, rel_tol=1e-10)
    print(f"Worked example amplitude exponent: {amplitude_exponent(small_trace, small_duration):.6f}/s")
    for order in (2, 3, 8, 9, 16, 25, 40):
        trace_squared, duration = verify_pair(order, order + 2)
        assert amplitude_exponent(trace_squared, duration) > limiting_exponent / 2
    trace_squared, duration = verify_pair(4, 96)
    assert isclose(amplitude_exponent(trace_squared, duration), limiting_exponent, rel_tol=0.02)
    print(f"Exact matrices and block counts checked. Limiting amplitude exponent: {limiting_exponent:.6f}/s.")
