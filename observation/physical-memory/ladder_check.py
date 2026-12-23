"""Which memory model does each physical assumption give?  Exhaustive small-case checks.

World: every location is a place.  A write issued at time t lands at t + omega; a read at
time t sees the location as it was at t - rho; a thread reads its own writes that have not
yet come back into view.  An execution (program order, reads-from, write order) is
*realizable* if some real event times produce it.

Checked on every execution of every program whose threads have lengths (2,2), (3,2), (3,3),
(2,1,1), (2,2,1), (2,2,2) or (2,2,1,1) on two locations, plus (2,2,2) on three:
  * arbitrary delays            ==  "geo":  only read -> later write of a thread stays ordered
  * signals at the maximal speed ==  "metr" (fixpoint axioms), and == fixed metric delay tables
  * each location at its only writer, threads in a metric space  ==  release-acquire (RA)
  * RA admits executions that no metric world realizes, and one that no delays realize
The named-test table classifies the classic litmus tests by the kind of delay table they need.

Run:  .venv/bin/python -B observation/physical-memory/ladder_check.py [--quick]
      (about 3 minutes; --quick about 1)
"""
import random
import sys
from fractions import Fraction
from functools import reduce
from itertools import combinations, permutations, product
from operator import or_

import z3

# ---------------------------------------------------------------- executions and relations

def executions(threads):
    """All (events, rf, mo) of a program; an event is (thread, kind, location)."""
    ev = [(i, k, l) for i, ops in enumerate(threads) for k, l in ops]
    locs = sorted({l for _, _, l in ev})
    writes = {l: [e for e, x in enumerate(ev) if x[1] == 'W' and x[2] == l] for l in locs}
    reads = [e for e, x in enumerate(ev) if x[1] == 'R']
    for rfc in product(*[[None] + writes[ev[r][2]] for r in reads]):
        for moc in product(*[list(permutations(writes[l])) for l in locs]):
            yield ev, dict(zip(reads, rfc)), dict(zip(locs, moc))


def tc(rel):
    rel = rel[:]
    for k in range(len(rel)):
        bk, rk = 1 << k, rel[k]
        for i in range(len(rel)):
            if rel[i] & bk:
                rel[i] |= rk
    return rel


def acyclic(rel):
    return all(not (row >> i) & 1 for i, row in enumerate(tc(rel)))


def union(*rs):
    return [reduce(or_, col) for col in zip(*rs)]


def ev_is(x, e, kind):
    return x.ev[e][1] == kind


