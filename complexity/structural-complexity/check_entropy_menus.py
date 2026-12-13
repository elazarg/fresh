"""DT83, DT84, DT87. Exhaustive small tests of guessing, spacing and hash estimates."""
from itertools import product, combinations
from functools import cache
from fractions import Fraction as Q


def guessing():
    total = 0
    for prior in product(range(3), repeat=6):
        cuts = [frozenset(range(i)) for i in range(1, 6)]
        for probes in (cuts, cuts+[frozenset((1, 3, 5))]):
            @cache
            def best(s, t, k):
                score = sum(sorted((prior[i] for i in s), reverse=True)[:k])
                if t and len(s) > k:
                    for p in probes:
                        if s-p and s & p:
                            score = max(score, best(s-p, t-1, k)+best(s & p, t-1, k))
                return score

            for t, k in product(range(4), (1, 2)):
                assert best(frozenset(range(6)), t, k) == sum(sorted(prior, reverse=True)[:k << t])
                total += 1
            best.cache_clear()
    print("List guessing optima", total)


def compositions(n, k):
    for cuts in combinations(range(1, n), k-1):
        yield tuple(y-x for x, y in zip((0,)+cuts, cuts+(n,)))


def spacing():
    def margin(left, right):
        m = sum(left)
        values = [0]
        for w in left+right:
            values += [x+w for x in values]
        assert values.count(m) >= 2
        return sorted(abs(x-m) for x in values)[2]

    checked = 0
    for a, b in product(range(1, 6), repeat=2):
        assert margin((b,)*a, (1,)*(b-1)+(a*b-b+1,)) == 1
        if max(a, b) <= 3:
            for m in range(max(a, b), 13):
                for l, r in product(compositions(m, a), compositions(m, b)):
                    assert a*b*margin(l, r) <= m
                    checked += 1
    print("Balanced integer priors", checked)


def affine():
    # All affine two-bit hashes of three-bit inputs, including rank-deficient maps.
    hashes = [tuple(((i & x).bit_count() % 2 | ((j & x).bit_count() % 2) << 1) ^ z
                    for x in range(8)) for i, j, z in product(range(8), range(8), range(4))]
    for x, y in combinations(range(8), 2):
        for a, b in product(range(4), repeat=2):
            assert sum(h[x] == a and h[y] == b for h in hashes) == len(hashes)//16
    for m in (2, 4, 6, 8):
        for mask in range(1 << m):
            value = sum((-1)**((x & (x >> (m//2))).bit_count() +
                               (x & mask).bit_count()) for x in range(1 << m))
            assert abs(value) == 1 << (m//2)
    # Variance of counts in an independently permuted group of four slots.
    groups = list(combinations(range(8), 4))
    checked = 0
    for counts in product(range(3), repeat=8):
        mean = sum(counts)
        var = Q(sum((2*sum(counts[i] for i in group)-mean)**2
                  for group in groups), len(groups)*4)
        assert var <= Q(sum(u*u for u in counts), 2)
        checked += 1
    print("Affine pairs and inner product signs passed,", checked, "slot variances")


def cut_rounding():
    # Compare realizing small masses with cuts at individual atom boundaries.
    count = 0
    for weights in product(range(1, 4), repeat=5):
        prefixes = [sum(weights[:i]) for i in range(6)]
        for a, b in combinations(range(sum(weights)+1), 2):
            lo, hi = (max(x for x in prefixes if x <= v) for v in (a, b))
            assert abs(a-lo)+abs(b-a-hi+lo)+abs(b-hi) <= 4*max(weights)
            count += 1
    print("Small atom allocations", count)


if __name__ == "__main__":
    guessing()
    spacing()
    affine()
    cut_rounding()
