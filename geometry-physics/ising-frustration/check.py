"""Exact spin enumeration and a short-cycle census for the cactus theorems."""

from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from math import prod


def chain(cycles):
    edges = []
    previous = None
    start = 0
    for length, sign in cycles:
        if previous is not None:
            edges.append((previous, start, 1))
        for j in range(length):
            edge_sign = sign if j == 0 else 1
            edges.append((start + j, start + (j + 1) % length, edge_sign))
        previous = start + 1
        start += length
    return start, edges


def enumerate_flips(cycles):
    """Count unsatisfied bonds for all spins, before and after each flip."""
    v, edges = chain(cycles)
    m = len(edges)
    toggles = [0] * v
    unsatisfied = 0
    for i, (u, w, sign) in enumerate(edges):
        bit = 1 << i
        toggles[u] |= bit
        toggles[w] |= bit
        if sign < 0:
            unsatisfied |= bit

    hist = [0] * (m + 1)
    has_defect = [[0] * (m + 1) for _ in edges]
    for step in range(1 << v):
        if step:
            # The changed spin in consecutive reflected Gray-code words.
            unsatisfied ^= toggles[(step & -step).bit_length() - 1]
        k = unsatisfied.bit_count()
        hist[k] += 1
        active = unsatisfied
        while active:
            bit = active & -active
            has_defect[bit.bit_length() - 1][k] += 1
            active ^= bit

    flipped = []
    for counts in has_defect:
        new = [0] * (m + 1)
        for k, count in enumerate(hist):
            if k:
                new[k - 1] += counts[k]
            if k < m:
                new[k + 1] += count - counts[k]
        flipped.append(new)
    return hist, flipped


def cycle_polynomial(cycles):
    coeffs = [1]
    for length, sign in cycles:
        before = coeffs
        coeffs = before + [0] * length
        for j, value in enumerate(before):
            coeffs[j + length] += sign * value
    return tuple(coeffs)


def classification_key(cycles):
    exponents = Counter()
    for length, sign in cycles:
        if sign == -1:
            exponents[length] += 1
        else:
            exponents[length] -= 1
            exponents[2 * length] += 1
    return tuple(sorted((l, e) for l, e in exponents.items() if e))


def census():
    choices = [(length, sign) for length in range(3, 13) for sign in (-1, 1)]
    lists = collisions = 0
    for r in range(1, 5):
        by_poly = defaultdict(list)
        key_to_poly = {}
        for cycles in combinations_with_replacement(choices, r):
            lists += 1
            poly = cycle_polynomial(cycles)
            key = classification_key(cycles)
            assert key_to_poly.setdefault(key, poly) == poly
            negatives = [length for length, sign in cycles if sign < 0]
            by_poly[poly].append((key, negatives))
        for group in by_poly.values():
            first, negative = group[0]
            q = len(negative)
            assert all(key == first and len(values) == q and
                       prod(values) == prod(negative) for key, values in group)
            if len(group) > 1:
                collisions += 1
            if q:
                girths = [min(values) for _, values in group]
                bound = 1 if q == 1 else 2 ** (r - q)
                assert max(girths) <= min(girths) * bound
    return lists, collisions


def main():
    a = [(3, -1), (3, 1), (12, -1)]
    b = [(6, -1), (6, -1), (6, 1)]
    ha, fa = enumerate_flips(a)
    hb, fb = enumerate_flips(b)
    assert ha == hb and sum(ha) == 2 ** 18
    assert ha[:3] == [0, 0, 72]
    assert [sum(row) for row in zip(*fa)] == [sum(row) for row in zip(*fb)]
    # Evaluate at exp(-2 beta)=1/2, multiplying by 2^m exp(-beta m).
    def scaled_z(row):
        return sum(count << (len(row) - 1 - k) for k, count in enumerate(row))

    za, zb = ([scaled_z(row) for row in group] for group in (fa, fb))
    assert sum(za) == sum(zb)
    assert sum(z*z for z in za) != sum(z*z for z in zb)
    print("Both 18-spin histograms agree in all 262144 states; ground multiplicity 72.")
    print("All 20 bond-flip histograms have equal aggregate; variances differ at exp(-2 beta)=1/2.")
    lists, collisions = census()
    print(f"Checked {lists} signed cycle lists; {collisions} non-singleton polynomial classes.")


if __name__ == "__main__":
    main()
