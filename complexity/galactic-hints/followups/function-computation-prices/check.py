#!/usr/bin/env python3
"""Finite checks for README.md (function computation over a network, with link prices).

Run from the workspace root:

    .venv/bin/python -B complexity/galactic-hints/followups/function-computation-prices/check.py
    .venv/bin/python -B complexity/galactic-hints/followups/function-computation-prices/check.py --full

The default run takes well under a minute and ends with ALL PASS.  --full adds the slower
enumerations quoted in the README (about 100 more seconds, under 0.6 GB of memory).

Model checked everywhere: deterministic, zero error, every input, STATIC schedule.  A protocol is a
fixed sequence of slots; slot s carries one bit over one link in one direction, and the bit is a
function of the sender's own input and of the bits the sender has received in earlier slots.  One
designated node must be able to output f from its own input and the bits it received (the variant
"every terminal outputs" is marked as such).  Traffic = number of slots on each link (or arc).

Two independent methods are used for the "no protocol exists" claims:
  * knowledge states: each node's view is a partition of the input space; a slot refines the
    receiver's partition by a two-colouring of the sender's classes (exhaustive over colourings);
  * a SAT encoding of one fixed slot sequence (z3), exhaustive over slot sequences.
"""
import itertools
import random
import sys
import time
from fractions import Fraction
from functools import lru_cache

import networkx as nx
import numpy as np
import z3

FULL = '--full' in sys.argv
T0 = time.time()
random.seed(20261203)


def section(title):
    print('\n[%5.1fs] %s' % (time.time() - T0, title))


# --------------------------------------------------------------------------------------------
# 1. Knowledge-state engine
# --------------------------------------------------------------------------------------------

def canon(labels):
    m = {}
    out = []
    for a in labels:
        b = m.get(a)
        if b is None:
            b = len(m)
            m[a] = b
        out.append(b)
    return tuple(out)


_ref_cache = {}


def refinements(Vu, Vv):
    """All partitions Vv ^ g(Vu), g a two-colouring of the classes of Vu (class 0 gets colour 0;
    the complementary colouring gives the same partition).  g constant is included."""
    key = (Vu, Vv)
    r = _ref_cache.get(key)
    if r is None:
        c = max(Vu) + 1
        res = set()
        for mask in range(1 << (c - 1)):
            col = mask << 1
            res.add(canon(tuple((Vv[p] << 1) | ((col >> Vu[p]) & 1) for p in range(len(Vu)))))
        r = tuple(res)
        _ref_cache[key] = r
    return r


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for i in range(total + 1):
        for rest in compositions(total - i, parts - 1):
            yield (i,) + rest


def reachable(init, arcs, budget, cap=None):
    """dict: arc-traffic vector tau (total <= budget, and tau <= cap if cap is given) -> set of
    knowledge states (one partition per node) reachable by some slot sequence using arc a exactly
    tau[a] times."""
    A = len(arcs)
    R = {tuple([0] * A): {init}}
    for total in range(1, budget + 1):
        for tau in compositions(total, A):
            if cap is not None and any(a > c for a, c in zip(tau, cap)):
                continue
            S = set()
            for a in range(A):
                if tau[a] == 0:
                    continue
                prev = list(tau)
                prev[a] -= 1
                u, v = arcs[a]
                for st in R[tuple(prev)]:
                    for nv in refinements(st[u], st[v]):
                        S.add(st if nv == st[v] else st[:v] + (nv,) + st[v + 1:])
            R[tau] = S
    return R


def refines(V, f):
    m = {}
    for a, b in zip(V, f):
        if m.setdefault(a, b) != b:
            return False
    return True


def class_masks(V):
    cls = [0] * (max(V) + 1)
    for p, a in enumerate(V):
        cls[a] |= 1 << p
    return cls


_fc_cache = {}


def funcs_const_on(V):
    """Boolean functions (bit masks over the points) that are constant on every class of V."""
    r = _fc_cache.get(V)
    if r is None:
        cls = class_masks(V)
        s = set()
        for mask in range(1 << len(cls)):
            f = 0
            for a in range(len(cls)):
                if (mask >> a) & 1:
                    f |= cls[a]
            s.add(f)
        r = frozenset(s)
        _fc_cache[V] = r
    return r


def funcs_known_to(states, nodes):
    """Boolean functions that every node in `nodes` can output, in at least one of the states."""
    F = set()
    seen = set()
    for st in states:
        key = tuple(st[v] for v in nodes)
        if key in seen:
            continue
        seen.add(key)
        S = None
        for V in key:
            S = funcs_const_on(V) if S is None else (S & funcs_const_on(V))
        F |= S
    return F


def minimal(vs):
    vs = set(vs)
    return sorted(v for v in vs if not any(w != v and all(a <= b for a, b in zip(w, v)) for w in vs))


# --------------------------------------------------------------------------------------------
# 2. Static two-party protocols by rectangle recursion (independent of the engine above)
# --------------------------------------------------------------------------------------------

def two_party_region(M, B, both=False):
    """M[r][c] = value.  Alice holds the row, Bob the column; Bob must output (Alice too if both).
    Returns all (a, b), a + b <= B, such that some fixed speaking order with a bits Alice->Bob and
    b bits Bob->Alice works.  Identical rows / columns are merged first (no loss)."""
    rs = sorted({tuple(row) for row in M})
    cs = sorted({tuple(row[j] for row in rs) for j in range(len(M[0]))})
    T = [[cs[j][i] for j in range(len(cs))] for i in range(len(rs))]
    nr, nc = len(rs), len(cs)

    def leaf_ok(A, Bm):
        ra = [i for i in range(nr) if A >> i & 1]
        cb = [j for j in range(nc) if Bm >> j & 1]
        for j in cb:
            if len({T[i][j] for i in ra}) > 1:
                return False
        if both:
            for i in ra:
                if len({T[i][j] for j in cb}) > 1:
                    return False
        return True

    @lru_cache(maxsize=None)
    def feas(sched, A, Bm):
        if A == 0 or Bm == 0 or leaf_ok(A, Bm):
            return True
        if not sched:
            return False
        rest = sched[1:]
        whole = A if sched[0] == 'A' else Bm
        low = whole & -whole
        s = (whole - 1) & whole
        while True:
            part0 = s | low
            part1 = whole & ~part0
            if part1:
                if sched[0] == 'A':
                    if feas(rest, part0, Bm) and feas(rest, part1, Bm):
                        return True
                else:
                    if feas(rest, A, part0) and feas(rest, A, part1):
                        return True
            if s == 0:
                break
            s = (s - 1) & whole
        return False

    reg = set()
    for T_ in range(B + 1):
        for sched in itertools.product('AB', repeat=T_):
            a = sched.count('A')
            b = T_ - a
            if (a, b) not in reg and feas(''.join(sched), (1 << nr) - 1, (1 << nc) - 1):
                for a2 in range(a, B + 1):
                    for b2 in range(b, B + 1 - a2):
                        reg.add((a2, b2))
    return reg


