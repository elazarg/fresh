"""Finite checks of DT50 and DT52–54, DT56 and DT58. No Monte Carlo assertions."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from random import Random

from check_exclusion import cost, covers


def selector(n, by_row):
    # The external probe gives index z. A gives individual bits of y.
    # Recompute the two-ply pruning game at every stage and traverse
    # all successful responses or all external inputs, respectively.
    ys = (1 << (1 << n)) - 1
    zs = (1 << n) - 1
    ones = [sum(1 << y for y in range(1 << n) if y >> z & 1) for z in range(n)]
    if by_row:
        cover = [(1 << y, z, c) for y in range(1 << n)
                 for c, z in enumerate((zs ^ y, y)) if z]
    else:
        cover = [(s, 1 << z, c) for z, mask in enumerate(ones)
                 for c, s in enumerate((ys ^ mask, mask))]
    counts = Counter()

    @lru_cache(None)
    def step(active, possible, external):
        size = Counter(c for _, _, c in active)
        for z in range(n):
            if external >> z & 1:
                for c, mask in enumerate((ys ^ ones[z], ones[z])):
                    union = 0
                    for s, t, color in active:
                        if color == c and t >> z & 1:
                            union |= s
                    assert not (mask & possible & ~union)
        if len(size) == 1:
            return

        def success(v):
            # Weight removed >= 1/4. Multiply by 4*M0*M1.
            return 2*sum(size[1-c] for s, _, c in active if not s & v) >= size[0]*size[1]

        @lru_cache(None)
        def force(v, depth):
            if success(v):
                return (v,)
            if depth:
                for mask in ones:
                    left, right = v & mask, v & ~mask
                    if left and right and force(left, depth-1) and force(right, depth-1):
                        return force(left, depth-1) + force(right, depth-1)
            return ()

        def advance(kept, new_y, new_z):
            after = Counter(c for _, _, c in kept)
            assert 2*after[0]*after[1] <= size[0]*size[1]
            step(kept, new_y, new_z)

        choices = force(ys, 2)
        if choices:
            counts["standalone"] += 1
            for v in choices:
                if v & possible:
                    advance(tuple(r for r in active if r[0] & v), possible & v, external)
        else:
            counts["simulation"] += 1
            for z, mask in enumerate(ones):
                if external >> z & 1:
                    for c, v in enumerate((ys ^ mask, mask)):
                        if not force(v, 1):
                            kept = tuple(r for r in active if r[2] == c or not r[0] & v)
                            advance(kept, possible, 1 << z)
    step(tuple(cover), ys, zs)
    return counts


def completions():
    # Enumerate every reserved column vector and possible set of <N
    # heavy cells for N=3, using the entire matrix family with tags.
    n = 3
    boards = range(1 << (n*n))
    checked = 0
    for k in product(range(n), repeat=n):
        selected = sum(1 << (i*n+j) for i, j in enumerate(k))
        other = [b for b in range(n*n) if not (selected >> b & 1)]
        for u in range(n):
            for cells in combinations(other, u):
                zeros = sum(1 << b for b in cells)
                matches = [y for y in boards if not y & zeros and y & selected == selected]
                assert len(matches)*(1 << n) >= n+2
                outcomes = {y & selected for y in boards if not y & zeros}
                assert {0, selected} <= outcomes
                checked += 1
    for n in range(8, 257):
        assert 1+2*n*n <= 2**n
        for m in (n, (n-1).bit_length()):
            t = n*m//4
            assert 2**n > t+1
            assert 6*n*n-1-m >= 4*m*n
            assert 2**(t+n+t//m) * t**(t//m) < 2**(4*m*n)
    print(checked, "reservation patterns and counting bounds through N=256.")


def code_checks():
    rng = Random(56)
    for d in range(1, 6):
        # Find a matrix and verify that NO d-1 deletions kill the span.
        for _ in range(100):
            rows = [rng.getrandbits(8*d) for _ in range(d)]
            span = [0]
            for r in rows:
                span += [x ^ r for x in span]
            if min(x.bit_count() for x in span[1:]) >= d:
                break
        else:
            raise AssertionError("no matrix")
        for erased in combinations(range(8*d), d-1):
            mask = sum(1 << i for i in erased)
            assert len({x & ~mask for x in span}) == 2**d
    print("All projections through threshold five verified.")


def forced_regions():
    for n in range(2, 5):
        selections = [sum(1 << (i*n+j) for i, j in enumerate(k))
                      for k in product(range(n), repeat=n)]
        # Board with zeros exactly on the first selection. Test all crosses.
        assert sum(not (b & ~a) for a, b in product(selections, repeat=2)) == n**n

    def pairs(counts):
        return sum(x*y for x, y in combinations(counts, 2))

    transitions = 0
    for sizes in product(range(1, 5), repeat=4):
        total = pairs(sizes)
        degrees = [sum(sizes)-x for x in sizes]
        assert max(x*y for x, y in zip(sizes, degrees)) <= total
        for keep in product(*(range(x+1) for x in sizes)):
            if 2*sum(x*y for x, y in zip(keep, degrees)) <= 3*total:
                assert 4*pairs(keep) <= 3*total
                transitions += 1
    print(transitions, "four-color deletions and crossed boards through N=4.")


def tables():
    # Two raw bits. There are two complete trees, one per root order.
    # Each table has 3 queryable nodes. Enumerate all off-path replies
    # and all independent row choices at the same answer.
    words = list(product(range(2), repeat=2))

    def expanded(labels):
        for a, b in product(range(4), repeat=2):
            if labels[a] != labels[b]:
                continue
            for u, v in words:
                x, y = words[a]
                s, t = words[b]
                yield labels[a], (x, u if x else y, y if x else u,
                                  t, v if t else s, s if t else v)

    def price(rows, family):
        parts = [frozenset(i for i, (_, word) in enumerate(rows) if word[j])
                 for j in range(len(rows[0][1]))]
        goals = tuple(frozenset(i for i, (label, _) in enumerate(rows) if label in g)
                      for g in family)
        return cost(parts, goals)

    checks = 0
    for labels in ((0, 1, 2, 3), (0, 0, 1, 2), (0, 1, 1, 2), (0, 1, 1, 0)):
        a = list(zip(labels, words))
        b = list(expanded(labels))
        for family in covers(frozenset(labels)):
            assert price(a, family) == price(b, family)
            checks += 1
    print(checks, "standalone optima with arbitrary jumps in two binary trees.")


def prefixes():
    # Full depth-six tree. Two blocks, three distinct coordinates each.
    # Condition one arbitrary coordinate to zero before freezing. Check
    # each node's address against every possible actual path, including
    # off-path queries and the endpoint at which weight first increases.
    nodes = [p for i in range(6) for p in product(range(2), repeat=i)]
    checked = 0
    for path in product(range(2), repeat=6):
        for p in nodes:
            turn = next((i for i, b in enumerate(p) if path[i] != b), len(p))
            length = turn+1
            for tail in product(range(2), repeat=6-length):
                new = path[:length] + tail
                assert (new[:len(p)] == p) == (path[:len(p)] == p)
                if new[:len(p)] == p:
                    assert new[len(p)] == path[len(p)]
            # Blocks alternate. The 3rd occurrence is at position 5 or 6.
            for w, endpoint in enumerate((5, 6), start=1):
                if length >= endpoint:
                    assert path[:endpoint-1] == p[:endpoint-1]
                    for zero in range(6):
                        if path[zero]:
                            continue
                        for block in range(w):
                            fixed = set(range(block, endpoint-1, 2)) - {zero}
                            assert len(fixed) >= 3-1-1
            checked += 1
    print(checked, "path/address pairs with all suffix changes checked.")


if __name__ == "__main__":
    cases = selector(3, True) + selector(5, False)
    assert cases["standalone"] and cases["simulation"]
    print("Pruning games", dict(cases))
    completions()
    code_checks()
    forced_regions()
    tables()
    prefixes()
