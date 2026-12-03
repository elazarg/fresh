"""Check small truncated plane branches by exact rational commutator ranks."""

from fractions import Fraction


def rank(rows):
    pivots = {}
    for row in rows:
        row = list(map(Fraction, row))
        for column, value in enumerate(row):
            if not value:
                continue
            if column not in pivots:
                pivots[column] = [entry / value for entry in row]
                break
            row[column:] = [
                entry - value * pivot
                for entry, pivot in zip(row[column:], pivots[column][column:])
            ]
    return len(pivots)


def accepts(m, s, order):
    basis = [(i, parity) for parity in (0, 1) for i in range(m - parity)]
    by_grade = {(2 * i + parity * s, parity): (i, parity) for i, parity in basis}
    def multiply(first, second):
        i, p = first
        j, q = second
        return i + j + s * ((p + q) // 2), (p + q) % 2

    for escaped in basis[1:]:
        degree, parity = 2 * escaped[0] + escaped[1] * s, escaped[1]
        outputs = {}
        for i, p in basis:
            output = by_grade.get((2 * i + p * s - degree, (p - parity) % 2))
            if output is not None:
                outputs[i, p] = output

        columns = []
        for source, target in outputs.items():
            equations = []
            for x_count in range(order + 2):
                operator = {(source, target): 1}
                generators = [(1, 0)] * x_count + [(0, 1)] * (order + 1 - x_count)
                for generator in generators:
                    next_operator = {}
                    for (initial, final), coefficient in operator.items():
                        for input_term in basis:
                            if multiply(input_term, generator) == initial:
                                term = input_term, final
                                next_operator[term] = next_operator.get(term, 0) + coefficient
                        product = multiply(final, generator)
                        if product in basis:
                            term = initial, product
                            next_operator[term] = next_operator.get(term, 0) - coefficient
                    operator = next_operator
                equations.extend(operator.get((i, j), 0) for i in basis for j in basis)
            columns.append(equations)

        equations = list(zip(*columns))
        extraction = [int(source == escaped) for source in outputs]
        if rank(equations + [extraction]) > rank(equations):
            return True
    return False


def main():
    cases = [(3, 3), (4, 3), (5, 3), (6, 3), (7, 3),
             (4, 4), (5, 4), (7, 4), (8, 4), (9, 4),
             (6, 5), (10, 5)]
    for m, s in cases:
        expected = 2 if m <= s else 3 if m < 2 * s else 4
        assert not accepts(m, s, expected - 1), (m, s, expected)
        assert accepts(m, s, expected), (m, s, expected)
    print(f"Exact threshold verified for {len(cases)} truncations.")


if __name__ == "__main__":
    main()
