from collections import Counter
from itertools import combinations, product


def verify_diameter_two(table):
    n = len(table)
    assert all(any(table[x][z] == table[y][z] == 1 for z in range(n))
               for x in range(n) for y in range(n) if table[x][y] == 2)


def metric(n, steps):
    table = tuple(tuple(0 if x == y else 1 if min((x-y)%n, (y-x)%n) in steps
                        else 2 for y in range(n)) for x in range(n))
    verify_diameter_two(table)
    return table


def update(table):
    return tuple(tuple(sum(a != b for a,b in zip(xrow,yrow)) for yrow in table)
                 for xrow in table)


def uniform_row_hist(table):
    profiles = [tuple(sorted(Counter(row).items())) for row in table]
    assert len(set(profiles)) == 1
    return profiles[0]


def edges_with_no_shared_neighbor(table):
    return sum(table[x][y] == 1 and not any(a == b == 1
               for a,b in zip(table[x],table[y]))
               for x in range(len(table)) for y in range(x))


def verify_rook_and_shrikhande():
    vertices = tuple(product(range(4), repeat=2))
    rook = lambda x, y: x[0] == y[0] or x[1] == y[1]
    steps = {(1,0), (3,0), (0,1), (0,3), (1,1), (3,3)}
    shrikhande = lambda x, y: tuple((a-b)%4 for a,b in zip(x,y)) in steps
    for adjacent, has_clique in ((rook, True), (shrikhande, False)):
        table = tuple(tuple(0 if x == y else 1 if adjacent(x,y) else 2
                            for y in vertices) for x in vertices)
        assert uniform_row_hist(table) == ((0,1), (1,6), (2,9))
        assert all(sum(a == b == 1 for a,b in zip(left,right)) == 2
                   for left,right in combinations(table,2))
        output = update(table)
        assert output == tuple(tuple((0,8,10)[value] for value in row)
                               for row in table)
        assert update(output) == output
        assert any(all(adjacent(x,y) for x,y in combinations(group,2))
                   for group in combinations(vertices,4)) == has_clique


if __name__ == "__main__":
    a, b = metric(10, {1,2,3}), metric(10, {1,2,4})
    common = (
        ((0,1), (1,6), (2,3)),
        ((0,1), (4,2), (6,5), (8,2)),
        ((0,1), (6,4), (8,4), (10,1)),
    )
    for expected in common:
        assert uniform_row_hist(a) == uniform_row_hist(b) == expected
        a, b = update(a), update(b)
    assert uniform_row_hist(a) == ((0,1), (4,4), (10,5))
    assert uniform_row_hist(b) == common[-1]
    a, b = metric(21, {1,3,6,7,8}), metric(21, {1,4,6,7,8})
    for _ in range(4):
        assert uniform_row_hist(a) == uniform_row_hist(b)
        a, b = update(a), update(b)
    assert uniform_row_hist(a)[1] == (8,4)
    assert uniform_row_hist(b)[1] == (8,2)
    a, b = metric(9, {1,2}), metric(9, {3,4})
    assert uniform_row_hist(a) == uniform_row_hist(b)
    assert update(a) == update(b)
    assert edges_with_no_shared_neighbor(a) == 0
    assert edges_with_no_shared_neighbor(b) == 9
    cycle = metric(8, {1,2})
    removed = {frozenset((0,1)), frozenset((0,6))}
    a = tuple(tuple(2 if frozenset((x,y)) in removed else value
                    for y, value in enumerate(row)) for x, row in enumerate(cycle))
    b = tuple(tuple(3-value if value else 0 for value in row) for row in a)
    for table in (a, b):
        verify_diameter_two(table)
        assert Counter(v for row in table for v in row) == {0:8, 1:28, 2:28}
    assert update(a) == update(b)
    assert Counter(row.count(1) for row in a) == {2:1, 3:2, 4:5}
    assert Counter(row.count(1) for row in b) == {3:5, 4:2, 5:1}
    verify_rook_and_shrikhande()
    print("Checked delayed separation, histogram incomparability, and full-geometry caveat.")
