#!/usr/bin/env python3
"""Exact arity-nine support rank and an integer certificate for signed rank."""

from functools import cache
from itertools import combinations
from math import comb


def canonical_colorings(colors, arity):
    """Fix endpoints 0 and 1 and introduce the remaining labels in order."""
    def extend(prefix, available):
        if len(prefix) == arity:
            yield prefix + (1,)
            return
        for label in range(min(colors, available + 1)):
            yield from extend(prefix + (label,), max(available, label + 1))

    yield from extend((0,), 2)


@cache
def trees(first, last):
    """List proper internal intervals as pairs of bounding prefix vertices."""
    if last == first + 1:
        return ((),)
    return tuple(((first, last),) + left + right
                 for split in range(first + 1, last)
                 for left in trees(first, split)
                 for right in trees(split, last))


def support_rank(colors, arity):
    rows = list(canonical_colorings(colors, arity))
    masks = {}
    for first, last in combinations(range(arity + 1), 2):
        if last == first + 1 or (first, last) == (0, arity):
            continue
        mask = bytearray((len(rows) + 7) // 8)
        for index, labels in enumerate(rows):
            if labels[first] != labels[last]:
                mask[index // 8] |= 1 << (index % 8)
        masks[first, last] = int.from_bytes(mask, 'little')

    basis = {}
    all_trees = trees(0, arity)
    assert len(all_trees) == comb(2 * arity - 2, arity - 1) // arity
    all_rows = (1 << len(rows)) - 1
    kernel = []
    for column, (_, *diagonals) in enumerate(all_trees):
        vector = all_rows
        coefficients = 1 << column
        for edge in diagonals:
            vector &= masks[edge]
        while vector:
            pivot = vector.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = (vector, coefficients)
                break
            old_vector, old_coefficients = basis[pivot]
            vector ^= old_vector
            coefficients ^= old_coefficients
        else:
            kernel.append(tuple(index for index in range(len(all_trees))
                                if coefficients >> index & 1))
    return len(rows), len(basis), len(all_trees), kernel


def signed_weight(tree, labels):
    value = 1
    for first, last in tree:
        value *= (0, 1, -1, -1, 1)[(labels[last] - labels[first]) % 5]
    return value


def signed_test(kernel):
    fixtures = (
        ((0, 3, 4, 4, 4, 1, 2, 3, 4, 1), (0, 1, 3, 2, 4)),
        ((0, 4, 1, 3, 2, 0, 3, 2, 4, 1), (0, 1, 3, 4, 2)),
        ((0, 1, 3, 0, 1, 1, 2, 0, 4, 1), (0, 1, 2, 4, 3)),
        ((0, 4, 1, 1, 3, 1, 0, 3, 0, 1), (0, 1, 4, 3, 2)),
    )
    columns = trees(0, 9)
    pairings = []
    for labels, permutation in fixtures:
        change = tuple(permutation[label] for label in labels)
        entries = []
        for tree in columns:
            delta = signed_weight(tree, labels) - signed_weight(tree, change)
            assert delta % 2 == 0
            entries.append(delta // 2)
        pairings.append(tuple(sum(entries[i] for i in relation) % 2
                              for relation in kernel))
    assert pairings == [(0, 1, 0, 0), (0, 1, 1, 0),
                        (0, 0, 0, 1), (1, 0, 0, 0)]
    print('Signed half-difference row pairings:', pairings)


def main():
    for colors, expected in [(3, 427), (5, 429)]:
        rows, rank, columns, _ = support_rank(colors, 8)
        print(f'q={colors}, arity=8, rows={rows}, rank={rank}/{columns}')
        assert (rank, columns) == (expected, 429)
    rows, rank, columns, kernel = support_rank(5, 9)
    print(f'q=5, arity=9, rows={rows}, rank={rank}/{columns}')
    assert (rows, rank, columns) == (68470, 1426, 1430)
    assert len(kernel) == 4 and all(len(relation) == 16 for relation in kernel)
    assert len(set().union(*map(set, kernel))) == 64
    for relation in kernel:
        print('Support relation, zero-based column indices:', relation)
    universal_rows, universal_rank, _, universal_kernel = support_rank(10, 9)
    assert (universal_rows, universal_rank) == (94828, rank)
    assert universal_kernel == kernel
    print(f'All equality patterns, rows={universal_rows}, rank={universal_rank}/{columns}')
    signed_test(kernel)


if __name__ == '__main__':
    main()