class Rel:
    """Bitmask relations of one execution: rel[a] has bit b set when a -> b."""

    def __init__(self, ev, rf, mo):
        n = self.n = len(ev)
        self.ev, self.rf, self.mo = ev, rf, mo
        self.R = sum(1 << e for e in range(n) if ev[e][1] == 'R')
        self.W = sum(1 << e for e in range(n) if ev[e][1] == 'W')
        self.loc = [sum(1 << b for b in range(n) if ev[b][2] == ev[a][2]) for a in range(n)]
        self.po = [sum(1 << b for b in range(a + 1, n) if ev[b][0] == ev[a][0]) for a in range(n)]
        self.rfr, self.rfe, self.mor, self.fr = [0] * n, [0] * n, [0] * n, [0] * n
        for r, w in rf.items():
            order = mo[ev[r][2]]
            for w2 in (order if w is None else order[order.index(w) + 1:]):
                self.fr[r] |= 1 << w2
            if w is not None:
                self.rfr[w] |= 1 << r
                if ev[w][0] != ev[r][0]:
                    self.rfe[w] |= 1 << r
        for order in mo.values():
            for a, b in combinations(order, 2):
                self.mor[a] |= 1 << b
        self.com = union(self.rfr, self.mor, self.fr)
        self.hb = tc(union(self.po, self.rfr))

    def cut(self, rel, src, dst, same_loc=False):
        return [(rel[a] & dst & (self.loc[a] if same_loc else -1)) if (src >> a) & 1 else 0
                for a in range(self.n)]

    # ---- axiomatic models
    def coherent(self):                       # every location is sequentially consistent
        return acyclic(union(self.cut(self.po, -1, -1, True), self.com))

    def sc(self):
        return acyclic(union(self.po, self.com))

    def _ppo_model(self, ppo):
        ext = union(self.rfe, self.mor, self.fr)
        return self.coherent() and acyclic(union(ppo, ext))

    def tso(self):                            # program order kept except write -> read
        po = self.po
        return self._ppo_model(union(self.cut(po, self.R, -1), self.cut(po, self.W, self.W)))

    def pso(self):                            # ... and except write -> write to another location
        po = self.po
        return self._ppo_model(union(self.cut(po, self.R, -1), self.cut(po, self.W, self.W, True)))

    def g_rel(self):                          # only read -> write kept, plus same-location same-kind
        po = self.po
        return union(self.cut(po, self.R, self.W), self.cut(po, self.W, self.W, True),
                     self.cut(po, self.R, self.R, True))

    def geo(self):                            # candidate for "some delays"
        return self._ppo_model(self.g_rel())

    def metric(self):
        """Candidate for "signals at the maximal speed": a write lands at the first moment its place
        can know of it, a read sees the last state of the place it can know of.  On effective times
        (landing of a write, view of a read):  if a later write of the same thread reaches a point p
        of the location of an earlier write w, then w has landed by p;  if a point p of the location
        of a read r reaches an earlier read of the same thread, then r sees at least p."""
        n = self.n
        strict = union(self.g_rel(), self.mor, self.fr)
        weak = self.rfe[:]
        while True:
            cl = tc(union(strict, weak))
            reach = [cl[a] | (1 << a) for a in range(n)]
            add = [0] * n
            for a in range(n):
                later = self.po[a]
                for b in range(n):
                    if not (later >> b) & 1:
                        continue
                    if ev_is(self, a, 'W') and ev_is(self, b, 'W'):       # a po b, both writes
                        add[a] |= reach[b] & self.loc[a] & ~(1 << a)
                    if ev_is(self, a, 'R') and ev_is(self, b, 'R'):       # a po b, both reads
                        for p in range(n):
                            if (reach[p] >> a) & 1 and (self.loc[b] >> p) & 1 and p != b:
                                add[p] |= 1 << b
            new = [weak[a] | add[a] for a in range(n)]
            if new == weak:
                break
            weak = new
        cl = tc(union(strict, weak))
        ok = not any((strict[a] >> b) & 1 and ((cl[b] >> a) & 1 or a == b)
                     for a in range(n) for b in range(n))
        return self.coherent() and ok

    def ra(self):                             # release-acquire: hb ; eco? irreflexive
        hb, eco = self.hb, tc(self.com)
        return all(not (hb[a] >> a) & 1 and not any((hb[a] >> b) & 1 and (eco[b] >> a) & 1
                                                    for b in range(self.n)) for a in range(self.n))

    def sra(self):                            # strong release-acquire: also hb u mo acyclic
        return self.ra() and acyclic(union(self.hb, self.mor))

    def causal_read(self):                    # the one axiom of RA that a third place breaks
        hb = self.hb                          # a write that happens-before a read is seen by it
        return not any((hb[w] >> r) & 1 and (self.fr[r] >> w) & 1
                       for w in range(self.n) for r in range(self.n))


# ---------------------------------------------------------------- the physical world

def read_cases(ev, rf, mo):
    """For each read, the alternative constraint sets on effective times m (landing / view).
    Returns None if some read is impossible outright.  Items are (a, b, strict): m[a] < or <= m[b]."""
    n, cases = len(ev), []
    for r, s in rf.items():
        i, _, loc = ev[r]
        own = [w for w in range(r) if ev[w] == (i, 'W', loc)]
        order = mo[loc]
        if s is None:
            if own:
                return None
            cases.append([[(r, w, True) for w in order]])
            continue
        later = [(r, w, True) for w in order[order.index(s) + 1:]]
        if s in own:
            if s != own[-1]:
                return None
            cases.append([[(r, s, True)],                      # forwarded: not yet back in view
                          [(s, r, False)] + later])            # seen at the place
        elif ev[s][0] == i:
            return None                                        # a write issued after the read
        else:
            cases.append([[(s, r, False)] + later + [(w, r, False) for w in own]])
    return cases