# --------------------------------------------------------------------------------------------
# 3. SAT encoding of one slot sequence (independent of the engine above)
# --------------------------------------------------------------------------------------------

def sat_protocol(sched, inputs, f, out_nodes):
    """Is there a static protocol with slot sequence `sched` (list of arcs (u, v)) after which
    every node in out_nodes can output f?  inputs: list of tuples, x[v] = input of node v."""
    s = z3.Solver()
    b = [[z3.Bool('b_%d_%d' % (i, t)) for t in range(len(sched))] for i in range(len(inputs))]

    def view_conditions(node, upto):
        return [t2 for t2 in range(upto) if sched[t2][1] == node]

    for t, (u, v) in enumerate(sched):
        recv = view_conditions(u, t)
        tab = {}
        for i, x in enumerate(inputs):
            for r in itertools.product([False, True], repeat=len(recv)):
                key = (x[u], r)
                if key not in tab:
                    tab[key] = z3.Bool('g_%d_%d' % (t, len(tab)))
                cond = [b[i][t2] if q else z3.Not(b[i][t2]) for t2, q in zip(recv, r)]
                s.add(z3.Implies(z3.And(cond) if cond else True, b[i][t] == tab[key]))
    for o in out_nodes:
        recv = view_conditions(o, len(sched))
        tab = {}
        for i, x in enumerate(inputs):
            for r in itertools.product([False, True], repeat=len(recv)):
                key = (x[o], r)
                if key not in tab:
                    tab[key] = z3.Int('h_%d_%d' % (o, len(tab)))
                cond = [b[i][t2] if q else z3.Not(b[i][t2]) for t2, q in zip(recv, r)]
                s.add(z3.Implies(z3.And(cond) if cond else True, tab[key] == f[i]))
    return s.check() == z3.sat


TRI_ARCS = [(0, 1), (1, 0), (1, 2), (2, 1), (0, 2), (2, 0)]
TRI_LINKS = [(0, 1), (1, 2), (0, 2)]


def link_vector(tau):
    return (tau[0] + tau[1], tau[2] + tau[3], tau[4] + tau[5])


def cut_flow(tau, arcs, S):
    a = sum(tau[i] for i, (u, v) in enumerate(arcs) if u in S and v not in S)
    b = sum(tau[i] for i, (u, v) in enumerate(arcs) if u not in S and v in S)
    return a, b


# --------------------------------------------------------------------------------------------
# 4. One-bit inputs: all 256 Boolean functions on path, star and triangle
# --------------------------------------------------------------------------------------------

def one_bit_network(nnodes, terminals, edges, B, outs_list):
    """Three terminals with one bit each.  For every `outs` in outs_list (the nodes that must know
    f) compare, for every arc-traffic vector tau of total <= B and every Boolean f:
        achievable(tau, f)   vs   every cut passes its exact two-party test.
    Returns per outs: (#(f, tau) pairs cut-feasible but not achievable,
                       #f whose sets of link vectors differ,
                       #f with min cut-feasible total < min achievable total, example,
                       #f whose minimal link vectors passing the undirected tests (U) differ
                       from the minimal achievable ones)."""
    X = list(itertools.product([0, 1], repeat=len(terminals)))
    P = len(X)

    def part_of(nodeset):
        idx = [terminals.index(v) for v in nodeset if v in terminals]
        return canon(tuple(tuple(x[i] for i in idx) for x in X))

    init = tuple(part_of([v]) for v in range(nnodes))
    arcs = [(u, v) for (u, v) in edges] + [(v, u) for (u, v) in edges]
    E = len(edges)
    R = reachable(init, arcs, B)
    cuts = [S for r in range(1, nnodes) for S in itertools.combinations(range(nnodes), r)]
    R2 = {}
    for S in cuts:
        if 0 not in S:
            continue                       # each cut once; Alice = side containing node 0
        Sc = tuple(v for v in range(nnodes) if v not in S)
        R2[S] = (Sc, reachable((part_of(S), part_of(Sc)), [(0, 1), (1, 0)], B))
    results = []
    for outs in outs_list:
        two = {}
        for S, (Sc, reach2) in R2.items():
            who = [i for i, side in enumerate((S, Sc)) if any(v in outs for v in side)]
            two[S] = {tau: funcs_known_to(sts, who) for tau, sts in reach2.items()}
        region_gaps = 0
        achv, feasv = {}, {}
        for tau, sts in R.items():
            t = tuple(tau[i] + tau[i + E] for i in range(E))
            ach = funcs_known_to(sts, outs)
            feas = None
            for S, reg in two.items():
                F = reg[cut_flow(tau, arcs, S)]
                feas = F if feas is None else (feas & F)
            assert ach <= feas                 # cut constraints are valid
            region_gaps += len(feas - ach)
            for f in ach:
                achv.setdefault(f, set()).add(t)
            for f in feas:
                feasv.setdefault(f, set()).add(t)
        link_diff = 0
        unit_gap = 0
        gap_values = set()
        example = None
        for f in range(1 << P):             # all comparisons are within the budget B
            av, fv = achv.get(f, set()), feasv.get(f, set())
            if minimal(av) != minimal(fv):
                link_diff += 1
            ca = min(map(sum, av)) if av else B + 1
            cf = min(map(sum, fv)) if fv else B + 1
            if cf < ca:
                unit_gap += 1
                gap_values.add((cf, ca))
                if f == 1 << (P - 1):       # AND
                    example = (minimal(fv), minimal(av))
        # undirected tests (U): t(delta S) >= D_S(f), D_S the least total of a two-party protocol
        DS = {}
        for S in two:
            d = {}
            for tau2, F in two[S].items():
                for f in F:
                    d[f] = min(d.get(f, B + 1), sum(tau2))
            DS[S] = d
        links = {tuple(tau[i] + tau[i + E] for i in range(E)) for tau in R}
        crossing = {S: [i for i, (u, v) in enumerate(edges) if (u in S) != (v in S)] for S in two}
        u_diff = 0
        for f in range(1 << P):
            uv = {t for t in links if all(sum(t[i] for i in crossing[S]) >= DS[S].get(f, B + 1) for S in two)}
            assert achv.get(f, set()) <= uv
            if minimal(uv) != minimal(achv.get(f, set())):
                u_diff += 1
        results.append((region_gaps, link_diff, unit_gap, example, u_diff, gap_values))
    return results


