from collections import Counter
from functools import cache
from itertools import combinations, product


@cache
def diagonals(i, j):
    """Diagonal sets of the triangulations of the rooted polygon i,...,j."""
    if j - i <= 1:
        return ((),)
    return tuple(tuple(sorted(left + right + sides))
                 for k in range(i + 1, j)
                 for sides in [tuple((a, b) for a, b in ((i, k), (k, j)) if b - a > 1)]
                 for left in diagonals(i, k)
                 for right in diagonals(k, j))


def subsets(edges):
    for count in range(len(edges) + 1):
        yield from combinations(edges, count)


def expand(diagram, vertex_count, boundary):
    coefficients = Counter()
    for edges in subsets(diagram):
        labels = list(range(vertex_count))
        for i, j in edges:
            kept, removed = sorted((labels[i], labels[j]))
            labels = [kept if value == removed else value for value in labels]
        if all(labels[i] != labels[j] for i, j in boundary):
            coefficients[tuple(labels)] += (-1) ** len(edges)
    return coefficients


def rank_mod(rows, modulus):
    pivots = {}
    for row in rows:
        row = [value % modulus for value in row]
        for i in range(len(row)):
            value = row[i]
            if not value:
                continue
            if i not in pivots:
                inverse = pow(value, -1, modulus)
                pivots[i] = [entry * inverse % modulus for entry in row]
                break
            row = [(a - value * b) % modulus for a, b in zip(row, pivots[i])]
    return len(pivots)


def partitions(n):
    if not n:
        yield ()
        return
    for word in partitions(n - 1):
        for label in range(max(word, default=-1) + 2):
            yield word + (label,)


def chi(value):
    return (0, 1, -1, -1, 1)[value % 5]


def signed_rows(vertex_count, diagrams):
    for middle in product(range(5), repeat=vertex_count - 2):
        # Affine normalization of the distinct root endpoints changes all columns
        # by the same sign. Every omitted row is zero or a scalar multiple.
        colors = (0,) + middle + (1,)
        if any(a == b for a, b in zip(colors, colors[1:])):
            continue
        yield [weight(colors, diagram) for diagram in diagrams]


def weight(colors, diagram):
    answer = 1
    for i, j in diagram:
        answer *= chi(colors[j] - colors[i])
    return answer


def check_polygon(n, partition_count, column_count, support_rank):
    boundary = tuple((i, (i + 1) % n) for i in range(n))
    quads = tuple(combinations(range(n), 4))
    allowed = [word for word in partitions(n)
               if all(word[i] != word[j] for i, j in boundary)
               and not any(word[a] == word[c] != word[b] == word[d] for a, b, c, d in quads)]
    assert len(allowed) == partition_count
    diagrams = diagonals(0, n - 1)
    assert len(diagrams) == len(set(diagrams)) == column_count
    expansions = [expand(d, n, boundary) for d in diagrams]
    keys = sorted({key for expansion in expansions for key in expansion})
    formal_rows = [[expansion[key] for expansion in expansions] for key in keys]
    actual_rows = list(signed_rows(n, diagrams))
    assert rank_mod(formal_rows, 2) == rank_mod(actual_rows, 2) == support_rank
    assert rank_mod(actual_rows, 3) == column_count
    print(f"{n}-gon: {partition_count} partitions, {column_count} columns, "
          f"support rank mod 2 = {support_rank}, signed rank mod 3 = {column_count}")


def check_hexagon_relation():
    terms = (
        (1, ((1, 5), (2, 4), (2, 5))),
        (-1, ((1, 4), (1, 5), (2, 4))),
        (1, ((0, 2), (0, 3), (3, 5))),
        (-1, ((0, 2), (2, 5), (3, 5))),
        (1, ((0, 4), (1, 3), (1, 4))),
        (-1, ((0, 3), (0, 4), (1, 3))),
    )
    boundary = tuple((i, (i + 1) % 6) for i in range(6))
    coefficients = Counter()
    for sign, diagram in terms:
        assert diagram in diagonals(0, 5)
        for partition, coefficient in expand(diagram, 6, boundary).items():
            coefficients[partition] += sign * coefficient
    assert len({diagram for _, diagram in terms}) == 6
    assert not any(coefficients.values())
    colors = (0, 1, 0, 3, 2, 1)
    assert sum(sign * weight(colors, diagram) for sign, diagram in terms) == 2
    assert weight(colors, boundary) == -1


if __name__ == "__main__":
    check_hexagon_relation()
    check_polygon(6, 15, 14, 13)
    check_polygon(7, 36, 42, 34)
