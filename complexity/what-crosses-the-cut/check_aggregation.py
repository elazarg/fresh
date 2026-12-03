"""Check additive residual formulas against explicit deterministic message alphabets."""

from collections import Counter
from itertools import combinations, product
from math import comb


class Group:
    """Finite abelian group given by a cyclic or binary-vector addition table."""

    def __init__(self, size, binary_vectors=False):
        self.elements = tuple(range(size))
        self.sum = tuple(
            tuple((x ^ y) if binary_vectors else (x + y) % size for y in self.elements)
            for x in self.elements
        )
        self.neg = tuple(row.index(0) for row in self.sum)

    def subset_sum(self, left, right):
        return frozenset(self.sum[a][b] for a in left for b in right)

    def orbit(self, subset):
        return min(tuple(sorted(self.sum[a][g] for a in subset)) for g in self.elements)

    def profile(self, rows):
        offsets = {}
        for row in rows:
            shape = tuple(self.sum[value][self.neg[row[0]]] for value in row)
            offsets.setdefault(shape, set()).add(row[0])
        return Counter(self.orbit(a) for a in offsets.values())


def recover_from_widths(group, widths):
    """Invert the constant-offset probes in increasing order of subset size."""
    universe = frozenset(group.elements)
    shape_count = widths[universe] // len(universe)
    recovered = Counter()
    orbit_types = sorted({group.orbit(b) for b in widths}, key=lambda a: (len(a), a))
    for representative in orbit_types:
        target = frozenset(representative)
        if target == universe:
            recovered[representative] = shape_count - sum(recovered.values())
            continue
        probe = frozenset(group.neg[c] for c in universe - target)
        remainder = len(universe) * shape_count - widths[probe]
        for smaller, multiplicity in recovered.items():
            placements = sum(
                all(group.sum[a][g] in target for a in smaller) for g in universe
            )
            remainder -= multiplicity * placements
        stabilizer = sum(
            all(group.sum[a][g] in target for a in target) for g in universe
        )
        assert remainder >= 0 and remainder % stabilizer == 0
        recovered[representative] = remainder // stabilizer
    return +recovered


def subsets(items, maximum_size):
    for size in range(1, maximum_size + 1):
        yield from combinations(items, size)


def check_orbits(group):
    all_rows = tuple(product(group.elements, repeat=2))
    row_sets = tuple(subsets(all_rows, 2))
    probes = tuple(frozenset(b) for b in subsets(group.elements, len(group.elements)))
    profiles = {rows: group.profile(rows) for rows in row_sets}
    # Two different shapes with independently chosen offset sets exercise
    # every subset size, including duplicate types and the full group.
    mixed = (
        tuple((a, a) for a in first) + tuple((b, group.sum[b][1]) for b in second)
        for first in probes for second in probes
    )
    for rows in (*row_sets, *mixed):
        widths = {
            b: len({
                tuple(group.sum[value][offset] for value in row)
                for offset in b for row in rows
            })
            for b in probes
        }
        assert recover_from_widths(group, widths) == group.profile(rows)

    for left in row_sets:
        for right in row_sets:
            direct = {
                tuple(group.sum[a][b] for a in row_left for b in row_right)
                for row_left in left for row_right in right
            }
            predicted = Counter()
            for a, count_a in profiles[left].items():
                for b, count_b in profiles[right].items():
                    predicted[group.orbit(group.subset_sum(a, b))] += count_a * count_b
            assert group.profile(direct) == predicted
    return len(row_sets) ** 2, len(row_sets) + len(probes) ** 2


def check_repetitions():
    base = ((0, 0), (1, 1), (0, 1))
    for n in range(1, 6):
        independent_y = tuple(product(range(2), repeat=n))
        synchronized_y = ((0,) * n, (1,) * n)
        outputs = [set() for _ in range(5)]
        offset_example = set()
        for choices in product(base + ((4, 4),), repeat=n):
            totals = tuple(
                sum(row[y] for row, y in zip(choices, future)) for future in independent_y
            )
            offset_example.add(totals)
            if (4, 4) in choices:
                continue
            # Evaluation at all-zero and all-one futures already distinguishes
            # ordered tuples of the three available local response functions.
            tuples = tuple(
                tuple(row[y] for row, y in zip(choices, future)) for future in synchronized_y
            )
            shared = tuple(map(sum, tuples))
            rows = (tuples, totals, tuple(v % 2 for v in totals), shared,
                    tuple(v % 2 for v in shared))
            for alphabet, row in zip(outputs, rows):
                alphabet.add(row)
        expected = (3**n, 2**n + n * 2**(n-1), 2**(n+1) - 1,
                    comb(n+2, 2), min(4, 2+n))
        assert tuple(map(len, outputs)) == expected
        # The extra offset 4 produces a genuine polynomial correction at base 1.
        assert len(offset_example) == (2*n - 2) * 2**n + n + 3


def check_delayed_collision():
    for large_offset in range(3, 25):
        totals = {0}
        first_collision = None
        for n in range(1, 2 * large_offset + 1):
            totals = {v + a for v in totals for a in (0, 1, large_offset)}
            pair_count = comb(n + 2, 2)
            if len(totals) < pair_count and first_collision is None:
                first_collision = n
            if n < large_offset:
                assert len(totals) == pair_count
            if n >= large_offset - 2:
                assert len(totals) == large_offset * n + 1 - comb(large_offset - 1, 2)
        assert first_collision == large_offset


if __name__ == "__main__":
    compositions = 0
    inversions = 0
    for group in (Group(2), Group(3), Group(4), Group(4, binary_vectors=True)):
        joined, recovered = check_orbits(group)
        compositions += joined
        inversions += recovered
    check_repetitions()
    check_delayed_collision()
    print(f"{compositions} composition checks and {inversions} probe inversions passed.")
    print("Five widths and an integer-offset exponential polynomial checked for n = 1..5.")
    print("First collisions and both growth formulas checked for M = 3..24.")
