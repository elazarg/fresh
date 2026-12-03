from functools import reduce
from itertools import combinations
from math import inf
from operator import xor


def subset_sum(values):
    return reduce(xor, values, 0)


def columns_for(labels):
    # The lowest syndrome bit is the direction of the shift.
    return [2 * label + bit for label in labels for bit in (0, 1)]


def relation_length(labels):
    for size in range(2, len(labels) + 1, 2):
        if any(subset_sum(group) == 0 for group in combinations(labels, size)):
            return size
    return inf


def visible_depths(labels):
    columns = columns_for(labels)
    visible = []
    for depth in range(len(columns) + 1):
        syndromes = {subset_sum(group) for group in combinations(columns, depth)}
        if syndromes != {value ^ 1 for value in syndromes}:
            visible.append(depth)
    return visible


def check_formula(labels):
    cutoff = relation_length(labels)
    count = 2 * len(labels)
    expected = [
        depth
        for depth in range(0, count + 1, 2)
        if min(depth, count - depth) < cutoff
    ]
    observed = visible_depths(labels)
    assert observed == expected, (labels, cutoff, observed, expected)
    return observed


def check_eight_bit_worlds():
    columns = columns_for(range(4))
    worlds = [set(), set()]
    for state in range(1 << len(columns)):
        syndrome = subset_sum(
            column for bit, column in enumerate(columns) if state & (1 << bit)
        )
        if syndrome in (0, 1):
            worlds[syndrome].add(state)
    assert [len(world) for world in worlds] == [32, 32]

    visible = []
    for depth in range(len(columns) + 1):
        masks = [
            subset_sum(1 << bit for bit in flipped)
            for flipped in combinations(range(len(columns)), depth)
        ]
        first, second = [{state ^ mask for state in world for mask in masks} for world in worlds]
        if first != second:
            visible.append(depth)
    assert visible == check_formula(range(4)) == [0, 2, 6, 8]
    print(f"Eight-bit example: visible at {visible}")


def main():
    check_eight_bit_worlds()
    for size in range(1, 9):
        for labels in combinations(range(8), size):
            check_formula(labels)
    print("Verified all 255 nonempty sets of labels in F_2^3.")

    for cutoff in (4, 6, 8):
        units = [1 << bit for bit in range(cutoff - 2)]
        labels = [0, *units, subset_sum(units), 1 << (cutoff - 2)]
        assert relation_length(labels) == cutoff
        print(f"Cutoff {cutoff}, with one added independent label: {check_formula(labels)}")

    independent = [0, 1, 2, 4]
    assert relation_length(independent) == inf
    print(f"No even relation: {check_formula(independent)}")


if __name__ == "__main__":
    main()