def free_feasible(ev, rf, mo):
    """Arbitrary non-negative delays per event, first-in-first-out per thread and location.
    All constraints are orderings, so feasibility is: no cycle through a strict edge."""
    n = len(ev)
    cases = read_cases(ev, rf, mo)
    if cases is None:
        return False
    T, M = (lambda e: e), (lambda e: n + e)
    base = []                                                  # (a, b, strict) on 2n nodes
    for a in range(n):
        base.append((T(a), M(a), False) if ev[a][1] == 'W' else (M(a), T(a), False))
        for b in range(a + 1, n):
            if ev[a][0] == ev[b][0]:
                base.append((T(a), T(b), True))
                if ev[a][1:] == ev[b][1:]:                     # same kind, same location
                    base.append((M(a), M(b), ev[a][1] == 'W'))
    for order in mo.values():
        base += [(M(a), M(b), True) for a, b in combinations(order, 2)]
    for choice in product(*cases):
        edges = base + [(M(a), M(b), s) for part in choice for a, b, s in part]
        rel = [0] * (2 * n)
        for a, b, _ in edges:
            rel[a] |= 1 << b
        cl = tc(rel)
        if not any(s and ((cl[b] >> a) & 1 or a == b) for a, b, s in edges):
            return True
    return False


def maxspeed_feasible(ev, rf, mo):
    """Any causal structure at all, but: a write lands at the FIRST point of its place reachable
    from it, a read sees the LAST point of its place that reaches it.  Fixpoint on 2n nodes."""
    n = len(ev)
    cases = read_cases(ev, rf, mo)
    if cases is None:
        return False
    T, M = (lambda e: e), (lambda e: n + e)
    base = []
    for a in range(n):
        base.append((T(a), M(a), False) if ev[a][1] == 'W' else (M(a), T(a), False))
        for b in range(a + 1, n):
            if ev[a][0] == ev[b][0]:
                base.append((T(a), T(b), True))
                if ev[a][1:] == ev[b][1:]:
                    base.append((M(a), M(b), ev[a][1] == 'W'))
    for order in mo.values():
        base += [(M(a), M(b), True) for a, b in combinations(order, 2)]
    same = [[b for b in range(n) if ev[b][2] == ev[a][2] and b != a] for a in range(n)]
    for choice in product(*cases):
        edges = set(base) | {(M(a), M(b), s) for part in choice for a, b, s in part}
        while True:
            rel = [0] * (2 * n)
            for a, b, _ in edges:
                rel[a] |= 1 << b
            cl = tc(rel)
            extra = set()
            for e in range(n):
                for p in same[e]:
                    if ev[e][1] == 'W' and (cl[T(e)] >> M(p)) & 1:     # first arrival
                        extra.add((M(e), M(p), False))
                    if ev[e][1] == 'R' and (cl[M(p)] >> T(e)) & 1:     # last departure
                        extra.add((M(p), M(e), False))
            if extra <= edges:
                break
            edges |= extra
        if not any(s and ((cl[b] >> a) & 1 or a == b) for a, b, s in edges):
            return True
    return False


def simulate(ev, t, m):
    """Independent replay: what does the world produce for these issue times t and effective times m?"""
    rf, mo = {}, {}
    for l in {x[2] for x in ev}:
        ws = [w for w in range(len(ev)) if ev[w][1:] == ('W', l)]
        mo[l] = tuple(sorted(ws, key=lambda w: m[w]))
        if len({m[w] for w in ws}) < len(ws):
            return None
    for r in range(len(ev)):
        if ev[r][1] != 'R':
            continue
        i, _, l = ev[r]
        pending = [w for w in range(len(ev)) if ev[w] == (i, 'W', l) and t[w] < t[r] and m[w] > m[r]]
        seen = [w for w in mo[l] if m[w] <= m[r]]
        rf[r] = max(pending, key=lambda w: t[w]) if pending else (seen[-1] if seen else None)
    return rf, mo


