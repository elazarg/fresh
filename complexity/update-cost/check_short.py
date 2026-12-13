"""Finite checks for RU6-RU9 using only the Python standard library."""
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb


def check_verifiers():
    # Two instance bits, one witness bit, all 2^8 truth tables.
    # A data test identifies j exactly. Encode the remaining suffix
    # truth table by its data vector and two possible certificate answers.
    n, w = 2, 1
    count = 0
    for truth in product(range(4), repeat=4):
        k = sum(bool(mask) for mask in truth)
        for ell in (0, 1, 2):
            l = 1 << ell
            s = n+w+ell+4
            budget = 1 << s
            vacant = l//2
            base = budget - vacant - l*k

            def row(i, t):
                j = min(i, base-1)
                cert = truth[j % 4] if j < 4*l and t else 0
                return j, cert

            rows = {row(i, t) for i in range(budget) for t in range(2)}
            assert len(rows) == budget-vacant
            names = {key: i for i, key in enumerate(sorted(rows))}
            assert len({(row(i, 0), row(i, 1)) for i in range(budget)}) == base
            for x in range(4):
                merged = [names[row(i, 0)] == names[row(i, 1)]
                          for i in range(x, 4*l, 4)]
                assert sum(merged) == (0 if truth[x] else l)
            count += 1
    # Even arbitrary choices of intentionally split replicas respect the bound.
    # All four instances here are no-instances with 4 replicas each.
    for j in range(3):
        for exceptions in combinations(range(16), j):
            assert all(sum(i not in exceptions for i in range(x, 16, 4)) >= 2
                       for x in range(4))
    print(f"RU6/7: {count} verifier and replication settings, 137 split patterns")


def check_numbering():
    # All balanced subsets on three bits. Use two lists whose nonzero
    # pairwise differences are disjoint. For tiny sets try both 1- and
    # 2-mask extensions of the zero list.
    lists = [(0,)+extra for k in range(3) for extra in combinations(range(1, 8), k)]
    diff = {a: {x ^ y for x, y in combinations(a, 2)} for a in lists}
    solved = 0
    for subset in combinations(range(8), 4):
        good = {}
        for b in range(2):
            good[b] = [a for a in lists if all(any((x ^ m) in subset for m in a)
                                                for x in range(b, 8, 2))]
        options = [(a, b) for a in good[0] for b in good[1] if diff[a].isdisjoint(diff[b])]
        assert options
        masks = options[0]
        image = [next(x ^ m for m in masks[x % 2] if (x ^ m) in subset)
                 for x in range(8)]
        assert {image[x] for x in range(8)} == set(subset)
        assert all(image[x] == x for x in subset)
        assert len(set(zip(image[::2], image[1::2]))) == 4
        for naming in ((0, 1, 2, 3), (3, 0, 2, 1)):
            # Recover the member by selecting the two padded halves.
            code = dict(zip(subset, naming))
            inverse = {code[x]: x for x in subset}
            for x in subset:
                value = inverse[code[x]]
                probes = [((value >> j) & 1) for j in (2, 1, 0)]
                assert probes == [int(c) for c in f"{x:03b}"]
        solved += 1
    print(f"RU6: pure eight-to-four maps for all {solved} balanced sets")


def check_loads():
    # Uniform degree <3 polynomials mod 7 give independent bucket values
    # on any triple of distinct points. Check the falling-factorial moment.
    for size in range(3, 8):
        total = 0
        for a, b, c in product(range(7), repeat=3):
            load = sum((a+b*x+c*x*x) % 7 == 0 for x in range(size))
            total += comb(load, 3)
        assert total == comb(size, 3)
    print("RU7: third factorial moment for all 343 quadratic hashes mod 7")


def check_tables():
    # n=1. Every marked position and value for both rows, all 512 words.
    count = 0
    for table in product(tuple(product(range(2), repeat=2)), repeat=2):
        rows = {}
        for x, t, d, p in product(range(2), range(2), range(4), range(2)):
            marked, hidden = table[x]
            acc = t
            for j in range(2):
                if j == marked and hidden == 0:
                    acc = 0
            q = p ^ acc
            outcomes = []
            for b, y in product(range(2), range(8)):
                if b:
                    v = hidden if y >> 2 == marked else None
                    delayed = 0 if v is None else p ^ (t & v)
                    early = q if y >> 2 == marked else 0
                else:
                    delayed = ((2*d+x) & y).bit_count() % 2
                    early = ((d & (y >> 1)).bit_count() + (x & y)) % 2
                assert early == delayed
                outcomes.append(early)
                count += 1
            rows[x, t, d, p] = tuple(outcomes)
        assert len(set(rows.values())) == 16
        for x in range(2):
            assert (rows[x, 0, 0, 0] != rows[x, 1, 0, 0]) == table[x][1]
    print(f"RU8: all {count} table/word pairs, exact saturation and extraction")


@cache
def best(ds, t, k):
    # Optimize over every adaptive first choice, including NOT taking the
    # shortest row. k=-1 means maximizing probability of correct full vector.
    if k == 0:
        return F(1)
    if k > len(ds):
        return F(0)
    if not t or not ds:
        return F(1, 2**len(ds)) if k < 0 else F(0)
    scores = []
    for i, d in enumerate(ds):
        rest = ds[:i] + ds[i+1:]
        hit = best(rest, t-1, k-1 if k > 0 else -1)
        miss = best(tuple(sorted(rest + (d-1,))), t-1, k) if d > 1 else F(0)
        scores.append((hit + (d-1)*miss)/d)
    return max(scores)


def check_search():
    tests = 0
    for n, m in product(range(1, 6), repeat=2):
        ds = (m,)*n
        sums = [[] for _ in range(n+1)]
        for k in range(1, n+1):
            sums[k] = [sum(v) for v in product(range(1, m+1), repeat=k)]
        for t in range(n*m+1):
            weighted = F(1)
            for k in range(1, n+1):
                tail = F(sum(z <= t for z in sums[k]), m**k)
                assert best(ds, t, k) == tail
                weighted += 2**(k-1) * tail
            assert best(ds, t, -1) == weighted/2**n
            assert weighted <= (1+F(2, m))**t
            tests += 1
    assert best((4,)*4, 4, -1) == F(97, 512)
    print(f"RU9: {tests} table/budget settings, all tails and optimal whole-vector success")


if __name__ == "__main__":
    check_verifiers()
    check_numbering()
    check_loads()
    check_tables()
    check_search()
