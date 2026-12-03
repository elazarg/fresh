"""Check the filtered cusp calculation with Python's exact rationals."""

from fractions import Fraction

SUPPORT = (0, 2, 3, 4, 5, 6, 7)


def commutator(coefficients, weight, generator):
    """Return coefficients of [D, M_(t^generator)] in weight weight+generator."""
    return {
        j: coefficients.get(j + generator, 0) - coefficients.get(j, 0)
        for j in SUPPORT
        if j + weight + generator in SUPPORT
    }


def equations(weight, length, indices):
    for x_count in range(length + 1):
        columns = []
        for index in indices:
            coefficients = {index: 1}
            current_weight = weight
            for generator in (2,) * x_count + (3,) * (length - x_count):
                coefficients = commutator(coefficients, current_weight, generator)
                current_weight += generator
            columns.append([coefficients.get(j, 0) for j in SUPPORT])
        yield from zip(*columns)


def rank(rows):
    pivots = {}
    for row in rows:
        row = list(map(Fraction, row))
        for column in range(len(row)):
            if not row[column]:
                continue
            if column not in pivots:
                pivots[column] = [value / row[column] for value in row]
                break
            row = [
                value - row[column] * pivot_value
                for value, pivot_value in zip(row, pivots[column])
            ]
    return len(pivots)


def main():
    observed_ranks = []
    for a in SUPPORT[1:]:
        indices = [j for j in SUPPORT if j - a in SUPPORT]
        observed_ranks.append(rank(equations(-a, 3, indices)))
    assert observed_ranks == [5, 4, 3, 2, 1, 1]

    rows = list(equations(-2, 4, (2, 4, 5, 6, 7)))
    expected = [(1, 0, -3, -1, 3), (0, 3, -6, -4, 6)]
    assert rank(rows) == rank(expected) == rank(rows + expected) == 2

    witness = (3, 4, 0, 3, 0)
    assert all(sum(a * b for a, b in zip(row, witness)) == 0 for row in rows)
    print("Cusp ranks and order-three witness verified.")


if __name__ == "__main__":
    main()
