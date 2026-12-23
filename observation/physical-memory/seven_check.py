"""Enumerate coherent strongly connected executions through seven operations."""
from functools import cache
from fractions import Fraction
from itertools import combinations, permutations, product

import z3

from ladder_check import Rel, executions, simulate, tc, union, test, solve
from forward_check import moving


def parts(n, limit):
    if not n:
        yield ()
    for first in range(min(n, limit), 0, -1):
        for tail in parts(n-first, first):
            yield (first, *tail)


def layouts(n):
    # Thread ids in contiguous blocks, location ids in order of first use.
    # Keeping a few duplicate representatives is harmless.
    for shape in parts(n, n-2):
        if sum(k >= 2 for k in shape) < 2:
            continue
        ids = tuple(i for i, k in enumerate(shape) for _ in range(k))
        for m in range(2, n//2 + 1):
            for tail in product(range(m), repeat=n-1):
                loc = (0, *tail)
                if any(loc.count(j) < 2 for j in range(m)):
                    continue
                if m == 3 and loc.index(2) < loc.index(1):
                    continue
                groups = [tuple(i for i in range(n) if loc[i] == j) for j in range(m)]
                # A singleton thread cannot connect a location to the rest.
                if any(sum(shape[ids[i]] >= 2 for i in g) < 2 for g in groups):
                    continue
                if any(len({ids[i] for i in g}) == 1 for g in groups):
                    continue
                if any(shape[ids[i]] == shape[ids[i+1]] == 1 and loc[i] > loc[i+1]
                       for i in range(n-1)):
                    continue
                yield ids, loc, groups


@cache
def local_models(labels, single):
    """Every coherent choice on one location, in local event indices."""
    sizes = [labels.count(i) for i in range(max(labels)+1)]
    out = []
    for kinds in product(*['W' if s else 'WR' for s in single]):
        if 'W' not in kinds:
            continue
        threads = [[(k, 0) for k, j in zip(kinds, labels) if j == i] for i in range(len(sizes))]
        for ev, rf, mo in executions(threads):
            x = Rel(ev, rf, mo)
            if not x.coherent():
                continue
            ext = union(x.mor, x.rfe, x.fr)
            if any(s and (not ext[i] or not any(row >> i & 1 for row in ext))
                   for i, s in enumerate(single)):
                continue
            out.append((kinds, rf, mo[0], ext))
    return out


def cases(n):
    for ids, loc, groups in layouts(n):
        options = []
        for g in groups:
            labels = [ids[e] for e in g]
            canonical = tuple(labels.index(i) for i in labels)
            models = local_models(canonical, tuple(ids.count(i) == 1 for i in labels))
            options.append([(k, rf, mo, [sum(1 << e for j, e in enumerate(g) if row >> j & 1)
                                          for row in ext]) for k, rf, mo, ext in models])
        po = [sum(1 << b for b in range(a+1, n) if ids[a] == ids[b]) for a in range(n)]
        for choice in product(*options):
            edges = po[:]
            for g, (_, _, _, ext) in zip(groups, choice):
                for i, row in zip(g, ext):
                    edges[i] |= row
            if not all(edges) or not all(row == (1 << n)-1 for row in tc(edges)):
                continue
            ev, rf, mo = [None]*n, {}, {}
            for l, (g, (k, reads, order, _)) in enumerate(zip(groups, choice)):
                for i, kind in zip(g, k):
                    ev[i] = (ids[i], kind, l)
                rf.update({g[i]: None if w is None else g[w] for i, w in reads.items()})
                mo[l] = tuple(g[i] for i in order)
            yield Rel(ev, rf, mo)


def forms(x):
    # Location edges cost 0 and thread edges cost s[b]-s[a].
    # Both inequalities matter when the same pair has both edges.
    n = x.n
    edges = [[] for _ in x.ev]
    ext = union(x.mor, x.rfe, x.fr)
    num = max(l for _, _, l in x.ev)+1
    sign = [(1 if k == 'W' else -1)*(1+i*num+l) for i, k, l in x.ev]
    for a, b in permutations(range(n), 2):
        if ext[a] >> b & 1:
            edges[a].append((b, ()))
        if x.po[a] >> b & 1:
            edges[a].append((b, (-sign[a], sign[b])))
    out = set()
    def walk(start, a, seen, terms):
        for b, inc in edges[a]:
            if b == start:
                buf = list(terms+inc)
                for t in terms+inc:
                    if t in buf and -t in buf:
                        buf.remove(t)
                        buf.remove(-t)
                out.add(tuple(sorted(buf)))
            elif b > start and not seen >> b & 1:
                walk(start, b, seen | (1 << b), terms+inc)
    for a in range(n):
        walk(a, a, 1 << a, ())
    return frozenset(out)


@cache
def static(rows, cols, constraints):
    assert () not in constraints
    d = [z3.Real('d'+str(k)) for k in range(rows*cols)]
    solver = z3.Solver()
    solver.add([v > 0 for v in d])
    for i, j in permutations(range(rows), 2):
        for a, b in permutations(range(cols), 2):
            solver.add(d[i*cols+a] <= d[i*cols+b]+d[j*cols+b]+d[j*cols+a])
    for row in constraints:
        solver.add(sum(d[abs(v)-1] if v > 0 else -d[abs(v)-1] for v in row) < 0)
    assert solver.check() == z3.sat, constraints
    model = solver.model()
    return tuple(Fraction(str(model[v])) for v in d)


def replay(x, table):
    # Work in issue times, with an independent list of raw inequalities.
    s = [table[i*len(x.mo)+l] * (1 if k == 'W' else -1) for i, k, l in x.ev]
    edges = []
    for a, b in permutations(range(x.n), 2):
        if x.po[a] >> b & 1:
            edges.append((a, b, 0))
        if (x.mor[a] | x.rfe[a] | x.fr[a]) >> b & 1:
            edges.append((a, b, s[a]-s[b]))
    # A negative simple-cycle sum has magnitude at least 1/den.
    from math import lcm
    den = lcm(*(v.denominator for v in table))
    edges = [(a, b, int(d*den)*(x.n+1)+1) for a, b, d in edges]
    t = [0]*x.n
    for _ in range(x.n-1):
        for a, b, d in edges:
            t[b] = max(t[b], t[a]+d)
    assert all(t[b] >= t[a]+d for a, b, d in edges)
    m = [t[a]+int(z*den)*(x.n+1) for a, z in enumerate(s)]
    assert simulate(x.ev, t, m) == (x.rf, x.mo)


def main():
    for n in range(4, 8):
        count = allowed = single = 0
        for x in cases(n):
            count += 1
            assert x.metric() == moving(x)
            if all(len({x.ev[w][0] for w in ww}) == 1 for ww in x.mo.values()) and x.ra():
                assert solve(x.ev, x.rf, x.mo, 'bcast')
                single += 1
            if not x.metric():
                continue
            allowed += 1
            replay(x, static(x.ev[-1][0]+1, len(x.mo), forms(x)))
        print(n, count, 'strongly connected cases,', allowed, 'moving, all static,',
              single, 'single-writer RA, all static broadcast,',
              static.cache_info().misses, 'systems so far', flush=True)
    eight = test([['Wx1','Wy1','Wy2','Wx2'], ['Ry1','Rx0','Rx2','Ry1']])
    assert moving(Rel(*eight)) and not solve(*eight, 'aniso')


if __name__ == '__main__':
    main()