section('One-bit inputs, three terminals, all 256 Boolean functions (exhaustive over static protocols)')
path = one_bit_network(3, [0, 1, 2], [(0, 1), (1, 2)], 5, [[0], [1], [0, 1, 2]])
star = one_bit_network(4, [0, 1, 2], [(0, 3), (1, 3), (2, 3)], 5, [[0], [3], [0, 1, 2]])
tri = one_bit_network(3, [0, 1, 2], [(0, 1), (1, 2), (0, 2)], 4, [[2], [0, 1, 2]])
print('  (D) = exact two-party test per cut and direction; (U) = least two-party total per cut')
for name, res in (('path, output at an end / the middle / all', path), ('star (Steiner centre), output at a leaf / the centre / all', star)):
    print('  %-58s (f,tau) gaps under (D), f with different link sets under (D), f with unit-price gap, f with different link sets under (U): %s'
          % (name, [r[:3] + (r[4],) for r in res]))
    assert all(r[:3] == (0, 0, 0) and r[4] == 0 for r in res)
print('  triangle, output at node 2:      arc-level (f,tau) gaps %d, link-level differences %d, unit-price gaps %d' % tri[0][:3]
      + ', link-level differences under (U) %d' % tri[0][4])
print('  triangle, all terminals output:  arc-level (f,tau) gaps %d, link-level differences %d, unit-price gaps %d' % tri[1][:3]
      + ', link-level differences under (U) %d' % tri[1][4])
assert tri[0][:3] == (448, 0, 0) and tri[0][4] == 0
assert tri[1][1] == 218 and tri[1][2] == 218 and tri[1][5] == {(3, 4)}
print('  all 218 unit-price gaps are (D) bound 3 against cost 4')
# AND of three bits, everybody must know it: cuts allow link traffic (1,1,1), the truth needs 4 bits
assert (1, 1, 1) in tri[1][3][0] and min(map(sum, tri[1][3][0])) == 3 and min(map(sum, tri[1][3][1])) == 4
print('  AND, all three must know: link traffic (1,1,1) passes every cut test; achievable minimal link vectors')
print('    %s' % tri[1][3][1])

section('Cross-check of the engine against the SAT encoding')
X1 = list(itertools.product([0, 1], repeat=3))
init1 = tuple(canon(tuple(x[i] for x in X1)) for i in range(3))
R1 = reachable(init1, TRI_ARCS, 3)
ncheck = 0
taus3 = [t for t in R1 if sum(t) == 3]
for trial in range(30):
    tau = random.choice(taus3)
    f = random.randrange(256)
    fl = [(f >> p) & 1 for p in range(8)]
    eng = f in funcs_known_to(R1[tau], [2])
    slots = [TRI_ARCS[i] for i in range(6) for _ in range(tau[i])]
    sat = any(sat_protocol(list(s), X1, fl, [2]) for s in set(itertools.permutations(slots)))
    assert eng == sat, (tau, f)
    ncheck += 1
AND = [int(x == (1, 1, 1)) for x in X1]
cyc = 0
for orient in itertools.product([0, 1], repeat=3):
    slots = [TRI_ARCS[2 * i + orient[i]] for i in range(3)]
    for s in itertools.permutations(slots):
        assert not sat_protocol(list(s), X1, AND, [0, 1, 2])
        cyc += 1
assert sat_protocol([(0, 1), (1, 2), (2, 0), (0, 1)], X1, AND, [0, 1, 2])
print('  %d random (traffic, function) pairs agree; AND-for-all has no protocol on any of the %d' % (ncheck, cyc))
print('  one-bit-per-link slot sequences, and has one with 4 bits')


# --------------------------------------------------------------------------------------------
# 5. Triangle, two-bit inputs, designated output: undirected cut bound 3, truth 4
# --------------------------------------------------------------------------------------------

def last_step_ok(Vu, Vo, f):
    """Is there a two-colouring g of the classes of Vu such that Vo ^ g(Vu) refines f?
    (points in one class of Vo with different f-values must get different colours)"""
    groups = {}
    for p in range(len(f)):
        groups.setdefault(Vo[p], []).append(p)
    adj = {}
    for pts in groups.values():
        by = {}
        for p in pts:
            by.setdefault(Vu[p], set()).add(f[p])
        items = list(by.items())
        if any(len(vals) > 1 for _, vals in items):
            return False
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                if items[i][1] != items[j][1]:
                    adj.setdefault(items[i][0], set()).add(items[j][0])
                    adj.setdefault(items[j][0], set()).add(items[i][0])
    col = {}
    for s in adj:
        if s in col:
            continue
        col[s] = 0
        stack = [s]
        while stack:
            a = stack.pop()
            for b_ in adj[a]:
                if b_ not in col:
                    col[b_] = 1 - col[a]
                    stack.append(b_)
                elif col[b_] == col[a]:
                    return False
    return True


def triangle_study(sizes, fdef, o=2, B2=4):
    """Returns (two-party complexities of the three cuts, undirected-cut minimum total,
    directional-cut minimum total, True iff some protocol with at most 3 slots exists)."""
    X = list(itertools.product(*[range(s) for s in sizes]))
    f = [fdef(x) for x in X]
    init = tuple(canon(tuple(x[i] for x in X)) for i in range(3))
    R = reachable(init, TRI_ARCS, 2)
    states = set().union(*R.values())
    ok3 = False
    for st in states:                    # at most 2 slots, then one more slot into o (or none)
        if refines(st[o], f) or any(last_step_ok(st[u], st[o], f) for u in range(3) if u != o):
            ok3 = True
            break
    others = [v for v in range(3) if v != o]
    regs = {}
    for S in [(others[0],), (others[1],), tuple(others)]:
        Sc = tuple(v for v in range(3) if v not in S)
        rows = sorted({tuple(x[i] for i in S) for x in X})
        cols = sorted({tuple(x[i] for i in Sc) for x in X})
        M = {(tuple(x[i] for i in S), tuple(x[i] for i in Sc)): val for x, val in zip(X, f)}
        regs[S] = two_party_region([[M[(r, c)] for c in cols] for r in rows], B2)
    D = {S: min(a + b for (a, b) in regs[S]) for S in regs}
    und = dire = None
    for total in range(B2 + 1):
        for tau in compositions(total, 6):
            if und is None and all(sum(cut_flow(tau, TRI_ARCS, S)) >= D[S] for S in regs):
                und = total
            if dire is None and all(cut_flow(tau, TRI_ARCS, S) in regs[S] for S in regs):
                dire = (total, tau)
    return tuple(D.values()), und, dire, ok3


