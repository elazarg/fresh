"""Check raw-reading noise witnesses using exact rational arithmetic."""
from fractions import Fraction
from math import comb, factorial


def multiply(a, b):
    n = len(a)
    return [sum(a[j] * b[i - j] for j in range(i + 1)) for i in range(n)]


def powers(unit, depth):
    table = [[1] + [0] * (len(unit) - 1)]
    for _ in range(depth):
        table.append(multiply(table[-1], unit))
    return table


def readings(n, f, depth, state):
    scalar_unit = f.copy()
    scalar_unit[0] += 1
    x_unit = powers(scalar_unit, depth)
    y_unit = powers([1, 1] + [0] * (n - 2), depth)
    a, b = state
    scalar = [multiply(a, row) for row in x_unit]
    linear = [multiply(b, row) for row in x_unit]
    for q in range(1, depth + 1):
        linear[q] = [v + q * w for v, w in zip(linear[q], scalar[q - 1])]
    return {
        (q, j): sum(linear[q][k] * y_unit[j][n - 1 - k] for k in range(n))
        for q in range(depth + 1)
        for j in range(depth + 1 - q)
    }


def difference(values, q, j):
    return sum(
        (-1) ** (q + j - p - i) * comb(q, p) * comb(j, i) * values[p, i]
        for p in range(q + 1)
        for i in range(j + 1)
    )


def recover_monomial(n, b, values):
    scalar = [0] * n
    linear = [0] * n
    for weight in range(n + b):
        q, j = divmod(weight, b)
        first = difference(values, q, j)
        if weight < b:
            linear[n - 1 - weight] = first
        elif weight < n:
            second = difference(values, q - 1, j + b)
            scalar[n - 1 - weight + b] = first - second
            linear[n - 1 - weight] = first - q * (first - second)
        else:
            scalar[n - 1 - weight + b] = first / Fraction(q)
    return scalar, linear


def monomial_depth(n, b):
    arrivals = []
    for weight in range(n + b):
        q, j = divmod(weight, b)
        arrivals.append(q + j + (b - 1 if b <= weight < n else 0))
    return max(arrivals)


def check_case(n, b):
    d0 = next(d for d in range(n + 1) if comb(d + 2, 2) >= 2 * n)
    f = [0, 0] + [Fraction(1, factorial(i)) for i in range(2, n)]
    hidden = ([1] + [0] * (n - 1), [0] * n)
    exp_signal = max(readings(n, f, d0 + 1, hidden).values())
    exp_bound = Fraction((d0 + 1) * d0 ** (n - 1), factorial(n - 1))
    assert 0 < exp_signal <= exp_bound

    d = monomial_depth(n, b)
    f = [int(i == b) for i in range(n)]
    monomial_signal = max(readings(n, f, d, hidden).values())
    assert monomial_signal >= 1

    state = ([i % 5 - 2 for i in range(n)], [i % 7 - 3 for i in range(n)])
    exact = readings(n, f, d, state)
    assert recover_monomial(n, b, exact) == state
    perturbed = {
        pair: value + (-1) ** sum(pair) for pair, value in exact.items()
    }
    errors = recover_monomial(n, b, perturbed)
    max_error = max(
        abs(a - b) for exact_row, recovered in zip(state, errors)
        for a, b in zip(exact_row, recovered)
    )
    assert max_error <= (2 * d + 1) * 2 ** d

    samples = [
        (-1) ** j * ((2 * j < n) - (2 * j > n)) for j in range(n + 1)
    ]
    assert sum((-1) ** (n - j) * comb(n, j) * samples[j] for j in range(n + 1)) == 0
    coefficients = [
        sum((-1) ** (k - j) * comb(k, j) * samples[j] for j in range(k + 1))
        for k in range(n)
    ]
    assert abs(coefficients[-1]) == comb(n - 1, (n - 1) // 2)
    unshifted = readings(n, [0] * n, n, ([0] * n, coefficients[::-1]))
    assert all(value == samples[j] for (_, j), value in unshifted.items())
    print(n, d0 + 1, d, f"{float(exp_signal):.4g}", monomial_signal, max_error)


if __name__ == "__main__":
    print("N exp_depth monomial_depth exp_signal monomial_signal recovered_error")
    for case in ((10, 2), (18, 3), (32, 4), (50, 5)):
        check_case(*case)