def solve(ev, rf, mo, mode, given=None, check=True, given_omega=None):
    """Is the execution realizable with fixed delays of the given kind?  (LP via z3.)
    modes: aniso (rho, omega free), quasi (aniso + triangle inequality for directed delays),
           sym (rho = omega), metric (sym + triangle inequality),
           place1 (one place: delay depends on the thread only),
           bcast (each location sits at its single writer; a metric between threads)."""
    n = len(ev)
    cases = read_cases(ev, rf, mo)
    if cases is None:
        return False
    threads = sorted({x[0] for x in ev})
    locs = sorted({x[2] for x in ev})
    t = [z3.Real(f't{e}') for e in range(n)]
    cons, rho, om = [], {}, {}
    if mode == 'bcast':
        owner = {}
        for i, k, l in ev:
            if k == 'W':
                if owner.setdefault(l, i) != i:
                    raise ValueError('bcast needs single-writer locations')
        D = {(i, j): z3.Real(f'D{i}_{j}') for i, j in combinations(threads, 2)}
        dist = lambda i, j: 0 if i == j else D[min(i, j), max(i, j)]
        cons += [v >= 0 for v in D.values()]
        cons += [dist(i, k) <= dist(i, j) + dist(j, k) for i, j, k in permutations(threads, 3)]
        for i in threads:
            for l in locs:
                om[i, l] = 0
                rho[i, l] = dist(owner[l], i) if l in owner else 0
    else:
        for i in threads:
            for l in locs:
                if mode in ('aniso', 'quasi'):
                    rho[i, l], om[i, l] = z3.Real(f'r{i}{l}'), z3.Real(f'o{i}{l}')
                elif mode == 'place1':
                    rho[i, l] = om[i, l] = z3.Real(f'd{i}')
                else:
                    rho[i, l] = om[i, l] = z3.Real(f'd{i}{l}')
                cons += [rho[i, l] >= 0, om[i, l] >= 0]
        if mode == 'metric':
            for i, j in permutations(threads, 2):
                for l, k in permutations(locs, 2):
                    cons.append(rho[i, l] <= rho[i, k] + rho[j, k] + rho[j, l])
        if mode == 'quasi':                                    # om: thread to location, rho: back
            for i, j in permutations(threads, 2):
                for l, k in permutations(locs, 2):
                    cons.append(om[i, l] <= om[i, k] + rho[j, k] + om[j, l])
                    cons.append(rho[i, l] <= rho[j, l] + om[j, k] + rho[i, k])
        if given is not None:
            cons += [rho[key] == val for key, val in given.items()]
        if given_omega is not None:
            cons += [om[key] == val for key, val in given_omega.items()]
    m = [t[e] + om[ev[e][0], ev[e][2]] if ev[e][1] == 'W' else t[e] - rho[ev[e][0], ev[e][2]]
         for e in range(n)]
    for a in range(n):
        for b in range(a + 1, n):
            if ev[a][0] == ev[b][0]:
                cons.append(t[a] < t[b])
    for order in mo.values():
        cons += [m[a] < m[b] for a, b in zip(order, order[1:])]
    for choice in product(*cases):
        s = z3.Solver()
        s.add(cons)
        s.add([m[a] < m[b] if strict else m[a] <= m[b] for part in choice for a, b, strict in part])
        if s.check() == z3.sat:
            if check:
                mod = s.model()
                val = lambda x: Fraction(str(mod.eval(x, model_completion=True))) if not isinstance(x, int) else Fraction(x)
                assert simulate(ev, [val(x) for x in t], [val(x) for x in m]) == (rf, mo), (ev, rf, mo, mode)
            return True
    return False


# ---------------------------------------------------------------- named litmus tests

def test(threads, **order):
    """threads: lists of 'Wx1' / 'Ry0' strings; order: location -> values in landing order."""
    ev, val = [], {}
    for i, ops in enumerate(threads):
        for op in ops:
            if op[0] == 'W':
                val[op[1], op[2]] = len(ev)
            ev.append((i, op[0], op[1]))
    rf = {}
    e = 0
    for ops in threads:
        for op in ops:
            if op[0] == 'R':
                rf[e] = None if op[2] == '0' else val[op[1], op[2]]
            e += 1
    mo = {}
    for l in sorted({x[2] for x in ev}):
        ws = [(v, w) for (ll, v), w in val.items() if ll == l]
        mo[l] = tuple(val[l, v] for v in order[l]) if l in order else tuple(w for _, w in sorted(ws))
    return ev, rf, mo