section('Triangle, 2-bit inputs, output at node 2: cut bounds against exhaustive search')
two_bit = {
    'XOR (2-bit output)': lambda x: x[0] ^ x[1] ^ x[2],
    'zero-sum [x0^x1^x2 = 0]': lambda x: int(x[0] ^ x[1] ^ x[2] == 0),
    'equality [x0 = x1 = x2]': lambda x: int(x[0] == x[1] == x[2]),
    'disjointness [x0&x1&x2 = 0]': lambda x: int(x[0] & x[1] & x[2] == 0),
    'distinctness': lambda x: int(len(set(x)) == 3),
    'sum mod 4': lambda x: (x[0] + x[1] + x[2]) % 4,
    'maximum': lambda x: max(x),
}
expect_und = {'XOR (2-bit output)': 3, 'zero-sum [x0^x1^x2 = 0]': 3, 'equality [x0 = x1 = x2]': 4,
              'disjointness [x0&x1&x2 = 0]': 3, 'distinctness': 4, 'sum mod 4': 3, 'maximum': 3}
print('  function                      cut complexities  undirected-cut  directional-cut  protocol with <= 3 bits')
for name, fdef in two_bit.items():
    D, und, dire, ok3 = triangle_study((4, 4, 4), fdef)
    print('  %-29s %-17s %-15d %-16d %s' % (name, D, und, dire[0], ok3))
    assert und == expect_und[name] and dire[0] == 4 and not ok3
# the trivial protocol (both other nodes send their two bits to node 2) uses 4 bits, so the truth is 4
X2 = list(itertools.product(range(4), repeat=3))
fx = [x[0] ^ x[1] ^ x[2] for x in X2]
nsat = 0
for orient in itertools.product([0, 1], repeat=3):
    slots = [TRI_ARCS[2 * i + orient[i]] for i in range(3)]
    for s in itertools.permutations(slots):
        if s[-1][1] != 2 and not FULL:
            continue                    # such a last slot is useless to node 2, and two slots are below the cut bound 3
        assert not sat_protocol(list(s), X2, fx, [2])
        nsat += 1
assert sat_protocol([(0, 2), (0, 2), (1, 2), (1, 2)], X2, fx, [2])
print('  SAT: XOR has no protocol on any of the %d slot sequences with one bit per link%s; 4 bits suffice'
      % (nsat, '' if FULL else ' that end at node 2'))


# --------------------------------------------------------------------------------------------
# 6. Smallest input shapes, all Boolean functions, unit prices
# --------------------------------------------------------------------------------------------

