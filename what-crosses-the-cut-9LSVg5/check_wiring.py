"""Finite checks of sharing tests, saturation bounds and a promise product."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb


def subsets(size):
    return [frozenset(i for i in range(size) if mask & (1 << i))
            for mask in range(1, 1 << size)]


def test_shared_future():
    checks = 0
    for size, xor in [(5, False), (8, True)]:
        def add(a, b):
            return a ^ b if xor else (a + b) % size

        def neg(a):
            return a if xor else (-a) % size

        def addsets(a, b):
            return {add(x, y) for x in a for y in b}

        universe = set(range(size))
        for left, right in combinations(subsets(size), 2):
            if len(left) != len(right):
                continue
            if any({add(x, c) for x in left} == right for c in universe):
                continue
            context = {neg(x) for x in universe - left}
            assert 0 not in addsets(left, context)
            assert addsets(right, context) == universe
            checks += 1
    return checks


def test_saturation():
    cases = 0
    for order in range(2, 7):
        types = [a for a in subsets(order) if 0 in a]
        subgroups = {frozenset((a * i) % order for i in range(order)) for a in range(order)}

        def addsets(a, b):
            return frozenset((x + y) % order for x in a for y in b)

        for letters in combinations_with_replacement(types, 2):
            joint = set.union(*(set(a) for a in letters))
            group = min((h for h in subgroups if joint <= h), key=len)
            if len(group) == 1:
                continue
            t = max(sum(a <= j for a in letters) for j in subgroups if j < group)
            counts = {frozenset({0}): 1}
            for n in range(1, 9):
                next_counts = Counter()
                for attained, count in counts.items():
                    for letter in letters:
                        next_counts[addsets(attained, letter)] += count
                counts = next_counts
                width = sum(len(a) * count for a, count in counts.items())
                deficit = len(group) * len(letters)**n - width
                if t:
                    upper = len(group) * sum(
                        comb(n, j) * len(letters)**j * t**(n - j)
                        for j in range(min(n, len(group) - 2) + 1)
                    )
                    assert t**n <= deficit <= upper
                elif n >= len(group) - 1:
                    assert deficit == 0
                cases += 1
    return cases


def test_pentagon():
    histories = list(product(range(5), repeat=2))
    classes = {i: [] for i in range(5)}
    for x, y in histories:
        classes[(x + 2 * y) % 5].append((x, y))
    close = {0, 1, 4}

    def conflict(h, k):
        return h != k and all((x - y) % 5 in close for x, y in zip(h, k))

    assert all(len(block) == 5 for block in classes.values())
    assert all(not conflict(h, k) for block in classes.values() for h, k in combinations(block, 2))

    def independent_six(chosen, remaining):
        if chosen == 6:
            return True
        for i, point in enumerate(remaining):
            if len(remaining) - i < 6 - chosen:
                break
            keep = [k for k in remaining[i + 1:] if not conflict(point, k)]
            if independent_six(chosen + 1, keep):
                return True
        return False

    assert not independent_six(0, histories)


if __name__ == "__main__":
    print(f"Separated {test_shared_future():,} pairs of equally large nontranslated row sets.")
    print(f"Checked {test_saturation():,} finite subgroup deficit bounds.")
    test_pentagon()
    print("Five messages are necessary and sufficient for the two-copy pentagon.")
