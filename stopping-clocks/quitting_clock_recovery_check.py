"""Exact quitting-clock queries, evaluated by drawing the clocks independently."""

from fractions import Fraction as F
from itertools import product


def plays(weights):
    """Integer counts on finite dates, then Never."""
    total = sum(weights)
    return [(date if date < len(weights) - 1 else None, F(w, total))
            for date, w in enumerate(weights) if w]


def two_copy_rows(weights):
    original = plays(weights)
    gated = [(date, probability / 2) for date, probability in original] + [(None, F(1, 2))]
    rows = []
    for date in range(len(weights)):  # include the first date after all finite atoms
        row = [F(0)] * 4
        for (a, pa), (b, pb) in product(original, gated):
            if (a is None or a >= date) and (b is None or b >= date):
                row[2 * (a == date) + (b == date)] += pa * pb
        rows.append(row)
    rows.append([F(0)] * 4)  # tester chooses Never
    return rows


def query_table(mass, survival):
    a, b = mass, survival + F(1, 2)
    return (-2 * a*a, -2 * a*a - 4*a + 2*a*b,
            -2 * a*a + 4*a + 2*a*b, -2 - 2*(a-b)**2)


def best(rows, reward):
    return max(sum(x * y for x, y in zip(row, reward)) for row in rows)


def one_copy_points(weights):
    total = sum(weights)
    earlier = 0
    points = []
    for weight in weights:
        points.append((F(earlier, total), F(weight, total)))
        earlier += weight
    return points + [(F(1), F(0))]


def hull(points):
    def turn(a, b, c):
        return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])

    def arc(ordered):
        vertices = []
        for p in ordered:
            while len(vertices) > 1 and turn(vertices[-2], vertices[-1], p) <= 0:
                vertices.pop()
            vertices.append(p)
        return vertices[:-1]

    pts = sorted(set(points))
    return arc(pts) + arc(reversed(pts))


def check_recovery(denominator, signatures):
    candidates = [(F(a, denominator), F(s, denominator))
                  for a in range(1, denominator + 1) for s in range(a, denominator + 1)]
    tables = [(a, s, query_table(a, s)) for a, s in candidates]
    count = 0
    for w0 in range(denominator + 1):
        for w1 in range(denominator - w0 + 1):
            for w2 in range(denominator - w0 - w1 + 1):
                weights = (w0, w1, w2, denominator - w0 - w1 - w2)
                rows = two_copy_rows(weights)
                recovered = [(s, a) for a, s, table in tables
                             if best(rows, table) == F(5, 4)*a*a]
                ordered = [a for s, a in sorted(recovered, reverse=True)]
                assert ordered == [F(w, denominator) for w in weights[:-1] if w]
                assert 1 - sum(ordered) == F(weights[-1], denominator)
                active = frozenset(tuple(row) for row in rows if any(row[1:]))
                idle = max(row[0] for row in rows if not any(row[1:]))
                idle_survivals = [F(sum(weights[date:]), denominator)
                                  for date, mass in enumerate(weights[:-1]) if not mass]
                largest_idle = max(idle_survivals + [F(weights[-1], denominator)])
                key = (tuple(ordered), largest_idle)
                signature = (active, idle)
                assert signatures.setdefault(key, signature) == signature
                count += 1
    return count


if __name__ == "__main__":
    first = (2, 2, 3, 6)
    second = (2, 3, 2, 6)
    assert hull(one_copy_points(first)) == hull(one_copy_points(second))
    separating_table = (0, 1, 0, 0)
    caps = [best(two_copy_rows(clock + (0,)), separating_table) for clock in (first, second)]
    assert caps == [F(11, 169), F(12, 169)]
    print(f"Same single-clock hull. Two-copy payoffs {caps[0]} and {caps[1]}.")
    signatures = {}
    count = sum(check_recovery(d, signatures) for d in range(1, 8))
    print(f"Checked both directions for {count} rational law instances on three dates.")