class FuncSets:
    """Sets of Boolean functions on P points as packed bit arrays."""

    def __init__(self, P):
        self.P = P
        self.F = np.arange(1 << P, dtype=np.uint32)
        self.cache = {}

    def of_partition(self, V):
        r = self.cache.get(V)
        if r is None:
            ok = np.ones(self.F.shape, dtype=bool)
            for c in class_masks(V):
                if c & (c - 1) == 0:
                    continue
                x = self.F & np.uint32(c)
                ok &= (x == 0) | (x == c)
            r = np.packbits(ok)
            self.cache[V] = r
        return r

    def of_partitions(self, parts):
        out = np.zeros((1 << self.P) // 8, dtype=np.uint8)
        for V in set(parts):
            out |= self.of_partition(V)
        return out


def exhaustive_shape(sizes, o, Bmax):
    """All Boolean functions of inputs with the given alphabet sizes, triangle, output at o.
    Returns arrays over functions: min achievable total, min directional-cut-feasible total,
    min undirected-cut-feasible total, each capped at Bmax + 1."""
    X = list(itertools.product(*[range(s) for s in sizes]))
    P = len(X)
    FS = FuncSets(P)
    init = tuple(canon(tuple(x[i] for x in X)) for i in range(3))
    R = reachable(init, TRI_ARCS, Bmax)

    def part_of(S):
        return canon(tuple(tuple(x[i] for i in S) for x in X))

    others = [v for v in range(3) if v != o]
    cuts = [(others[0],), (others[1],), tuple(others)]
    two = {}
    for S in cuts:
        Sc = tuple(v for v in range(3) if v not in S)
        R2 = reachable((part_of(S), part_of(Sc)), [(0, 1), (1, 0)], Bmax)
        two[S] = {tau: FS.of_partitions([st[1] for st in sts]) for tau, sts in R2.items()}
    nF = 1 << P
    ach = np.full(nF, Bmax + 1, dtype=np.int8)
    cut = np.full(nF, Bmax + 1, dtype=np.int8)
    for tau, sts in R.items():
        T = sum(tau)
        a_ok = np.unpackbits(FS.of_partitions([st[o] for st in sts])).astype(bool)
        ach[a_ok] = np.minimum(ach[a_ok], T)
        c_ok = None
        for S, reg in two.items():
            r = reg[cut_flow(tau, TRI_ARCS, S)]
            c_ok = r if c_ok is None else (c_ok & r)
        c_ok = np.unpackbits(c_ok).astype(bool)
        cut[c_ok] = np.minimum(cut[c_ok], T)
    D = {}
    for S in cuts:
        d = np.full(nF, Bmax + 1, dtype=np.int8)
        for (a, b), reg in two[S].items():
            m = np.unpackbits(reg).astype(bool)
            d[m] = np.minimum(d[m], a + b)
        D[S] = d
    und = np.full(nF, Bmax + 1, dtype=np.int8)
    for total in range(Bmax + 1):
        for t in compositions(total, 3):
            ok = np.ones(nF, dtype=bool)
            for S in cuts:
                cap = sum(t[i] for i, (u, v) in enumerate(TRI_LINKS) if (u in S) != (v in S))
                ok &= (D[S] <= cap)
            und[ok] = np.minimum(und[ok], total)
    assert (und <= cut).all() and (cut <= ach).all()
    return ach, cut, und


section('Triangle, designated output, unit prices: every Boolean function of small input shapes')
shapes = [((2, 2, 2), 2), ((3, 2, 2), 0), ((3, 2, 2), 2), ((4, 2, 2), 0), ((4, 2, 2), 2)]
if FULL:
    shapes += [((3, 3, 2), 0)]
for sizes, o in shapes:
    # the two other nodes can send their inputs to o with ceil(log) bits each: at most 3 bits here,
    # so budget 2 decides every function (a gap needs a cut bound <= 2 and a true cost of 3).
    assert sum((s - 1).bit_length() for i, s in enumerate(sizes) if i != o) <= 3
    ach, cut, und = exhaustive_shape(sizes, o, 2)
    print('  input alphabets %s, output at node %d: %6d functions, directional cut < truth: %d, undirected cut < truth: %d'
          % (sizes, o, len(ach), int((cut < ach).sum()), int((und < ach).sum())))
    assert int((und < ach).sum()) == 0
if not FULL:
    print('  (shape (3,3,2) with output at a ternary node, 262144 functions: run with --full)')

section('Index-XOR: inputs of sizes 3, 3, 2 (18 input points), output at the binary node')


def index_xor(x):
    v = (0b00, 0b01, 0b10)                      # x0, x1 are subsets of {0,1} of size <= 1; x2 is a position
    return ((v[x[0]] >> x[2]) ^ (v[x[1]] >> x[2])) & 1


D, und, dire, ok3 = triangle_study((3, 3, 2), index_xor)
print('  cut complexities %s; undirected-cut bound %d; directional-cut bound %d at arc traffic %s; protocol with <= 3 bits: %s'
      % (D, und, dire[0], dict((TRI_ARCS[i], c) for i, c in enumerate(dire[1]) if c), ok3))
assert und == 3 and dire[0] == 3 and not ok3
X18 = list(itertools.product(range(3), range(3), range(2)))
f18 = [index_xor(x) for x in X18]
nseq = 0
for s in itertools.product(TRI_ARCS, repeat=3):
    # a last slot that does not enter the output node changes nothing the output node sees, so it
    # can be replaced by one that does: sequences ending at node 2 decide the question
    if s[-1][1] != 2 and not FULL:
        continue
    assert not sat_protocol(list(s), X18, f18, [2])
    nseq += 1
assert nseq == (216 if FULL else 72)
assert sat_protocol([(2, 0), (2, 1), (0, 2), (1, 2)], X18, f18, [2])
print('  SAT: none of the %d sequences of three slots %scomputes it; 4 bits suffice (2 sends its bit to 0 and 1, both answer)'
      % (nseq, '' if FULL else 'ending at node 2 (no loss; all 216 with --full) '))


# --------------------------------------------------------------------------------------------
# 7. Zero-sum on the triangle: directional cut bound against 2n
# --------------------------------------------------------------------------------------------

def eq_region(n, a, b):
    """Static two-party region of equality of two n-bit strings, Bob outputs (README, Proposition E)."""
    return a >= n or (a >= 1 and a + b >= n + 1)


section('Zero-sum [x0^x1^x2 = 0] with n-bit inputs, triangle, output at node 2')
for n, B in ((1, 5), (2, 5), (3, 4)):
    N = 1 << n
    reg = two_party_region([[int(x == y) for y in range(N)] for x in range(N)], B)
    assert all(((a, b) in reg) == eq_region(n, a, b) for a in range(B + 1) for b in range(B + 1 - a))
print('  two-party equality region {a >= n} u {a >= 1, a + b >= n + 1} confirmed for n = 1, 2, 3')
row = []
for n in range(1, 9):
    best = None
    for total in range(2 * n + 1):
        if any(all(eq_region(n, *cut_flow(tau, TRI_ARCS, S)) for S in ((0,), (1,), (0, 1)))
               for tau in compositions(total, 6)):
            best = total
            break
    row.append((n, best, 2 * n))
    assert best == 3 * n // 2 + 1
print('  (n, least total passing all three two-party tests, true cost 2n): %s' % row)
if FULL:
    X3 = list(itertools.product(range(8), repeat=3))
    f3 = [int(x[0] ^ x[1] ^ x[2] == 0) for x in X3]
    count = 0
    for tau in compositions(5, 6):
        if not all(eq_region(3, *cut_flow(tau, TRI_ARCS, S)) for S in ((0,), (1,), (0, 1))):
            continue
        slots = [TRI_ARCS[i] for i in range(6) for _ in range(tau[i])]
        for s in sorted(set(itertools.permutations(slots))):
            assert not sat_protocol(list(s), X3, f3, [2])
            count += 1
    print('  SAT (n = 3): none of the %d slot sequences with a cut-feasible traffic of 5 bits works' % count)


# --------------------------------------------------------------------------------------------
# 7b. Two terminals and a relay: in arc coordinates (D) at every cut does not suffice
# --------------------------------------------------------------------------------------------

section('Two terminals s = 0, t = 2 and a relay m = 1 on a path; equality of 2-bit strings, output at t (remark to Theorem B)')
PATH_ARCS = [(0, 1), (1, 0), (1, 2), (2, 1)]
Xp = [(a, 0, b) for a in range(4) for b in range(4)]          # the relay's input is constant
fp = [int(x[0] == x[2]) for x in Xp]
tau_bad = (1, 2, 2, 0)                                         # s->m 1, m->s 2, m->t 2, t->m 0
reg2 = two_party_region([[int(x == y) for y in range(4)] for x in range(4)], 5)
assert (tau_bad[0], tau_bad[1]) in reg2 and (tau_bad[2], tau_bad[3]) in reg2   # (D) at {s} and at {s, m}
initp = tuple(canon(tuple(x[v] for x in Xp)) for v in range(3))
Rp = reachable(initp, PATH_ARCS, 5, cap=None if FULL else tau_bad)
assert not any(refines(st[2], fp) for st in Rp[tau_bad])
slots = [PATH_ARCS[i] for i in range(4) for _ in range(tau_bad[i])]
seqs = sorted(set(itertools.permutations(slots)))
assert not any(sat_protocol(list(s), Xp, fp, [2]) for s in seqs)
assert sat_protocol([(0, 1), (0, 1), (1, 2), (1, 2)], Xp, fp, [2])   # link traffic (2, 2) <= (3, 2) works
print('  arc traffic s->m 1, m->s 2, m->t 2, t->m 0 passes (D) at both cuts; no protocol (engine, and SAT on all %d orders);'
      % len(seqs))
print('  its link traffic (3, 2) is achievable (route x: two bits per link)')
if FULL:
    bad = [t for t, sts in Rp.items() if (t[0], t[1]) in reg2 and (t[2], t[3]) in reg2
           and not any(refines(st[2], fp) for st in sts)]
    assert bad == [tau_bad]
    print('  it is the only arc traffic of total <= 5 that passes (D) at both cuts without being achievable')


# --------------------------------------------------------------------------------------------
# 8. Graph theory behind the XOR theorems
# --------------------------------------------------------------------------------------------

def set_partitions(items):
    items = list(items)
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


def has_disjoint_spanning_trees(n, edges, mult, k):
    copies = [e for e, m in zip(edges, mult) for _ in range(m)]
    if len(copies) < k * (n - 1):
        return False

    def connected(es):
        g = nx.Graph()
        g.add_nodes_from(range(n))
        g.add_edges_from(es)
        return nx.is_connected(g)

    def rec(i, groups):
        if i == len(copies):
            return all(connected(g) for g in groups)
        seen = set()
        for j in range(k):
            key = tuple(sorted(groups[j]))
            if key in seen:
                continue
            seen.add(key)
            groups[j].append(copies[i])
            found = rec(i + 1, groups)
            groups[j].pop()
            if found:
                return True
        return False

    return rec(0, [[] for _ in range(k)])


def partition_inequalities_hold(n, edges, mult, k):
    for p in set_partitions(range(n)):
        if len(p) < 2:
            continue
        where = {v: i for i, part in enumerate(p) for v in part}
        if sum(m for (u, v), m in zip(edges, mult) if where[u] != where[v]) < k * (len(p) - 1):
            return False
    return True


section('Tree packing (Nash-Williams, Tutte) by brute force on small multigraphs')
cnt = 0
for n, maxm, ks in ((3, 3, (1, 2, 3)), (4, 2, (1, 2))):
    edges = list(itertools.combinations(range(n), 2))
    for mult in itertools.product(range(maxm + 1), repeat=len(edges)):
        for k in ks:
            assert partition_inequalities_hold(n, edges, mult, k) == has_disjoint_spanning_trees(n, edges, mult, k)
            cnt += 1
print('  partition inequalities <=> k edge-disjoint spanning trees on %d (multigraph, k) pairs' % cnt)
# consequence used in the README: region of XOR with n-bit inputs on the triangle
for n in (1, 2):
    for t in itertools.product(range(5), repeat=3):
        cuts_ok = all(t[i] + t[j] >= n for i, j in ((0, 1), (0, 2), (1, 2)))
        trees_ok = has_disjoint_spanning_trees(3, [(0, 1), (1, 2), (0, 2)], t, n)
        assert trees_ok == (cuts_ok and sum(t) >= 2 * n)
assert not has_disjoint_spanning_trees(3, [(0, 1), (1, 2), (0, 2)], (1, 1, 1), 2)


def block_data(G, K):
    """For every block: (vertex set, edges, gates, hanging part of every block vertex)."""
    out = []
    for be in nx.biconnected_component_edges(G):
        be = list(be)
        bv = set(v for e in be for v in e)
        H = G.copy()
        H.remove_edges_from(be)
        comp = {}
        for c in nx.connected_components(H):
            for v in c:
                comp[v] = frozenset(c)
        out.append((bv, be, [v for v in bv if comp[v] & K], comp))
    return out


def terminal_triangle_minor(G, K):
    nodes = list(G.nodes())
    for assign in itertools.product(range(4), repeat=len(nodes)):
        parts = [[v for v, a in zip(nodes, assign) if a == i] for i in (1, 2, 3)]
        if any(not p or not (set(p) & K) for p in parts):
            continue
        if not (min(parts[0]) < min(parts[1]) < min(parts[2])):
            continue
        if not all(nx.is_connected(G.subgraph(p)) for p in parts):
            continue
        if all(any(G.has_edge(a, b) for a in parts[i] for b in parts[j]) for i, j in ((0, 1), (0, 2), (1, 2))):
            return parts
    return None


def steiner_cost(G, K):
    best = None
    others = [v for v in G.nodes() if v not in K]
    for r in range(len(others) + 1):
        for extra in itertools.combinations(others, r):
            H = G.subgraph(list(K) + list(extra))
            if not nx.is_connected(H):
                continue
            c = sum(d['w'] for _, _, d in nx.minimum_spanning_tree(H, weight='w').edges(data=True))
            if best is None or c < best:
                best = c
    return best


section('Undirected cut relaxation of the Steiner tree is exact  <=>  no terminal-triangle minor')
atlas = [g for g in nx.graph_atlas_g() if 3 <= g.number_of_nodes() <= 5 and nx.is_connected(g)]
npairs = nminor = 0
for G in atlas:
    nodes = list(G.nodes())
    for r in range(2, len(nodes) + 1):
        for Kt in itertools.combinations(nodes, r):
            K = frozenset(Kt)
            npairs += 1
            parts = terminal_triangle_minor(G, K)
            bl = block_data(G, K)
            assert (parts is not None) == any(len(g) >= 3 for _, _, g, _ in bl)
            if parts is not None:
                nminor += 1
                # prices: 0 inside three connected parts, 1 on one link between each pair, 100 elsewhere;
                # the cut relaxation has a solution of cost 3/2, every Steiner tree costs 2
                parts = [set(p) for p in parts]
                rest = set(nodes) - set().union(*parts)
                while rest:
                    for v in list(rest):
                        for p in parts:
                            if any(G.has_edge(v, u) for u in p):
                                p.add(v)
                                rest.discard(v)
                                break
                where = {v: i for i, p in enumerate(parts) for v in p}
                tree_edges = set()
                for p in parts:
                    tree_edges |= {frozenset(e) for e in nx.minimum_spanning_tree(G.subgraph(p)).edges()}
                chosen = {}
                for u, v in G.edges():
                    if where[u] != where[v]:
                        chosen.setdefault(frozenset((where[u], where[v])), frozenset((u, v)))
                tvec = {}
                for u, v in G.edges():
                    e = frozenset((u, v))
                    if e in tree_edges:
                        G[u][v]['w'], tvec[e] = 0, Fraction(1)
                    elif e in chosen.values():
                        G[u][v]['w'], tvec[e] = 1, Fraction(1, 2)
                    else:
                        G[u][v]['w'], tvec[e] = 100, Fraction(0)
                for rr in range(1, len(nodes)):
                    for S in map(set, itertools.combinations(nodes, rr)):
                        if (S & K) and (K - S):
                            assert sum(tvec[frozenset((u, v))] for u, v in G.edges() if (u in S) != (v in S)) >= 1
                assert sum(tvec[frozenset((u, v))] * G[u][v]['w'] for u, v in G.edges()) == Fraction(3, 2)
                assert steiner_cost(G, K) == 2
            else:
                # explicit packing of terminal-separating cuts of total weight = Steiner tree cost
                for trial in range(2):
                    for u, v in G.edges():
                        G[u][v]['w'] = random.randint(1, 6)
                    load = {frozenset(e): 0 for e in G.edges()}
                    total = 0
                    for bv, be, g, comp in bl:
                        if len(g) != 2:
                            continue
                        u, v = g
                        Bk = nx.Graph()
                        Bk.add_edges_from((a, b, {'w': G[a][b]['w']}) for a, b in be)
                        dist = nx.single_source_dijkstra_path_length(Bk, u, weight='w')
                        levels = sorted({min(d, dist[v]) for d in dist.values()})
                        for lo, hi in zip(levels, levels[1:]):
                            S = set()
                            for x in bv:
                                if dist[x] <= lo:
                                    S |= comp[x]
                            assert (S & K) and (K - S)
                            for a, b in G.edges():
                                if (a in S) != (b in S):
                                    load[frozenset((a, b))] += hi - lo
                            total += hi - lo
                    assert all(load[frozenset(e)] <= G[e[0]][e[1]]['w'] for e in G.edges())
                    assert total == steiner_cost(G, K)
print('  %d pairs (graph on <= 5 nodes, terminal set): minor <=> a block with three gates in all;' % npairs)
print('  %d with the minor (cut bound 3/2 < 2 at explicit prices), %d without (explicit cut packing = Steiner cost)' % (nminor, npairs - nminor))


# --------------------------------------------------------------------------------------------
# 9. Polyhedra and linear programs
# --------------------------------------------------------------------------------------------

def lp_min(nvar, cost, cons):
    """min cost.x subject to sum_{i in idx} x_i >= rhs for (idx, rhs) in cons, x >= 0.  Exact."""
    o = z3.Optimize()
    x = [z3.Real('x%d' % i) for i in range(nvar)]
    for v in x:
        o.add(v >= 0)
    for idx, rhs in cons:
        o.add(z3.Sum([x[i] for i in idx]) >= rhs)
    h = o.minimize(z3.Sum([c * v for c, v in zip(cost, x)]))
    assert o.check() == z3.sat
    return Fraction(o.lower(h).as_string())


def all_cuts(nodes):
    nodes = list(nodes)
    for r in range(1, len(nodes)):
        for S in itertools.combinations(nodes[1:], r):
            yield frozenset(S)


def cut_lp(G, demand, length=None):
    edges = list(G.edges())
    cons = []
    for S in all_cuts(G.nodes()):
        d = demand(S)
        if d > 0:
            cons.append(([i for i, (u, v) in enumerate(edges) if (u in S) != (v in S)], d))
    cost = [1] * len(edges) if length is None else [length[frozenset(e)] for e in edges]
    return lp_min(len(edges), cost, cons)


def partition_lp(G, length):
    edges = list(G.edges())
    cons = []
    for p in set_partitions(G.nodes()):
        if len(p) >= 2:
            where = {v: i for i, part in enumerate(p) for v in part}
            cons.append(([i for i, (u, v) in enumerate(edges) if where[u] != where[v]], len(p) - 1))
    return lp_min(len(edges), [length[frozenset(e)] for e in edges], cons)


def rank_exact(rows):
    M = [[Fraction(x) for x in r] for r in rows]
    rk = 0
    for c in range(len(M[0]) if M else 0):
        p = next((r for r in range(rk, len(M)) if M[r][c] != 0), None)
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]
        for r in range(len(M)):
            if r != rk and M[r][c] != 0:
                fac = M[r][c] / M[rk][c]
                M[r] = [x - fac * y for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk


def cut_polyhedron_vertices(n):
    """Vertices of {t >= 0, t(delta S) >= 1 for all cuts S} on the complete graph K_n.
    Floating-point enumeration of bases, then exact verification of every vertex found."""
    edges = list(itertools.combinations(range(n), 2))
    m = len(edges)
    rows, rhs = [], []
    for S in all_cuts(range(n)):
        rows.append([1 if ((u in S) != (v in S)) else 0 for (u, v) in edges])
        rhs.append(1)
    for i in range(m):
        rows.append([1 if j == i else 0 for j in range(m)])
        rhs.append(0)
    A = np.array(rows, dtype=float)
    b = np.array(rhs, dtype=float)
    verts = set()
    it = itertools.combinations(range(len(rows)), m)
    while True:
        idx = np.array(list(itertools.islice(it, 200000)), dtype=np.int32)
        if len(idx) == 0:
            break
        good = np.abs(np.linalg.det(A[idx])) > 1e-9
        if not good.any():
            continue
        idxg = idx[good]
        x = np.linalg.solve(A[idxg], b[idxg][..., None])[..., 0]
        feas = (x @ A.T >= b - 1e-9).all(axis=1)
        for row in np.unique(np.round(x[feas], 9), axis=0):
            verts.add(tuple(Fraction(float(q)).limit_denominator(60) for q in row))
    for v in verts:                                  # exact: feasible, and tight rows have full rank
        tight = []
        for r, bb in zip(rows, rhs):
            s = sum(a * q for a, q in zip(r, v))
            assert s >= bb
            if s == bb:
                tight.append(r)
        assert rank_exact(tight) == m
    return edges, sorted(verts)


section('Cut polyhedron {t >= 0, every cut >= 1} on complete graphs: vertices')
for n in (3, 4, 5) if FULL else (3, 4):
    edges, V = cut_polyhedron_vertices(n)
    for v in V:
        two = [2 * q for q in v]
        assert all(q.denominator == 1 and 0 <= q <= 2 for q in two)
        for S in all_cuts(range(n)):                 # 2v is a 2-edge-connected spanning multigraph
            assert sum(q for (a, b), q in zip(edges, two) if (a in S) != (b in S)) >= 2
    trees = sum(1 for v in V if set(v) <= {0, 1} and sum(v) == n - 1)
    print('  K%d: %d vertices, all of them half of a 2-edge-connected spanning multigraph; %d are spanning trees' % (n, len(V), trees))
    assert len(V) == {3: 4, 4: 31, 5: 362}[n] and trees == n ** (n - 2)
if not FULL:
    print('  (K5: 362 vertices, same conclusion; run with --full)')
# six nodes: the prism (two triangles joined by three rungs), price 2 on triangle links, 1 on rungs
prism_edges = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]
prism_price = [2] * 6 + [1] * 3
prism_rows = [[i for i, (u, v) in enumerate(prism_edges) if (u in S) != (v in S)] for S in all_cuts(range(6))]
prism_lp = lp_min(9, prism_price, [(r, 1) for r in prism_rows])
prism_int = min(sum(p * x for p, x in zip(prism_price, h)) for h in itertools.product(range(3), repeat=9)
                if all(sum(h[i] for i in r) >= 2 for r in prism_rows))
