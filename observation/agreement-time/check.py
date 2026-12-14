"""Exact checks for reconstruction from the first agreement time."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, prod


def multiply_one_minus(poly, degree):
    result = poly.copy()
    for exponent, coefficient in poly.items():
        result[exponent + degree] -= coefficient
    return result


def clock_from_lists(first, second, rates):
    """Sum over the set of labels still uncalled, with x = exp(-t)."""
    tail = Counter()
    for mask in range(1 << len(rates)):
        unseen = {i for i in range(len(rates)) if mask & (1 << i)}
        if [i for i in first if i in unseen] == [i for i in second if i in unseen]:
            continue
        term = Counter({sum(rates[i] for i in unseen): 1})
        for i, rate in enumerate(rates):
            if i not in unseen:
                term = multiply_one_minus(term, rate)
        tail.update(term)
    return tail


def clock_from_edges(edges, rates):
    """Inclusion-exclusion over unresolved pair disagreements."""
    tail = Counter()
    for size in range(1, len(edges) + 1):
        sign = (-1) ** (size + 1)
        for chosen in combinations(edges, size):
            vertices = {v for edge in chosen for v in edge}
            tail[sum(rates[i] for i in vertices)] += sign
    return tail


def check_decoder():
    rates = (1, 2, 4, 6)
    orders = list(permutations(range(4)))
    pairs = sorted(combinations(range(4), 2), key=lambda p: sum(rates[i] for i in p))
    assert len({rates[i] + rates[j] for i, j in pairs}) == len(pairs)
    for first in orders:
        for second in orders:
            tail = clock_from_lists(first, second, rates)
            decoded = set()
            for i, j in pairs:
                degree = rates[i] + rates[j]
                difference = tail[degree] - clock_from_edges(decoded, rates)[degree]
                assert difference in (0, 1)
                if difference:
                    decoded.add((i, j))
            expected = {(i, j) for i, j in pairs if
                        (first.index(i) - first.index(j)) *
                        (second.index(i) - second.index(j)) < 0}
            assert decoded == expected
    assert clock_from_lists((0, 1, 2, 3), (1, 2, 3, 0), rates)[7] == 0
    print("Recovered every disagreement in all 576 ordered pairs of four-name lists.")

    # For this known first order, two pairs have equal rate sum but all means differ.
    means = set()
    for order in orders:
        tail = clock_from_lists((0, 1, 2, 3), order, (1, 2, 3, 4))
        means.add(sum(Fraction(c, degree) for degree, c in tail.items() if c))
    assert len(means) == 24
    print("With the first list fixed, rates (1, 2, 3, 4) yield 24 distinct means.")


def first_completed_block_rank(sizes):
    """Reveal uniform draws by rank. Count k-subsets with every block incomplete."""
    total = sum(sizes)
    counts = [1]
    for size in sizes:
        extended = [0] * (len(counts) + size - 1)
        for take in range(size):
            choices = comb(size, take)
            for j, count in enumerate(counts):
                extended[take + j] += choices * count
        counts = extended
    counts.extend([0] * (total + 1 - len(counts)))
    tail = [Fraction(count, comb(total, k)) for k, count in enumerate(counts)]
    weights = [a - b for a, b in zip(tail, tail[1:])]
    assert min(weights) >= 0 and sum(weights) == 1
    return weights


def rank_by_inclusion_exclusion(sizes):
    """Count reveals where a union of specified blocks finishes at rank k."""
    total = sum(sizes)
    counts = [0] * (total + 1)
    for length in range(1, len(sizes) + 1):
        sign = (-1) ** (length + 1)
        for blocks in combinations(sizes, length):
            size = sum(blocks)
            for k in range(size, total + 1):
                # Select the last label of the union and k-size outside labels.
                counts[k] += sign * size * comb(total - size, k - size)
    return [Fraction(counts[k], k * comb(total, k)) for k in range(1, total + 1)]


def check_ten_names():
    marks = (0, 1, 2, 4, 7, 12, 20, 29, 38, 52)
    assert len({a + b for a, b in combinations(marks, 2)}) == 45
    first = ((0, 7), (1, 8), (2, 9), (3, 5), (4, 6))
    second = ((0, 6), (1, 9), (2, 8), (3, 7), (4, 5))
    assert set(first).isdisjoint(second)
    distributions = []
    for matching in (first, second):
        assert sorted(i for pair in matching for i in pair) == list(range(10))
        sizes = [104 + marks[i] + marks[j] for i, j in matching]
        assert sum(sizes) == 685
        rank = first_completed_block_rank(sizes)
        assert rank == rank_by_inclusion_exclusion(sizes)
        distributions.append(rank)
    first_rank, second_rank = distributions
    # Round each nonnegative summand upwards before adding, to bound the
    # divergence without forming a common denominator across 685 ranks.
    scale = 10**16
    upper_units = 0
    for p, q in zip(first_rank, second_rank):
        if p == 0:
            assert q == 0
            continue
        term = scale * (q - p)**2 / p
        upper_units += -(-term.numerator // term.denominator)
    assert upper_units < scale // 10**8
    print(f"Ten-name rank chi-square divergence <= {upper_units}/{scale} < 1e-8.")
    # e^x <= 1 + x + x^2/(2(1-x/3)) for 0 <= x < 3, by the Taylor series.
    x = Fraction(36_000_000, 10**8)
    assert 1 + x + x*x / (2 * (1 - x/3)) < Fraction(13, 9)
    print("36,000,000 independent times still give total variation below 1/3.")

    rates = [1 if i in (0, 7) else 2 for i in range(10)]
    x = Fraction(1, 2)
    early = [prod(1 - x**(rates[i] + rates[j]) for i, j in matching)
             for matching in (first, second)]
    assert early == [Fraction(151875, 262144), Fraction(165375, 262144)]
    # Decide B if at least 46 of 75 clicks arrive before the deadline.
    for probability, wrong_counts in zip(early, (range(46, 76), range(46))):
        error = sum(comb(75, k) * probability**k * (1 - probability)**(75-k)
                    for k in wrong_counts)
        assert error < Fraction(1, 3)
        print(f"After retuning, 75 clicks give error {float(error):.6f} for p={probability}.")


if __name__ == "__main__":
    check_decoder()
    check_ten_names()