CATALOGUE = {
    'SB':    test([['Wx1', 'Ry0'], ['Wy1', 'Rx0']]),
    'R':     test([['Wx1', 'Wy1'], ['Wy2', 'Rx0']], y='12'),
    'RWC':   test([['Wx1'], ['Rx1', 'Ry0'], ['Wy1', 'Rx0']]),
    '3.SB':  test([['Wx1', 'Ry0'], ['Wy1', 'Rz0'], ['Wz1', 'Rx0']]),
    'MP':    test([['Wx1', 'Wy1'], ['Ry1', 'Rx0']]),
    '2+2W':  test([['Wx2', 'Wy1'], ['Wy2', 'Wx1']], x='12', y='12'),
    'IRIW':  test([['Wx1'], ['Wy1'], ['Rx1', 'Ry0'], ['Ry1', 'Rx0']]),
    'ISA2':  test([['Wx1', 'Wy1'], ['Ry1', 'Wz1'], ['Rz1', 'Rx0']]),
    'W+RWC': test([['Wx1', 'Wz1'], ['Rz1', 'Ry0'], ['Wy1', 'Rx0']]),
    '3.2W':  test([['Wx2', 'Wy1'], ['Wy2', 'Wz1'], ['Wz2', 'Wx1']], x='12', y='12', z='12'),
    'relay-SB': test([['Wx1', 'Ry0'], ['Wy1'], ['Ry1', 'Wz1'], ['Rz1', 'Rx0']]),
    'S':     test([['Wx2', 'Wy1'], ['Ry1', 'Wx1']], x='12'),
    'WRC':   test([['Wx1'], ['Rx1', 'Wy1'], ['Ry1', 'Rx0']]),
    'LB':    test([['Rx1', 'Wy1'], ['Ry1', 'Wx1']]),
    'WWC':   test([['Wx2'], ['Rx2', 'Wy1'], ['Ry1', 'Wx1']], x='12'),
    '3.LB':  test([['Rx1', 'Wy1'], ['Ry1', 'Wz1'], ['Rz1', 'Wx1']]),
    'LB-by-order': test([['Ry2', 'Wx1'], ['Rx2', 'Wy1'], ['Wx2'], ['Wy2']], x='12', y='12'),
}


def cycle_weights(ev, rf, mo):
    """Weight of every simple cycle of the constraint graph, as a linear form in the distances d(i, L).
    The execution is realizable for a table d exactly when every form is negative."""
    n = len(ev)
    x = Rel(ev, rf, mo)
    assert all(ev[w][0] != ev[r][0] for r, w in rf.items() if w is not None), 'no own-write reads here'
    sign = lambda e: 1 if ev[e][1] == 'W' else -1
    edges = {a: [] for a in range(n)}
    for a in range(n):
        for b in range(n):
            if (x.po[a] >> b) & 1:
                w = {}
                for e, s in ((b, 1), (a, -1)):
                    key = (ev[e][0], ev[e][2])
                    w[key] = w.get(key, 0) + s * sign(e)
                edges[a].append((b, w))
            elif (x.com[a] >> b) & 1:
                edges[a].append((b, {}))
    forms = []

    def walk(start, node, seen, acc):
        for nxt, w in edges[node]:
            tot = dict(acc)
            for k, c in w.items():
                tot[k] = tot.get(k, 0) + c
            if nxt == start:
                forms.append({k: c for k, c in tot.items() if c})
            elif nxt > start and nxt not in seen:
                walk(start, nxt, seen | {nxt}, tot)
    for s in range(n):
        walk(s, s, {s}, {})
    return forms


def metric_class(ev, rf, mo):
    """always / generic / depends / never, over tables d >= 1 obeying the triangle inequality."""
    threads = sorted({x[0] for x in ev})
    locs = sorted({x[2] for x in ev})
    d = {(i, l): z3.Real(f'd{i}{l}') for i in threads for l in locs}
    cone = [v >= 1 for v in d.values()]
    cone += [d[i, l] <= d[i, k] + d[j, k] + d[j, l]
             for i, j in permutations(threads, 2) for l, k in permutations(locs, 2)]
    def some(strict):
        for form in cycle_weights(ev, rf, mo):
            s = z3.Solver()
            s.add(cone)
            total = z3.Sum([c * d[k] for k, c in form.items()]) if form else z3.RealVal(0)
            s.add(total > 0 if strict else total >= 0)
            if s.check() == z3.sat:
                return True
        return False
    if not solve(ev, rf, mo, 'metric'):
        return 'never'
    return 'depends' if some(True) else ('generic' if some(False) else 'always')


