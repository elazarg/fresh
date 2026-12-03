"""Small computations behind SURVEY.md (where else "pricing wires" could be used).

1. Transposition on a k x k grid of sites with unit links (site (i,j) sends to (j,i)): the best
   rate at which all messages can be routed equals a cut bound, exactly, for k = 2..6.  A cut
   bound also limits coded transmission, so on these grids combining messages gains nothing.
   Same for the transposition of address halves on the hypercube of dimension 2 and 4.
   (k = 7, 8, 9 and dimension 6 give the same agreement, to eight digits, with a floating-point
   LP solver that is not in this workspace's environment: rates 5/19, 5/22, 1/5 and 1.)
2. One permutation on the 4 x 4 grid where routing (11/24) falls short of every cut (1/2): the
   smallest kind of place where a coded scheme could in principle gain.
3. Cutting wires in a quantum circuit by sampling: for a network of wires of dimension q, the
   largest squared overlap of the network state with a product state is q^-(number of wires),
   so the sum of the absolute coefficients of any such scheme is at least 2 q^(wires) - 1.
   Checked numerically on the triangle and on K4.
4. The single-bit crossing identity (Penrose's binor identity) at all 16 settings, over the
   integers and modulo 2, with the ranks of its two terms in the two directions.

Exact arithmetic (z3 as a rational LP solver) in 1 and 2; floating point in 3.

Run:  .venv/bin/python complexity/galactic-hints/experiments/survey_probes.py        (about 3 s)
"""
import itertools
from fractions import Fraction

import numpy as np
from z3 import Optimize, Real, RealVal, Solver, Sum, sat


# ---------------------------------------------------------------- graphs and flows
def grid(k):
    idx = lambda i, j: i * k + j
    edges = []
    for i in range(k):
        for j in range(k):
            if i + 1 < k:
                edges.append((idx(i, j), idx(i + 1, j)))
            if j + 1 < k:
                edges.append((idx(i, j), idx(i, j + 1)))
    return k * k, edges


def hypercube(m):
    return 1 << m, [(x, x ^ (1 << b)) for x in range(1 << m) for b in range(m) if x < x ^ (1 << b)]


def flow_constraints(solver, n, edges, pairs, rate):
    """Each (a, b, d) in pairs asks for d * rate units between a and b; every link carries at
    most one unit in the two directions together."""
    load = [[] for _ in edges]
    for c, (a, b, d) in enumerate(pairs):
        net = [[] for _ in range(n)]
        for e, (u, v) in enumerate(edges):
            f, g = Real(f"f{c}_{e}"), Real(f"g{c}_{e}")
            solver.add(f >= 0, g >= 0)
            net[u].append(f - g)
            net[v].append(g - f)
            load[e] += [f, g]
        for v in range(n):
            solver.add(Sum(net[v]) == (d * rate if v == a else (-d * rate if v == b else 0)))
    for e in range(len(edges)):
        solver.add(Sum(load[e]) <= 1)


def routable(n, edges, pairs, rate):
    s = Solver()
    flow_constraints(s, n, edges, pairs, RealVal(str(Fraction(rate))))
    return s.check() == sat


def best_rate(n, edges, pairs):
    opt, lam = Optimize(), Real("lam")
    flow_constraints(opt, n, edges, pairs, lam)
    h = opt.maximize(lam)
    assert opt.check() == sat
    return Fraction(str(opt.upper(h)))


def best_cut(n, edges, pairs):
    """Least (links cut) / (demand separated) over all sets of sites, by enumeration."""
    count = 1 << (n - 1)
    sets = np.arange(count, dtype=np.int64)
    bit = lambda v: ((sets >> v) & 1) if v < n - 1 else np.zeros(count, dtype=np.int64)
    cap, dem = np.zeros(count, dtype=np.int64), np.zeros(count, dtype=np.int64)
    for u, v in edges:
        cap += bit(u) ^ bit(v)
    for a, b, d in pairs:
        dem += d * (bit(a) ^ bit(b))
    best = None
    for i in np.flatnonzero(dem > 0):
        q = Fraction(int(cap[i]), int(dem[i]))
        if best is None or q < best:
            best = q
    return best


# ---------------------------------------------------------------- 1  transposition
def staircase_cut(k):
    """Least ratio over sets {(i,j): j >= c_i} with c nondecreasing and c_i >= i."""
    best = [None, None]

    def rec(i, lo, c):
        if i == k:
            dem = sum(2 * max(0, k - max(c[r], r + 1)) for r in range(k))
            cap = sum(abs(c[r] - c[r + 1]) for r in range(k - 1)) + sum(1 for r in range(k) if 0 < c[r] < k)
            if dem and (best[0] is None or Fraction(cap, dem) < best[0]):
                best[0], best[1] = Fraction(cap, dem), tuple(c)
            return
        for ci in range(max(lo, i), k + 1):
            rec(i + 1, ci, c + [ci])

    rec(0, 0, [])
    return best


