"""Verify separating contexts using finite sets and direct order enumeration."""

from itertools import combinations
from math import comb, factorial

from check_ordering import enumerate_extensions


def sumset(left, right):
    return {a + b for a in left for b in right}


def separating_degrees(left, right):
    """Return a realizable independent factor that distinguishes two degree sets."""
    if 0 not in left or 0 not in right or left == right:
        raise ValueError("Expected different finite degree sets containing zero")
    if len(left) != len(right):
        return {0}
    span = max(max(left), max(right))
    if max(left) != max(right):
        return set(range(span + 1))
    holes = {2 * span + 1 - degree for degree in left}
    return set(range(4 * span + 3)) - holes


def check_degrees(span=8):
    sets = [
        {0, *(i + 1 for i in range(span) if mask & (1 << i))}
        for mask in range(1 << span)
    ]
    for left, right in combinations(sets, 2):
        context = separating_degrees(left, right)
        assert 0 in context
        assert len(sumset(left, context)) != len(sumset(right, context))
    return comb(len(sets), 2)


def relations(size):
    """All transitive strict relations compatible with the displayed label order."""
    pairs = list(combinations(range(size), 2))
    for bits in range(1 << len(pairs)):
        pred = [0] * size
        for i, (x, y) in enumerate(pairs):
            if bits & (1 << i):
                pred[y] |= 1 << x
        if all(not (pred[x] & ~pred[y]) for x, y in pairs if pred[y] & (1 << x)):
            yield tuple(pred)


def check_antichains(max_size=4):
    cases = 0
    for n in range(1, max_size + 1):
        for pred in relations(n):
            # Measure only completely compulsory orders after adding fresh labels.
            observations = []
            for k in range(n):
                all_compulsory = enumerate_extensions(pred + (0,) * k)[-1]
                unit = factorial(k)
                assert all_compulsory % unit == 0
                observations.append(all_compulsory // unit)

            # Multiply the observed truncated series by (1-z)^(n+1).
            recovered = [
                sum(
                    (-1) ** i * comb(n + 1, i) * observations[r - i]
                    for i in range(r + 1)
                )
                for r in range(n)
            ]
            assert tuple(reversed(recovered)) == enumerate_extensions(pred)
            cases += 1
    return cases


if __name__ == "__main__":
    print(f"Separated {check_degrees():,} distinct pairs of degree sets.")
    print(f"Recovered certificate histograms for {check_antichains()} posets.")
