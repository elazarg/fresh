#!/usr/bin/env python3
"""Independent exact checks for the four paired mathematics proposals."""
from functools import cache
from itertools import combinations, product
from math import comb
from fractions import Fraction
from random import Random


@cache
def intervals(first, last):
    if last == first + 1:
        return (frozenset(),)
    return tuple(
        left | right | {(first, last)}
        for middle in range(first + 1, last)
        for left in intervals(first, middle)
        for right in intervals(middle, last)
    )


def proper_three_coloring(edges, arity):
    colors = [None] * (arity + 1)
    colors[0], colors[arity] = 0, 1

    def color(first, last):
        if last == first + 1:
            return
        (middle,) = [
            vertex for vertex in range(first + 1, last)
            if (middle_is_boundary(first, vertex) or (first, vertex) in edges)
            and (middle_is_boundary(vertex, last) or (vertex, last) in edges)
        ]
        colors[middle] = 3 - colors[first] - colors[last]
        color(first, middle)
        color(middle, last)

    color(0, arity)
    assert all(colors[i] != colors[j] for i, j in edges)
    return colors


def middle_is_boundary(start, end):
    return end - start == 1


def character_table(prime):
    return tuple(
        0 if value == 0 else (1 if pow(value, (prime - 1) // 2, prime) == 1 else -1)
        for value in range(prime)
    )


def weight(field, edges, colors):
    value = 1
    for i, j in edges:
        value *= field[(colors[j] - colors[i]) % len(field)]
    return value


def check_separation():
    prime = 5
    field = character_table(prime)
    count = 0
    for arity in range(2, 8):
        all_trees = intervals(0, arity)
        assert len(all_trees) == comb(2 * arity - 2, arity - 1) // arity
        for left in all_trees:
            base = proper_three_coloring(left, arity)
            for right in all_trees:
                if left == right:
                    continue
                first, last = min(right - left)
                colors = base.copy()
                colors[first] = colors[last] = 3
                assert weight(field, left, colors) in (-1, 1)
                assert weight(field, right, colors) == 0
                count += 1
    print(f'four-color separation verified on {count:,} ordered pairs, through arity 7')


def check_small_gram():
    field7 = character_table(7)
    assert sum(field7[y * (y - 1) * (y - 3) % 7] for y in range(7)) == -4
    for prime in (3, 5):
        for arity in range(2, 6):
            vertices = tuple(product(range(prime), repeat=arity))
            for edges in intervals(0, arity):
                forks = sum(
                    any((first, k) in edges and (k, last) in edges
                        for k in range(first + 1, last))
                    for first, last in edges
                )
                support = sum(
                    all(labels[i] != labels[j] for i, j in edges)
                    for labels in ((0,) + row for row in vertices)
                )
                assert (
                    Fraction(support, prime ** arity)
                    == Fraction(prime - 1, prime) ** (arity - 1 - forks)
                       * Fraction(prime - 2, prime - 1) ** forks
                )
    for prime in (3, 5, 7, 11, 31):
        field = character_table(prime)
        left, right = intervals(0, 3)
        lhs = rhs = overlap = 0
        for labels in product(range(prime), repeat=3):
            colors = (0,) + labels
            lval, rval = weight(field, left, colors), weight(field, right, colors)
            lhs += lval ** 2
            rhs += rval ** 2
            overlap += lval * rval
        assert lhs == rhs == prime * (prime - 1) ** 2 and overlap == 0
    print('arity 3 Gram verified at primes 3, 5, 7, 11, 31')


def mod2_support_rank(prime, arity):
    # Fix s_0 = 0 and s_m = 1 by the common affine covariance.
    internal = tuple(product(range(prime), repeat=arity - 1))
    masks = {}
    for first, last in combinations(range(arity + 1), 2):
        if last == first + 1 or (first == 0 and last == arity):
            continue
        mask = bytearray((len(internal) + 7) // 8)
        for row, labels in enumerate(internal):
            a = 0 if first == 0 else labels[first - 1]
            b = 1 if last == arity else labels[last - 1]
            if a != b:
                mask[row // 8] |= 1 << (row % 8)
        masks[first, last] = int.from_bytes(mask, 'little')
    basis = {}
    all_trees = intervals(0, arity)
    for edges in all_trees:
        vector = (1 << len(internal)) - 1
        for edge in edges - {(0, arity)}:
            vector &= masks[edge]
        while vector:
            pivot = vector.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = vector
                break
            vector ^= basis[pivot]
    return len(basis), len(all_trees)


def check_small_ranks():
    for prime, maximum in ((3, 10), (5, 8)):
        for arity in range(2, maximum + 1):
            rank, columns = mod2_support_rank(prime, arity)
            if prime == 5 or arity <= 7:
                assert rank == columns
            elif arity == 8:
                assert (rank, columns) == (427, 429)
            print(f'q={prime}, m={arity}: support rank mod 2 {rank:,}/{columns:,}')
    first_dimension_obstruction = min(
        arity for arity in range(1, 20)
        if comb(2 * arity - 2, arity - 1) // arity > 3 ** (arity - 1)
    )
    assert first_dimension_obstruction == 18


@cache
def partitions(total, largest):
    if total == 0:
        return ((),)
    return tuple(
        (part,) + rest
        for part in range(min(total, largest), 1 - 1, -1)
        for rest in partitions(total - part, part)
    )


def cdf_powers(parts):
    total = sum(parts)
    return tuple(sum(min(part, cutoff) for part in parts) - total
                 for cutoff in range(total + 1))


def check_group_profiles():
    count = 0
    for total in range(4, 24):
        signatures = set()
        for parts in partitions(total, total):
            powers = cdf_powers(parts)
            censored = tuple(power if power >= 3 - total else None for power in powers)
            assert censored not in signatures
            signatures.add(censored)
            differences = tuple(b-a for a,b in zip(powers, powers[1:])) + (0,)
            recovered = tuple(
                cutoff
                for cutoff in range(total, 0, -1)
                for _ in range(differences[cutoff - 1] - differences[cutoff])
            )
            assert recovered == parts
            count += 1
        a, b = cdf_powers((total - 2, 2)), cdf_powers((total - 2, 1, 1))
        assert [i for i, (x, y) in enumerate(zip(a, b)) if x != y] == [1]
        for p in (2, 3, 7):
            A, B = [[Fraction(p) ** x for x in exp] for exp in (a, b)]
            pa, pb = [[x[0]] + [v-u for u,v in zip(x, x[1:])] for x in (A, B)]
            assert sum(abs(u-v) for u,v in zip(pa,pb)) / 2 == Fraction(p-1) * Fraction(p) ** (2-total)
    print(f'censored p-group signature verified on {count:,} types through N=23')


def check_leak_board():
    for alpha in (Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(1)):
        for optimizing, sign in ((min, -1), (max, 1)):
            def step(x, old):
                values = old(x-1), old(x+1)
                return alpha * optimizing(values) + (1-alpha) * sum(values) / 2
            assert step(0, lambda x: step(x, abs)) == 1 + sign * alpha
    print('two-step game fixtures verified in exact rational arithmetic')


if __name__ == '__main__':
    check_separation()
    check_small_gram()
    check_small_ranks()
    check_group_profiles()
    check_leak_board()
