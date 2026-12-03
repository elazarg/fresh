"""Checks for README.md in this folder (two-direction width).

Run from the workspace root (about 13 seconds, under 1 GB):
    .venv/bin/python -B complexity/galactic-hints/followups/two-direction-width/check.py
Optional, slow: the searches over every pairing that README.md quotes for the octahedron
(12 s), the Wagner graph (3.5 min) and the cube (3.5 min), one core, under 100 MB:
    .venv/bin/python -B complexity/galactic-hints/followups/two-direction-width/check.py --full octahedron
    (likewise --full wagner, --full cube)
and the ranks of two pieces across the split that cuts neither wire (1 min, 1 GB):
    .venv/bin/python -B complexity/galactic-hints/followups/two-direction-width/check.py --full diag

Units: one wire of lambda bits counts 12, so that the costs of a pair of wires that are both
cut, in the count of Lemma 2 of the ETH paper (24 uncut price, 22 balanced piece, 20 cheap
side of a one-sided piece), are integers. "Circle" pieces are those of the paper's Appendix B:
a pair cut in both wires costs (24 cos a, 24 sin a). Everything is exact integer arithmetic
except where a float tolerance is written out.
"""
import itertools
import math
import random
import sys
import time

import networkx as nx
import numpy as np

T0 = time.time()
W1 = 12                        # one wire
FULL, BAL, CHEAP = 24, 22, 20  # Lemma-2 count for a pair cut in both wires, long strings
DIAG = 24                      # the split that cuts neither wire: trivial factorization, 2 lambda
SQ = 24 / math.sqrt(2)

# adversary's choices per pair (cost in orientation o1, cost in orientation o2) and the two
# half-ranges used for upper bounds (coordinatewise maxima over the half-range)
LEMMA2_GRID = [(CHEAP, FULL), (BAL, BAL), (FULL, CHEAP)]
LEMMA2_CELLS = [(BAL, FULL), (FULL, BAL)]
CIRCLE_GRID = [(0.0, 24.0), (SQ, SQ), (24.0, 0.0)]
CIRCLE_CELLS = [(SQ, 24.0), (24.0, SQ)]


def say(msg):
    print("[%5.1fs] %s" % (time.time() - T0, msg), flush=True)


# --------------------------------------------------------------------------- A. the identity
def octonion_blocks():
    def bits(x):
        return [(x >> 2) & 1, (x >> 1) & 1, x & 1]

    def phi(p, q):
        P, Q = bits(p), bits(q)
        s = sum(P[i] * Q[j] for i in range(3) for j in range(i, 3))
        return (s + Q[0] * P[1] * P[2] + P[0] * Q[1] * P[2] + P[0] * P[1] * Q[2]) % 2

    sig = np.array([[(-1) ** phi(p, q) for q in range(8)] for p in range(8)])
    X = np.zeros((8, 8, 8, 8), dtype=np.int64)
    R = np.zeros_like(X)
    C = np.zeros_like(X)
    for x, y, u, v in itertools.product(range(8), repeat=4):
        par = (x ^ y ^ u ^ v) == 0
        R[x, y, u, v] = par * sig[x, y] * sig[v, u]
        C[x, y, u, v] = par * sig[x, u] * sig[v, y]
        X[x, y, u, v] = (x == v) * (y == u)
    return X, R, C


