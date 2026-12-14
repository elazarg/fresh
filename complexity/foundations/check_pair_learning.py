"""Checks for FC34–36. All tests use finite exact counts and rational laws."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product

from check_noisy_registers import coordinates, four_members, nullspace, table, units


def dot(a, x):
    return (a & x).bit_count() & 1


def lift_matrix(b, length):
    """Choose column pairs by conditional expectation. Scores scaled by 3^i."""
    scores = [1]*((1 << b)-1)
    columns = []
    for _ in range(length):
        def extend(pair):
            x, y = pair
            return [old*(1 if dot(a, x) or dot(a, y) else 3)
                    for a, old in enumerate(scores, start=1)]
        pair = min(product(range(1 << b), repeat=2), key=lambda ab: sum(extend(ab)))
        columns.extend(pair)
        after = extend(pair)
        assert 2*sum(after) <= 3*sum(scores)
        scores = after
    return columns


def verify_lift(b, length):
    f = lift_matrix(b, length)
    pop, _ = table(units(2*length))
    fibers = defaultdict(list)
    for z in pop:
        fibers[coordinates(z, f)].append(z)
    assert len(fibers) == 1 << b
    for x, fiber in fibers.items():
        density = F(len(fiber)*(1 << b), len(pop))
        assert abs(density-1) <= F(1 << b, 1 << length)
        assert density/2 <= 1
        # Joint probability per word before conditioning on acceptance.
        assert F(1, 1 << b)*density/2/len(fiber) == F(1, 2*len(pop))
    return f, pop


def noisy():
    for b in (1, 2, 3, 4):
        verify_lift(b, b+2)
    f, pop = verify_lift(2, 3)
    d = len(f)
    eta = F(1, 8)
    for secret in range(1 << 2):
        shear = sum(dot(secret, col) << i for i, col in enumerate(f))
        basis = [x | (dot(x, shear) << d) for x in units(d+2)]
        allowed, split = table(basis)
        target = four_members(1 << d, 2 << d)
        # Use only plane memberships to recover the secret from the graph.
        projected = {v % (1 << d): v >> d for p in split-{target} for v in p}
        consistent = [s for s in range(4)
                      if all(dot(s, col) == projected[1 << i] for i, col in enumerate(f))]
        assert consistent == [secret]
        direct, via_labels, coupled = Counter(), Counter(), Counter()
        for x in allowed:
            direct[x] += 1-eta
            direct[x ^ (1 << d)] += eta
            coupled[x] += 1-eta
            coupled[x ^ (1 << d) if x >> (d+1) else x] += eta
        for z in pop:
            for uv in range(3):
                for error, prob in enumerate((1-eta, eta)):
                    y = dot(secret, coordinates(z, f)) ^ error
                    via_labels[z | ((uv ^ y) << d)] += prob
        assert direct == via_labels == coupled
        assert sum(mass for x, mass in direct.items() if x not in allowed)/len(allowed) == eta/3


def joint():
    # FC34 low-dimensional relations among four candidate bits.
    for a, b in product(range(1, 4), repeat=2):
        fibers = [[(u, v) for u, v in product(range(4), repeat=2)
                   if dot(a, u) ^ dot(b, v) == w] for w in (0, 1)]
        hits = [F(sum(u != 3 and v != 3 for u, v in fiber), len(fiber)) for fiber in fibers]
        assert set(hits) == {F(1, 2), F(5, 8)}
        assert max((2*x+y)/3 for x, y in permutations(hits)) == F(7, 12)
        # For an exact shared sign, one value leaves just one allowed V.
        assert all(sum(v != 3 for x, v in fibers[0] if x == u)
                   == 2-(dot(a, u) == dot(b, 3)) for u in range(3))
    for B in permutations(range(1, 4), 2):
        passes = [F(sum(u != 3 and coordinates(u, B) ^ w != 3 for u in range(4)), 4)
                  for w in range(4)]
        assert sorted(passes) == [F(1, 2)]*3+[F(3, 4)]
    # Exact comparisons of the exponential rates to zero at c=4/log2(4/3).
    assert F(5, 6)**4 * F(4, 3)**2 < 1
    assert F(7, 12)**4 * F(4, 3)**6 < 1
    assert F(2, 3)**4 * F(4, 3)**4 < 1
    assert F(4, 3)**75 < 2**32  # 0.32 > (3/4) log2(4/3)
    assert 2**400000 < F(4, 3)**963769 and 2**400000 > F(4, 3)**963768


def candidates(samples, d):
    masks = {a: sum(dot(a, z) << i for i, z in enumerate(samples))
             for a in range(1, 1 << d)}
    return [(a, b) for a, b in combinations(masks, 2) if not (masks[a] & masks[b])]


def population():
    count = 0
    for basis in permutations(range(1, 16), 4):
        if any(nullspace(basis, 4)):
            continue
        allowed, split = table(basis)
        actual = candidates(allowed, 4)
        assert len(actual) == 2
        assert frozenset(four_members(*nullspace(pair, 4)) for pair in actual) == split
        count += 1
    assert count == 20160
    # Check all spurious replacements for proper subsets of S^2.
    full, _ = table(units(4))
    pairs = [(a, b) for a, b in combinations(range(1, 16), 2)
             if a % 4 and b % 4 and a % 4 != b % 4]
    laws = {}
    for a, b in pairs:
        law = frozenset(x for x in range(16)
                        if x >> 2 != 3 and not (dot(a, x) and dot(b, x)))
        assert len(law) == 9 and law not in laws
        laws[law] = a, b
    for n in range(10):
        for sample in combinations(full, n):
            assert set(candidates(sample, 4)).intersection(pairs) == {
                pair for law, pair in laws.items() if set(sample) <= law}


def sums():
    for r in (1, 2, 3):
        pop, _ = table(units(2*r))
        law = Counter({0: 1})
        for j in range(1, 10):
            nxt = Counter()
            for x, n in law.items():
                for y in pop:
                    nxt[x ^ y] += n
            law = nxt
            assert F(law[0], len(pop)**j) == ((1+2*F(1, 3)**j+F(-1, 3)**j)/4)**r


if __name__ == "__main__":
    joint()
    population()
    noisy()
    sums()
    print("Pair learning: 20160 bases, joint pass bounds, exact parity lift, "
          "one-bit noise coupling and sample relations passed")