def euclid_fraction(ev, rf, mo, rng, samples):
    """Fraction of random planar arrangements (threads and locations at random points) realizing it."""
    threads = sorted({x[0] for x in ev})
    locs = sorted({x[2] for x in ev})
    hit = 0
    for _ in range(samples):
        P = {k: (rng.random(), rng.random()) for k in threads + locs}
        given = {(i, l): Fraction(round(1000 * ((P[i][0] - P[l][0]) ** 2 + (P[i][1] - P[l][1]) ** 2) ** .5) + 1, 1000)
                 for i in threads for l in locs}
        hit += solve(ev, rf, mo, 'sym', given)
    return hit / samples


def catalogue(samples):
    rng = random.Random(0)
    yn = lambda b: 'yes' if b else '-'
    print('\nNamed tests: axiomatic models, then realizability by kind of delay table')
    head = ['test', 'SC', 'TSO', 'PSO', 'SRA', 'RA', 'geo', 'metr', '|', '1place', 'metric', 'sym', 'aniso', 'free', 'class', 'planar']
    print(('{:<12}' + '{:<5}' * 7 + '{:<2}' + '{:<7}' * 5 + '{:<8}{}').format(*head))
    rows = {}
    for name, (ev, rf, mo) in CATALOGUE.items():
        x = Rel(ev, rf, mo)
        ax = [x.sc(), x.tso(), x.pso(), x.sra(), x.ra(), x.geo(), x.metric()]
        ph = [solve(ev, rf, mo, k) for k in ('place1', 'metric', 'sym', 'aniso')] + [free_feasible(ev, rf, mo)]
        frac = euclid_fraction(ev, rf, mo, rng, samples) if ph[1] else 0.0
        cls = metric_class(ev, rf, mo)
        rows[name] = ax, ph, cls
        print(('{:<12}' + '{:<5}' * 7 + '{:<2}' + '{:<7}' * 5 + '{:<8}{:.2f}').format(
            name, *map(yn, ax), '|', *map(yn, ph), cls, frac))
        assert ax[5] == ph[4], name                           # candidate "geo" = free delays
        assert ph[1] <= ax[6], name                           # a metric world obeys "metr"
    # the structural claims made in the notes
    cls = {n: c for n, (_, _, c) in rows.items()}
    assert [n for n in cls if cls[n] == 'always'] == ['SB', '3.SB'], cls
    assert [n for n in cls if cls[n] == 'generic'] == ['R', 'RWC'], cls
    assert [n for n in cls if cls[n] == 'depends'] == ['MP', '2+2W', 'IRIW', 'ISA2', 'W+RWC', '3.2W', 'relay-SB'], cls
    assert not rows['S'][1][1] and rows['S'][1][2]            # S: needs a non-metric table
    assert not rows['WRC'][1][1] and rows['WRC'][1][2]
    for n in ('LB', 'WWC', '3.LB', 'LB-by-order'):
        assert not rows[n][1][4]                              # no delays at all
    assert rows['LB-by-order'][0][4] and not rows['LB-by-order'][0][3]   # RA allows it, SRA does not
    assert rows['MP'][1][1] and not rows['MP'][0][4]          # metric world allows MP, RA forbids it


# ---------------------------------------------------------------- exhaustive comparison

def programs(shape, locs):
    """Programs of the given thread-length shape, one per symmetry class of threads of equal length
    (and with the first operation on location locs[0])."""
    ops = [(k, l) for k in 'RW' for l in locs]
    seen = set()
    for flat in product(ops, repeat=sum(shape)):
        if flat[0][1] != locs[0]:
            continue
        threads, pos = [], 0
        for ln in shape:
            threads.append(flat[pos:pos + ln])
            pos += ln
        key = tuple(sorted(threads, key=lambda th: (len(th), th)))
        if key not in seen:
            seen.add(key)
            yield tuple(threads)


