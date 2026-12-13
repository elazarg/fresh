"""Finite checks for TM11–13, with exact counts and fractions."""
from fractions import Fraction
from itertools import product
from math import comb, prod


def check_address_supports(n, w):
    # Each entry is the set of reachable states after the given address,
    # unioned over all incoming states attainable on a zero history.
    count = 0
    for reach in product(range(1, 1 << w), repeat=n):
        sources = [set(x for x, mask in enumerate(reach) if mask >> s & 1)
                   for s in range(w)]
        targets = {x for xs in sources if len(xs) == 1 for x in xs}
        assert len(targets) < w
        for x in set(range(n)) - targets:
            alternatives = 0
            for y, mask in enumerate(reach):
                if x != y:
                    alternatives |= mask
            assert reach[x] & ~alternatives == 0
        count += 1
    return count


def check_schedules():
    # Three rows of weights 1,2,3. Lists of at most two of three addresses.
    masses = [sum(j+1 for j in range(3) if s >> j & 1) for s in range(8)]
    columns = []
    for lists in product(range(7), repeat=3):
        hits = [sum(1 << j for j, row in enumerate(lists) if row >> x & 1)
                for x in range(3)]
        covered = [all(h & s for h in hits) for s in range(8)]
        assert Fraction(sum(covered), 8)**2 <= prod(
            1-Fraction(1, 2**h.bit_count()) for h in hits)
        columns.append((hits, covered))
    for (a, ca), (b, cb) in product(columns, repeat=2):
        worst = max(masses[7 ^ (x | y)] for x in a for y in b)
        dual = max(masses[s] for s in range(8) if not ca[s] and not cb[s])
        assert worst == dual
    return len(columns)**2


def check_partition(b, t):
    # Inclusion-exclusion for uniform subsets seeing every group.
    k = b*t
    counts = [sum((-1)**i * comb(b, i) * comb(k-i*t, j)
                  for i in range(b+1)) for j in range(k+1)]
    probs = [Fraction(v, comb(k, j)) for j, v in enumerate(counts)]
    assert probs == sorted(probs)
    independent = sum(v*7**(k-j) for j, v in enumerate(counts))
    assert independent == (8**t-7**t)**b
    tail = sum(comb(k, j)*7**(k-j) for j in range(k//4+1, k+1))
    assert 8**k * probs[k//4] >= independent - tail
    if t >= 100:
        assert 2*tail <= independent


if __name__ == '__main__':
    print("TM11 address support maps checked", check_address_supports(4, 3))
    print("TM11–12 weighted two-column schedules checked", check_schedules())
    for groups, size in product(range(2, 6), [1, 2, 4, 8, 16, 100]):
        check_partition(groups, size)
    print("TM13 balanced partitions through 500 rows checked")
