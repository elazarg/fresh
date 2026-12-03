"""Check the depth ranks by multiplying the original controls."""
from fractions import Fraction
from math import factorial


def multiply_control(vector, n, y_terms, has_x):
    """Multiply by a unit given by its nonconstant terms."""
    result = vector.copy()
    for x_degree in range(2):
        for y_degree in range(n):
            coefficient = vector[x_degree * n + y_degree]
            for exponent, scalar in y_terms:
                if y_degree + exponent < n:
                    result[x_degree * n + y_degree + exponent] += coefficient * scalar
            if x_degree == 0 and has_x:
                result[n + y_degree] += coefficient
    return result


def observed_ranks(n, x_control, prime):
    """Insert rows in increasing depth, maintaining an echelon basis."""
    layers = [[1] + [0] * (2 * n - 1)]
    pivots = {}
    ranks = []
    for _ in range(n + 1):
        for vector in layers:
            if prime:
                row = [value % prime for value in vector]
            else:
                row = [Fraction(value) for value in vector]
            for column in range(2 * n):
                value = row[column]
                if not value:
                    continue
                if column not in pivots:
                    inverse = pow(value, -1, prime) if prime else 1 / value
                    row = [entry * inverse for entry in row]
                    if prime:
                        row = [entry % prime for entry in row]
                    pivots[column] = row
                    break
                row = [
                    entry - value * pivot_entry
                    for entry, pivot_entry in zip(row, pivots[column])
                ]
                if prime:
                    row = [entry % prime for entry in row]
        ranks.append(len(pivots))
        if len(pivots) == 2 * n:
            break
        layers = [multiply_control(layers[0], n, ((1, 1),), False)] + [
            multiply_control(vector, n, x_control, True) for vector in layers
        ]
    return ranks


def predicted_ranks(n, b, prime):
    if b is None:
        return [min(n, depth + 1) + min(n, depth) for depth in range(n + 1)]
    arrivals = []
    for weight in range(n + b):
        quotient, remainder = divmod(weight, b)
        first = quotient + remainder
        second = first + b - 1
        if weight < b:
            arrivals.append(first)
        elif weight < n:
            arrivals.extend((first, second))
        else:
            vanishes = prime and quotient % prime == 0
            arrivals.append(second if vanishes else first)
    return [
        sum(arrival <= depth for arrival in arrivals)
        for depth in range(max(arrivals) + 1)
    ]


def main():
    cases = 0
    for prime in (0, 2, 3, 5):
        for n in range(2, 23):
            for b in (None, *range(2, n)):
                x_terms = () if b is None else ((b, 1),)
                actual = observed_ranks(n, x_terms, prime)
                expected = predicted_ranks(n, b, prime)
                assert actual == expected, (n, b, prime, actual, expected)
                cases += 1
    print(f"Verified every depth in {cases} rank profiles.")

    n = 10
    rational_terms = tuple(
        (i, Fraction(1, factorial(i))) for i in range(2, n)
    )
    prime_terms = tuple((i, pow(factorial(i), -1, 11)) for i in range(2, n))
    expected = [1, 3, 6, 10, 15, 20]
    assert observed_ranks(n, rational_terms, 0) == expected
    assert observed_ranks(n, prime_terms, 11) == expected
    print("Verified the exponential lift at the dimension bound over Q and F11.")


if __name__ == "__main__":
    main()