def exhaustive(shapes, lp_budget):
    names = ['SC', 'TSO', 'PSO', 'SRA', 'RA', 'geo', 'metr']
    inside = {a: {b: 0 for b in names} for a in names}        # |a \ b|
    total = {a: 0 for a in names}
    n_exec = n_lp = 0
    metric_gap = sra_not_geo = 0
    ra_not_geo = None
    metr_minus_causal = metr_and_causal_not_ra = n_place = 0
    gap_example = None
    rng = random.Random(1)
    for shape, locs in shapes:
        for threads in programs(shape, locs):
            for ev, rf, mo in executions(threads):
                n_exec += 1
                x = Rel(ev, rf, mo)
                v = dict(zip(names, [x.sc(), x.tso(), x.pso(), x.sra(), x.ra(), x.geo(), x.metric()]))
                free = free_feasible(ev, rf, mo)
                assert free == v['geo'], ('geo', threads, rf, mo)          # THEOREM G
                assert maxspeed_feasible(ev, rf, mo) == v['metr'], ('metr', threads, rf, mo)
                for a in names:
                    if v[a]:
                        total[a] += 1
                        for b in names:
                            inside[a][b] += not v[b]
                if v['RA'] and not v['geo'] and (ra_not_geo is None or len(ev) < len(ra_not_geo[0])):
                    ra_not_geo = (ev, rf, mo)
                sra_not_geo += v['SRA'] and not v['geo']
                if v['metr']:
                    c = x.causal_read()
                    metr_minus_causal += not c
                    metr_and_causal_not_ra += c and not v['RA']
                # static metric worlds against "metr".  A TSO execution is a one-place world, which is
                # metric, so the LP is only needed for the others.
                if free and not v['TSO']:
                    n_lp += 1
                    real = solve(ev, rf, mo, 'metric')
                    assert real <= v['metr'], ('metric world violates metr', threads, rf, mo)
                    metric_gap += v['metr'] and not real
                    if v['metr'] and not real and gap_example is None:
                        gap_example = (threads, rf, mo)
                elif free and rng.random() < lp_budget:
                    assert solve(ev, rf, mo, 'place1') and v['metr']
                    n_place += 1
    print(f'\nExhaustive: {n_exec} executions over shapes {[s for s, _ in shapes]}')
    print('  free delays  ==  "only read->write order kept" (geo): no exception')
    print('  model sizes:', ', '.join(f'{a} {total[a]}' for a in names))
    print('  executions in the row model but not in the column model:')
    print('        ' + ''.join(f'{b:>7}' for b in names))
    for a in names:
        print(f'  {a:<6}' + ''.join(f'{inside[a][b]:>7}' for b in names))
    assert inside['SC']['TSO'] == inside['TSO']['PSO'] == inside['PSO']['geo'] == 0
    assert inside['metr']['geo'] == 0 and inside['SRA']['RA'] == 0
    print(f'  SRA executions not realizable by any delays: {sra_not_geo}')
    print(f'  RA executions not realizable by any delays: {inside["RA"]["geo"]}'
          + (f'; smallest has {len(ra_not_geo[0])} events' if ra_not_geo else ''))
    print(f'  maximal-speed world by definition  ==  metr: no exception')
    print(f'  fixed metric tables (LP on all {n_lp} non-TSO realizable executions): each obeys metr; '
          f'{metric_gap} metr executions have no fixed metric table' + (f', e.g. {gap_example}' if gap_example else ''))
    print(f'  TSO executions are one-place worlds (LP on a sample of {n_place})')
    assert inside['TSO']['metr'] == 0
    print(f'  metr executions breaking "a write that happens-before a read is seen": {metr_minus_causal}')
    print(f'  metr executions satisfying it but outside RA: {metr_and_causal_not_ra}')
    return ra_not_geo


def broadcast(shapes, lp_budget):
    """Each location sits at its only writer, threads in a metric space: against release-acquire."""
    rng = random.Random(2)
    n = both = only_ra = only_world = 0
    example = None
    for shape, locs in shapes:
        for threads in programs(shape, locs):
            owners = {}
            if any(owners.setdefault(l, i) != i for i, ops in enumerate(threads) for k, l in ops if k == 'W'):
                continue
            for ev, rf, mo in executions(threads):
                if lp_budget is not None and rng.random() > lp_budget:
                    continue
                n += 1
                ra, world = Rel(ev, rf, mo).ra(), solve(ev, rf, mo, 'bcast')
                both += ra and world
                only_ra += ra and not world
                only_world += world and not ra
                if ra and not world and (example is None or len(ev) < len(example[0])):
                    example = (ev, rf, mo)
    print(f'\nBroadcast world (single-writer programs, {n} executions): RA and world {both}, '
          f'RA only {only_ra}, world only {only_world}')
    assert only_world == 0
    return example


