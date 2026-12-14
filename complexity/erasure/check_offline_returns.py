"""ER158–164. Exact finite tests for offline reversible computation."""
from collections import Counter
from itertools import combinations, permutations, product
from math import ceil, log2


def dot(x, y):
    return (x & y).bit_count() % 2


def rank(vectors):
    basis = {}
    for x in vectors:
        while x and x.bit_length() in basis:
            x ^= basis[x.bit_length()]
        if x:
            basis[x.bit_length()] = x
    return len(basis)


def interaction(table, n):
    return {(i, j) for i, j in combinations(range(n), 2)
            if any(table[x] ^ table[x ^ (1 << i)] ^ table[x ^ (1 << j)]
                   ^ table[x ^ (1 << i) ^ (1 << j)] for x in range(1 << n))}


def terminal(table):
    """ER1 on a total truth table in low-bit-first order."""
    counts = Counter({tuple(table): 1})
    while len(next(iter(counts))) > 1:
        targets = [Counter(), Counter()]
        for f, amount in counts.items():
            for bit in range(2):
                targets[bit][f[bit::2]] += amount
        counts = targets[0] | targets[1]
    return max(counts.values())


def is_clique_schedule(order, edges):
    return all(max(order.index(i), order.index(j)) <=
               len(order)-1-max(order[::-1].index(i), order[::-1].index(j))
               for i, j in edges)


def cut_test(table, order):
    """Compare equality relations under common continuations, using the whole table."""
    for t in range(1, len(order)):
        left = set(order[:t])-set(order[t:])
        right = set(order[t:])-set(order[:t])
        for i, j in product(left, right):
            for x in range(len(table)):
                other = x ^ (1 << j)
                if (table[x] == table[x ^ (1 << i)]) != (table[other] == table[other ^ (1 << i)]):
                    return False
    return True


def schedules():
    n, cases = 3, 0
    words = [w for size in range(n, 2*n)
             for w in product(range(n), repeat=size) if len(set(w)) == n]
    for mask in range(1 << (1 << n)):
        table = [(mask >> x) & 1 for x in range(1 << n)]
        edges = interaction(table, n)
        cover = min(r.bit_count() for r in range(1 << n)
                    if all((r >> i | r >> j) & 1 for i, j in edges))
        best = 2*n
        for order in words:
            ok = cut_test(table, order)
            assert ok == is_clique_schedule(order, edges)
            if ok:
                best = min(best, len(order))
            cases += 1
        assert best == n+cover
    return cases


def quadratic_checks():
    cases = 0
    for n in range(1, 6):
        pairs = list(combinations(range(n), 2))
        for graph in range(1 << len(pairs)):
            edges = [(i, j) for t, (i, j) in enumerate(pairs) if graph >> t & 1]
            rows = [sum(1 << j for i, j in edges if i == t) for t in range(n)]
            sym = [row | sum(1 << i for i, j in edges if j == t)
                   for t, row in enumerate(rows)]
            g = 0
            for i in range(n):
                prefix = [row >> (i+1) for row in rows[:i+1]]
                g += rank(prefix) - rank(prefix[:-1])
            table = [sum(((x >> i) & (x >> j) & 1) for i, j in edges) % 2
                     for x in range(1 << n)]
            for linear in (0, (1 << n)-1):
                b = ceil(log2(terminal([y ^ dot(linear, x) for x, y in enumerate(table)])))
                assert g-1 <= b <= g
            r = rank(sym)//2
            walsh = [sum((-1)**(y ^ dot(a, x)) for x, y in enumerate(table))
                     for a in range(1 << n)]
            assert max(map(abs, walsh)) == 1 << (n-r)
            # Try every induced subgraph as the surviving singleton coordinates.
            for s in range(1 << n):
                sr = rank([row & s for i, row in enumerate(sym) if s >> i & 1])
                assert sr % 2 == 0
                assert (sr == 0) == all(not ((s >> i) & (s >> j) & 1) for i, j in edges)
            cases += 1
    for order in permutations(range(6)):
        table = [sum(((x >> order[i]) & (x >> order[i+1]) & 1) for i in range(0, 6, 2)) % 2
                 for x in range(64)]
        assert terminal(table) >= 8
    return cases


def address_checks():
    # All normalized three-state two-bit transitions meeting the global permutation test.
    count = 0
    for addresses in product(range(2), repeat=3):
        for targets in product(range(3), repeat=3):
            steps = [tuple(targets[i] if x >> a & 1 else i for i, a in enumerate(addresses))
                     for x in range(4)]
            if all(len(set(row)) == 3 for row in steps):
                assert all(addresses[i] == addresses[v] for i, v in enumerate(targets))
                count += 1
    for l in (1, 2, 3):
        n = 2*l+2**l
        mask = (1 << l)-1
        truth = []
        for x in range(1 << n):
            i, j, data = x & mask, (x >> l) & mask, x >> (2*l)
            truth.append((data >> i) & (data >> j) & 1)
        assert len(interaction(truth, n)) == n*(n-1)//2
    return count


def adaptive_paths():
    # With three states, at most one class of a normalized layer moves.
    moves = [[(s, None) for s in range(3)]]
    for perm in permutations(range(3)):
        if perm != (0, 1, 2):
            for i in range(3):
                moves.append([(v, i if v != s else None) for s, v in enumerate(perm)])
    examples = 0
    for program in product(moves, repeat=4):
        paths = []
        for x in range(8):
            s, counts = 0, [0]*3
            for step in program:
                v, i = step[s]
                if i is not None:
                    counts[i] += 1
                    if x >> i & 1:
                        s = v
            paths.append((s, counts))
        states = [p[0] for p in paths]
        if len(set(states)) > 2:
            continue
        examples += 1
        for x, (s, counts) in enumerate(paths):
            sensitive = [s != states[x ^ (1 << i)] for i in range(3)]
            active = sum(1 << i for i, v in enumerate(counts) if v)
            assert all((x ^ y) & active or states[y] == s for y in range(8))
            assert all(v != 1 or sensitive[i] for i, v in enumerate(counts))
            assert sum(counts) >= 2*active.bit_count()-sum(sensitive)
        if states[0] == 0:
            u, v = paths[0][1].count(0), paths[0][1].count(1)
            assert v <= sum(states[1 << i] != 0 for i in range(3))
            assert u*(u-1)//2 <= sum(states[y] == 0 for y in (3, 5, 6))
    return examples


if __name__ == "__main__":
    print("Schedule/return comparisons", schedules())
    print("Ordered quadratic graphs", quadratic_checks())
    print("Normalized adaptive permutations", address_checks())
    print("Clean three-state adaptive programs", adaptive_paths())
