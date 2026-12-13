"""DT126–128. Check the exposure and protection arguments on small set systems."""
from itertools import combinations, product
from math import comb


def masks(n, k):
    return [sum(1 << i for i in s) for s in combinations(range(n), k)]


def exposure():
    # Record exactly what the first positive search discloses. Rows are
    # selected adaptively. Check conditional independence by counting
    # consistent full arrays instead of assuming fresh trials.
    edges = masks(6, 4)
    rules = masks(6, 2)
    count = 0

    def visit(rows, live, hidden):
        nonlocal count
        assert len(rows) == prod_lengths(live)
        count += 1
        if not hidden:
            return
        chosen = rules[(len(rows) + sum(min(c) for c in live)) % len(rules)]
        groups = {}
        for row in rows:
            i = next((j for j in hidden if row[j] & chosen == chosen), None)
            key = (i, row[i]) if i is not None else (None, None)
            groups.setdefault(key, []).append(row)
        for (i, value), group in groups.items():
            after = list(live)
            for j in hidden:
                if i == j:
                    after[j] = {value}
                    break
                after[j] = {e for e in live[j] if e & chosen != chosen}
            visit(group, after, [j for j in hidden if j != i] if i is not None else [])

    def prod_lengths(sets):
        result = 1
        for s in sets:
            result *= len(s)
        return result

    visit(list(product(edges, repeat=4)), [set(edges) for _ in range(4)], list(range(4)))
    print("DT126: independent fibers after", count, "adaptive histories")


def protection():
    count = 0
    for u in (1, 2, 3):
        for edge in masks(8, 2*u):
            for old in range(256):
                free = edge & ~old
                if not free:
                    continue
                lock = (free & -free) if (edge & old).bit_count() >= u else 0
                for new in range(256):
                    if new & lock or (new & edge).bit_count() >= u:
                        continue
                    assert (old | new) & edge != edge
                    count += 1
    print("DT127: protected edge extensions", count)


def parameters():
    # Use integers even at the exponentially small probabilities in DT126.
    for k in (64, 256, 4096, 2**32):
        q = 1025*k
        start = (q-1).bit_length()
        for u in (start, start+1, 2*start, 4*start):
            if 4*u > k:
                continue
            m = 2*q*2050**(2*u)
            assert m*comb(2*u, u)*2**(5*u) <= 2**(32*u)
            assert comb(2*u, u)*2**(7*u) <= 1025**u
            assert comb(2*u, u)*2**(6*u+1) < 2**(32*u)
            assert q + 2**(5*u) + 2 < (5*u-1)*2**(6*u)
            assert q+2 < 5*u*(q//2)
    print("DT128: parameter inequalities through k=2^32")


if __name__ == "__main__":
    exposure()
    protection()
    parameters()
