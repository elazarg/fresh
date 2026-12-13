"""DT32–33. Exact one-coordinate optimizer for finite binary devices."""
from fractions import Fraction as F
from functools import cache
from itertools import product


def experiment_ratio(zero_rows, one_rows):
    """Return alpha and a maximizing (cheaper side, TV, cost) certificate.

    Each row lists all probe replies. Use the uniform distribution on each
    row list. Application to worst-case inputs in DT32 assumes symmetry.
    """
    n0, n1 = len(zero_rows), len(one_rows)
    rows = tuple(zero_rows) + tuple(one_rows)
    m = len(rows[0])
    assert n0 and n1 and all(len(r) == m for r in rows)
    assert set(zero_rows).isdisjoint(one_rows)
    scale = n0*n1
    start = tuple(range(len(rows)))

    @cache
    def children(active):
        result = []
        for j in range(m):
            groups = {}
            for i in active:
                groups.setdefault(rows[i][j], []).append(i)
            if len(groups) > 1:
                result.append(tuple(map(tuple, groups.values())))
        return tuple(result)

    def optimize(side):
        num, den = 0, 1

        @cache
        def best(active):
            # Unconditional mass times scale. Summing positive differences
            # over the terminal histories gives the total variation.
            n = sum(i < n0 for i in active)
            p0, p1 = n*n1, (len(active)-n)*n0
            tv = max(0, p1-p0)
            winner = (tv*den, tv, 0)
            for split in children(active):
                parts = [best(child) for child in split]
                gain = sum(v for _, v, _ in parts)
                cost = (p0, p1)[side] + sum(c for _, _, c in parts)
                winner = max(winner, (gain*den-cost*num, gain, cost))
            return winner

        # At lambda = num/den, maximize TV - lambda * expected cost.
        # Each strict increase switches to a higher finite policy ratio.
        while True:
            best.cache_clear()
            diff, gain, cost = best(start)
            if diff == 0:
                return F(num, den), (side, F(num, scale), F(den, scale))
            assert diff > 0 and cost > 0
            num, den = gain, cost

    return max(map(optimize, (0, 1)))


def words(m, minority):
    return [tuple(i == minority for i in range(m)),
            tuple(i != minority for i in range(m))]


def single_minority():
    for m in range(3, 13):
        zero, one = zip(*(words(m, i) for i in range(m)))
        ratio, (side, tv, cost) = experiment_ratio(zero, one)
        assert ratio == (F(2, 5) if m == 3 else F(m-2, m))
        assert (ratio*F(3, 2) > 1) == (m >= 7)
        print("m =", m, "alpha =", ratio, "side", side, "TV", tv, "cost", cost)


def controls():
    # An erasure channel has coefficient equal to its reciprocal mean wait.
    from itertools import combinations
    for n in range(1, 9):
        for h in range(n):
            zero, one = [[tuple(None if i in blank else bit for i in range(n))
                          for blank in combinations(range(n), h)] for bit in (0, 1)]
            assert experiment_ratio(zero, one)[0] == F(n-h+1, n+1)
    # No need for a symmetry exchanging signs. A zero word versus a
    # single 1 in a uniformly random position has one-sided cost (n+1)/2.
    for n in range(2, 10):
        assert experiment_ratio([(0,)*n], [words(n, i)[0] for i in range(n)])[0] == F(2, n+1)
    print("36 erasure controls and 8 asymmetric controls passed.")


def score():
    checked = 0
    for u0, u1, c0, c1, pi in product(
            (F(j, 8) for j in range(9)), (F(j, 8) for j in range(9)),
            (1, F(5, 3), 3), (1, F(9, 4), 3), (F(1, 99), F(1, 2), F(98, 99))):
        if u0 >= u1:
            continue
        a = (u1-u0)/((1-pi)*c0+pi*c1)
        t = u0+(1-pi)*a*c0
        f0, f1 = [(t-r)/(1-pi) for r in (0, 1)], [(r-t)/pi for r in (0, 1)]
        assert (1-u0)*f0[0]+u0*f0[1] == a*c0
        assert (1-u1)*f1[0]+u1*f1[1] == a*c1
        assert all((1-pi)*x+pi*y == 0 for x, y in zip(f0, f1))
        assert (1-pi)*max(f0)+pi*max(f1) == 1
        checked += 1
    print(checked, "score identities passed.")


if __name__ == "__main__":
    single_minority()
    controls()
    score()
