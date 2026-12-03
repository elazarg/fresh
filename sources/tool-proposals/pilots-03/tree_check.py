"""Exact forward and inverse checks for Q10. Run with python3 tree_check.py."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def solve(matrix, rhs):
    rows = [list(map(Q, a + b)) for a, b in zip(matrix, rhs)]
    n = len(rows)
    for j in range(n):
        pivot = next(i for i in range(j, n) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        rows[j] = [v / rows[j][j] for v in rows[j]]
        for i in range(n):
            if i != j:
                rows[i] = [x - rows[i][j] * y for x, y in zip(rows[i], rows[j])]
    return [row[n:] for row in rows]


def direction(row):
    scale = next(x for x in row if x)
    return tuple(x / scale for x in row)


def forward(n, edges):
    size = 1 + max(max(a, b) for a, b, _ in edges)
    lap = [[Q(0) for _ in range(size)] for _ in range(size)]
    for a, b, r in edges:
        c = 1 / Q(r)
        lap[a][a] += c
        lap[b][b] += c
        lap[a][b] -= c
        lap[b][a] -= c
    embedding = [[Q(i == j) for j in range(n)] for i in range(n)]
    embedding += solve([row[n:] for row in lap[n:]],
                       [[-x for x in row[:n]] for row in lap[n:]])
    creases = {direction([x - y for x, y in zip(embedding[a], embedding[b])])
               for a, b, _ in edges}
    response = [[sum(lap[i][v] * embedding[v][j] for v in range(size))
                 for j in range(n)] for i in range(n)]
    return creases, response


def pendant_rows(creases):
    rows = {}
    for normal in creases:
        assert all(normal) and sum(normal) == 0
        for sign in (-1, 1):
            positive = [i for i, x in enumerate(normal) if sign * x > 0]
            if len(positive) == 1:
                i = positive[0]
                rows[i] = [x / normal[i] for x in normal]
    return rows


def inverse_response(rows):
    anchor = min(rows)
    n = len(rows[anchor])
    response = [None] * n
    for i, row in rows.items():
        assert row[anchor]
        response[i] = [x * rows[anchor][i] / row[anchor] for x in row]
    missing = set(range(n)) - rows.keys()
    if missing:
        i, = missing
        response[i] = [-sum(row[j] for row in response if row is not None)
                       for j in range(n)]
    return response


def recover_lengths(n, creases, response):
    grounded_inverse = solve([row[1:] for row in response[1:]],
                             [[int(i == j) for j in range(n-1)] for i in range(n-1)])
    inv = [[Q(0)] * n] + [[Q(0)] + row for row in grounded_inverse]

    def distance(i, j):
        return inv[i][i] + inv[j][j] - 2 * inv[i][j]

    lengths = {}
    for normal in creases:
        left = frozenset(i for i, x in enumerate(normal) if x < 0)
        right = frozenset(range(n)) - left
        if len(left) == 1 or len(right) == 1:
            single, other = (left, right) if len(left) == 1 else (right, left)
            i, = single
            if n == 2:
                length = distance(0, 1)
            else:
                length = min((distance(i, j) + distance(i, k) - distance(j, k)) / 2
                             for j, k in combinations(other, 2))
        else:
            length = min((distance(a, c) + distance(b, d) - distance(a, b)
                          - distance(c, d)) / 2
                         for (a, b), (c, d) in product(combinations(left, 2),
                                                       combinations(right, 2)))
        lengths[left] = length
    return lengths


def expected_lengths(n, edges):
    lengths = {}
    for a, b, r in edges:
        side = {0}
        for _ in edges:
            for u, v, _ in edges:
                if (u, v) != (a, b) and (u in side or v in side):
                    side.update((u, v))
        lengths[frozenset(range(n)) - side] = r
    return lengths


def check_tree(n, edges):
    creases, response = forward(n, edges)
    assert len(creases) == len(edges)
    rows = pendant_rows(creases)
    assert set(rows) == set(range(n))
    for omitted in range(n):
        selected = {i: row for i, row in rows.items() if i != omitted}
        result = inverse_response(selected)
        scale = result[0][0] / response[0][0]
        assert result == [[scale * x for x in row] for row in response]
        lengths = recover_lengths(n, creases, result)
        assert lengths == {s: r / scale for s, r in expected_lengths(n, edges).items()}


def main():
    unit_star = [(i, 3, 1) for i in range(3)]
    doubled_star = [(0, 3, Q(1, 2)), (1, 3, 1), (2, 3, 1)]
    triangle = [(0, 1, 3), (1, 2, 3), (2, 0, 3)]
    star_lines, star_response = forward(3, unit_star)
    assert star_lines & forward(3, doubled_star)[0] == {(Q(1), Q(-1, 2), Q(-1, 2))}
    triangle_lines, triangle_response = forward(3, triangle)
    assert star_response == triangle_response and not star_lines & triangle_lines
    quartet = [(0, 4, 2), (1, 4, 2), (4, 5, 3), (2, 5, 3), (3, 5, 7)]
    variant = [(0, 4, 4), (1, 4, 4), (4, 5, 2), (2, 5, 3), (3, 5, 7)]
    lines, response = forward(4, quartet)
    other_lines, other_response = forward(4, variant)
    assert response[2:] == other_response[2:] and response != other_response
    assert lines != other_lines
    hidden_star = [(6, i, 1) for i in (7, 8, 9)]
    twigs = [(i, 7 + i // 2, i + 1) for i in range(6)]
    duplicate = [(v, i, 2) for i in (7, 8, 9) for v in (6, 10)]
    assert forward(6, hidden_star + twigs) == forward(6, duplicate + twigs)
    rng = Random(10)
    shapes = [(2, [(0, 1, 5)]), (3, unit_star), (3, doubled_star), (4, quartet),
              (4, variant), (5, [(i, 5, 1) for i in range(5)]),
              (6, hidden_star + twigs)]
    for n, edges in shapes:
        check_tree(n, edges)
        for _ in range(10):
            check_tree(n, [(a, b, Q(rng.randint(1, 20), rng.randint(1, 20)))
                           for a, b, _ in edges])
    print("Passed 77 exact tree checks and the star/triangle, missing-pair, and cyclic examples.")


if __name__ == "__main__":
    main()
