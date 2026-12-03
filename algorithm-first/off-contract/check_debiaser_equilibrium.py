"""Exact counter bounds from literal two-stage filtering on small hidden chains."""
from fractions import Fraction as F
from itertools import product
from math import prod

from check_debiaser import stationary


def cascade(matrix, labels):
    n = len(labels)
    states = list(product(range(n), (None, 0, 1)))
    index = {state: i for i, state in enumerate(states)}
    trans = [[F(0)] * len(states) for _ in states]
    rewards = [[F(0), F(0)] for _ in states]
    for i, (last, pending) in enumerate(states):
        for x, y in product(range(n), repeat=2):
            mass = matrix[last][x] * matrix[x][y]
            after = pending
            if labels[x] != labels[y]:
                rewards[i][0] += mass
                if pending is None:
                    after = labels[x]
                else:
                    rewards[i][1] += mass * (pending != labels[x])
                    after = None
            trans[i][index[y, after]] += mass
    pi = stationary(trans)
    return tuple(sum(p * r[j] for p, r in zip(pi, rewards)) / 2 for j in (0, 1))


def spin_kernel(weights, lag):
    flips = [(1 - F(1, 2 ** (w * lag))) / 2 for w in weights]
    states = range(2 ** len(weights))
    return [[prod(p if (i ^ j) & (1 << k) else 1 - p for k, p in enumerate(flips))
             for j in states] for i in states]


def main():
    tests = 0
    for weights in ((1, 2), (1, 1), (1, 2, 4)):
        p = spin_kernel(weights, 1)
        two = spin_kernel(weights, 2)
        n = len(p)
        # Complementing the observed labels leaves the rewards identical.
        masks = range(1, 1 << (n - 1)) if n == 4 else (1, 3, 5, 7, 15, 23, 27, 51, 85, 105)
        for mask in masks:
            label = [(mask >> i) & 1 for i in range(n)]
            r, second = cascade(p, label)
            z = second / r
            r_two = sum(two[i][j] for i, j in product(range(n), repeat=2)
                        if label[i] != label[j]) / (2 * n)
            bound = r_two / (2 * (r + r_two))
            assert F(1, 4) <= z <= bound <= (1 - 2 * r) / (3 - 4 * r)
            exits = [sum(w for k, w in enumerate(weights) if label[i] != label[i ^ (1 << k)])
                     for i in range(n)]
            autonomous = all(len({exits[i] for i in range(n) if label[i] == j}) == 1 for j in (0, 1))
            assert (z == bound) == autonomous
            tests += 1

    ring = [[F((41, 27, 9, 3)[(j - i) % 4], 80) for j in range(4)] for i in range(4)]
    r, second = cascade(ring, (0, 0, 1, 1))
    assert (r, second / r) == (F(3, 20), F(41, 132))
    print(f'{tests} reversible readouts verified, including the exact two-cadence equality test.')
    print('Directed ring exceeds the one-cadence bound by', second / r - (1 - 2*r)/(3 - 4*r))


if __name__ == '__main__':
    main()