assert prism_lp == Fraction(9, 2) and prism_int == 10
print('  prism with prices 2 (triangle links) and 1 (rungs): cut bound %s, half the cheapest 2-edge-connected multigraph %s'
      % (prism_lp, Fraction(prism_int, 2)))

section('Linear programs: the three kinds of demand')
print('  Steiner kind, all nodes terminals, k-cycle: (k, cut bound, partition bound = tree)')
for k in range(3, 9):
    G = nx.cycle_graph(k)
    unit = {frozenset(e): 1 for e in G.edges()}
    c = cut_lp(G, lambda S: 1)
    assert c == Fraction(k, 2)
    if k <= 6:
        assert partition_lp(G, unit) == k - 1
print('    cut bound k/2, tree k-1 for k = 3..8 (partition LP = k-1 checked for k <= 6)')
# triangle with metric prices: equality pays half the perimeter, XOR the two shortest sides
for trial in range(20):
    a, b_ = random.randint(1, 9), random.randint(1, 9)
    c = random.randint(abs(a - b_), a + b_)
    G = nx.cycle_graph(3)
    ell = {frozenset((0, 1)): a, frozenset((1, 2)): b_, frozenset((0, 2)): c}
    assert cut_lp(G, lambda S: 1, ell) == Fraction(a + b_ + c, 2)
    assert partition_lp(G, ell) == a + b_ + c - max(a, b_, c)
