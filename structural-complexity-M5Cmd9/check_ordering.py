"""Check the certificate calculus on every binary expression through seven leaves."""

from functools import cache
from math import comb


def block_product(left, right, series):
    coefficients = [0] * (len(left) + len(right) - 1)
    for i in range(1, len(left)):
        for j in range(1, len(right)):
            ways = left[i] * right[j]
            if series:
                coefficients[i + j] += ways
                coefficients[i + j - 1] += ways
            else:
                coefficients[i + j] += comb(i + j, i) * ways
    return tuple(coefficients)


def jump_distribution(blocks):
    """Compute (1-t)^n C(t/(1-t))/t in the monomial basis."""
    n = len(blocks) - 1
    jumps = [0] * n
    for k in range(1, n + 1):
        for i in range(n - k + 1):
            jumps[k + i - 1] += blocks[k] * comb(n - k, i) * (-1) ** i
    return tuple(jumps)


@cache
def enumerate_extensions(predecessors):
    """Independently enumerate topological orders and tally their compulsory gaps."""
    n = len(predecessors)
    histogram = [0] * n

    def visit(remaining, previous_bit, jumps):
        if not remaining:
            histogram[jumps] += 1
            return
        for x, required in enumerate(predecessors):
            bit = 1 << x
            if remaining & bit and not remaining & required:
                jump = bool(previous_bit and not previous_bit & required)
                visit(remaining ^ bit, bit, jumps + jump)

    visit((1 << n) - 1, 0, 0)
    return tuple(histogram)


def check(max_leaves=7):
    # An expression is represented by the relation it generates and by its C.
    by_size = {1: [((0,), (0, 1))]}
    expressions = orders = 0
    for n in range(2, max_leaves + 1):
        by_size[n] = []
        for a in range(1, n):
            for left_relation, left_blocks in by_size[a]:
                for right_relation, right_blocks in by_size[n - a]:
                    for series in (False, True):
                        prior = (1 << a) - 1 if series else 0
                        shifted = tuple((mask << a) | prior for mask in right_relation)
                        relation = left_relation + shifted
                        blocks = block_product(left_blocks, right_blocks, series)
                        calculated = jump_distribution(blocks)
                        observed = enumerate_extensions(relation)
                        if calculated != observed:
                            raise AssertionError((relation, calculated, observed))
                        by_size[n].append((relation, blocks))
                        expressions += 1
                        orders += sum(observed)
    return expressions, orders


if __name__ == "__main__":
    expressions, orders = check()
    print(f"Verified {expressions:,} expressions with two through seven leaves.")
    print(f"These represent {orders:,} linear extensions across expressions.")
