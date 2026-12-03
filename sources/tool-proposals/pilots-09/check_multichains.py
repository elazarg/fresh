"""Small exact checks for fractional multichains on polytopes."""
from fractions import Fraction


def intervals(facets):
    """Get every face by intersecting facets, including the whole vertex set."""
    top = frozenset().union(*facets)
    faces = {top}
    for facet in facets:
        faces.update({face & facet for face in faces})
    faces = sorted(faces, key=lambda face: (len(face), tuple(sorted(face))))
    counts = {}
    for lower in faces:
        values = {lower: [1]}
        for upper in faces:
            if lower < upper:
                predecessors = [p for p in values if p < upper]
                result = [0] * (1 + max(len(values[p]) for p in predecessors))
                for p in predecessors:
                    for steps, count in enumerate(values[p], start=1):
                        result[steps] += count
                values[upper] = result
        counts.update({(lower, upper): row for upper, row in values.items()})
    return top, counts


def evaluate(counts, t):
    coefficient = Fraction(1)
    result = counts[0] * coefficient
    for steps, count in enumerate(counts[1:], start=1):
        coefficient *= (t - steps + 1) / steps
        result += count * coefficient
    return result


def polygon(n):
    return [frozenset({i, (i + 1) % n}) for i in range(n)]


def simplex(n):
    vertices = frozenset(range(n))
    return [vertices - {i} for i in vertices]


def join(first, second):
    first_top = frozenset().union(*first)
    offset = 1 + max(first_top)
    shifted = [frozenset(i + offset for i in f) for f in second]
    second_top = frozenset().union(*shifted)
    return [f | second_top for f in first] + [first_top | f for f in shifted]


def check(facets, expected_half, all_nonnegative):
    top, counts = intervals(facets)
    half = Fraction(1, 2)
    assert evaluate(counts[frozenset(), top], half) == expected_half
    assert all(evaluate(c, half) >= 0 for c in counts.values()) == all_nonnegative
    return counts[frozenset(), top]


def main():
    for n in range(3, 9):
        counts = check(polygon(n), Fraction(4 - n, 8), n <= 4)
        for t in (Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(3)):
            assert evaluate(counts, t) == t * (1 - n * (1 - t * t) / 3)
    for facets, n, squares, expected_half in (
        (simplex(5), 5, 0, Fraction(1, 32)),
        (join(polygon(4), simplex(2)), 6, 1, 0),
    ):
        counts = check(facets, expected_half, True)
        for t in (Fraction(1, 2), Fraction(2, 3), Fraction(2)):
            u = t * t
            assert evaluate(counts, t) == t * (
                1 - (1 - u) * (3 * n * (1 + u) - squares * (3 - 2 * u)) / 15
            )
    check(join(polygon(4), polygon(4)), 0, True)
    prism = [frozenset({0, 1, 2}), frozenset({3, 4, 5})]
    prism += [frozenset({i, (i + 1) % 3, i + 3, (i + 1) % 3 + 3})
              for i in range(3)]
    counts = check(prism, Fraction(-1, 32), False)
    for t in (Fraction(1, 2), Fraction(2, 3), Fraction(2)):
        assert evaluate(counts, t) == t * t * (1 + Fraction(9, 6) * (t*t - 1))
    print("Exact checks passed.")


if __name__ == "__main__":
    main()