G = nx.complete_graph(4)
for trial in range(10):
    ell = {frozenset(e): random.randint(1, 9) for e in G.edges()}
    for u, v in G.edges():
        G[u][v]['w'] = ell[frozenset((u, v))]
    mst = sum(d['w'] for _, _, d in nx.minimum_spanning_tree(G, weight='w').edges(data=True))
    assert partition_lp(G, ell) == mst and cut_lp(G, lambda S: 1, ell) <= mst
print('  triangle, 20 random metric prices: cut bound = half the perimeter, partition bound = two shortest sides')
print('  K4, 10 random prices: partition bound = minimum spanning tree')


def median(G):
    d = dict(nx.all_pairs_shortest_path_length(G))
    return min(sum(d[v].values()) for v in G.nodes())


def expansion(G):
    n = G.number_of_nodes()
    best = None
    for S in all_cuts(G.nodes()):
        r = Fraction(sum(1 for u, v in G.edges() if (u in S) != (v in S)), min(len(S), n - len(S)))
        if best is None or r < best:
            best = r
    return best


print('  median kind, all nodes terminals: (graph, cut bound, 1-median, links/expansion)')
expected = {'C3': (Fraction(3, 2), 2), 'C6': (9, 9), 'C7': (Fraction(21, 2), 12), 'cube Q3': (12, 12), 'K4': (3, 3),
            'K5': (Fraction(10, 3), 4), 'K33': (Fraction(27, 5), 7), 'Petersen': (15, 15), 'grid 3x3': (12, 12)}
