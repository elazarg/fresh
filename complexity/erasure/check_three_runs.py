"""ER155–156. Full binary trees and the four-coordinate arbitrary-order certificate."""
from functools import cache
from itertools import combinations_with_replacement, permutations, product

from check_refresh import F, cdf, evaluate, joint, normalize


@cache
def profiles(g, b):
    """Joint probability at budgets 0..g under independent node predictions.

    Keep all shapes here (small g,b). Repeated paths are permitted.
    """
    if g == 0:
        return {(F(1),)}
    ans = set()
    for i in range(b//2+1):
        for left, right in product(profiles(g-1, i), profiles(g-1, b-i)):
            a = (F(i == 0), *left, F(1))
            c = (F(i == b), *right, F(1))
            ans.add(tuple((a[j+1]*c[j]+a[j]*c[j+1])/2 for j in range(g+1)))
    return ans


def triple(g, r):
    return (cdf(g-1, r)*joint(g-1, r-1)+cdf(g-1, r-1)*joint(g-1, r))/2


def certificate():
    # Canonical first path. Precompute the record and suffix for each initial vector.
    bets = list(product(range(2), repeat=4))
    paths = [tuple(zip(order, bits)) for order in permutations(range(4)) for bits in bets]

    def first(path, vector):
        for j, (i, x) in enumerate(path):
            if vector[i] != x:
                return (frozenset(path[:j]), i, x), path[j+1:]
        return None, ()

    table = [[first(p, v) for v in bets] for p in paths]

    @cache
    def conditional(suffixes):
        # Scale a group of k by 8^k. It consults at most 3k fresh fair bits.
        p = evaluate(normalize(suffixes), 1) * 8**len(suffixes)
        assert p.denominator == 1
        return p.numerator

    best, ties = 8192, 0
    for a, b in combinations_with_replacement(table, 2):
        total = 0
        for outcomes in zip(table[0], a, b):
            groups = {}
            weight = 1
            for record, suffix in outcomes:
                if record is None:
                    weight *= 8
                else:
                    groups.setdefault(record, []).append(suffix)
            for group in groups.values():
                weight *= conditional(tuple(group))
            total += weight
        if total < best:
            best, ties = total, 0
        ties += total == best
    assert F(best, 16*8**3) == triple(4, 2) == F(69, 256)
    print(len(paths)*(len(paths)+1)//2, "relative triples,", ties, "tight at", best, "/ 8192")


if __name__ == "__main__":
    for g in range(2, 10):
        for r in range(g+1):
            for b, formula in enumerate((cdf, joint, triple), start=1):
                assert min(p[r] for p in profiles(g, b)) == formula(g, r)
    certificate()
