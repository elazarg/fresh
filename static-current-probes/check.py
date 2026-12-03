"""Check static current detection ranks and the explicit hidden cube current."""

from fractions import Fraction
from itertools import combinations, product
from math import prod


PRIME = 1_000_000_007


def rank_mod_prime(rows):
    pivots = {}
    for row in rows:
        row = [value % PRIME for value in row]
        for index in range(len(row)):
            value = row[index]
            if value == 0:
                continue
            if index not in pivots:
                inverse = pow(value, -1, PRIME)
                pivots[index] = [entry * inverse % PRIME for entry in row]
                break
            row = [
                (entry - value * pivot) % PRIME
                for entry, pivot in zip(row, pivots[index])
            ]
    return len(pivots)


def cube(n):
    return [
        (vertex, vertex | (1 << bit))
        for vertex in range(1 << n)
        for bit in range(n)
        if not vertex & (1 << bit)
    ]


def moment_rows(n, edges, field, order):
    rows = []
    for vertex in range(1 << n):
        for k in range(order + 1):
            row = []
            for u, v in edges:
                if vertex == u:
                    row.append((field[v] - field[u]) ** k)
                elif vertex == v:
                    row.append(-(field[u] - field[v]) ** k)
                else:
                    row.append(0)
            rows.append(row)
    return rows


def hidden_current(n, weights, vertex, bit):
    signs = [1 - 2 * ((vertex >> i) & 1) for i in range(n)]
    increments = [weight * sign for weight, sign in zip(weights, signs)]
    others = [i for i in range(n) if i != bit]
    return (-1) ** bit * prod(signs) * prod(
        increments[i] - increments[j] for i, j in combinations(others, 2)
    )


def check_cube(n):
    edges = cube(n)
    occupancy = [vertex.bit_count() for vertex in range(1 << n)]
    expected = len(edges) - 2 * ((1 << n) - 1) + n
    assert len(edges) - rank_mod_prime(moment_rows(n, edges, occupancy, 1)) == expected

    weights = list(range(1, n + 1))
    field = [
        sum(weight for bit, weight in enumerate(weights) if vertex & (1 << bit))
        for vertex in range(1 << n)
    ]
    invisible_rows = moment_rows(n, edges, field, n - 2)
    detected_rows = moment_rows(n, edges, field, n - 1)
    assert rank_mod_prime(invisible_rows) == len(edges) - 1
    assert rank_mod_prime(detected_rows) == len(edges)

    current = []
    for u, v in edges:
        bit = (u ^ v).bit_length() - 1
        value = hidden_current(n, weights, u, bit)
        assert value == -hidden_current(n, weights, v, bit)
        current.append(value)
    assert all(sum(a * b for a, b in zip(row, current)) == 0 for row in invisible_rows)
    assert any(sum(a * b for a, b in zip(row, current)) != 0 for row in detected_rows)

    coordinate_rows = []
    for bit in range(n - 1):
        probe = [(vertex >> bit) & 1 for vertex in range(1 << n)]
        coordinate_rows.extend(moment_rows(n, edges, probe, 1))
    assert rank_mod_prime(coordinate_rows) == len(edges)
    print(f"n={n}: uniform field hides {expected} dimensions, last jet is order {n-1}")


def determinant(matrix):
    rows = [[Fraction(entry) for entry in row] for row in matrix]
    result = Fraction(1)
    for i in range(len(rows)):
        pivot = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            rows[i], rows[pivot] = rows[pivot], rows[i]
            result = -result
        divisor = rows[i][i]
        result *= divisor
        for j in range(i + 1, len(rows)):
            scale = rows[j][i] / divisor
            for k in range(i + 1, len(rows)):
                rows[j][k] -= scale * rows[i][k]
    assert result.denominator == 1
    return int(result)


def check_mixed_fields():
    # Two amplitudes and order two give six monomials.
    site_vectors = [(74, 5), (55, 62), (74, 2), (27, 60), (63, 36), (84, 21), (5, 67)]
    cofactors = {}
    for signs in product((-1, 1), repeat=len(site_vectors)):
        features = []
        for sign, (a, b) in zip(signs, site_vectors):
            features.append((1, sign * a, sign * b, a * a, a * b, b * b))
        rows = list(zip(*features))
        current = []
        for i in range(len(site_vectors)):
            minor = [row[:i] + row[i + 1:] for row in rows]
            current.append(prod(signs) * (-1) ** i * determinant(minor))
        assert all(current)
        assert all(sum(a * b for a, b in zip(row, current)) == 0 for row in rows)
        cofactors[signs] = current

    for signs, current in cofactors.items():
        for i, value in enumerate(current):
            neighbor = signs[:i] + (-signs[i],) + signs[i + 1:]
            assert value == -cofactors[neighbor][i]

    edges = len(site_vectors) * len(cofactors) // 2
    assert (len(cofactors), edges) == (128, 448)
    print(f"two fields, order two: hidden current on {len(cofactors)} vertices and {edges} edges")


def solve_linear(rows):
    n = len(rows)
    for i in range(n):
        j = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        pivot = rows[i][i]
        rows[i] = [value / pivot for value in rows[i]]
        for j in range(n):
            if j == i:
                continue
            scale = rows[j][i]
            rows[j] = [value - scale * entry for value, entry in zip(rows[j], rows[i])]
    return [row[-1] for row in rows]


def check_finite_stationary_response():
    cycle = [4, 6, 2, 3, 1, 5]
    clockwise = set(zip(cycle, cycle[1:] + cycle[:1]))
    counterclockwise = {(v, u) for u, v in clockwise}

    def tilted_law(field):
        # Amplitude 2 log(2) gives rational tilted rates.
        rows = [[Fraction(0) for _ in range(9)] for _ in range(8)]
        for low, high in cube(3):
            for u, v in ((low, high), (high, low)):
                rate = Fraction(1)
                if (u, v) in clockwise:
                    rate = Fraction(3, 2)
                elif (u, v) in counterclockwise:
                    rate = Fraction(1, 2)
                rate *= Fraction(2) ** (field[v] - field[u])
                rows[v][u] = rate
                rows[u][u] -= rate
        rows[-1] = [Fraction(1)] * 9
        actual = solve_linear(rows)
        candidate = [Fraction(4) ** value for value in field]
        mass = sum(candidate)
        return actual, [value / mass for value in candidate]

    actual, candidate = tilted_law([vertex.bit_count() for vertex in range(8)])
    assert actual == candidate
    actual, candidate = tilted_law([vertex & 1 for vertex in range(8)])
    assert actual != candidate
    print("finite field: exact stationary solve confirms uniform invisibility and local detection")


if __name__ == "__main__":
    for dimension in range(2, 7):
        check_cube(dimension)
    check_mixed_fields()
    check_finite_stationary_response()
