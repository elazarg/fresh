"""Exact finite-map experiments for the ring observer paper. Run with Python 3."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod


def distinct_probability(size, samples):
    if samples > size:
        return Fraction(0)
    return prod((Fraction(size - j, size) for j in range(samples)), start=Fraction(1))


def first_return(sizes, period):
    """Probability that the seed first returns to itself after this many laps."""
    return prod(distinct_probability(q, period) for q in sizes) / sizes[0]


def recover_capacity_polynomial(laps, root_size, stage_count):
    """Low-to-high coefficients of prod(1-x/q), from exact root return probabilities.

    laps[d] is the probability of a return at lap d, with laps[0] unused.
    Requires the minimum size to be at least stage_count.
    """
    masses = [Fraction(0)]
    for d in range(1, stage_count + 2):
        earlier = sum(masses[i] for i in range(1, d) if d % i == 0)
        masses.append(laps[d] - earlier)
    if masses[1] != Fraction(1, root_size) or any(m == 0 for m in masses[1:-1]):
        raise ValueError("the return data do not support this interpolation")
    values = [Fraction(1)] + [masses[h + 1] / masses[h] for h in range(1, stage_count + 1)]
    # Newton forward differences on consecutive integers.
    coefficients = [Fraction(0)] * len(values)
    basis = [Fraction(1)]
    for degree in range(len(values)):
        for j, coeff in enumerate(basis):
            coefficients[j] += values[0] * coeff
        values = [right - left for left, right in zip(values, values[1:])]
        following = [Fraction(0)] * (len(basis) + 1)
        for j, coeff in enumerate(basis):
            following[j] -= degree * coeff / (degree + 1)
            following[j + 1] += coeff / (degree + 1)
        basis = following
    return coefficients


def composite_counts(sizes):
    """Count labelled return maps, enumerating all local rules with multiplicity."""
    root = sizes[0]
    counts = Counter({tuple(range(root)): 1})
    for source, target in zip(sizes, sizes[1:] + (root,)):
        following = Counter()
        for local_map in product(range(target), repeat=source):
            for current, count in counts.items():
                following[tuple(local_map[x] for x in current)] += count
        counts = following
    assert sum(counts.values()) == prod(t ** s for s, t in zip(sizes, sizes[1:] + (root,)))
    return counts


def orbit(mapping):
    history = [0]
    while mapping[history[-1]] not in history:
        history.append(mapping[history[-1]])
    return tuple(history + [mapping[history[-1]]])


def law(counts, observe):
    result = Counter()
    total = sum(counts.values())
    for mapping, n in counts.items():
        result[observe(mapping)] += Fraction(n, total)
    return result


def four_score(outputs):
    a, b, c, d = outputs
    if a != b and c == a:
        return int(d == a) - int(d == b)
    return 0


def two_seed_score(mapping):
    a, b = mapping[:2]
    if a == b or min(a, b) < 2:
        return 0
    return four_score((a, b, mapping[a], mapping[b]))


def score_mean(counts, score):
    return Fraction(sum(score(mapping) * n for mapping, n in counts.items()), sum(counts.values()))


def variation(left, right):
    return sum(abs(left[k] - right[k]) for k in left.keys() | right.keys()) / 2


def check_orbit(sizes, counts):
    history_law = law(counts, orbit)
    for length in range(1, sizes[0] + 2):
        mass = sum(p for h, p in history_law.items() if len(h) == length + 1 and h[-1] == 0)
        assert mass == first_return(sizes, length)
        survival = sum(p for h, p in history_law.items() if len(h) > length + 1)
        predicted = (sizes[0] - length) * first_return(sizes, length)
        assert survival == predicted
        # Every previously reached noninitial state has the same first-hit mass.
        masses = [sum(p for h, p in history_law.items()
                      if len(h) == length + 1 and h[-1] == h[j]) for j in range(1, length)]
        assert len(set(masses)) <= 1
    return history_law


def main():
    left = (4, 2, 3)
    right = (4, 3, 2)
    counts_l, counts_r = composite_counts(left), composite_counts(right)
    assert check_orbit(left, counts_l) == check_orbit(right, counts_r)
    for seeds in range(1, 4):
        assert law(counts_l, lambda f: f[:seeds]) == law(counts_r, lambda f: f[:seeds])
    for sizes, counts in ((left, counts_l), (right, counts_r)):
        print(f"{sizes}  local rules = {sum(counts.values())}")
        for name, score in (("four simultaneous", four_score), ("two seeds, two laps", two_seed_score)):
            probabilities = law(counts, score)
            print(f"  {name}: + {probabilities[1]}, - {probabilities[-1]}, mean {score_mean(counts, score)}")
    assert score_mean(counts_l, four_score) - score_mean(counts_r, four_score) == Fraction(-1, 72)
    assert score_mean(counts_l, two_seed_score) - score_mean(counts_r, two_seed_score) == Fraction(-1, 432)
    two_laps = lambda f: (f[0], f[1], f[f[0]], f[f[1]])
    for observe, expected in ((tuple, Fraction(1, 36)), (two_laps, Fraction(1, 432))):
        gap = variation(law(counts_l, observe), law(counts_r, observe))
        assert gap == expected
        print(f"  total variation = {gap}")

    # The complete return map at a binary root has the same law on these rings.
    assert law(composite_counts((2, 3, 10)), tuple) == law(composite_counts((2, 4, 5)), tuple)
    sizes = (4, 3, 5)
    counts = composite_counts(sizes)
    histories = check_orbit(sizes, counts)
    laps = [Fraction(0)] + [sum(p for h, p in histories.items()
                               if h[-1] == 0 and d % (len(h) - 1) == 0) for d in range(1, 5)]
    coefficients = recover_capacity_polynomial(laps, 4, 3)
    assert coefficients == [1, Fraction(-47, 60), Fraction(1, 5), Fraction(-1, 60)]
    print(f"{sizes}  return fractions: " + ", ".join(map(str, laps[1:])))
    print("  60 times recovered capacity polynomial:", [int(60 * x) for x in coefficients])
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
