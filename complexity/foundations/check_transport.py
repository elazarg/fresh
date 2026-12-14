"""Check the transport proof on small matchings, actual strip maps and toy matrices."""
from functools import lru_cache
from itertools import permutations, product
from random import Random


def step(i, j, n):
    return (j-i+n//2) % n - n//2


def winding(p):
    n = len(p)
    assert sorted(p) == list(range(n))
    total = sum(step(i, j, n) for i, j in enumerate(p))
    assert total % n == 0
    return total // n


def triples(pi):
    l = len(pi)
    return [(i, l+j, 2*l+i) for i, j in enumerate(pi)]


def geometry(pi):
    """Find minimum radius with winding −1 by assigning triples in order."""
    groups = triples(pi)
    n = 3*len(groups)
    costs = {(0, 0): 0}
    for source in groups:
        new = {}
        for j, group in enumerate(groups):
            for target in permutations(group):
                jumps = [step(i, j, n) for i, j in zip(source, target)]
                r = max(map(abs, jumps))
                if 2*r >= n:
                    continue
                for (mask, dist), old in costs.items():
                    if not mask >> j & 1:
                        key = mask | (1 << j), dist+sum(jumps)
                        new[key] = min(new.get(key, n), max(r, old))
        costs = new
    return costs.get(((1 << len(groups))-1, -n), n)


def brute(pi):
    groups = triples(pi)
    n = 3*len(groups)
    best = n
    for order in permutations(groups):
        for targets in product(*(permutations(g) for g in order)):
            p = [None]*n
            for src, dst in zip(groups, targets):
                for i, j in zip(src, dst):
                    p[i] = j
            if winding(p) == -1:
                r = max(abs(step(i, j, n)) for i, j in enumerate(p))
                if 2*r < n:
                    best = min(best, r)
    return best


def determinant(cols):
    """Nonzero Laurent coefficients modulo two via permutation expansion."""
    n = len(cols)

    @lru_cache(None)
    def expansion(i, used):
        if i == n:
            return {0}
        exponents = set()
        for j in cols[i]:
            if not used >> j & 1:
                k = (step(i, j, n)+i-j) // n
                exponents ^= {k+u for u in expansion(i+1, used | (1 << j))}
        return exponents

    return expansion(0, 0)


def multiply(a, b):
    out = []
    for col in b:
        v = set()
        for j in col:
            v ^= a[j]
        out.append(v)
    return out


def deletion():
    # Exhaust the binary maps on a three-position neighborhood, embedded
    # across a cut. Test the separation filter whenever its forward and
    # inverse implications apply. These need not be physical circuits.
    n = 12
    region = n-1, 0, 1
    unit = [{i} for i in range(n)]
    tested = 0
    for bits in range(512):
        m = unit.copy()
        for i, j in enumerate(region):
            m[j] = {k for t, k in enumerate(region) if bits >> (3*i+t) & 1}
        if not determinant(m):
            continue
        inv = unit.copy()
        for s in range(8):
            v, subset = set(), set()
            for i, j in enumerate(region):
                if s >> i & 1:
                    v ^= m[j]
                    subset.add(j)
            if len(v) == 1:
                inv[v.pop()] = subset
        assert multiply(inv, m) == unit
        for sizes in product((1, 3, 6), repeat=3):
            a = dict(zip(region, sizes))
            if any(a[j] > a[i]+2 for mat in (m, inv)
                   for i in region for j in mat[i]):
                continue
            b = [set() for _ in range(n)]
            for i in region:
                b[i] = {j for j in m[i] if a[i] > 4 and a[j] <= 2}
            if any(b):
                v = multiply(inv, b)
                assert not any(multiply(v, v))
                assert determinant(m) == determinant([x-y for x, y in zip(m, b)])
                tested += 1
    assert tested > 0
    return tested


def actual_maps():
    # The even triples are aligned. Reverse the odd Y indices, putting
    # two partners close together at each of the other physical seams.
    l = 320
    n = 3*l
    pi = [i if i % 2 == 0 else l-i for i in range(l)]
    groups = triples(pi)
    rep = [t[0 if i < l//2 else 2] for i, t in enumerate(groups)]
    nearby = {p: set(t)-{p} for t in groups for p in t}
    rng = Random(175)

    def note(a):
        return sum(sum(a[i] for i in t) >= 2 for t in groups) % 2

    def nonlinear_swap(a, data):
        # Conditional swap within one close pair fixes that majority.
        i, j, _ = groups[l-1]
        if data:
            a[i], a[j] = a[j], a[i]

    def mix(a):
        # I+J is orthogonal on four bits. Use it on three corresponding
        # sets in parallel, including across the artificial join.
        for arc in range(3):
            sites = [arc*l+l//2+i for i in range(-4, 4, 2)]
            parity = sum(a[i] for i in sites) % 2
            for i in sites:
                a[i] ^= parity

    def run(a, data, inverse):
        a = a.copy()
        if inverse:
            nonlinear_swap(a, data)
            mix(a)
            a[::2] = a[-2::2]+a[:-2:2]
        else:
            a[::2] = a[2::2]+a[:1]
            mix(a)
            nonlinear_swap(a, data)
        return a

    matrices = []
    for inverse in (False, True):
        original = None
        for data in (0, 1):
            a = [rng.randrange(2) for _ in range(n)]
            b = run(a, data, inverse)
            assert note(a) == note(b) and a == run(b, data, not inverse)
            cols = []
            for i, p in enumerate(rep):
                a[p] ^= 1
                changed = run(a, data, inverse)
                a[p] ^= 1
                hits = {q for q in range(n) if b[q] != changed[q]}
                assert all(abs(step(p, q, n)) <= 8 for q in hits)
                for q in hits:
                    assert all(any(abs(step(u, v, n)) <= 8 for u in nearby[p])
                               for v in nearby[q])
                cols.append({q % l for q in hits})
            if original is not None:
                assert cols == original
            original = cols
        matrices.append(cols)
    m, inv = matrices
    assert multiply(inv, m) == [{i} for i in range(l)]
    assert any(len(v) > 1 for v in m)
    assert determinant(m) == {-1} and determinant(inv) == {1}
    motion = [(i-2) % n if i % 2 == 0 else i for i in range(n)]
    assert winding(motion) == -1
    assert {frozenset(motion[i] for i in t) for t in groups} == set(map(frozenset, groups))


if __name__ == "__main__":
    for l in (2, 4):
        for pi in permutations(range(l)):
            b = geometry(pi)
            assert b == brute(pi)
            assert (b == 1) == (pi == tuple(range(l)))
    for l in (6, 8, 10):
        assert geometry(list(range(l))) == 1
        assert geometry([i if i % 2 == 0 else l-i for i in range(l)]) == 2
    tested = deletion()
    actual_maps()
    print(f"Transport checks passed: triple assignments, {tested} nonempty deletions, "
          "nonlinear strip map, marked determinants")
