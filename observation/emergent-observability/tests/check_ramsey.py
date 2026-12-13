"""Exact integer truth tables and Walsh tests for overlapping quotient maps."""
from itertools import combinations, product

import numpy as np


def cube(n):
    return np.array(list(product((-1, 1), repeat=n)), dtype=np.int64).T


def homogeneous(values, x, degree):
    # Project onto the target degree and compare squared norms.
    coeff = np.array([np.prod(x[list(s)], axis=0) @ values.T
                      for s in combinations(range(len(x)), degree)])
    assert np.all(abs(values) == 1)
    assert np.all((coeff**2).sum(axis=0) == values.shape[1]**2)


def flips(tables, n):
    indices = np.arange(2**n)
    return np.array([(tables != tables[:, indices ^ (1 << i)]).sum(axis=1)
                     for i in reversed(range(n))])


def ordered_type(row, counts):
    # Fix irrelevant inputs to -1, retaining lexicographic order.
    unused = sum(1 << i for i, count in enumerate(reversed(counts)) if count == 0)
    active = row[(np.arange(len(row)) & unused) == 0]
    return tuple(active * active[0])


def quadratic_signs():
    # Enumerate all truth tables on four variables up to negation.
    x = cube(4)
    other = cube(15).T
    signs = np.column_stack((np.ones(len(other), dtype=np.int64), other))
    quadratic = np.array([x[i]*x[j] for i, j in combinations(range(4), 2)])
    coeff = signs @ quadratic.T
    return signs[(coeff**2).sum(axis=1) == 16**2]


def shared(a, b, c, d):
    f = (a*b+b*c+c*d-d*a)//2
    return [f, f*a*b*c*d]


def verify(x, y, signs):
    for r in range(1, 5):
        vals = np.array([np.prod(y[list(s)], axis=0) for s in combinations(range(4), r)])
        homogeneous(vals, x, 2*r)
    indices = (np.array([8, 4, 2, 1]) @ ((y+1)//2))
    pullbacks = signs[:, indices]
    homogeneous(pullbacks, x, 4)
    counts = flips(pullbacks, 8)
    assert np.array_equal(counts*16, flips(y, 8) @ flips(signs, 4))
    types = {ordered_type(row, c) for row, c in zip(pullbacks, counts.T)}
    assert len(types) >= 13
    return len(types)


def error_gap():
    # rho = 1/2, s = 1. Inspect all 4^8 maps from three bits to two.
    x = cube(3)
    maps = np.arange(4**8)[:, None] // (4**np.arange(8)) % 4
    # Weights multiply by 3 for each unchanged bit, denominator 4^3.
    inputs = 3 ** ((x[:, :, None] == x[:, None, :]).sum(axis=0))
    y = cube(2)
    target = 4 * 3 ** ((y[:, :, None] == y[:, None, :]).sum(axis=0))
    distance = sum(abs((maps == label) @ inputs - target[maps, label])
                   for label in range(4)).max(axis=1)
    # Total variation has denominator 128. The theorem gives 1/64.
    assert np.count_nonzero(distance == 0) == 24
    assert min(distance[distance > 0]) == 12
    assert distance[np.all(maps == [3, 3, 2, 1, 2, 1, 0, 0], axis=1)].item() == 12
    print("Three bits to two, smallest positive TV:", min(distance[distance > 0]), "/128")


if __name__ == '__main__':
    signs = quadratic_signs()
    assert len(signs) == 18
    assert len({ordered_type(row, c) for row, c in zip(signs, flips(signs, 4).T)}) == 13
    x = cube(8)
    for last, expected in [(shared(*x[4:]), 17), ([x[4]*x[5], x[6]*x[7]], 15)]:
        y = np.array(shared(*x[:4]) + last)
        assert verify(x, y, signs) == expected
        print("Speed two, ordered pullback types on eight inputs:", expected)
    error_gap()
