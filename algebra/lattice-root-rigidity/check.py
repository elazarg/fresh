"""Exact finite checks for the translation and square identities."""
from itertools import product


def add(x, y, mod=None):
    if mod is None:
        return tuple(a + b for a, b in zip(x, y))
    return tuple((a + b) % mod for a, b in zip(x, y))


def axes(d, stride):
    return [tuple(sign * stride * (i == j) for i in range(d))
            for j in range(d) for sign in (1, -1)]


def commutator_nullity(d, period, support, steps):
    sites = list(product(range(period), repeat=d))
    columns = {(x, s): i for i, (x, s) in enumerate(product(sites, support))}
    offsets = {add(s, t) for s, t in product(support, steps)}
    prime = 101
    pivots = {}
    for x, u in product(sites, offsets):
        row = {}
        for s, t in product(support, steps):
            if add(s, t) != u:
                continue
            i = columns[add(x, t, period), s]
            j = columns[x, s]
            row[i] = row.get(i, 0) + 1
            row[j] = row.get(j, 0) - 1
        while row:
            i = min(row)
            value = row.pop(i) % prime
            if not value:
                continue
            if i not in pivots:
                inv = pow(value, -1, prime)
                pivots[i] = {k: v * inv % prime for k, v in row.items() if v % prime}
                break
            for k, v in pivots[i].items():
                row[k] = row.get(k, 0) - value * v
    return len(columns) - len(pivots)


def tensor(*factors):
    indices = list(product(range(2), repeat=len(factors)))
    return [[entry(factors, a, b) for b in indices] for a in indices]


def entry(factors, a, b):
    value = 1
    for factor, i, j in zip(factors, a, b):
        value *= factor[i][j]
    return value


def matrix_product(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def check_clifford_square(d):
    ident = [[1, 0], [0, 1]]
    pauli_x = [[0, 1], [1, 0]]
    pauli_y = [[0, -1j], [1j, 0]]
    pauli_z = [[1, 0], [0, -1]]
    zero = (0,) * d
    n = 1 << d
    symbol = {zero: [[0] * n for _ in range(n)]}
    steps = axes(d, 1)
    for j in range(d):
        prefix = [pauli_z] * j
        suffix = [ident] * (d - j - 1)
        a = tensor(*prefix, pauli_x, *suffix)
        b = tensor(*prefix, pauli_y, *suffix)
        for i, k in product(range(n), repeat=2):
            symbol[zero][i][k] -= 2 * a[i][k]
        for s, step in zip((1, -1), steps[2*j:2*j+2]):
            symbol[step] = [[a[i][k] - s * 1j * b[i][k]
                             for k in range(n)] for i in range(n)]
    coeff = {}
    for s, t in product(symbol, repeat=2):
        out = coeff.setdefault(add(s, t), [[0] * n for _ in range(n)])
        term = matrix_product(symbol[s], symbol[t])
        for i, j in product(range(n), repeat=2):
            out[i][j] += term[i][j]
    for step, matrix in coeff.items():
        expected = 8*d if step == zero else -4 if step in steps else 0
        assert all(matrix[i][j] == expected * (i == j)
                   for i, j in product(range(n), repeat=2))


def check_staggered_square(d):
    steps = axes(d, 1)
    for x in product((0, 1), repeat=d):
        coeff = {}
        for i, s in enumerate(steps):
            first = (-1)**sum(x[:i//2]) * (1 if i % 2 else -1) * 1j
            y = add(x, s)
            for j, t in enumerate(steps):
                second = (-1)**sum(y[:j//2]) * (1 if j % 2 else -1) * 1j
                u = add(s, t)
                coeff[u] = coeff.get(u, 0) + first * second
        for step, value in coeff.items():
            expected = 2*d if step == (0,)*d else -1 if step in axes(d, 2) else 0
            assert expected == value


def main():
    wide_support = list(product((-1, 0, 1), repeat=2))
    assert commutator_nullity(2, 5, wide_support, axes(2, 1)) == len(wide_support)
    assert commutator_nullity(2, 6, wide_support, axes(2, 2)) == 4 * len(wide_support)
    for d in range(1, 5):
        check_clifford_square(d)
        check_staggered_square(d)
    print('Two exact commutator ranks and eight square identities passed.')


if __name__ == '__main__':
    main()
