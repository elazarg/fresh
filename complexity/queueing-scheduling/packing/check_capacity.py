"""Exact certificates for the length-dependent LLM capacity calculation.

The default checks use only the standard library. With --solve, also solve the
dual for these examples using the repository's existing SymPy installation.
"""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement


def duration(tokens):
    return 1 + (tokens + 3) // 4


def shapes(max_tokens, max_requests, max_width):
    for count in range(1, min(max_tokens, max_requests) + 1):
        for widths in combinations_with_replacement(range(1, max_width + 1), count):
            if sum(widths) <= max_tokens:
                yield widths


def prompt_prices(prices, max_prompt):
    lower = [Fraction(0)]
    for prompt in range(1, max_prompt + 1):
        lower.append(min(
            prices[j] + lower[prompt - j]
            for j in range(1, min(prompt, len(prices) - 1) + 1)
        ))
    return lower


def certificate(partitions, output_mean, batches):
    # Counts refer to a representative collection of requests. The comparison
    # mixture in the proof turns its supply of width slots into a causal policy.
    prices = [Fraction(0), Fraction(1)] + [Fraction(j + 1, 4) for j in range(2, 9)]
    legal = set(shapes(8, 2, 8))
    for shape in legal:
        assert sum(prices[j] for j in shape) <= duration(sum(shape))

    population = sum(partitions.values())
    demand = Counter({1: population * output_mean})
    prompt_counts = Counter()
    for partition, count in partitions.items():
        prompt_counts[sum(partition)] += count
        for width in partition:
            demand[width] += count

    supply = Counter()
    elapsed = 0
    for shape, count in batches.items():
        assert shape in legal
        for width in shape:
            supply[width] += count
        elapsed += duration(sum(shape)) * count
    assert supply == demand

    lower = prompt_prices(prices, max(prompt_counts))
    law = {p: Fraction(n, population) for p, n in prompt_counts.items()}
    dual = prices[1] * output_mean + sum(law[p] * lower[p] for p in law)
    primal = Fraction(elapsed, population)
    assert dual == primal
    return law, primal


def solve_slots_per_request(prompt_law, output_mean, token_cap, request_cap, batch_time):
    """Solve the finite dual for a positive integer prompt law and rational mean.

    batch_time is a positive, nondecreasing duration by token count. This
    enumerates batch shapes, so it is intended for small instances.
    """
    from sympy.solvers.simplex import linprog

    last = max(prompt_law)
    width_count = min(token_cap, last)
    variables = width_count + last  # slot prices, followed by H(1), ..., H(last)
    rows, limits = [], []
    for batch in shapes(token_cap, request_cap, width_count):
        row = [0] * variables
        for width in batch:
            row[width - 1] += 1
        rows.append(row)
        limits.append(batch_time(sum(batch)))
    for p in range(1, last + 1):
        for width in range(1, min(p, width_count) + 1):
            row = [0] * variables
            row[width_count + p - 1] = 1
            row[width - 1] = -1
            if p > width:
                row[width_count + p - width - 1] = -1
            rows.append(row)
            limits.append(0)

    # linprog minimizes. All variables are nonnegative; the minimum cost of
    # a partition is nonnegative and attainable as H(p) for any price vector.
    objective = [0] * variables
    objective[0] = -output_mean
    for p, mass in prompt_law.items():
        objective[width_count + p - 1] = -mass
    value, solution = linprog(objective, rows, limits)
    assert all(x >= 0 for x in solution)
    assert all(sum(a * x for a, x in zip(row, solution)) <= limit
               for row, limit in zip(rows, limits))
    return Fraction(-value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solve", action="store_true", help="also solve the finite dual LP")
    args = parser.parse_args()
    examples = [
        ({(1,): 1}, 1, {(1, 1): 1}, Fraction(2)),
        ({(3,): 1}, 3, {(1, 1): 1, (1, 3): 1}, Fraction(4)),
        ({(1,): 7, (7, 7, 3): 1}, 3, {(1, 1): 14, (1, 3): 1, (1, 7): 2}, Fraction(9, 2)),
    ]
    for partitions, output_mean, batches, expected in examples:
        law, slots = certificate(partitions, output_mean, batches)
        assert slots == expected
        if args.solve:
            assert solve_slots_per_request(law, output_mean, 8, 2, duration) == slots
        print(f"Prompt law {law}, E[D]={output_mean}, slots/request={slots}, capacity={1/slots}")


if __name__ == "__main__":
    main()
