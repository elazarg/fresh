"""Finite checks for universal-entropy.md. Python standard library only."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, permutations
from math import comb, factorial
from random import Random


def prefix_law():
    """Each subset of size k has probability 1/((n+1)*binomial(n,k))."""
    count = 0
    for n in range(1, 9):
        frequencies = Counter()
        for order in permutations(range(n)):
            mask = 0
            frequencies[mask] += 1
            for i in order:
                mask |= 1 << i
                frequencies[mask] += 1
        assert len(frequencies) == 1 << n
        for mask, mult in frequencies.items():
            assert mult * comb(n, mask.bit_count()) == factorial(n)
            count += 1
    return count


def tail_structure():
    """All optimal heavy orientations on small integer priors, including ties."""
    cases = Counter()
    for n in range(2, 8):
        for weights in combinations_with_replacement(range(1, 10), n):
            masses = [0]
            for w in weights:
                masses += [p + w for p in masses]
            total = sum(weights)
            bias = min(abs(2 * p - total) for p in masses)
            if not bias:
                cases["balanced"] += 1
                continue
            tiny = sum(w for w in weights if 2 * w <= bias)
            for mask, mass in enumerate(masses):
                if 2 * mass - total != bias:
                    continue
                heavy = [w for i, w in enumerate(weights) if mask >> i & 1]
                assert min(heavy) >= bias
                assert tiny <= min(heavy) - bias
                if 2 * bias > total:
                    assert len(heavy) == 1
                cases["nonempty tail" if tiny else "empty tail"] += 1
    assert len(cases) == 3
    return dict(cases)


def prescribe(medium, total, wanted):
    """Residual for the small names after choosing a medium prefix."""
    if 4 * wanted <= total:
        return "low", wanted
    if 4 * wanted >= 4 * sum(medium) + 3 * total:
        return "high", wanted - sum(medium)
    remaining = wanted
    for w in medium:
        if 4 * remaining <= 3 * total:
            break
        remaining -= w
    assert total <= 4 * remaining <= 3 * total
    return "central", remaining


def small_mass():
    """Test residuals and the full threshold argument on a finite tag grid.

    Use masses and tags with denominator r^4. The good-threshold
    neighborhood has width one grid unit. For a fixed assignment of
    small tags the endpoints delimit the admissible threshold interval.
    """
    random = Random(165)
    cases = Counter()
    r = 128
    unit = r**4
    for trial in range(300):
        # Small mass between 1/3 and 1/2.
        small = [random.randint(unit // (2 * r), unit // r)
                 for _ in range(72)]
        total = sum(small)
        assert total * r > 32 * unit
        medium = [random.randint(unit // r + 1, total // 8)
                  for _ in range(5)]
        assert total + sum(medium) <= unit
        tags = sorted((random.randrange(unit), w) for w in small)
        # Check the weighted-pair certificate for all short intervals.
        close = sum(w * z for i, (t, w) in enumerate(tags)
                    for v, z in tags[i + 1:] if v - t <= 1)
        if r * r * close >= unit * unit:
            continue
        for t, _ in tags:
            assert r * sum(w for v, w in tags if t <= v <= t + 1) <= 2 * unit

        maximum = total + sum(medium)
        for target in [0, total // 4, total // 2, maximum - total // 4, maximum,
                       random.randint(0, maximum)]:
            branch, w = prescribe(medium, total, target)
            if branch == "central":
                a, b = Fraction(unit, 32), Fraction(31 * unit, 32)
                values = tags
            else:
                a, b = Fraction(unit * unit, 16 * r * total), Fraction(unit, 2)
                values = tags
                if branch == "high":
                    w = total - w
                    values = sorted((unit - t, z) for t, z in tags)
                assert 0 <= 4 * w <= total
            at_left = sum(z for t, z in values if t <= a)
            at_right = sum(z for t, z in values if t <= b)
            if at_left > w + unit // r or at_right < w - unit // r:
                continue
            threshold = a
            now = at_left
            for t, z in values:
                if t <= a:
                    continue
                if now >= w - unit // r:
                    break
                threshold = t
                now += z
            assert a <= threshold <= b
            start = min(threshold, b - 1)
            assert a <= start and start + 1 <= b
            for u in (start, start + 1):
                mass = sum(z for t, z in values if t <= u)
                assert r * abs(mass - w) <= 3 * unit
            cases[branch] += 1
    assert set(cases) == {"low", "central", "high"}
    return dict(cases)


def partitions(n, k, part=(0,)):
    if len(part) == n:
        if max(part) == k - 1:
            yield part
        return
    for label in range(min(k, max(part) + 2)):
        yield from partitions(n, k, part + (label,))


def check_exchange():
    """Integer entropy comparison, with r=2 for the structural exchange only."""
    cases = high_tiny = 0
    powers = [max(1, i) ** i for i in range(50)]
    for n, k in [(6, 3), (7, 4)]:
        slots = list(partitions(n, k))
        for weights in combinations_with_replacement(range(1, 7), n):
            best = None
            candidates = []
            for part in slots:
                masses = [0] * k
                for j, w in zip(part, weights):
                    masses[j] += w
                score = 1
                for a in masses:
                    score *= powers[a]
                if best is None or score < best:
                    candidates.clear()
                    best = score
                if score == best:
                    candidates.append((part, masses))
            for part, masses in candidates:
                mu = min(masses)
                tiny = sum(w for w in weights if 2 * w <= mu)
                for i, a in enumerate(masses):
                    atoms = [w for j, w in zip(part, weights) if i == j]
                    b = min(atoms)
                    assert b >= a - mu
                    if a > 2 * mu:
                        assert len(atoms) == 1
                        assert tiny <= 2 * k * min(mu, b)
                        high_tiny += int(tiny > 0)
                        for h in range(k):
                            light = sum(w for j, w in zip(part, weights)
                                        if j == h and 2 * w <= mu)
                            if light:
                                assert light <= b - (a - masses[h])
                cases += 1
    assert high_tiny > 0
    return cases, high_tiny


def check_cuts():
    """Use units of tau and equally weighted small names on rational tag grids."""
    random = Random(173)
    trials = 0
    for k in (2, 4, 8, 16):
        for medium in (False, True):
            total = 64 * k if medium else 40
            lam = Fraction(1, 64 * total**2)
            q = 10**13
            accepted = 0
            for _ in range(24):
                tags = sorted(random.sample(range(q), total))
                if any((y - x) <= lam * q for x, y in zip(tags, tags[2:])):
                    continue
                if medium:
                    width = Fraction(1, 1024 * k**2)
                    length = total // (4 * k)
                    if any((y - x) <= width * q for x, y in zip(tags, tags[length - 1:])):
                        continue

                extra = 3 * k if medium else 0
                marks = sorted(random.choices(range(total + 2 * extra + 1), k=k - 1))
                endpoints = [0, *marks, total + 2 * extra]
                need = [b - a for a, b in zip(endpoints, endpoints[1:])]
                assigned = set()
                for _ in range(extra):
                    j = need.index(max(need))
                    need[j] -= 2
                    assert 2 * k * need[j] >= total
                    assigned.add(j)

                cuts = [Fraction(0)]
                cumulative = 0
                for j, w in enumerate(need[:-1], start=1):
                    cumulative += w
                    c = Fraction(tags[cumulative - 1], q) if cumulative else Fraction(0)
                    cuts.append((1 - lam / 2) * c + lam * j / (2 * k))
                cuts.append(Fraction(1))
                for j, (a, b) in enumerate(zip(cuts, cuts[1:])):
                    for left in (a - lam / (8 * k), a + lam / (8 * k)):
                        for right in (b - lam / (8 * k), b + lam / (8 * k)):
                            lo = left if j else Fraction(0)
                            hi = right if j < k - 1 else Fraction(1)
                            assert hi - lo >= lam / (4 * k)
                            mass = bisect_right(tags, hi * q) - bisect_right(tags, lo * q)
                            assert abs(mass - need[j]) <= 6
                            if j in assigned:
                                assert hi - lo > Fraction(1, 1024 * k**2)
                accepted += 1
            assert accepted >= 20
            trials += accepted
    return trials


if __name__ == "__main__":
    print("Prefix law", prefix_law())
    print("Optimal splits", tail_structure())
    print("Threshold intervals", small_mass())
    print("Multi-bin optima and high bins with tiny atoms elsewhere", check_exchange())
    print("Multi-bin cut boxes", check_cuts())
