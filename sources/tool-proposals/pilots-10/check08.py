#!/usr/bin/env python3
"""Exact finite checks for the observation-horizon and trace-profile constructions."""

from itertools import product
from math import comb
from random import Random


PRIME = 65537


def new_pivot(row, pivots):
    row = list(row)
    for column, value in enumerate(row):
        if not value:
            continue
        if column in pivots:
            row = [(a - value * b) % PRIME for a, b in zip(row, pivots[column])]
        else:
            inverse = pow(value, -1, PRIME)
            pivots[column] = [a * inverse % PRIME for a in row]
            return 1
    return 0


def apply(matrix, vector):
    return tuple(sum(a * b for a, b in zip(row, vector)) % PRIME for row in matrix)


def times(matrix, vector, count):
    for _ in range(count):
        vector = apply(matrix, vector)
    return vector


def basis(size, index):
    return tuple(int(column == index) for column in range(size))


def check_cyclic_and_switched():
    tested = 0
    for state_rank, block_degree in product(range(1, 7), repeat=2):
        dimension = state_rank * block_degree
        transition = tuple(basis(dimension, (i + 1) % dimension) for i in range(dimension))
        witness = basis(dimension, dimension - 1)
        assert [times(transition, witness, j)[0] for j in range(dimension)] == [0] * (dimension - 1) + [1]
        tested += 1

    zero = basis(4, -1)
    a0 = (basis(4, 1), zero, basis(4, 3), zero)
    a1 = (zero, basis(4, 2), zero, zero)
    witness = basis(4, 3)
    for length in range(4):
        detecting = []
        for word in product(range(2), repeat=length):
            state = witness
            for mode in word:
                state = apply((a0, a1)[mode], state)
            if state[0]:
                detecting.append(word)
        assert detecting == ([(0, 1, 0)] if length == 3 else [])

    def right_multiply(row, matrix):
        return tuple(sum(a * b for a, b in zip(row, col)) % PRIME for col in zip(*matrix))

    rng = Random(188)
    for dimension, mode_count in product(range(1, 7), (1, 2, 3)):
        matrices = tuple(tuple(tuple(rng.randrange(3) for _ in range(dimension))
                               for _ in range(dimension)) for _ in range(mode_count))
        output = (1,) + (0,) * (dimension - 1)
        rows = [output]
        pivots = {}
        for length in range(dimension + 2):
            before = len(pivots)
            for row in rows:
                new_pivot(row, pivots)
            if length >= dimension:
                assert len(pivots) == before
            rows = [right_multiply(row, mode) for row in rows for mode in matrices]
    print(f'{tested} cyclic delays, 1 strict switching witness, 18 all-word rank checks')


def weak_compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in weak_compositions(total - first, parts - 1):
            yield (first,) + tail


def check_commuting_vandermonde():
    generator = 3
    assert pow(generator, (PRIME - 1) // 2, PRIME) == PRIME - 1
    for modes, depth in product(range(1, 5), range(5)):
        dimension = comb(depth + modes, modes)
        pivots = {}
        nodes = set()
        for layer in range(depth + 1):
            start = len(pivots)
            for alpha in weak_compositions(layer, modes):
                exponent = sum(a * (depth + 1) ** i for i, a in enumerate(alpha))
                node = pow(generator, -exponent, PRIME)
                assert node not in nodes
                nodes.add(node)
                assert new_pivot([pow(node, i, PRIME) for i in range(dimension)], pivots)
            assert len(pivots) - start == comb(layer + modes - 1, modes - 1)
        assert len(pivots) == dimension
    print('20 exact commuting Vandermonde blocks')


def check_tree_permutations():
    for modes, depth in product(range(1, 5), range(5)):
        levels = [[()]]
        for _ in range(depth):
            levels.append([v + (mode,) for v in levels[-1] for mode in range(modes)])
        vertices = [v for level in levels for v in level]
        permutations = []
        for mode in range(modes):
            action = {v: v[:-1] for v in vertices if v and v[-1] == mode}
            available_sources = [v for v in vertices if v not in action]
            unused_targets = [v for v in vertices if v not in action.values()]
            for source, target in zip(available_sources, unused_targets):
                assert len(source) <= len(target) + 1
                action[source] = target
            assert set(action) == set(action.values()) == set(vertices)
            permutations.append(action)
        known = {()}
        for distance in range(1, depth + 1):
            known |= {v for v in vertices if any(action[v] in known for action in permutations)}
            assert known == {v for v in vertices if len(v) <= distance}
    print('20 exact finite tree blocks')


if __name__ == '__main__':
    check_cyclic_and_switched()
    check_commuting_vandermonde()
    check_tree_permutations()
