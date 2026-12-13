"""Finite checks for DT55, DT57, DT59 and DT61–62."""
from functools import cache
from itertools import combinations, permutations, product


def partitions(prefix=()):
    if len(prefix) == 8:
        yield prefix
    else:
        for value in range(max(prefix, default=-1)+2):
            yield from partitions(prefix+(value,))


def canonical(f):
    names = {}
    return tuple(names.setdefault(x, len(names)) for x in f)


def mask(indices):
    return sum(1 << i for i in indices)


def binary_device(hints):
    # N=2. Ordinary groups {0,1}, {2,3}, common group {4,5,6,7}.
    rows = ([(y, i, s) for y in range(8) for i in range(2)
             if y >= 4 or y//2 == i for s in range(4)] if hints else
            [(y, 0, 0) for y in range(8)])
    tests = []
    for pick in product((-1, 0, 1), (-1, 2, 3), (-1, 4, 5, 6, 7)):
        tests.append(mask(j for j, (y, _, _) in enumerate(rows) if y in pick))
    if hints:
        for b in range(2):
            tests.append(mask(j for j, (_, _, s) in enumerate(rows) if s >> b & 1))
        for v in range(4):
            tests.append(mask(j for j, (_, i, s) in enumerate(rows) if i and s == v))
    labels = [mask(j for j, (y, _, _) in enumerate(rows) if y == k) for k in range(8)]
    full = (1 << len(rows))-1

    @cache
    def distinct(u):
        return tuple(k for k, subset in enumerate(labels) if u & subset)

    @cache
    def branches(u):
        return sorted({(u & t, u & ~t) for t in tests if u & t and u & ~t},
                      key=lambda pair: max(x.bit_count() for x in pair))

    def optimum(f):
        @cache
        def fits(u, budget):
            count = len({f[y] for y in distinct(u)})
            if count == 1:
                return True
            if count > 1 << budget:
                return False
            return any(fits(a, budget-1) and fits(b, budget-1) for a, b in branches(u))

        return next(d for d in range(8) if fits(full, d))

    return optimum


def functions():
    # Swap labels inside groups, keeping the two hint values distinct.
    # Every one of these permutations preserves both menus.
    a, b = binary_device(True), binary_device(False)
    seen = set()
    representatives = 0
    for f in partitions():
        if f in seen:
            continue
        assert a(f) == b(f), f
        representatives += 1
        for p, q, r in product(permutations(f[:2]), permutations(f[2:4]), permutations(f[4:])):
            seen.add(canonical(p+q+r))
    assert len(seen) == 4140
    print(len(seen), "function partitions in", representatives, "symmetry classes.")


def strings():
    # All two-word states reachable using bit reads, single guesses or a
    # simultaneous guess. No path shorter than m per singleton.
    n = 3
    domain = frozenset(range(1 << n))
    start = (domain, domain)
    seen = {start}
    frontier = {start}
    for depth in range(2*n+1):
        following = set()
        for state in frontier:
            assert depth >= n*sum(len(s) == 1 for s in state)
            for i, s in enumerate(state):
                if len(s) == 1:
                    continue
                changes = [s-{g} for g in s]
                for j in range(n):
                    side = frozenset(x for x in s if x >> j & 1)
                    changes.append(max((side, s-side), key=len))
                for t in changes:
                    assert 2*len(t) >= len(s)
                    pair = list(state)
                    pair[i] = t
                    following.add(tuple(pair))
        frontier = following-seen
        seen.update(frontier)
    assert any(len(x) == len(y) == 1 for x, y in seen)
    print(len(seen), "string states through six operations.")


def columns():
    # Provisional histories can have entirely different vector orders.
    vectors = tuple(product(range(2), repeat=2))
    checked = 0
    for histories in product(permutations(vectors, 2), repeat=2):
        table = [tuple(histories[r][i][r] for r in range(2)) for i in range(2)]
        for r, history in enumerate(histories):
            for i, v in enumerate(history):
                assert v[r] == table[i][r]
                for row in product(range(2), repeat=2):
                    if not row[v[r]]:
                        continue
                    for w in vectors:
                        for old in range(4):
                            new = old | 1 << w[r]
                            enabled = lambda gate, m: row[gate[r]] and all(
                                row[j] for j in range(2) if m >> j & 1)
                            assert enabled(w, old) == enabled(table[i], new)
                            checked += 1
    print(checked, "continuations after a hit on a two-row list.")


def powers(a, modulus, d, count):
    result = []
    x = 1
    for _ in range(count):
        result.append(x)
        z, term = 0, x
        for b in range(d):
            if a >> b & 1:
                z ^= term
            term <<= 1
            if term >> d:
                term ^= modulus
        x = z
    return result


def gates():
    # Allow different witnesses for different sets as in the proof.
    pending = set(combinations(range(16), 8))
    for a in range(2, 4096):
        p = powers(a, 0x1053, 12, 16)
        for pattern in tuple(pending):
            basis = {}
            for j in pattern:
                x = p[j]
                while x and x.bit_length() in basis:
                    x ^= basis[x.bit_length()]
                if x:
                    basis[x.bit_length()] = x
            if len(basis) == 8:
                pending.remove(pattern)
        if not pending:
            break
    assert not pending
    print("All 12,870 eight-cell prescriptions support every bit pattern.")


def marking():
    # Twelve labels, two private copies per label, four probes. Generate
    # projected transcript sets, including partial and adaptive paths.
    n = 12
    labels = (1 << n)-1
    private = (1 << (2*n))-1
    probes = [mask(i for i in range(2*n) if (i % n + (i//n)*(1+j)) >> j & 1)
              for j in range(4)]
    projections = set()
    frontier = {private}
    for _ in range(3):
        projections.update((p | (p >> n)) & labels for p in frontier)
        frontier = {p & t for p in frontier for q in probes for t in (q, private ^ q)}
    large = [p for p in projections if p.bit_count() >= n//2]
    # Overlapping A leaves. Use a tighter load cutoff than the asymptotic
    # lemma to exercise both requirements nontrivially on twelve labels.
    leaves = [mask((i+j) % n for j in range(4)) for i in range(n)]
    good = [s for s in range(1 << n) if all(p & s for p in large)
            and max((s & leaf).bit_count() for leaf in leaves) <= 2]
    assert good and len(large) > 2
    assert all(all((s & p) or p.bit_count() < n//2 for p in projections) for s in good)

    # DT59. Check the avoidance probability as an exact count for every
    # remaining subset of three unequal groups.
    groups = ((0, 1), (2, 3, 4), (5, 6, 7, 8))
    choices = list(map(mask, product(*groups)))
    for remaining in range(1 << 9):
        expected = 1
        for g in groups:
            expected *= len(g) - (mask(g) & remaining).bit_count()
        assert sum(not (s & remaining) for s in choices) == expected
    print(len(good), "simultaneous markings and 512 grouped avoidance counts.")


def settled():
    # DT62. Exhaust all 3 by 3 Boolean tables, helper restrictions and
    # impossible rows. Freezing any remaining helper must agree on all
    # settled rows, even when the settled colors differ.
    mixed = total = 0
    for rows in product(range(8), repeat=3):
        for helpers in range(1, 8):
            for possible in range(1, 8):
                active = [i for i in range(3) if possible >> i & 1]
                left = [i for i in active if rows[i] & helpers not in (0, helpers)]
                fixed = [i for i in active if i not in left]
                if len({rows[i] & helpers for i in fixed}) > 1:
                    mixed += 1
                for z in range(3):
                    if helpers >> z & 1:
                        for i in fixed:
                            assert (rows[i] >> z & 1) == bool(rows[i] & helpers)
                total += 1
    assert mixed
    print(total, "helper restrictions including", mixed, "mixed settled outcomes.")


if __name__ == "__main__":
    functions()
    strings()
    columns()
    gates()
    marking()
    settled()
