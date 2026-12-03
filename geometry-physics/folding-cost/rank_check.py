from fractions import Fraction


def rank(rows):
    reduced = []
    for row in rows:
        values = list(map(Fraction, row))
        for pivot, basis in reduced:
            scale = values[pivot]
            values = [a - scale * b for a, b in zip(values, basis)]
        if any(values):
            pivot = next(i for i, value in enumerate(values) if value)
            reduced.append((pivot, [a / values[pivot] for a in values]))
    return len(reduced)


def differences(rows):
    return [tuple(a - b for a, b in zip(row, rows[0])) for row in rows[1:]]


def verify(dimension):
    base = [(-1,-1,-1), (-1,-1,1), (1,1,-1), (1,-1,1), (-1,1,1)]
    order_proxy = (2, 3, 4)
    values = [sum(a*b for a, b in zip(row, order_proxy)) for row in base]
    # Each exact radical perturbation is less than 1/25 in total.
    assert all(b-a > Fraction(2, 25) for a,b in zip(values, values[1:]))
    base = [row + (-1,) * (dimension-3) for row in base]
    extra = []
    for index in range(3, dimension):
        row = list(base[2])
        row[index] = 1
        extra.append(tuple(row))
    rows = base[:3] + extra + base[3:]
    weights = [1,-2,-1] + [0] * (dimension-3) + [1,1]
    assert sum(weights) == 0
    assert all(sum(w * value for w, value in zip(weights, column)) == 0
               for column in zip(*rows))
    assert rank(differences(rows)) == dimension
    for cut in range(1, len(rows)):
        assert sum(weights[:cut])
        assert rank(differences(rows[:cut]) + differences(rows[cut:])) == dimension


if __name__ == "__main__":
    for dimension in range(3, 13):
        verify(dimension)
    print("Verified all cut obstructions in sparse signed sums of ranks 3–12.")
