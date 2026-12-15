"""Small exact checks for hidden-rows.md. Python standard library only."""

from collections import Counter
from itertools import combinations, permutations, product


def subsets(universe, sizes):
    return tuple(frozenset(s) for n in sizes for s in combinations(universe, n))


def exposures():
    """Condition on a list prefix, its values and any direct helper touches.

    Only equality patterns matter in the prefix, so fix its order and
    relabel remaining rows to put direct touches first. Count over all
    unseen helper values and injective suffixes, for every possible S.
    """
    R, ell, C = 4, 3, 4
    menus = subsets(range(C), (2, 3))
    cases = 0
    for p in range(ell):
        for t in range(R - p + 1):
            suffixes = list(permutations(range(p, R), ell - p))
            for values in product(range(C), repeat=p + t):
                for visible in menus:
                    if any(c not in visible for c in values[:p]):
                        continue  # This activation reuses an earlier row.
                    bad = total = 0
                    for suffix in suffixes:
                        row = suffix[0]
                        for more in product(range(C), repeat=R-p-t):
                            columns = values + more
                            total += 1
                            if row < p+t or columns[row] in visible:
                                bad += 1
                                continue
                            # Both tags, both leaf choices, same provisional flags.
                            assert not (visible & {columns[row]})
                            assert next(r for r in suffix
                                        if columns[r] not in visible) == row
                    assert bad * (R-p) * C == total * (
                        t*C + (R-p-t)*len(visible))
                    cases += 1
    return cases


def retries():
    """Rows and full/singleton choices can change with the copy."""
    columns = range(6)
    count = 0
    for n in range(1, 5):
        for hidden in product(columns, repeat=n):
            def solve(visible, tries):
                assert tries <= n+1
                # A full row always promotes on the first flag.
                worst = tries
                for c in set(hidden) - visible:
                    # A singleton misses exactly in these cases.
                    worst = max(worst, solve(visible | {c}, tries+1))
                return worst
            assert solve({0, 1}, 1) == 1+len(set(hidden)-{0, 1})
            count += 1
    return count


def times(a, b):
    """GF(8) with modulus x^3+x+1."""
    z = 0
    while b:
        if b & 1:
            z ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= 11
    return z


def adaptive_keys():
    """Three distinct copy names. Branch on truncated field values."""
    field = range(8)
    counts = Counter()
    for a, b, c in product(field, repeat=3):
        def key(x, bits):
            return (a ^ times(x, b ^ times(c, x))) >> (3-bits)
        first = key(0, 2)
        second = key(1+first, 1)
        third = key(5+second, 3)
        counts[first, second, third] += 1
    assert len(counts) == 4*2*8 and set(counts.values()) == {8}
    return len(counts)


def charges():
    checked = 0
    for p in range(3, 9):
        k = 2**p
        for q in range(1, 9):
            n = k**q
            spent = 0
            for i in range(q):
                primary = 8*p*k**i
                numbered = p*k**(i+1)
                spent += numbered
                assert primary + spent <= 4*numbered
                # Weight of each activation times the guessing bound.
                assert k**i * (n*k*p) <= n*(numbered+1)
                checked += 1
    return checked


if __name__ == "__main__":
    print("Conditional exposure laws", exposures())
    print("Adaptive retries", retries())
    print("Adaptive truncated key transcripts", adaptive_keys())
    print("Key and path charges", charges())
