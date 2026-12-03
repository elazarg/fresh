"""Finite checks for the modular trace argument in seed_traces.md."""

from itertools import combinations, product
from math import comb


def partitions(cards, size):
    if not cards:
        yield ()
        return
    for rest in combinations(cards[1:], size - 1):
        cell = (cards[0],) + rest
        remainder = tuple(card for card in cards if card not in cell)
        for tail in partitions(remainder, size):
            yield (cell,) + tail


def rank_mod_prime(rows, prime):
    pivots = {}
    for row in rows:
        row = list(row)
        for column in range(len(row)):
            value = row[column]
            if value == 0:
                continue
            if column in pivots:
                reduce_by = pivots[column]
                row = [(a - value * b) % prime for a, b in zip(row, reduce_by)]
            else:
                inverse = pow(value, -1, prime)
                pivots[column] = [(entry * inverse) % prime for entry in row]
                break
    return len(pivots)


def check_context_kernel(cards, size, contexts, cells, tests):
    # These context sums vanish for each difference of two object indicators.
    # The last function gives affine constant 1 by compensating at object 0.
    num_cells = len(contexts[0])
    functions = [
        [(int(i in cell) - int(0 in cell)) % size for cell in cells]
        for i in cards[1:]
    ]
    functions.append([(1 - num_cells * (0 in cell)) % size for cell in cells])
    indices = {cell: index for index, cell in enumerate(cells)}
    for function, constant in zip(functions, [0] * (len(cards) - 1) + [1]):
        assert all(sum(function[indices[cell]] for cell in context) % size == 0
                   for context in contexts)
        assert all(sum(function[indices[cell]] for cell in test) % size == constant
                   for test in tests)

    # This also checks that the functions span the kernel in these two cases.
    context_rows = ([int(cell in context) for cell in cells] for context in contexts)
    assert rank_mod_prime(context_rows, size) + rank_mod_prime(functions, size) == len(cells)


def check_two_round_selector(cells, contexts, tests, size):
    # The first star at 0 branches according to whether its cell contains 1.
    # If the second cell contains both possible centers, use a different first
    # star there. This keeps one selection per context pair.
    selector = set()
    for first, second in product(cells, repeat=2):
        if 0 in second and 1 in second:
            selected = 2 in first
        else:
            second_center = int(1 in first)
            selected = 0 in first and second_center in second
        if selected:
            selector.add((first, second))

    assert all(sum(pair in selector for pair in product(first, second)) == 1
               for first, second in product(contexts, repeat=2))
    traces = {sum(pair in selector for pair in product(first, second))
              for first, second in product(tests, repeat=2)}
    assert 0 in traces and len(traces) > 1
    assert all(trace % size == 0 for trace in traces)
    return traces


def check_case(k, q):
    cards = tuple(range(k * q))
    cells = tuple(combinations(cards, q))
    contexts = tuple(partitions(cards, q))
    tests = tuple(tuple(combinations(objects, q)) for objects in combinations(cards, q + 1))
    assert len(tests) == comb(k * q, q + 1)
    check_context_kernel(cards, q, contexts, cells, tests)
    traces = check_two_round_selector(cells, contexts, tests, q)
    print(f"k={k}, q={q}: checked kernel and all test products, traces {sorted(traces)}")


if __name__ == "__main__":
    check_case(4, 2)
    check_case(3, 3)