rowm = []
for name, G in [('C3', nx.cycle_graph(3)), ('C6', nx.cycle_graph(6)), ('C7', nx.cycle_graph(7)),
                ('cube Q3', nx.hypercube_graph(3)), ('K4', nx.complete_graph(4)), ('K5', nx.complete_graph(5)),
                ('K33', nx.complete_bipartite_graph(3, 3)), ('Petersen', nx.petersen_graph()),
                ('grid 3x3', nx.grid_2d_graph(3, 3))]:
    G = nx.convert_node_labels_to_integers(G)
    n = G.number_of_nodes()
    lp = cut_lp(G, lambda S: min(len(S), n - len(S)))
    bound = Fraction(G.number_of_edges()) / expansion(G)
    assert (lp, median(G)) == expected[name] and lp <= bound
    rowm.append('%s %s/%s/%s' % (name, lp, median(G), bound))
print('    ' + ';  '.join(rowm))
G = nx.Graph()
G.add_edges_from([('a', 1), ('a', 2), ('a', 3), ('b', 1), ('b', 2), ('b', 3)])
pairs = [('a', 'b'), (1, 2), (2, 3), (1, 3)]
lp = cut_lp(G, lambda S: sum(1 for (u, v) in pairs if (u in S) != (v in S)))
d = dict(nx.all_pairs_shortest_path_length(G))
assert lp == 6 and sum(d[u][v] for u, v in pairs) == 8
print('  pair kind, K_{2,3} with four pairs: cut bound 6, routing 8')


# --------------------------------------------------------------------------------------------
# 10. Equality on the triangle: the combinatorial condition
# --------------------------------------------------------------------------------------------

def triangle_condition(A, B, C):
    """Necessary for equality of three inputs on the triangle (README, Proposition F(a)): A, B, C map
    an input value to the transcript on link 01, 02, 12 when all three inputs equal that value.
    No x, y, z, not all equal, with A[x] = A[y], B[x] = B[z], C[y] = C[z]."""
    N = len(A)
    for x in range(N):
        for y in range(N):
            if A[x] != A[y]:
                continue
            for z in range(N):
                if B[x] == B[z] and C[y] == C[z] and not (x == y == z):
                    return False
    return True


def latin_squares(m):
    def rec(rows):
        if len(rows) == m:
            yield [list(r) for r in rows]
            return
        for perm in itertools.permutations(range(m)):
            if all(perm[j] != r[j] for r in rows for j in range(m)):
                yield from rec(rows + [perm])
    yield from rec([])


section('Equality of three inputs on the triangle: transcripts on the diagonal')
# (README, Proposition F(d): impossible for every m >= 2 by a Latin-square argument; checked here for m <= 4)
assert not any(triangle_condition(A, B, C) for A in itertools.product(range(2), repeat=4)
               for B in itertools.product(range(2), repeat=4) for C in itertools.product(range(2), repeat=4))
nls = 0
for m in (2, 3, 4):
    for L in latin_squares(m):
        A = [i for i in range(m) for j in range(m)]
        B = [j for i in range(m) for j in range(m)]
        C = [L[i][j] for i in range(m) for j in range(m)]
        assert not triangle_condition(A, B, C)
        nls += 1
# Liang and Vaidya's table for six values and three symbols per link satisfies the condition
assert triangle_condition([0, 0, 1, 1, 2, 2], [0, 1, 1, 2, 2, 0], [0, 1, 2, 0, 1, 2])
print('  4 values with one bit per link: impossible (all 4096 assignments);')
print('  m*m values with m symbols per link: impossible (all %d Latin squares of order 2, 3, 4);' % nls)
print('  6 values with 3 symbols per link: possible (the table of Liang and Vaidya)')

print('\ntotal time %.1fs%s' % (time.time() - T0, ' (--full)' if FULL else ''))
print('ALL PASS')