def check_transposition():
    print("1  transposition on a k x k grid: a cut bound, and a routing that meets it")
    print("     k   rate   first column kept in each row")
    for k in range(2, 7):
        n, edges = grid(k)
        pairs = [(i * k + j, j * k + i, 2) for i in range(k) for j in range(i)]
        q, c = staircase_cut(k)
        assert routable(n, edges, pairs, q)
        if k <= 4:
            assert best_cut(n, edges, pairs) == q
        print(f"     {k}   {str(q):5}  {c}", flush=True)
    for m in (2, 4):
        n, edges = hypercube(m)
        h = m // 2
        tr = lambda x: ((x & ((1 << h) - 1)) << h) | (x >> h)
        pairs = [(x, tr(x), 2) for x in range(n) if x < tr(x)]
        # cutting one coordinate separates 2^(m-1) messages with 2^(m-1) links
        assert routable(n, edges, pairs, 1)
    print("     hypercube of dimension 2 and 4, exchanging the two halves of the address: rate 1,")
    print("     equal to the cut across one coordinate")


# ---------------------------------------------------------------- 2  a gap on the 4 x 4 grid
def check_gap():
    perm = [13, 0, 15, 6, 14, 1, 9, 4, 10, 12, 8, 3, 7, 2, 5, 11]
    n, edges = grid(4)
    dem = {}
    for s, t in enumerate(perm):
        if s != t:
            key = (min(s, t), max(s, t))
            dem[key] = dem.get(key, 0) + 1
    pairs = [(a, b, d) for (a, b), d in dem.items()]
    rate, cut = best_rate(n, edges, pairs), best_cut(n, edges, pairs)
    assert (rate, cut) == (Fraction(11, 24), Fraction(1, 2))
    print(f"2  a permutation of the 4 x 4 grid: best routing rate {rate}, least cut bound {cut}")


# ---------------------------------------------------------------- 3  product overlap of a wire network
def best_product_overlap(vertex_legs, q, rng, sweeps=200):
    """Largest |contraction| of unit-norm tensors placed at the vertices of a network whose
    wires all have dimension q (alternating maximisation, real tensors, several starts)."""
    letters = "abcdefghijklmnop"
    names = [''.join(letters[w] for w in legs) for legs in vertex_legs]
    best = 0.0
    for _ in range(20):
        ts = [rng.standard_normal([q] * len(legs)) for legs in vertex_legs]
        ts = [t / np.linalg.norm(t) for t in ts]
        for _ in range(sweeps):
            for v in range(len(ts)):
                others = [ts[u] for u in range(len(ts)) if u != v]
                spec = ','.join(names[u] for u in range(len(ts)) if u != v) + '->' + names[v]
                env = np.einsum(spec, *others)
                ts[v] = env / np.linalg.norm(env)
        best = max(best, abs(np.einsum(','.join(names) + '->', *ts)))
    return best


def check_wire_cutting():
    rng = np.random.default_rng(0)
    triangle = [(0, 2), (0, 1), (1, 2)]                 # three wires, each vertex holds two ends
    k4 = [(0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5)]   # six wires, each vertex holds three ends
    for name, legs, wires, qs in (("triangle", triangle, 3, (2, 3, 4)), ("K4", k4, 6, (2, 3))):
        for q in qs:
            val = best_product_overlap(legs, q, rng)
            assert val < 1 + 1e-9 and val > 1 - 1e-6
            # the normalised network state is the contraction divided by q^(wires/2)
            print(f"3  {name}, wires of dimension {q}: largest overlap with a product state "
                  f"{val:.6f} / {q}^({wires}/2); coefficient sum at least 2*{q}^{wires} - 1 = {2 * q ** wires - 1}, "
                  f"against (2*{q}-1)^{wires} = {(2 * q - 1) ** wires} for cutting the wires one by one")


# ---------------------------------------------------------------- 4  the single-bit crossing identity
def check_binor():
    bits = (0, 1)
    cross = np.zeros((2, 2, 2, 2), dtype=int)
    keep = np.zeros((2, 2, 2, 2), dtype=int)
    cupcap = np.zeros((2, 2, 2, 2), dtype=int)
    for x, y, u, v in itertools.product(bits, repeat=4):
        cross[x, y, u, v] = (x == v) * (y == u)
        keep[x, y, u, v] = (x == u) * (y == v)
        cupcap[x, y, u, v] = (x != y) * (-1) ** x * (u != v) * (-1) ** u
    assert (cross == keep - cupcap).all()
    assert ((cross - keep - np.abs(cupcap)) % 2 == 0).all()
    rows = lambda t: np.linalg.matrix_rank(t.reshape(4, 4))                         # (x,y) | (u,v)
    cols = lambda t: np.linalg.matrix_rank(t.transpose(0, 2, 1, 3).reshape(4, 4))    # (x,u) | (y,v)
    assert (rows(cross), cols(cross)) == (4, 4)
    assert (rows(keep), cols(keep)) == (4, 1) and (rows(cupcap), cols(cupcap)) == (1, 4)
    print("4  [x=v][y=u] = [x=u][y=v] - [x!=y](-1)^x [u!=v](-1)^u at all 16 settings, and modulo 2;")
    print("     ranks (rows, columns): crossing (4, 4), first term (4, 1), second term (1, 4)")


if __name__ == '__main__':
    check_transposition()
    check_gap()
    check_wire_cutting()
    check_binor()
    print("ALL PASS")
