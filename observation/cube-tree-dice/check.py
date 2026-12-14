"""Exact finite tests for direction labels on cube spanning trees."""

from collections import Counter
from itertools import combinations, product
from math import lcm


def add(x, y, moduli):
    return tuple((a + b) % m for a, b, m in zip(x, y, moduli))


def enumerator_histogram(labels, moduli):
    """Multiply direction-subset factors in the integral group ring."""
    d = len(labels)
    counts = Counter({(0,) * len(moduli): 1})
    for size in range(1, d + 1):
        for block in combinations(labels, size):
            updated = Counter()
            for x, mass in counts.items():
                for label in block:
                    updated[add(x, label, moduli)] += mass
            counts = updated
    scale = 2 ** (2**d - 1 - d)
    return Counter({x: mass * scale for x, mass in counts.items()})


def raw_tree_histogram(labels, moduli):
    """Test every candidate tree of a small cube by connectivity."""
    d = len(labels)
    vertices = 2**d
    edges = [(v, v + (1 << i), i) for i in range(d)
             for v in range(vertices) if not v & (1 << i)]
    counts = Counter()
    for candidate in combinations(edges, vertices - 1):
        parent = list(range(vertices))

        def root(v):
            while parent[v] != v:
                v = parent[v]
            return v

        value = (0,) * len(moduli)
        for u, v, i in candidate:
            a, b = root(u), root(v)
            if a == b:
                break
            parent[a] = b
            value = add(value, labels[i], moduli)
        else:
            counts[value] += 1
    return counts


def antipode_masks(moduli):
    """One bit per nontrivial character. Record which see each difference as -1."""
    group = list(product(*(range(m) for m in moduli)))
    exponent = lcm(*moduli)
    masks = {}
    for x in group:
        mask = 0
        for i, chi in enumerate(group[1:]):
            phase = sum(a * c * (exponent // m) for a, c, m in zip(x, chi, moduli))
            if phase % exponent == exponent // 2:
                mask |= 1 << i
        masks[x] = mask
    return group, masks


def fair_completions(moduli, fixed, size):
    """Exhaust all distinct label sets of the given size containing fixed."""
    group, masks = antipode_masks(moduli)
    full_mask = (1 << (len(group) - 1)) - 1
    rest = [x for x in group if x not in fixed]
    for extra in combinations(rest, size - len(fixed)):
        mask = 0
        labels = tuple(fixed) + extra
        for x, y in combinations(labels, 2):
            delta = tuple((a - b) % m for a, b, m in zip(x, y, moduli))
            mask |= masks[delta]
        if mask == full_mask:
            yield labels


def rank_three_obstruction():
    """Fix the affine basis 0,e1,e2,e3 and exclude every seven-label extension."""
    moduli = (8, 8, 8)
    group, masks = antipode_masks(moduli)
    basis = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
    rest = [x for x in group if x not in basis]

    def pair_mask(x, y):
        return masks[tuple((a - b) % 8 for a, b in zip(x, y))]

    missing = (1 << (len(group) - 1)) - 1
    for x, y in combinations(basis, 2):
        missing &= ~pair_mask(x, y)

    # A set bit means this character still sees no antipodal pair.
    after_one = []
    for x in rest:
        remaining = missing
        for y in basis:
            remaining &= ~pair_mask(x, y)
        after_one.append(remaining)
    missed_pairs = [[~pair_mask(x, y) for y in rest] for x in rest]

    for i, first in enumerate(after_one):
        remaining = [first & one & pair for one, pair in zip(after_one, missed_pairs[i])]
        for j in range(i + 1, len(rest)):
            after_two = remaining[j]
            row = missed_pairs[j]
            for k in range(j + 1, len(rest)):
                assert after_two & remaining[k] & row[k]
    print("All 21,720,556 completions of an affine basis to seven labels fail for (C8)^3.")


def main():
    for labels, moduli in [
        ([(0,), (1,), (2,)], (4,)),
        ([(0,), (1,), (2,)], (8,)),
        ([(0, 0), (1, 0), (0, 1)], (2, 2)),
        ([(0,), (1,), (2,)], (3,)),
    ]:
        actual = raw_tree_histogram(labels, moduli)
        assert actual == enumerator_histogram(labels, moduli)
        assert sum(actual.values()) == 384
    print("Direct edge-set enumeration of Q3 agrees for four labelings.")

    dice = [(0, 0), (1, 0), (0, 1), (3, 3)]
    result = enumerator_histogram(dice, (4, 4))
    assert len(result) == 16 and set(result.values()) == {2_654_208}
    print(f"Q4: {sum(result.values()):,} trees, each of 16 pairs occurs {result[(0, 0)]:,} times.")

    for moduli in [(16,), (2, 2, 2, 2)]:
        zero = (0,) * len(moduli)
        assert not any(fair_completions(moduli, [zero], 4))
    print("No translated four-label set rolls C16 or (C2)^4.")

    fixed = [(0, 0), (1, 0), (0, 1)]
    assert not any(fair_completions((8, 8), fixed, 5))
    dice8 = fixed + [(2, 0), (0, 2), (6, 6)]
    hist8 = enumerator_histogram(dice8, (8, 8))
    assert len(hist8) == 64 and len(set(hist8.values())) == 1
    print("No five labels roll (C8)^2; all 64 outputs occur equally often with six.")

    basis3 = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
    dice8_rank3 = basis3 + [(2, 0, 6), (0, 6, 2), (6, 1, 0), (1, 2, 0)]
    assert any(fair_completions((8, 8, 8), dice8_rank3, 8))
    rank_three_obstruction()

    for p, a in [(2, 3), (3, 2)]:
        labels = [(0,)] + [(j * p**k,) for k in range(a) for j in range(1, p)]
        hist = enumerator_histogram(labels, (p**a,))
        assert len(hist) == p**a and len(set(hist.values())) == 1
    print("Cyclic digit constructions for 8 and 9 give flat histograms.")


if __name__ == "__main__":
    main()