def spot_check_free(samples):
    """The ordering argument for free delays against an LP with explicit delay variables."""
    rng = random.Random(3)
    progs = list(programs((2, 2, 2), 'xy')) + list(programs((2, 2, 1, 1), 'xy'))
    done = 0
    while done < samples:
        ev, rf, mo = rng.choice(list(executions(rng.choice(progs))))
        # aniso fixed tables are a special case of free delays, never the other way round
        if solve(ev, rf, mo, 'aniso'):
            assert free_feasible(ev, rf, mo)
        done += 1
    print(f'\nSpot check: fixed delay tables never realize what free delays cannot ({samples} executions)')


def gauge(samples):
    """Rescaling, one clock offset per thread and one per location change no verdict."""
    rng = random.Random(4)
    progs = list(programs((2, 2, 2), 'xy')) + list(programs((2, 2, 1, 1), 'xy'))
    pool = list(CATALOGUE.values())
    while len(pool) < samples:
        cand = rng.choice(list(executions(rng.choice(progs))))
        if free_feasible(*cand):
            pool.append(cand)
    for ev, rf, mo in pool:
        threads = sorted({x[0] for x in ev}); locs = sorted({x[2] for x in ev})
        rho = {(i, l): Fraction(rng.randint(5, 20)) for i in threads for l in locs}
        om = {(i, l): Fraction(rng.randint(5, 20)) for i in threads for l in locs}
        a = Fraction(rng.randint(1, 5), rng.randint(1, 5))
        p = {i: Fraction(rng.randint(-2, 2)) * a for i in threads}
        q = {l: Fraction(rng.randint(-2, 2)) * a for l in locs}   # keeps every delay positive
        rho2 = {(i, l): a * rho[i, l] + p[i] - q[l] for i, l in rho}
        om2 = {(i, l): a * om[i, l] - p[i] + q[l] for i, l in om}
        one = solve(ev, rf, mo, 'aniso', rho, given_omega=om)
        two = solve(ev, rf, mo, 'aniso', rho2, given_omega=om2)
        assert one == two
    print(f'\nSymmetry: {len(pool)} executions keep their verdict under rescaling and one clock offset per '
          f'thread and per location')


def moving_beats_fixed():
    """Message passing twice between the same two threads, with x and y exchanged: allowed when
    the threads may move, impossible for any fixed delay table."""
    ev, rf, mo = test([['Wx1', 'Wy1', 'Wy2', 'Wx2'], ['Ry1', 'Rx0', 'Rx2', 'Ry1']], x='12', y='12')
    x = Rel(ev, rf, mo)
    assert x.metric() and maxspeed_feasible(ev, rf, mo) and free_feasible(ev, rf, mo)
    assert not any(solve(ev, rf, mo, k) for k in ('metric', 'sym', 'aniso'))
    print('\nEight operations: allowed by the maximal-speed axioms, by no fixed delay table')
    # release-acquire against metric worlds, smallest witnesses in readable form
    ev, rf, mo = test([['Rx2', 'Wy1'], ['Wy2', 'Wx1'], ['Wx2']], x='12', y='12')
    x = Rel(ev, rf, mo)
    assert x.ra() and not x.sra() and not x.metric() and solve(ev, rf, mo, 'sym')
    ev, rf, mo = test([['Rx2', 'Ry0'], ['Ry1', 'Wx1'], ['Wx2'], ['Wy1']], x='12')
    x = Rel(ev, rf, mo)
    assert x.sra() and not x.metric() and solve(ev, rf, mo, 'sym')
    print('RA (5 operations) and SRA (6 operations) each allow an execution that needs a non-metric table')


if __name__ == '__main__':
    quick = '--quick' in sys.argv
    catalogue(samples=40 if quick else 200)
    small = [((2, 2), 'xy'), ((3, 2), 'xy'), ((2, 2, 1), 'xy'), ((2, 1, 1), 'xy'), ((3, 3), 'xy')]
    big = [((2, 2, 2), 'xy'), ((2, 2, 1, 1), 'xy'), ((2, 2, 2), 'xyz')]
    witness = exhaustive(small if quick else small + big, lp_budget=0.01)
    print('  smallest RA execution with no delays:', witness)
    ex = broadcast(small if quick else small + [((2, 2, 2), 'xy'), ((2, 2, 1, 1), 'xy'), ((2, 2, 2), 'xyz')],
                   lp_budget=None)
    print('  smallest RA execution with no static broadcast world:', ex)
    spot_check_free(100 if quick else 400)
    gauge(60 if quick else 300)
    moving_beats_fixed()
    print('\nall checks passed')
