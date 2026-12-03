"""Verify order collisions and separation by exact labelled-partition counts."""

from fractions import Fraction
from math import prod


def partitions(size):
    """Yield set partitions as tuples of block indices in first-appearance order."""
    if size == 0:
        yield ()
        return
    for partition in partitions(size - 1):
        for block in range(max(partition, default=-1) + 2):
            yield (*partition, block)


def refines(finer, coarser):
    image = {}
    return all(image.setdefault(i, j) == j for i, j in zip(finer, coarser))


def partition_law(seed_count, capacities):
    """Compute the equality partition after maps into the given capacities."""
    all_partitions = tuple(partitions(seed_count))
    block_count = {p: max(p) + 1 for p in all_partitions}
    refinements = {
        p: tuple(q for q in all_partitions if refines(q, p))
        for p in all_partitions
    }
    discrete = tuple(range(seed_count))
    probabilities = {p: Fraction(int(p == discrete)) for p in all_partitions}
    for capacity in capacities:
        probabilities = {
            p: prod(range(capacity - block_count[p] + 1, capacity + 1))
            * sum(
                probabilities[q] / capacity ** block_count[q]
                for q in refinements[p]
            )
            for p in all_partitions
        }
        assert sum(probabilities.values()) == 1
    return probabilities


def total_variation(left, right):
    return sum(abs(p - right[k]) for k, p in left.items()) / 2


def main():
    forward = (7, 4, 10)
    reverse = (10, 4, 7)

    # The output labels are uniform conditional on the equality partition.
    # Thus, for all visible inputs, partition TV equals return-map TV.
    left = partition_law(4, (*forward, 4))
    right = partition_law(4, (*reverse, 4))
    assert left == right
    print("Visible size 4, opposite hidden orders: TV = 0")

    for visible in (5, 6):
        left = partition_law(visible, (4, *forward, visible))
        right = partition_law(visible, (4, *reverse, visible))
        assert left == right
        print(f"Visible size {visible}, shared initial hidden size 4: TV = 0")

    left = partition_law(5, (*forward, 5))
    right = partition_law(5, (*reverse, 5))
    gap = total_variation(left, right)
    assert gap == Fraction(8019, 48020000)
    print(f"Visible size 5, opposite hidden orders: TV = {gap}")


if __name__ == "__main__":
    main()
