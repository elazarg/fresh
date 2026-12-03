"""Exact checks for alternating row and column order statistics, on log data."""
from itertools import permutations, product
from math import lcm
from fractions import Fraction


def polish(table, row_rank, col_rank):
    rows = []
    for row in table:
        pivot = sorted(row)[row_rank - 1]
        rows.append(tuple(x - pivot for x in row))
    pivots = [sorted(col)[col_rank - 1] for col in zip(*rows)]
    return tuple(tuple(x - y for x, y in zip(row, pivots)) for row in rows)


def latin_gate(perm, row_rank, col_rank):
    n = len(perm)
    table = [[0] * n for _ in perm]
    for i, j in enumerate(perm):
        table[i][i] = col_rank
        table[i][j] = row_rank
    for label in range(1, n + 1):
        if label in (row_rank, col_rank):
            continue
        # Find one matching in the remaining regular bipartite graph.
        owners = {}

        def assign(i, seen):
            for j in range(n):
                if table[i][j] or j in seen:
                    continue
                seen.add(j)
                if j not in owners or assign(owners[j], seen):
                    owners[j] = i
                    return True
            return False

        for i in range(n):
            assert assign(i, set())
        for j, i in owners.items():
            table[i][j] = label
    return tuple(tuple((n + 1) * x + j for j, x in enumerate(row)) for row in table)


def period(perm):
    todo = set(range(len(perm)))
    p = 1
    while todo:
        i = next(iter(todo))
        length = 0
        while i in todo:
            todo.remove(i)
            i = perm[i]
            length += 1
        p = lcm(p, length)
    return p


def check_cycle(table, k, ell, length):
    current = polish(table, k, ell)
    start = current
    for _ in range(1, length):
        current = polish(current, k, ell)
        assert current != start
    assert polish(current, k, ell) == start



def steps_to_simultaneous(table, row_rank, col_rank):
    seen = set()
    while table not in seen:
        if (all(sorted(row)[row_rank - 1] == 0 for row in table)
                and all(sorted(col)[col_rank - 1] == 0 for col in zip(*table))):
            return len(seen)
        seen.add(table)
        table = polish(table, row_rank, col_rank)
    raise AssertionError(('repeated without simultaneous normalization', table))


def run():
    cases = 0
    for n in range(2, 6):
        for perm in permutations(range(n)):
            if any(i == j for i, j in enumerate(perm)):
                continue
            for k, ell in permutations(range(1, n + 1), 2):
                check_cycle(latin_gate(perm, k, ell), k, ell, period(perm))
                cases += 1
    print(f'{cases} Latin-table cycles with verified exact periods')
    # Landau g(9)=20, witnessed by cycles of length 4 and 5.
    perm = (1, 2, 3, 0, 5, 6, 7, 8, 4)
    table = latin_gate(perm, 9, 1)
    check_cycle(table + (table[-1],) * 3, 9, 1, 20)
    print('12 by 9 max/min table, exact period 20')
    for raw in product(range(3), repeat=6):
        matrix = (raw[:3], raw[3:])
        for k, ell in ((1, 1), (2, 1), (2, 2), (3, 2)):
            steps_to_simultaneous(matrix, k, ell)
    print('2,916 compatible rectangular examples reached simultaneous normalization')
    for raw in product(range(2), repeat=9):
        matrix = (raw[:3], raw[3:6], raw[6:])
        for rank in (1, 2, 3):
            steps_to_simultaneous(matrix, rank, rank)
    print('1,536 equal-rank square examples reached simultaneous normalization')
    # The referee's 4 by 3 family at N=50, with one entry per log unit.
    slow = ((51, 51, 57), (58, 57, 0), (50, 54, 0), (8, 7, 53))
    assert steps_to_simultaneous(slow, 1, 2) == 101
    print('compatible ranks (1, 2) reached simultaneous normalization in 101 passes')
    # Row sums followed by column maxima, exact fixed shape at the optimum.
    a = ((Fraction(2), Fraction(1)), (Fraction(1), Fraction(8)))
    u = (2, 1)
    shares = [[x * v / sum(y * w for y, w in zip(row, u))
               for x, v in zip(row, u)] for row in a]
    assert [max(col) for col in zip(*shares)] == [Fraction(4, 5)] * 2
    print('sum/max best worst-column share 4/5')


if __name__ == '__main__':
    run()
