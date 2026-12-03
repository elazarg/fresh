"""Independent exhaustive checks for finite and full random-map seed views."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod


def answers(mapping, seeds, laps):
    """Run simultaneous trajectories and record only first queries."""
    queried = set()
    word = []
    positions = list(range(seeds))
    for _ in range(laps):
        for state in positions:
            if state not in queried:
                queried.add(state)
                word.append(mapping[state])
        positions = [mapping[state] for state in positions]
    return tuple(word)


def admissible(word, seeds, laps):
    """Check the ordered first-discovery/depth conditions on an answer word."""
    seen = set(range(seeds))
    depths = [0] * seeds
    for i, state in enumerate(word):
        if i == len(depths) or depths[i] >= laps:
            return False
        if state not in seen:
            seen.add(state)
            depths.append(depths[i] + 1)
    return len(word) == len(depths) or depths[len(word)] >= laps


def composite_counts(root, a, b):
    """Count maps by enumerating downstream maps and then root assignments."""
    frequencies = Counter()
    middle_maps = list(product(range(b), repeat=a))
    for back in product(range(root), repeat=b):
        for middle in middle_maps:
            outputs = sorted(back[x] for x in middle)
            frequencies[tuple(outputs)] += 1

    counts = Counter()
    for outputs, downstream_count in frequencies.items():
        weights = Counter(outputs)
        for mapping in product(weights, repeat=root):
            counts[mapping] += downstream_count * prod(weights[x] for x in mapping)
    assert sum(counts.values()) == a**root * b**a * root**b
    return counts


def view_counts(counts, seeds, laps):
    result = Counter()
    for mapping, count in counts.items():
        result[answers(mapping, seeds, laps)] += count
    return result


def check_finite_views(root, a, b):
    maps = list(product(range(root), repeat=root))
    words = [word for length in range(1, root + 1)
             for word in product(range(root), repeat=length)]
    counts = composite_counts(root, a, b)
    prefixes = [Counter() for _ in range(root + 1)]
    for mapping, weight in counts.items():
        for length in range(1, root + 1):
            prefixes[length][mapping[:length]] += weight

    cases = 0
    for seeds in range(1, root + 1):
        for laps in range(1, root + 2):
            physical = Counter(answers(mapping, seeds, laps) for mapping in maps)
            legal = {word for word in words if admissible(word, seeds, laps)}
            assert physical.keys() == legal, (root, seeds, laps)
            assert all(physical[w] == root**(root-len(w)) for w in legal)
            ensemble = view_counts(counts, seeds, laps)
            assert all(ensemble[w] == prefixes[len(w)][w] for w in legal)
            cases += 1
    print(f"root {root}: {cases} seed/horizon cases passed", flush=True)


def falling(n, r):
    return prod(n-i for i in range(r))


def two_seed_tv(root, a, b, laps):
    value = Fraction(0)
    for r in range(2, min(root-2, a, b)+1):
        contribution = Fraction(
            abs(a-b) * r * (r*r-1) * falling(root-2, r) * falling(a, r) * falling(b, r),
            2 * (a*b)**(r+2) * root**r,
        )
        if laps is not None:
            admissible_first_repeats = sum(
                p-1 for p in range(2, r+2) if r+2-(p+1)//2 <= laps
            )
            contribution *= Fraction(2*admissible_first_repeats, r*(r+1))
        value += contribution
    return value


def check_tv(root, a, b):
    first = composite_counts(root, a, b)
    second = composite_counts(root, b, a)
    total_first, total_second = sum(first.values()), sum(second.values())
    results = []
    for laps in (1, 2, 3, 4, None):
        lhs = view_counts(first, 2, laps or root)
        rhs = view_counts(second, 2, laps or root)
        measured = sum(abs(Fraction(lhs[w], total_first) - Fraction(rhs[w], total_second))
                       for w in lhs.keys() | rhs.keys()) / 2
        assert measured == two_seed_tv(root, a, b, laps), (root, a, b, laps)
        results.append(str(measured))
    print(f"{(root, a, b)} TV (1, 2, 3, 4, forever): {', '.join(results)}", flush=True)


if __name__ == "__main__":
    check_finite_views(4, 2, 3)
    check_finite_views(5, 3, 4)
    for capacities in [(4, 2, 3), (5, 2, 3), (5, 3, 4), (6, 3, 4), (6, 4, 5)]:
        check_tv(*capacities)
