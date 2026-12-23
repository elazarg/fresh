"""Construct the 98- and 242-operation tests and certify their stated outcomes."""
from fractions import Fraction as F
from itertools import combinations, product

from forward_check import broadcast, issue_graph, moving
from ladder_check import Rel, tc


def subsets(n, sizes):
    return [frozenset(s) for k in sizes for s in combinations(range(n), k)]


def history(threads):
    """One write per register. Read syntax is (name, bit), write syntax (name, None)."""
    ops = [(i, name, bit) for i, thread in enumerate(threads) for name, bit in thread]
    writes = {name: e for e, (_, name, bit) in enumerate(ops) if bit is None}
    assert len(writes) == sum(bit is None for _, _, bit in ops)
    ev = [(i, 'W' if bit is None else 'R', name) for i, name, bit in ops]
    rf = {e: writes[name] if bit else None
          for e, (_, name, bit) in enumerate(ops) if bit is not None}
    assert all(ev[r][0] != ev[writes[ev[r][2]]][0] for r in rf)
    x = Rel(ev, rf, {name: (w,) for name, w in writes.items()})
    assert broadcast(x) and moving(x)
    return x, writes, tc(issue_graph(x))


def boolean_test():
    layers = subsets(6, range(1, 6))
    threads = []
    for a in layers:
        th = [(a-{i}, 1) for i in sorted(a) if len(a) > 1]
        if len(a) == 5:
            th.append((frozenset(range(6))-a, 0))
        else:
            th.append((a, None))
        threads.append(th)
    x, writes, reach = history(threads)
    assert (x.n, len(writes), len(threads)) == (242, 56, 62)
    # Hamming metric scaled by 100. Thread of rank k starts at 110*k.
    t = [110*len(a)+j for a, th in zip(layers, threads) for j in range(len(th))]
    for r, src in x.rf.items():
        i, _, name = x.ev[r]
        w = writes[name]
        assert (t[w]+100*len(layers[i] ^ name) <= t[r]) == (src == w)
    node = {a: x.n+w for a, w in writes.items()}
    for r, src in x.rf.items():
        if src is None:
            a = layers[x.ev[r][0]]
            node[a] = r
            assert x.fr[r] >> writes[x.ev[r][2]] & 1
    # To forbid a -> b for i in a-b, concatenate singleton i -> a
    # and b -> complement of i, with either end possibly trivial.
    def path(a, b):
        return a == b or (reach[node[a]] >> node[b] & 1)
    for a, b in product(layers, repeat=2):
        assert bool(path(a, b)) == (a <= b)
        if not a <= b:
            i = min(a-b)
            atom = frozenset([i])
            coatom = frozenset(range(6))-atom
            assert path(atom, a) and path(b, coatom)
            assert x.fr[node[coatom]] >> writes[atom] & 1
    print('Boolean test: 242 operations, all reads on the cube and all 62^2 order entries checked')


def sphere_test():
    # Vertices v_i / sqrt(3). A subset is placed in the direction of its sum.
    verts = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    groups = subsets(4, (2, 3))
    def dot(a, b):
        return sum(x*y for x, y in zip(a, b))
    directions = {s: tuple(sum(verts[i][j] for i in s) for j in range(3)) for s in groups}
    # Lower writes at -pi/2. All middle operations within 1/8 of zero.
    # All upper reads within 1/8 of pi/2. The normalized dot products
    # have magnitude >= 1/3, so the angle margins exceed 1/8.
    threads = [[(s, None)] for s in groups]
    positions = [directions[s] for s in groups]
    for i in range(4):
        threads.append([(s, 1) for s in groups if i in s] + [(i, None)])
        threads.append([(i, 1)] + [(s, 0) for s in groups if i not in s])
        positions.extend([verts[i], verts[i]])
    for s in groups:
        threads.append([(i, int(i in s)) for i in sorted(range(4), key=lambda i: i not in s)])
        positions.append(directions[s])
    x, writes, reach = history(threads)
    assert (x.n, len(writes), len(threads)) == (98, 14, 28)
    # Code times as (multiple of pi/2, integer offset in units of 1/100).
    t = []
    for a, th in enumerate(threads):
        block = -1 if a < 10 else (1 if a >= 18 else 0)
        first = 0 if block else (-6 if a % 2 == 0 else 1)
        t.extend((block, first+j) for j in range(len(th)))
    for r, src in x.rf.items():
        i, _, name = x.ev[r]
        w = writes[name]
        a, b = positions[i], positions[x.ev[w][0]]
        if t[r][0] == t[w][0]:
            assert a == b and t[r] > t[w] and src == w
        else:
            assert t[r][0]-t[w][0] == 1 and abs(t[r][1]-t[w][1])*8 < 100
            assert 9*dot(a, b)**2 >= dot(a, a)*dot(b, b)
            assert (dot(a, b) > 0) == (src == w)
    # Verify precisely the paths and missing reads used in the necessity proof.
    for j, s in enumerate(groups):
        r = max(e for e, (i, _, name) in enumerate(x.ev) if i == 18+j and name in s)
        for i in range(4):
            p = x.n+writes[i]
            q = x.n+writes[s]
            if i in s:
                assert (reach[q] >> p & 1) and (reach[p] >> r & 1)
            else:
                for node, missing in [(p, s), (r, i)]:
                    assert any(reach[node] >> e & 1 and x.fr[e] >> writes[missing] & 1
                               for e in x.rf)
    print('Sphere test: 98 operations, exact angle bounds, all lower and upper witnesses checked')


def simplex_test(d):
    # Unit simplex corners at t=0, centre at t=3/4. Work with Gram
    # products to avoid square roots. Centre is strictly first at
    # small radius and strictly after all selected corners at large radius.
    tau = F(3, 4)
    assert 1+16+F(8, d) < (4+tau)**2  # all corners without centre
    seen = {frozenset(), frozenset([d+1]), frozenset(range(d+1)), frozenset(range(d+2))}
    for s in subsets(d+1, range(1, d+1)):
        k = len(s)
        for centre, scale in [(False, F(1)), (True, F(1, 8*(d+1)))]:
            r2 = scale**2 * F(k*(d+1-k), d)
            dsq = [1+r2-2*scale*(F(d+1-k, d) if i in s else F(-k, d))
                   for i in range(d+1)]
            inner = max(dsq[i] for i in s)
            assert inner < min(dsq[i] for i in range(d+1) if i not in s)
            if centre:
                assert r2 < F(1, 64) and min(dsq) > (tau+F(1, 8))**2
            else:
                assert r2 >= 1 and inner < r2+2*tau+tau**2
            seen.add(s | {d+1} if centre else s)
    assert len(seen) == 2**(d+2)


if __name__ == '__main__':
    boolean_test()
    sphere_test()
    for d in range(2, 9):
        simplex_test(d)
    print('All one-way subsets checked for spatial dimensions 2 through 8')
