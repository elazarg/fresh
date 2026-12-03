"""Construct a positive 20 by 20 table, represented by its base-two integer logs."""

import csv
from functools import lru_cache
from itertools import combinations, product
from math import lcm
from pathlib import Path

from check import polish


def register_step(word, degree=9, feedback=17):
    """Multiply by X modulo X^degree + feedback over F_2."""
    carry = word >> (degree - 1)
    return ((word << 1) & ((1 << degree) - 1)) ^ (feedback if carry else 0)


def terms_for(bit, rail, degree, feedback):
    if bit and (feedback >> bit) & 1:
        return [((bit - 1, b), (degree - 1, rail ^ b)) for b in (0, 1)]
    return [(((bit - 1) % degree, rail),)]


def build_table(degree=9, feedback=17, banks=1):
    outputs = [(bit, rail, terms_for(bit, rail, degree, feedback))
               for bit in range(degree) for rail in (0, 1)]
    return build_from_terms(outputs, banks)


def build_from_terms(outputs, banks):
    # One row (term) and one duplicate output column per clause.
    slots = []
    terms = []
    for bit, rail, clauses in outputs:
        for clause in clauses:
            slots.append((bit, rail))
            terms.append(clause)

    matrix = []
    bank_size = len(slots)
    assert banks in (1, 2)
    for i in range(banks * bank_size):
        bank, local_i = divmod(i, bank_size)
        dest, term = slots[local_i], terms[local_i]
        writers = [bank * bank_size + j for j, label in enumerate(slots) if label == dest]
        read_bank = (bank + 1) % banks
        readers = [read_bank * bank_size + slots.index(label) for label in term]
        sacrificial = bank * bank_size + (local_i + 2) % bank_size
        assert sacrificial not in writers + readers
        assert set(writers).isdisjoint(readers)
        row = [12] * (banks * bank_size)
        for j in readers:
            row[j] = 9
        for j in writers:
            row[j] = 3
        row[sacrificial] = 0
        if len(writers) == 1:
            row[row.index(12)] = 6
        matrix.append(tuple(row))
    return slots * banks, tuple(matrix)


def encode(slots, word):
    return tuple(int(((word >> bit) & 1) == rail) for bit, rail in slots)


def levels_for_ranks(base, ranks):
    if ranks == (4, 2):
        return base
    assert ranks == (3, 1)
    return tuple(tuple(12 if x == 0 else x for x in row) for row in base)


def matrix_step(base, offsets, ranks=(4, 2)):
    raw = tuple(tuple(x + off for x, off in zip(row, offsets)) for row in base)
    return polish(raw, *ranks)


@lru_cache(maxsize=None)
def permutation_orders(n, largest):
    if n == 0:
        return {1}
    return {lcm(k, smaller)
            for k in range(1, min(largest, n) + 1)
            for smaller in permutation_orders(n - k, k)}


def check_register(degree, feedback, banks, ranks):
    slots, base = build_table(degree, feedback, banks)
    base = levels_for_ranks(base, ranks)
    word = 1
    first = matrix_step(base, encode(slots, word), ranks)
    table = first
    seen_words = set()
    for _ in range((1 << degree) - 1):
        assert word and word not in seen_words
        seen_words.add(word)
        next_word = register_step(word, degree, feedback)
        # Row differences decode outgoing rails and eliminate the shared drift.
        differences = tuple(x - a for x, a in zip(table[0], base[0]))
        assert tuple(x - min(differences) for x in differences) == encode(slots, next_word)
        word = next_word
        table = polish(table, *ranks)
        assert table == matrix_step(base, encode(slots, word), ranks)
    assert table == first and word == 1
    return len(slots)


@lru_cache(maxsize=32)
def binary_clauses(mask, rail):
    """Find at most two clauses for a particular output rail of a binary truth table."""
    literals = list(product((0, 1), repeat=2))
    terms = [(lit,) for lit in literals] + list(combinations(literals, 2))
    for length in (1, 2):
        for chosen in combinations(terms, length):
            for word in range(4):
                truth = any(all(((word >> bit) & 1) == b for bit, b in term) for term in chosen)
                if truth != (((mask >> word) & 1) == rail):
                    break
            else:
                return chosen
    raise AssertionError((mask, rail))


def check_binary_gates(ranks):
    for mask in range(16):
        outputs = [(0, b, binary_clauses(mask, b)) for b in (0, 1)]
        outputs.extend((1, b, [((1, b),)]) for b in (0, 1))
        slots, base = build_from_terms(outputs, 2)
        base = levels_for_ranks(base, ranks)
        half = len(slots) // 2
        observer = slots.index((1, 0))
        positive = slots.index((0, 1), half)
        negative = slots.index((0, 0), half)
        assert base[observer][positive] == base[observer][negative] == 12
        for word in range(4):
            table = matrix_step(base, encode(slots, word), ranks)
            differences = tuple(x - a for x, a in zip(table[0], base[0]))
            actual = tuple(x - min(differences) for x in differences)
            next_bit = (mask >> word) & 1
            assert actual == encode(slots, (word & 2) | next_bit)
            assert (table[observer][positive] > table[observer][negative]) == bool(next_bit)


def main():
    slots, base = build_table()
    levels = levels_for_ranks(base, (3, 1))
    cycle_start = matrix_step(levels, encode(slots, 1), (3, 1))
    with Path(__file__).with_name("period-511.csv").open(newline="") as data:
        assert list(csv.reader(data)) == [[str(2**x) for x in row] for row in cycle_start]
    assert max(permutation_orders(20, 20)) == 420
    for ranks in ((4, 2), (3, 1)):
        assert check_register(9, 17, 1, ranks) == 20
        print(f'20 by 20 table, ranks {ranks}: 511 distinct full-pass states; Landau g(20)=420')
        for degree, feedback in ((2, 3), (3, 3), (4, 3), (5, 5), (8, 29)):
            assert check_register(degree, feedback, 2, ranks) <= 8 * degree
        check_binary_gates(ranks)
        print(f'Ranks {ranks}: all binary gates and marked comparisons on all inputs verified')
        print(f'Ranks {ranks}: complete two-bank matrix orbits checked at degrees 2, 3, 4, 5 and 8')


if __name__ == '__main__':
    main()