def section_identity():
    X, R, C = octonion_blocks()
    assert (R + C == 2 * X).all()                       # eq. (12)/(31) of the paper

    def rk(T, left):
        right = [i for i in range(4) if i not in left]
        return int(np.linalg.matrix_rank(T.transpose(left + right).reshape(8 ** len(left), -1)))

    # corners a, a', b, b' hold x, y, u, v; the wires are x-v and y-u
    splits = {"row": [0, 1], "col": [0, 2], "diag": [0, 3], "x": [0], "y": [1], "u": [2], "v": [3]}
    got = {nm: {k: rk(T, s) for k, s in splits.items()} for nm, T in (("X", X), ("R", R), ("C", C))}
    assert got["X"] == dict(row=64, col=64, diag=1, x=8, y=8, u=8, v=8)
    assert got["R"] == dict(row=8, col=64, diag=29, x=8, y=8, u=8, v=8)
    assert got["C"] == dict(row=64, col=8, diag=29, x=8, y=8, u=8, v=8)

    # every piece A_i has full rank 2^lambda across each split that isolates one corner:
    # per block, over the columns indexed by the other three corners, R R^T = C C^T = 64 I and
    # R C^T = -48 I, so A_i A_i^T = c I with c = sum over pairs of i-sets Q, Q' of
    # 64^(t - |Q xor Q'|) (-48)^|Q xor Q'| > 0 (|Q xor Q'| is even)
    for corner in range(4):
        perm = [corner] + [i for i in range(4) if i != corner]
        Rm, Cm = R.transpose(perm).reshape(8, -1), C.transpose(perm).reshape(8, -1)
        I8 = np.eye(8, dtype=np.int64)
        assert (Rm @ Rm.T == 64 * I8).all() and (Cm @ Cm.T == 64 * I8).all() and (Rm @ Cm.T == -48 * I8).all()
    for t in range(1, 41):
        for i in range(t + 1):
            c = sum(math.comb(t, i) * math.comb(i, j) * math.comb(t - i, j) * 64 ** (t - 2 * j) * 48 ** (2 * j)
                    for j in range(min(i, t - i) + 1))
            assert c > 0

    # ranks of the pieces A_i from the spectrum (Appendix H): R^2 = 8R, C = 2 - R
    Rm = R.transpose(0, 1, 3, 2).reshape(64, 64)
    Cm = C.transpose(0, 1, 3, 2).reshape(64, 64)
    assert (Rm @ Rm == 8 * Rm).all() and (Cm == 2 * np.eye(64, dtype=np.int64) - Rm).all()
    assert int(np.linalg.matrix_rank(Rm)) == 8

    def rank_piece(t, i):
        tot = 0
        for z in range(min(i, t) + 1):          # z blocks in the 56-dimensional eigenspace
            k = i - z
            if k <= t - z:                       # eigenvalue 2^z C(t-z,k) 8^(t-z-k) (-6)^k is nonzero
                tot += math.comb(t, z) * 56 ** z * 8 ** (t - z)
        return tot

    ev = np.rint(np.linalg.eigvalsh(Rm.astype(float))).astype(int)
    eig_A1 = np.multiply.outer(ev, 2 - ev) + np.multiply.outer(2 - ev, ev)
    assert int((eig_A1 != 0).sum()) == rank_piece(2, 1) == 960
    for t in (1, 2, 3, 6, 12, 24, 48, 96):
        for i in range(t + 1):
            assert math.log2(rank_piece(t, i)) <= min(6 * t, 4 * t + 3 * i) + 1e-9      # Lemma 2(b)
            assert math.log2(rank_piece(t, t - i)) <= min(6 * t, 7 * t - 3 * i) + 1e-9
    # Lemma-2 count: every piece costs at most 11t in the two directions together, and the
    # adversary's useful range is i in [t/3, 2t/3]: costs (5/6, 1) ... (11/12, 11/12) ... (1, 5/6)
    t = 12
    for i in range(t + 1):
        r, c = min(6 * t, 4 * t + 3 * i), min(6 * t, 7 * t - 3 * i)
        assert r + c <= 11 * t and r >= 4 * t and c >= 4 * t
        j = min(max(i, t // 3), 2 * t // 3)      # clamp: the clamped piece costs at least as much
        assert min(6 * t, 4 * t + 3 * j) >= r and min(6 * t, 7 * t - 3 * j) >= c
    assert (min(72, 48 + 3 * 4), min(72, 84 - 3 * 4)) == (60, 72)       # i = t/3: (5/6, 1)
    assert (min(72, 48 + 3 * 6), min(72, 84 - 3 * 6)) == (66, 66)       # i = t/2: (11/12, 11/12)
    h = lambda p: -p * math.log2(p) - (1 - p) * math.log2(1 - p)
    bal_rank = (3 + h(0.5) + 0.5 * math.log2(7)) / 6
    side_rank = (3 + h(1 / 8) + math.log2(7) / 8) / 6
    assert abs(bal_rank - 0.9006) < 1e-4 and abs(side_rank - 0.6491) < 1e-4
    say("A  identity; ranks across the 7 splits (R: 8/64/29, singles 8); every piece has full rank "
        "across one-corner splits; rank count: balanced %.4f, one-sided %.4f" % (bal_rank, side_rank))
    return bal_rank, side_rank


# --------------------------------------------------------------------------- B. bookkeeping
def bookkeeping(edges, row, col):
    """Unit edges. Returns (I, H, V, D, Dp): edges inside a cell, same row, same column,
    diagonals, and paired diagonals (2 min(d1, d2) summed over rectangles)."""
    inner = hor = ver = 0
    cellpair = {}
    for u, v in edges:
        ru, cu, rv, cv = row[u], col[u], row[v], col[v]
        if ru == rv and cu == cv:
            inner += 1
        elif ru == rv:
            hor += 1
        elif cu == cv:
            ver += 1
        else:
            if ru > rv:
                ru, cu, rv, cv = rv, cv, ru, cu
            cellpair[(ru, cu, rv, cv)] = cellpair.get((ru, cu, rv, cv), 0) + 1
    D = sum(cellpair.values())
    Dp = 0
    for (ru, cu, rv, cv), d1 in cellpair.items():
        if cu < cv:
            Dp += 2 * min(d1, cellpair.get((ru, cv, rv, cu), 0))
    return inner, hor, ver, D, Dp


def one_level(H, V, D, Dp):
    """Wires between merged parts before and after one grid-and-merge level (worst term,
    better of rows/columns, long strings, Lemma-2 count)."""
    before = D + min(H, V)
    gain = max(0.0, Dp / 12 - abs(H - V) / 2)
    return before, before - gain


def one_level_bruteforce(H, V, D, Dp, t):
    """The same by enumeration over the pieces i in {0..t} of the Dp/2 pairs (lambda = 3t)."""
    lam = 3 * t
    best = 0
    for combo in itertools.combinations_with_replacement(range(t + 1), Dp // 2):
        rows = V * lam + (D - Dp) * lam + sum(min(2 * lam, 4 * t + 3 * i) for i in combo)
        cols = H * lam + (D - Dp) * lam + sum(min(2 * lam, 7 * t - 3 * i) for i in combo)
        best = max(best, min(rows, cols))
    return best / lam


def poisson_pair_fraction(mu):
    """E min(X1, X2) / mu for independent Poisson(mu) X1, X2."""
    kmax = int(mu + 12 * math.sqrt(mu) + 30)
    pmf = [math.exp(-mu)]
    for k in range(1, kmax + 1):
        pmf.append(pmf[-1] * mu / k)
    tail = 1.0
    s = 0.0
    for k in range(1, kmax + 1):
        tail -= pmf[k - 1]
        s += max(tail, 0.0) ** 2
    return s / mu


def section_bookkeeping():
    # complete graph on a g x g grid: the paper's own case
    for g in (3, 4, 6):
        n = g * g
        edges = list(itertools.combinations(range(n), 2))
        I, H, V, D, Dp = bookkeeping(edges, [v // g for v in range(n)], [v % g for v in range(n)])
        S = len(edges)
        assert I == 0 and H == V == g * g * (g - 1) // 2 and D == Dp == g * g * (g - 1) ** 2 // 2
        assert (H + V) * (g + 1) == 2 * S                      # side edges are a 2/(g+1) fraction
        before, after = one_level(H, V, D, Dp)
        assert abs(after - (H + 11 * D / 12)) < 1e-9 and after <= (11 / 12 + 1 / g) * S
        if g == 3:
            assert abs(one_level_bruteforce(H, V, D, Dp, 4) - after) < 1e-9
    # an unbalanced grid: K6 on 2 rows x 3 columns, the imbalance |H-V|/2 eats the gain
    edges = list(itertools.combinations(range(6), 2))
    I, H, V, D, Dp = bookkeeping(edges, [v // 3 for v in range(6)], [v % 3 for v in range(6)])
    assert (H, V, D, Dp) == (6, 3, 6, 6)
    assert one_level(H, V, D, Dp) == (9, 9) and one_level_bruteforce(H, V, D, Dp, 4) == 9
    # sparse random placements: formula = enumeration
    rs = random.Random(4)
    tested = 0
    while tested < 6:
        G = nx.random_regular_graph(3, 16, seed=rs.randrange(10 ** 6))
        cell = {v: rs.randrange(9) for v in G}
        q = bookkeeping(list(G.edges()), {v: cell[v] // 3 for v in G}, {v: cell[v] % 3 for v in G})
        if 2 <= q[4] // 2 <= 6:
            assert abs(one_level_bruteforce(*q[1:], 6) - one_level(*q[1:])[1]) < 1e-9
            tested += 1

    # the k x k lattice, one node per cell
    out = []
    for k in (4, 8, 16):
        G = nx.grid_2d_graph(k, k)
        nodes = list(G.nodes())
        edges = list(G.edges())
        S = len(edges)
        nat = bookkeeping(edges, {v: v[0] for v in nodes}, {v: v[1] for v in nodes})
        assert nat == (0, k * (k - 1), k * (k - 1), 0, 0)       # no diagonals: nothing to rewrite
        rot = bookkeeping(edges, {v: v[0] + v[1] for v in nodes}, {v: v[0] - v[1] for v in nodes})
        assert rot == (0, 0, 0, S, 0)                           # all diagonals, none paired
        rng = random.Random(k)
        for trial in range(5):
            perm = nodes[:]
            rng.shuffle(perm)
            pos = {v: divmod(i, k) for i, v in enumerate(perm)}
            rnd = bookkeeping(edges, {v: pos[v][0] for v in nodes}, {v: pos[v][1] for v in nodes})
            b, a = one_level(*rnd[1:])
            assert a >= 11 * b / 12 - 1e-9 and b >= k ** 1.5      # isoperimetry: >= k^(3/2) wires
        out.append((k, rnd[4] / max(rnd[3], 1)))
    # a twisted placement (k odd) pairs all but 2(k-1) edges, but then every wire joins merged parts
    for k in (5, 9, 17, 33):
        G = nx.grid_2d_graph(k, k)
        edges = list(G.edges())
        S = len(edges)
        tw = bookkeeping(edges, {v: (v[0] + v[1]) % k for v in G}, {v: (v[0] - v[1]) % k for v in G})
        assert tw[:4] == (0, 0, 0, S) and tw[4] == S - 2 * (k - 1)
        b, a = one_level(*tw[1:])
        assert b == S and abs(a - S * (1 - (1 - 1 / k) / 12)) < 1e-9
    # a sparse 3-regular graph: fine placement (one node per cell) against coarse placements
    n, d = 4096, 3
    G = nx.random_regular_graph(d, n, seed=7)
    edges = list(G.edges())
    S = len(edges)
    rng = random.Random(11)
    perm = list(range(n))
    rng.shuffle(perm)
    rows = []
    for g in (64, 16, 8, 4):
        cell = {v: (i % (g * g)) for i, v in enumerate(perm)}
        I, H, V, D, Dp = bookkeeping(edges, {v: cell[v] // g for v in G}, {v: cell[v] % g for v in G})
        mu = 2 * D / (g * g * (g - 1) ** 2)                    # edges per diagonal pair of cells
        before, after = one_level(H, V, D, Dp)
        rows.append((g, mu, Dp / D, poisson_pair_fraction(mu), (before - after) / (D / 12), before / S))
    assert rows[0][2] < 0.01 and rows[0][4] < 0.01              # one node per cell: almost nothing paired
    assert rows[-1][2] > 0.9 and rows[-1][4] > 0.8              # 256 nodes per cell: most of D/12 is back
    assert all(r[5] > 0.6 for r in rows)                        # but > 60% of all wires join merged parts
    for g, mu, frac, pf, ratio, bf in rows:
        assert abs(frac - pf) < 0.05 + 2 / math.sqrt(S)
    assert abs(poisson_pair_fraction(1e-3) - 1e-3) < 1e-5       # ~ mu for small mu
    assert abs(poisson_pair_fraction(400.0) - (1 - 1 / math.sqrt(math.pi * 400))) < 2e-3
    say("B  bookkeeping: formula = enumeration; K_{g^2} gives H + 11D/12; lattice: natural placement has no "
        "diagonal, rotated has no pair, random placement pairs %s of diagonals, twisted (k odd) pairs all but 2(k-1) "
        "edges and keeps all 2k(k-1) wires between merged parts"
        % ", ".join("%.3f (k=%d)" % (f, k) for k, f in out))
    say("B  3-regular, n=4096: (g, edges per cell pair, paired fraction, Poisson, gain/(D/12), wires between "
        "parts/all) = " + "; ".join("(%d, %.3g, %.3f, %.3f, %.3f, %.2f)" % r for r in rows))


# --------------------------------------------------------------------------- C. width machinery
def masks_of(n):
    return np.arange(1 << n, dtype=np.int64)


def cut_table(n, edges):
    A = masks_of(n)
    f = np.zeros(1 << n, dtype=np.int64)
    for u, v in edges:
        f += W1 * (((A >> u) ^ (A >> v)) & 1)
    return f


def pair_tables(n, e1, e2):
    """Wires e1 = (p, q), e2 = (r, s). Indicator arrays over all node sets A:
    single (one wire cut), o1 = {p,r}|{q,s}, o2 = {p,s}|{q,r}, diag = {p,q}|{r,s}."""
    A = masks_of(n)
    bp, bq, br, bs = [(A >> x) & 1 for x in (e1[0], e1[1], e2[0], e2[1])]
    c1, c2 = bp ^ bq, br ^ bs
    both = c1 & c2
    return c1 ^ c2, both & (1 - (bp ^ br)), both & (bp ^ br), (1 - c1) & (1 - c2) & (bp ^ br)


def term_cuts(n, edges, pairing, pieces):
    """Cut functions of the terms. pairing: list of (i, j) edge indices; pieces: (T, |P|, 2)."""
    paired = {i for p in pairing for i in p}
    base = cut_table(n, [e for k, e in enumerate(edges) if k not in paired])
    pieces = np.asarray(pieces)
    f = np.tile(base.astype(pieces.dtype if pieces.size else np.int64), (pieces.shape[0], 1))
    for k, (i, j) in enumerate(pairing):
        single, o1, o2, diag = pair_tables(n, edges[i], edges[j])
        f += W1 * single + DIAG * diag
        f += pieces[:, k, 0][:, None] * o1[None, :] + pieces[:, k, 1][:, None] * o2[None, :]
    return f


def carving_width(f, n):
    """min over trees (leaves = nodes, inner nodes of degree 3) of the largest cut f(A) over the
    tree's edges. Subset DP rooted at leaf n-1; vectorised over the leading axes of f."""
    f = np.asarray(f)
    m = n - 1
    g = np.zeros(f.shape[:-1] + (1 << m,), dtype=f.dtype)
    for X in range(1, 1 << m):
        if X & (X - 1) == 0:
            g[..., X] = f[..., X]
            continue
        best = None
        sub = (X - 1) & X
        while sub > 0:
            other = X ^ sub
            if sub > other:
                cand = np.maximum(g[..., sub], g[..., other])
                best = cand if best is None else np.minimum(best, cand)
            sub = (sub - 1) & X
        g[..., X] = np.maximum(f[..., X], best)
    return g[..., (1 << m) - 1]


def carving_width_by_trees(f, n):
    """The same by listing all trees (rooted at leaf n-1), for testing the DP."""
    def trees(leaves):
        if len(leaves) == 1:
            yield [1 << leaves[0]]
            return
        first, rest = leaves[0], leaves[1:]
        for r in range(len(rest)):
            for part in itertools.combinations(rest, r):
                left = [first] + list(part)
                right = [x for x in rest if x not in part]
                for a in trees(left):
                    for b in trees(right):
                        yield a + b + [sum(1 << x for x in leaves)]
    return min(max(int(f[X]) for X in t) for t in trees(list(range(n - 1))))


def all_terms(npairs, options):
    if npairs == 0:
        return np.zeros((1, 0, 2), dtype=np.asarray(options).dtype)
    return np.array(list(itertools.product(options, repeat=npairs))).reshape(-1, npairs, 2)


def tdw1_bounds(n, edges, pairing, grid=LEMMA2_GRID, cells=LEMMA2_CELLS):
    """Lower and upper bound on  max over terms of (carving width of the term)  for one pairing.
    Lower: the three listed pieces per pair. Upper: per pair the half-range it lies in, with
    costs replaced by their maxima over the half-range (a tree chosen per half-range)."""
    lo = carving_width(term_cuts(n, edges, pairing, all_terms(len(pairing), grid)), n).max()
    hi = carving_width(term_cuts(n, edges, pairing, all_terms(len(pairing), cells)), n).max()
    return lo, hi


def pairings(edges):
    """All sets of pairwise edge-disjoint pairs of vertex-disjoint edges."""
    m = len(edges)
    ok = [[len(set(edges[i]) | set(edges[j])) == 4 for j in range(m)] for i in range(m)]

    def rec(i, used, acc):
        while i < m and (used >> i) & 1:
            i += 1
        if i == m:
            yield list(acc)
            return
        yield from rec(i + 1, used | (1 << i), acc)
        for j in range(i + 1, m):
            if not (used >> j) & 1 and ok[i][j]:
                acc.append((i, j))
                yield from rec(i + 1, used | (1 << i) | (1 << j), acc)
                acc.pop()
    yield from rec(0, 0, [])


def named_graph(name):
    G = {"K4": nx.complete_graph(4), "K5": nx.complete_graph(5), "C5": nx.cycle_graph(5),
         "K33": nx.complete_bipartite_graph(3, 3), "prism": nx.circular_ladder_graph(3),
         "cube": nx.hypercube_graph(3), "K9": nx.complete_graph(9),
         "wagner": nx.circulant_graph(8, [1, 4]),
         "octahedron": nx.complete_multipartite_graph(2, 2, 2)}[name]
    G = nx.convert_node_labels_to_integers(G)
    return G.number_of_nodes(), [tuple(e) for e in G.edges()]


def tdw1(name, grid, cells):
    """min over all pairings; returns (cw, value); asserts that lower and upper bounds meet."""
    n, edges = named_graph(name)
    cw = int(carving_width(cut_table(n, edges), n))
    min_lo = min_hi = None
    for P in pairings(edges):
        lo, hi = tdw1_bounds(n, edges, P, grid, cells)
        assert hi >= lo - 1e-9
        min_lo = lo if min_lo is None else min(min_lo, lo)
        min_hi = hi if min_hi is None else min(min_hi, hi)
    assert abs(min_lo - min_hi) < 1e-9
    return cw, float(min_hi)


def section_width():
    rng = np.random.default_rng(1)
    for n in (4, 5, 6):
        for _ in range(4):
            f = rng.integers(1, 50, size=1 << n)
            f = np.minimum(f, f[::-1])           # symmetric under complement, as cut functions are
            assert int(carving_width(f, n)) == carving_width_by_trees(f, n)
    res = {}
    for name in ("K4", "C5", "K5", "K33", "prism"):
        res[name] = (tdw1(name, LEMMA2_GRID, LEMMA2_CELLS), tdw1(name, CIRCLE_GRID, CIRCLE_CELLS))
    assert res["K4"][0] == (48, 46) and abs(res["K4"][1][1] - (24 + SQ)) < 1e-9
    assert res["C5"][0] == (24, 24) and res["K33"][0] == (48, 48)
    assert res["K5"][0] == (72, 70) and res["prism"][0] == (48, 46)
    assert abs(res["K5"][1][1] - (48 + SQ)) < 1e-9 and abs(res["prism"][1][1] - (24 + SQ)) < 1e-9
    assert abs(res["C5"][1][1] - 24) < 1e-9 and abs(res["K33"][1][1] - 48) < 1e-9
    say("C  tdw / cw in wires (Lemma-2 pieces | circle pieces): "
        + "; ".join("%s %g/%g | %.4g/%g" % (k, v[0][1] / 12, v[0][0] / 12, v[1][1] / 12, v[1][0] / 12)
                    for k, v in res.items()))

    # K9 with the paper's own pairing (3 x 3 grid, 9 rectangles)
    n, edges = named_graph("K9")
    eidx = {e: k for k, e in enumerate(edges)}
    P = []
    for a, a2 in itertools.combinations(range(3), 2):
        for j, j2 in itertools.combinations(range(3), 2):
            P.append((eidx[(3 * a + j, 3 * a2 + j2)], eidx[(3 * a + j2, 3 * a2 + j)]))
    cw9 = int(carving_width(cut_table(n, edges), n))
    lo, hi = tdw1_bounds(n, edges, P)
    bal = int(carving_width(term_cuts(n, edges, P, all_terms(9, [(BAL, BAL)])), n)[0])
    assert cw9 == 18 * 12 and bal == 17 * 12 and lo == 208 and hi == 212
    say("C  K9 with the paper's grid pairing (cw = 18 wires): the all-balanced term needs 17; "
        "the worst term needs between 17 1/3 and 17 2/3")

    # sandwich and deletion-monotonicity on random small networks
    rs = random.Random(5)
    checked = 0
    for trial in range(40):
        n = rs.choice((5, 6))
        G = nx.gnp_random_graph(n, 0.7, seed=rs.randrange(10 ** 6))
        edges = [tuple(e) for e in G.edges()]
        if len(edges) < 5:
            continue
        P = rs.choice(list(pairings(edges)))
        cw = int(carving_width(cut_table(n, edges), n))
        lo, hi = tdw1_bounds(n, edges, P)
        assert 12 * lo >= 11 * cw                # the worst term of any pairing needs >= (11/12) cw
        fb = term_cuts(n, edges, P, all_terms(len(P), [(BAL, BAL)]))[0]
        assert (12 * fb >= 11 * cut_table(n, edges)).all()       # the balanced term dominates (11/12) f
        fc = term_cuts(n, edges, P, all_terms(len(P), [(SQ, SQ)]))[0]
        assert (fc >= cut_table(n, edges) / math.sqrt(2) - 1e-9).all()
        k = rs.randrange(len(edges))
        edges2 = edges[:k] + edges[k + 1:]
        P2 = [(i - (i > k), j - (j > k)) for i, j in P if k not in (i, j)]
        lo2, hi2 = tdw1_bounds(n, edges2, P2)
        assert hi2 <= hi and lo2 <= lo
        checked += 1
    assert checked >= 30
    say("C  %d random networks: every pairing's worst term needs >= (11/12) cw; balanced terms dominate; "
        "deleting an edge does not increase the bounds" % checked)


# --------------------------------------------------------------------------- D. rewiring
def section_rewiring():
    """Model P costs of a pair (wires p-q, r-s) against the cut functions of the three perfect
    matchings of its corners, on all 16 subsets of the corners."""
    p, q, r, s = 0, 1, 2, 3

    def cut(match, A):
        return sum(((A >> a) & 1) ^ ((A >> b) & 1) for a, b in match)

    def pair_cost(A, o1, o2):
        _, O1, O2, DG = [int(x[A]) for x in pair_tables(4, (p, q), (r, s))]
        single = cut([(p, q), (r, s)], A) == 1
        return W1 * single + o1 * O1 + o2 * O2 + DIAG * DG

    for A in range(16):
        # the two wires themselves: o1 = o2 = 2 wires, nothing on the diagonal split
        _, O1, O2, DG = [int(x[A]) for x in pair_tables(4, (p, q), (r, s))]
        assert pair_cost(A, 24, 24) - DIAG * DG == 12 * cut([(p, q), (r, s)], A)
        assert pair_cost(A, 24, 0) == 12 * cut([(p, s), (q, r)], A)     # o2 free: rewired to ps, qr
        assert pair_cost(A, 0, 24) == 12 * cut([(p, r), (q, s)], A)     # o1 free: rewired to pr, qs
    # laminarity: the corner sets of o1 and o2 cross, so one carving tree never uses both
    o1, o2 = {p, r}, {p, s}
    assert o1 & o2 and not (o1 <= o2 or o2 <= o1) and (o1 | o2) != {p, q, r, s}
    say("D  an extreme piece of Appendix B costs exactly the cut function of a rewired pair; "
        "o1 and o2 cross, so a tree uses a pair in at most one orientation")


# --------------------------------------------------------------------------- E. cube
def cube_adversary(anti_disc, mixed_disc):
    n, edges = named_graph("cube")
    H = nx.hypercube_graph(3)
    lab = {v: v[0] * 4 + v[1] * 2 + v[2] for v in H}
    edges = [(lab[a], lab[b]) for a, b in H.edges()]
    dirs = [int(math.log2(u ^ v)) for u, v in edges]
    worst = None
    for A in range(1, 255):
        if not 3 <= bin(A).count("1") <= 5:      # every tree on 8 leaves has such a cut
            continue
        plus, minus = [0, 0, 0], [0, 0, 0]
        for (u, v), d in zip(edges, dirs):
            lo, hi = min(u, v), max(u, v)
            plus[d] += (A >> lo) & 1 and not (A >> hi) & 1
            minus[d] += (A >> hi) & 1 and not (A >> lo) & 1
        raw = sum(plus) + sum(minus)
        best = 0
        for a in itertools.product(*[range(min(plus[d], minus[d]) + 1) for d in range(3)]):
            rem = [plus[d] + minus[d] - 2 * a[d] for d in range(3)]
            b = min(sum(rem) // 2, sum(rem) - max(rem))     # pairs of edges of different directions
            best = max(best, anti_disc * sum(a) + mixed_disc * b)
        cost = 12 * raw - best
        worst = cost if worst is None else min(worst, cost)
    return worst


def section_cube():
    n, edges = named_graph("cube")
    assert int(carving_width(cut_table(n, edges), n)) == 48
    assert cube_adversary(4, 2) == 48            # Lemma-2 pieces: no gain, any pairing, any diag cost
    assert abs(cube_adversary(24, 24 - SQ)) < 1e-9   # the same rule is useless for circle pieces
    allP = list(pairings(edges))
    assert len(allP) == 21696
    rs = random.Random(8)
    for P in rs.sample(allP, 60):
        lo, _ = tdw1_bounds(n, edges, P)
        assert lo >= 48
        lo = carving_width(term_cuts(n, edges, P, all_terms(len(P), CIRCLE_GRID)), n).max()
        assert lo >= 48 - 1e-9
    say("E  cube: Lemma-2 pieces, every cut with 3..5 nodes on a side costs >= 4 wires in the adversary's "
        "term for every pairing (cw = 4); circle pieces: 60 sampled pairings, no gain (all: --full cube)")


# --------------------------------------------------------------------------- F. lattice
def lattice_min_cost(k, params, chunk=1 << 21):
    """For each (d1, d2) in params: min over node sets A with n/3 <= |A| <= 2n/3 of
    h + v - D(A), D the largest discount any pairing gets in the adversary's term (d1 per edge of
    an antiparallel pair of two horizontal or two vertical edges, d2 per edge of a pair of one
    horizontal and one vertical edge). Checks nL - nR = l - r and nT - nB = tau - beta on every A
    and the closed form of h + v - D. Also returns min of (edge boundary) - min(2 sqrt|A|, k)."""
    n = k * k
    hl = [(i * k + j, i * k + j + 1) for i in range(k) for j in range(k - 1)]
    vt = [(i * k + j, (i + 1) * k + j) for i in range(k - 1) for j in range(k)]
    best = [math.inf] * len(params)
    iso = math.inf
    for start in range(0, 1 << (n - 1), chunk):               # complement symmetry
        A = np.arange(start, min(start + chunk, 1 << (n - 1)), dtype=np.int64)
        col = [((A >> c) & 1).astype(np.int8) for c in range(n)]
        size = np.zeros(A.shape, dtype=np.int16)
        for c in range(n):
            size += col[c]
        cnt = [np.zeros(A.shape, dtype=np.int16) for _ in range(8)]
        nL, nR, nT, nB, l, r, tau, beta = cnt
        for a, b in hl:
            nL += col[a] & (1 - col[b])
            nR += (1 - col[a]) & col[b]
        for a, b in vt:
            nT += col[a] & (1 - col[b])
            nB += (1 - col[a]) & col[b]
        for i in range(k):
            l += col[i * k]
            r += col[i * k + k - 1]
            tau += col[i]
            beta += col[(k - 1) * k + i]
        assert (nL - nR == l - r).all() and (nT - nB == tau - beta).all()
        h, v = nL + nR, nT + nB
        small = np.minimum(size, n - size).astype(float)
        nz = small > 0
        iso = min(iso, float(((h + v)[nz] - np.minimum(2 * np.sqrt(small[nz]), k)).min()))
        ok = (3 * size >= n) & (3 * size <= 2 * n)
        if ok.any():
            h, v, nL, nR, nT, nB, l, r, tau, beta = [x[ok] for x in (h, v, nL, nR, nT, nB, l, r, tau, beta)]
            aH, aV = 2 * np.minimum(nL, nR), 2 * np.minimum(nT, nB)
            mixed = np.minimum(h - aH, v - aV)
            mx = np.maximum(abs(l - r), abs(tau - beta))
            mn = np.minimum(abs(l - r), abs(tau - beta))
            for idx, (d1, d2) in enumerate(params):
                cost = (h + v) - d1 * (aH + aV) - 2 * d2 * mixed
                if 2 * d2 <= d1:
                    assert np.allclose(cost, (1 - d1) * (h + v) + d1 * mx + (d1 - 2 * d2) * mn)
                best[idx] = min(best[idx], float(cost.min()))
    return best, iso


def carving_at_most(f, n, W):
    """Is there a carving tree with every cut <= W? (bitset DP, for one cut function)"""
    m = n - 1
    fl = f.tolist()
    feas = bytearray(1 << m)
    for X in range(1, 1 << m):
        if fl[X] > W:
            continue
        if X & (X - 1) == 0:
            feas[X] = 1
            continue
        rest = X ^ (X & -X)
        sub = rest
        while sub:
            if feas[sub] and feas[X ^ sub]:
                feas[X] = 1
                break
            sub = (sub - 1) & rest
    return bool(feas[(1 << m) - 1])


def section_lattice(side_rank, bal_rank):
    cws = {}
    for k in (2, 3, 4):
        G = nx.convert_node_labels_to_integers(nx.grid_2d_graph(k, k))
        f = cut_table(k * k, list(G.edges())) // 12
        w = 1
        while not carving_at_most(f, k * k, w):
            w += 1
        cws[k] = w
    assert cws == {2: 2, 3: 4, 4: 4}
    params = [(1 / 6, 1 / 12),                         # Lemma-2 count
              (1 / 5, 1 / 10),                         # the end of the range covered by the proof
              (1 - side_rank, 1 - bal_rank),           # the same pieces, bits counted by rank
              (1.0, 1 - 1 / math.sqrt(2))]             # circle pieces
    for k in (2, 3, 4, 5):
        best, iso = lattice_min_cost(k, params)
        assert abs(best[0] - k) < 1e-9 and abs(best[1] - k) < 1e-9, (k, best)   # Theorem 4
        assert abs(best[2] - k) < 1e-9                 # rank count: not covered by the proof
        assert best[3] < 1e-9                          # the rule gives nothing for circle pieces
        assert iso >= -1e-9                            # edge-isoperimetric inequality
    # numbers used in the proof of Theorem L (README, section 3.3), case beta2
    assert 9 / math.sqrt(3) >= 5 and 9 * math.sqrt(1 / 3 - 0.1) + 0.7 >= 5 and 2 / math.sqrt(3) + 0.1 >= 1.25
    # the relaxation: (u + x)w >= 2C, (w + y)u >= 2C, 0 <= x <= u, 0 <= y <= w  =>  4(u+w) + max(x,y) >= 9 sqrt(C)
    rr = np.random.default_rng(3)
    u, w = rr.uniform(0, 2, 200000), rr.uniform(0, 2, 200000)
    x, y = u * rr.uniform(0, 1, 200000), w * rr.uniform(0, 1, 200000)
    C = np.minimum((u + x) * w, (w + y) * u) / 2
    assert (4 * (u + w) + np.maximum(x, y) >= 9 * np.sqrt(C) - 1e-9).all()
    t_ = 1 / math.sqrt(3)                                 # equality at u = w = x = y = 1/sqrt(3), C = 1/3
    assert abs(4 * (2 * t_) + t_ - 9 * math.sqrt(1 / 3)) < 1e-12
    # row-major order: prefix cuts have at most k + 1 edges, so cw <= k + 1 (k >= 3)
    for k in (3, 5, 8, 12):
        G = nx.grid_2d_graph(k, k)
        order = sorted(G.nodes())
        pos = {v: i for i, v in enumerate(order)}
        cuts = [sum(1 for a, b in G.edges() if (pos[a] < m) != (pos[b] < m)) for m in range(1, k * k)]
        assert max(cuts) == k + 1
    say("F  lattice: cw = 2, 4, 4 for k = 2, 3, 4 and k <= cw <= k+1; in the adversary's term every balanced "
        "cut costs >= k for every pairing, k = 2..5 (Lemma-2, d1 = 1/5, rank count); nothing for circle pieces")


# --------------------------------------------------------------------------- G. recursion
def section_recursion():
    rho = 11 / 12
    need = lambda phi, r: math.ceil(math.log(1 / phi) / math.log(1 / r))
    assert need(4 / 9, rho) == 10 and need(0.1, rho) == 27 and need(0.1, 1 / math.sqrt(2)) == 7
    # a sample sparse graph: a spectral order bounds its carving width (cw <= max(cutwidth, degree))
    n = 600
    G = nx.random_regular_graph(3, n, seed=2)
    Lap = np.zeros((n, n))
    for u, v in G.edges():
        Lap[u, u] += 1
        Lap[v, v] += 1
        Lap[u, v] -= 1
        Lap[v, u] -= 1
    w, vecs = np.linalg.eigh(Lap)
    pos = np.empty(n, dtype=int)
    pos[np.argsort(vecs[:, 1])] = np.arange(n)
    diff = np.zeros(n + 1, dtype=int)
    for u, v in G.edges():
        a, b = sorted((pos[u], pos[v]))
        diff[a] += 1
        diff[b] -= 1
    phi = int(np.cumsum(diff).max()) / G.number_of_edges()
    assert 0.05 < phi < 0.45
    levels = need(phi, rho)
    assert levels >= 10
    log2K = [6.0]                                   # K_0 = 64, K_l = 9 K_{l-1}^16
    for _ in range(levels):
        log2K.append(math.log2(9) + 16 * log2K[-1])
    assert log2K[levels] > 2 ** 100

    # Lemma 1 on the k x k lattice (k >= 4), node settings = copies of the strings on its edges,
    # any clustering into g = 3K^8 clusters (K >= 2): additive term 2gP/K >= 6.9 k wires
    for K in range(2, 200):
        assert 6 * K ** 7 * 2 >= 6.9                     # some cluster has >= k nodes: P >= 2k lambda
        assert 4 * math.sqrt(3) * K ** 3 >= 6.9          # g <= n, all clusters < k nodes: P >= 2 sqrt(n/g) lambda
    for k in range(4, 10 ** 4):
        assert 12 * (k * k / 3) ** (7 / 8) >= 6.9 * k     # g > n: K^7 > (k^2/3)^(7/8), P >= 2 lambda
    # the algorithm as written on the k x k lattice. Per level the all-balanced chain keeps
    # >= (11/12)(1 - 1/(g+1))(1 - 1/K - tiny) >= 0.81 of the bits. At the top level either one group
    # has >= (k+1)/2 nodes (its table sums over >= 2^((k+1) lambda) settings) or
    #  (a) the padded K_l-clique has >= C(K_l, 2) lambda bits and (b) >= k^1.5 lambda bits.
    # Beating 2^((k+1) lambda) needs 0.81^l C(K_l,2) < k+1 and 0.81^l k^1.5 < k+1 at once.
    keep = rho * (1 - 7 / 64)
    assert keep >= 0.81
    c81 = math.log2(1 / 0.81)
    assert c81 <= 0.305
    for l in range(0, 200):                        # 16^l grows faster than both sides beyond
        assert log2K[min(l, levels)] >= 6 * 16 ** min(l, levels)           # K_l >= 2^(6 * 16^l)
        # (a) with C(K,2) >= K^2/4:  12*16^l - 2 - 0.305 l < log2(k+1), and the left side >= 10*16^l
        assert 12 * 16.0 ** l - 2 - c81 * l >= 10 * 16.0 ** l
        # (b) with log2 k >= log2(k+1) - 1:  log2(k+1) < 0.61 l + 3.  Both: 10*16^l < 0.61 l + 3, false
        assert 10 * 16.0 ** l >= 0.61 * l + 3
    for e in range(7, 400):                          # the same, numerically, for k = 2^(e/4) up to 2^100
        k = 2 ** (e / 4)
        for l in range(0, 60):
            lg = -l * c81
            a = lg + 2 * log2K[min(l, len(log2K) - 1)] - 2 < math.log2(k + 1)
            b = lg + 1.5 * math.log2(k) < math.log2(k + 1)
            assert not (a and b)
    say("G  levels before (11/12)^l falls below a cut fraction: 10 for 4/9, 27 for 0.1; 3-regular n=600: "
        "cut fraction <= %.3f -> >= %d levels, K with log2 K = 2^%.0f; lattice: Lemma 1's additive term "
        ">= 6.9 k wires; the algorithm as written: no level beats 2^((k+1) lambda), any k" % (phi, levels, math.log2(log2K[levels])))


# --------------------------------------------------------------------------- optional
def full_search(name):
    """Every pairing of the named graph, both families of pieces. Slow."""
    n, edges = named_graph(name)
    cw = int(carving_width(cut_table(n, edges), n))
    for label, grid, cells in (("Lemma-2", LEMMA2_GRID, LEMMA2_CELLS), ("circle", CIRCLE_GRID, CIRCLE_CELLS)):
        min_lo = min_hi = None
        count = 0
        for P in pairings(edges):
            count += 1
            lo = carving_width(term_cuts(n, edges, P, all_terms(len(P), grid)), n).max()
            min_lo = lo if min_lo is None else min(min_lo, lo)
            if min_hi is not None and lo >= min_hi - 1e-9:
                continue                           # cannot improve the best upper bound
            hi = carving_width(term_cuts(n, edges, P, all_terms(len(P), cells)), n).max()
            min_hi = hi if min_hi is None else min(min_hi, hi)
        assert abs(min_lo - min_hi) < 1e-9
        say("%s, %s pieces: %d pairings, cw = %g wires, tdw = %.6g wires" % (name, label, count, cw / 12, min_hi / 12))
        expect = {"cube": (48, 48), "wagner": (48, 48), "octahedron": (70, 48 + SQ)}[name]
        assert abs(min_hi - expect[0 if label == "Lemma-2" else 1]) < 1e-9
    print("ALL PASS")


def diag_ranks():
    """Ranks of A_0 and A_1 (t = 2, lambda = 6) across the split {x,v}|{y,u}."""
    X, R, C = octonion_blocks()
    out = []
    for terms in ([(R, R)], [(R, C), (C, R)]):
        T = sum(np.einsum('abcd,efgh->aebfcgdh', P1, P2).reshape(64, 64, 64, 64) for P1, P2 in terms)
        M = T.transpose(0, 3, 1, 2).reshape(4096, 4096).astype(float)
        out.append(int(np.linalg.matrix_rank(M)))
    assert out == [841, 785]
    say("A_0, A_1 at t = 2 across {x,v}|{y,u}: ranks %s, i.e. %.3f and %.3f of 2 lambda"
        % (out, math.log2(out[0]) / 12, math.log2(out[1]) / 12))
    print("ALL PASS")


def main():
    if "--full" in sys.argv:
        what = sys.argv[sys.argv.index("--full") + 1]
        diag_ranks() if what == "diag" else full_search(what)
        return
    bal_rank, side_rank = section_identity()
    section_bookkeeping()
    section_width()
    section_rewiring()
    section_cube()
    section_lattice(side_rank, bal_rank)
    section_recursion()
    print("ALL PASS")


if __name__ == "__main__":
    main()
