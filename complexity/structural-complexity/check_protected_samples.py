"""Finite checks for protected-samples.md. Python standard library only."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import comb


def shattered(family, positions):
    """All position sets on which all patterns occur."""
    return [mask for mask in range(1 << positions)
            if len({word & mask for word in family}) == 1 << mask.bit_count()]


def trace_inequality():
    """Check every binary pattern family through four positions."""
    count = 0
    for a in range(5):
        words = range(1 << a)
        for bits in range(1 << len(words)):
            family = [w for w in words if bits >> w & 1]
            assert len(family) <= len(shattered(family, a))
            count += 1
    return count


def protected_patterns():
    """All pairs of lists, including duplicates, for two finite cover systems.

    The small systems test the expectation inequality at their actual
    mass bounds. The next check tests the smaller error regime of DT185.
    """
    fano = {frozenset((i, j, i ^ j)) for i, j in combinations(range(1, 8), 2)}
    triples = {frozenset(x) for x in combinations(range(6), 3)}
    checked = protected_duplicates = 0
    for names, probes, a, s in [(range(1, 8), fano, 2, 3), (range(6), triples, 3, 2)]:
        probes = probes | {frozenset()}
        e = Fraction(max(map(len, probes)), len(names))
        for chosen in combinations(names, a):
            assert any(set(chosen) <= probe for probe in probes)
        counts = [0] * (1 << a)
        for sample in product(names, repeat=a + s):
            t, protected = sample[:a], sample[a:]
            patterns = set()
            for probe in probes:
                if probe.isdisjoint(protected):
                    patterns.add(sum(1 << i for i, x in enumerate(t) if x in probe))
            for pattern in patterns:
                counts[pattern] += 1
            for mask in shattered(patterns, a):
                chosen = [x for i, x in enumerate(t) if mask >> i & 1]
                assert len(set(chosen)) == len(chosen)
                assert set(chosen).isdisjoint(protected)
                if chosen and len(set(protected)) < len(protected):
                    protected_duplicates += 1
            checked += 1
        for count in counts:
            assert Fraction(count, len(names) ** (a + s)) >= (1 - e) ** (a + s)
    assert protected_duplicates > 0
    return checked


def shattering_threshold():
    """Use exact fractions at the largest allowed e for several sample ratios."""
    checked = 0
    for a in (24, 31, 32, 65, 128, 191):
        upper_if_failed = Fraction(sum(comb(a, j) for j in range((a + 3) // 4)), 1 << a)
        for s in (0, 1, a, 3 * a, 7 * a):
            e = Fraction(a, 128 * (a + s))
            assert (1 - e) ** (a + s) - upper_if_failed >= Fraction(1, 1 << a)
            checked += 1
    return checked


def protected_leaf():
    """Realize digit probes on four names while excluding a protected list."""
    n = 8
    names = range(n)
    menu = [frozenset(x) for size in range(5) for x in combinations(names, size)]
    checked = 0
    for protected in product(names, repeat=3):
        for chosen in combinations(set(names) - set(protected), 4):
            # Enumerate all traces on the chosen names, retaining one
            # witnessing probe per trace. A probe may select other names.
            witnesses = {}
            for probe in menu:
                if probe.isdisjoint(protected):
                    word = sum(1 << i for i, x in enumerate(chosen) if x in probe)
                    witnesses[word] = probe
            assert len(witnesses) == 16
            digits = [witnesses[0b1010], witnesses[0b1100]]

            def leaf(x):
                return sum(1 << j for j, probe in enumerate(digits) if x in probe)

            assert list(map(leaf, chosen)) == list(range(4))
            assert all(leaf(x) == 0 for x in protected)
            # Omit chosen[0] and use the empirical protected distribution.
            masses = [0] * 4
            for x in chosen[1:]:
                masses[leaf(x)] += len(protected)
            for x in protected:
                masses[leaf(x)] += 1
            assert masses == [len(protected)] * 4
            checked += 1
    return checked


def cell_sizes():
    """Check integer rounding, and exponents in the two union bounds."""
    cases = 0
    for denominator in range(1, 100):
        levels = (512 * denominator - 1).bit_length()
        for m in (8192 * denominator, 10009 * denominator + 3, 678913):
            a = m // denominator
            k = 1 << (100 * m - 1).bit_length()
            cells = 1 << levels
            assert k % (2 * cells) == 0
            r = k // (2 * cells)
            assert 0 < 4 * r <= a
            assert 4 * a * denominator > m
            b = a * cells
            assert b <= 1024 * m <= 11 * k
            assert 2 * m + b - 32 * k < -b
            cases += 1
    return cases


@lru_cache(None)
def correct(positive, negative, s, depth):
    """Optimal number correct for probes selecting at most s names or their complements."""
    if depth == 0 or min(positive, negative) == 0:
        return max(positive, negative)
    return max(
        correct(i, j, s, depth - 1)
        + correct(positive - i, negative - j, s, depth - 1)
        for i in range(min(s, positive) + 1)
        for j in range(min(s - i, negative) + 1)
    )


def support_bound():
    checked = 0
    for j in range(4, 22, 2):
        for s in (1, 2, 3, 4):
            n = j * s
            for t in range(j // 2 + 1):
                assert correct(n // 2, n // 2, s, t) == n // 2 + t * s
                checked += 1
    return checked


def multiple_anchors():
    """Enumerate all possible masses in the leaf containing the special name."""
    checked = 0
    k = 8
    for q in (1, 2, 3, 7, 16):
        m_total = k * q
        # Each negative leaf has q names with a common binary code.
        words = [j for j in range(k // 2) for _ in range(q)]
        masks = [{i for i, word in enumerate(words) if word >> bit & 1}
                 for bit in range((k // 2).bit_length() - 1)]
        code = [sum(1 << bit for bit, mask in enumerate(masks) if i in mask)
                for i in range(len(words))]
        assert code == words and all(code.count(j) == q for j in range(k // 2))
        for delta in (Fraction(1, 3), Fraction(1, 5), Fraction(1, 16)):
            target = Fraction(1, k)
            special = target - Fraction(1, 2 * m_total)
            slack = delta / (2 * m_total)
            assert (k // 4) * (target + slack) < Fraction(3, 8)
            for neg in range(m_total // 2 + 1):
                for pos in range(k // 2):
                    for hits in range(18):
                        mass = (special + Fraction(neg, m_total) + pos * target
                                + Fraction(hits, 17 * 2 * m_total))
                        if abs(mass - target) <= slack:
                            assert not (neg or pos)
                            assert Fraction(hits, 17) >= 1 - delta
                        checked += 1
    return checked


def variable_depth():
    checked = 0
    for m in (7011, 81337, 985231):
        k = 4
        while k <= 100 * m:
            q = (100 * m + k - 1) // k
            total = k * q
            assert 100 * m <= total < 200 * m
            assert 12 * k**2 * q**2 < 10**6 * m**2
            for cells in (1, 2, 4, 8, 16, 32, 64):
                if 2 * cells <= k:
                    assert total // (2 * cells) == q * (k // (2 * cells))
            k *= 2
            checked += 1
    return checked



if __name__ == "__main__":
    print("Pattern families", trace_inequality())
    print("List pairs", protected_patterns())
    print("Shattering thresholds", shattering_threshold())
    print("Protected leaf constructions", protected_leaf())
    print("Tree size and union bounds", cell_sizes())
    print("Sparse-menu optima", support_bound())

    print("Special leaf allocations", multiple_anchors())
    print("Second test depths", variable_depth())
