#!/usr/bin/env python3
"""Checks for README.md (expressivity bounds from all cuts at once).

Run from the workspace root:
    .venv/bin/python -B complexity/galactic-hints/followups/architecture-cuts/check.py

Exact integer arithmetic (python-flint ranks) unless a line says "float".
Sections follow the README: A single cuts, B trees, C weighted cuts and the
cut polyhedron, D the ring of four, E the sign-sector bound, F dimensions,
G the triangle, H the five-site instance.
"""
import itertools
import time
from fractions import Fraction
from math import comb

import numpy as np
import sympy as sp
from flint import fmpz_mat

T0 = time.time()
RNG = np.random.default_rng(20261203)


def note(msg):
    print(f"[{time.time() - T0:5.1f}s] {msg}")


def exact_rank(M):
    M = np.asarray(M)
    if M.size == 0:
        return 0
    return fmpz_mat(M.shape[0], M.shape[1], [int(v) for v in M.ravel()]).rank()


def rint(shape, lo=-2, hi=2):
    return RNG.integers(lo, hi + 1, size=shape).astype(np.int64)


# --------------------------------------------------------------------------
# A. Single-cut bound on general networks
# --------------------------------------------------------------------------

def contract(n_vertices, edges, bonds, phys, tensors):
    """Vertex v has legs [physical (if phys[v] > 0)] + incident edges in edge order."""
    args = []
    out = []
    for v in range(n_vertices):
        legs = []
        if phys[v] > 0:
            legs.append(30 + v)
            out.append(30 + v)
        legs += [e for e, (a, b) in enumerate(edges) if v in (a, b)]
        args += [tensors[v], legs]
    return np.einsum(*args, out)


def random_network(n_vertices, edges, bonds, phys):
    tensors = []
    for v in range(n_vertices):
        shape = ([phys[v]] if phys[v] > 0 else []) + [bonds[e] for e, (a, b) in enumerate(edges) if v in (a, b)]
        tensors.append(rint(shape))
    return contract(n_vertices, edges, bonds, phys, tensors)


def min_cut(n_vertices, edges, bonds, phys, S):
    """Least product of bond dimensions over vertex sets X that contain the
    physical vertices in S and none of the other physical vertices."""
    physical = [v for v in range(n_vertices) if phys[v] > 0]
    internal = [v for v in range(n_vertices) if phys[v] == 0]
    best = None
    for k in range(len(internal) + 1):
        for extra in itertools.combinations(internal, k):
            X = set(S) | set(extra)
            w = 1
            for e, (a, b) in enumerate(edges):
                if (a in X) != (b in X):
                    w *= bonds[e]
            best = w if best is None else min(best, w)
    return best, physical


def check_single_cut():
    nets = {
        "path of 4": (4, [(0, 1), (1, 2), (2, 3)], [2, 3, 2], [3, 2, 2, 3]),
        "binary tree, 4 leaves, 3 internal": (7, [(0, 4), (1, 4), (2, 5), (3, 5), (4, 6), (5, 6)],
                                              [2, 3, 2, 2, 3, 2], [3, 3, 3, 3, 0, 0, 0]),
        "ring of 4, bonds 2,3,2,2": (4, [(0, 1), (1, 2), (2, 3), (3, 0)], [2, 3, 2, 2], [4, 4, 4, 4]),
        "2x3 grid, middle column internal": (6, [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)],
                                             [2, 2, 2, 2, 3, 2, 3], [4, 0, 4, 4, 0, 4]),
    }
    for name, (n, edges, bonds, phys) in nets.items():
        T = random_network(n, edges, bonds, phys)
        physical = [v for v in range(n) if phys[v] > 0]
        m = len(physical)
        tight = total = 0
        for k in range(1, m // 2 + 1):
            for S in itertools.combinations(range(m), k):
                rest = [i for i in range(m) if i not in S]
                rows = int(np.prod([T.shape[i] for i in S]))
                rk = exact_rank(T.transpose(list(S) + rest).reshape(rows, -1))
                cut, _ = min_cut(n, edges, bonds, phys, [physical[i] for i in S])
                bound = min(cut, rows, T.size // rows)
                assert rk <= bound, (name, S, rk, bound)
                total += 1
                tight += rk == bound
        note(f"A  {name}: rank <= min cut on all {total} bipartitions; equality on {tight}")
    # Cui, Freedman, Sattath, Stong, Minton, Example 3.15: min cut 8, generic rank 7.
    ranks = set()
    for _ in range(5):
        T1, T2, T3 = rint((2, 2, 2)), rint((2, 2, 3)), rint((2, 2, 3))
        M = np.einsum("apq,bpo,qcu->abcou", T1, T2, T3).reshape(8, 9)
        ranks.add(exact_rank(M))
    assert max(ranks) == 7, ranks
    note("A  Cui et al. Example 3.15 (inputs 2,2,2; outputs 3,3; inner bonds 2,2): min cut 8, rank 7 at 5 random points")


# --------------------------------------------------------------------------
# B. Trees: the edge cuts are sufficient (float)
# --------------------------------------------------------------------------

def ring_tensor(mats):
    cur = mats[0]
    for s in range(1, len(mats)):
        cur = np.einsum("...ab,jbc->...jac", cur, mats[s])
    return np.einsum("...aa->...", cur)


def check_tree_exact():
    dims = (2, 3, 2, 3, 2)
    T = ring_tensor([rint((d, 2, 2)) for d in dims]).astype(float)   # a ring state, not given as a train
    ranks = []
    for k in range(1, 5):
        ranks.append(np.linalg.matrix_rank(T.reshape(int(np.prod(dims[:k])), -1), tol=1e-8))
    cores = []
    rest = T.reshape(1, -1)
    r_prev = 1
    for k in range(4):
        M = rest.reshape(r_prev * dims[k], -1)
        U, s, Vh = np.linalg.svd(M, full_matrices=False)
        r = ranks[k]
        cores.append(U[:, :r].reshape(r_prev, dims[k], r))
        rest = s[:r, None] * Vh[:r]
        r_prev = r
    cores.append(rest.reshape(r_prev, dims[4], 1))
    rec = cores[0]
    for c in cores[1:]:
        rec = np.tensordot(rec, c, axes=([-1], [0]))
    err = np.abs(rec.reshape(dims) - T).max() / np.abs(T).max()
    assert err < 1e-10, err
    # every other cut bound of the path is then implied
    for k in range(1, 3):
        for S in itertools.combinations(range(5), k):
            rest_idx = [i for i in range(5) if i not in S]
            rows = int(np.prod([dims[i] for i in S]))
            rk = np.linalg.matrix_rank(T.transpose(list(S) + rest_idx).reshape(rows, -1), tol=1e-8)
            cut = 1
            for e in range(4):
                if (e in S) != (e + 1 in S):
                    cut *= ranks[e]
            assert rk <= cut
    note(f"B  path of 5 (float): a ring state rebuilt as a train with bonds = its 4 edge ranks {ranks}, "
         f"relative error {err:.1e}; all 15 cut bounds of that train hold")


# --------------------------------------------------------------------------
# C. The cut polyhedron of the ring of four
# --------------------------------------------------------------------------

def solve_exact(A, b):
    """Solve a square rational system; None if singular."""
    n = len(A)
    M = [[Fraction(x) for x in row] + [Fraction(bi)] for row, bi in zip(A, b)]
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None:
            return None
        M[c], M[piv] = M[piv], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                M[r] = [x - M[r][c] * y for x, y in zip(M[r], M[c])]
    return tuple(M[r][n] for r in range(n))


def polyhedron_vertices(cons):
    """cons: list of (a, beta) meaning a.x >= beta, in dimension 4."""
    verts = set()
    for sub in itertools.combinations(cons, 4):
        x = solve_exact([c[0] for c in sub], [c[1] for c in sub])
        if x is not None and all(sum(a * xi for a, xi in zip(c[0], x)) >= c[1] for c in cons):
            verts.add(x)
    return verts


def check_cut_polyhedron():
    # edges in order (12, 23, 34, 41); log-ranks in units of log d
    def cons_for(singles, r12, r14, r13):
        cons = [((1, 0, 0, 1), singles), ((1, 1, 0, 0), singles), ((0, 1, 1, 0), singles), ((0, 0, 1, 1), singles),
                ((0, 1, 0, 1), r12), ((1, 0, 1, 0), r14), ((1, 1, 1, 1), r13)]
        cons += [(tuple(int(i == j) for j in range(4)), 0) for i in range(4)]
        return cons
    rot = {(2, 1, 0, 1), (1, 2, 1, 0), (0, 1, 2, 1), (1, 0, 1, 2)}
    for name, r13 in (("the crossing", 0), ("a generic tensor", 2)):
        V = polyhedron_vertices(cons_for(1, 2, 2, r13))
        assert V == {tuple(Fraction(v) for v in p) for p in rot}, V
    centre = tuple(sum(p[i] for p in rot) / Fraction(4) for i in range(4))
    assert centre == (1, 1, 1, 1)
    # the four vertices are the four ways of deleting an edge (a path with bonds = its edge ranks)
    # explicit multiflow for the crossing at the centre: each diagonal pair split over both sides
    load = [Fraction(0)] * 4
    for path in ((0, 1), (3, 2)):          # 1 -> 3 via 2, via 4
        for e in path:
            load[e] += Fraction(1, 2)
    for path in ((1, 2), (0, 3)):          # 2 -> 4 via 3, via 1
        for e in path:
            load[e] += Fraction(1, 2)
    assert load == [1, 1, 1, 1]
    # GHZ on the ring: the cut polyhedron has the vertex (1/2,1/2,1/2,1/2), which no mixture of paths reaches
    V = polyhedron_vertices(cons_for(1, 1, 1, 1))
    half = tuple(Fraction(1, 2) for _ in range(4))
    assert half in V and min(sum(v) for v in V) == 2
    note("C  ring of four, log-widths in units of log d: for the crossing and for a generic tensor the cut "
         "polyhedron has exactly the 4 vertices (2,1,0,1) and rotations = the 4 deleted-edge paths; "
         "their mean is (1,1,1,1); for GHZ the vertex (1/2,1/2,1/2,1/2) has total 2 < 3 = total of every path point")


# --------------------------------------------------------------------------
# D, E, F. The ring of four: the form b_T(x,t) = minor of T(x, . , t, . )
# --------------------------------------------------------------------------

def ring4(A, B, C, D):
    return np.einsum("ipq,jqr,krs,lsp->ijkl", A, B, C, D)


def sym_matrix(d):
    """Rows: monomials x_i x_j (i<=j); columns: ordered pairs (i,j)."""
    pairs = [(i, j) for i in range(d) for j in range(i, d)]
    S = np.zeros((len(pairs), d * d), dtype=object)
    for a, (i, j) in enumerate(pairs):
        S[a, i * d + j] = 1
        S[a, j * d + i] = 1
    return S


def form_bilinear(T, U, minor=((0, 1), (0, 1))):
    """F(T,U): coefficient matrix of  T(x,j,t,l) U(x,j',t,l') - T(x,j,t,l') U(x,j',t,l)
    in the monomials x_i x_i' (rows) and t_k t_k' (columns).  form(T) = F(T,T)."""
    (j, jp), (l, lp) = minor
    d1, d3 = T.shape[0], T.shape[2]
    T = T.astype(object)
    U = U.astype(object)
    full = np.einsum("ik,ab->iakb", T[:, j, :, l], U[:, jp, :, lp]) - np.einsum("ik,ab->iakb", T[:, j, :, lp], U[:, jp, :, l])
    return sym_matrix(d1) @ full.reshape(d1 * d1, d3 * d3) @ sym_matrix(d3).T


def form(T, minor=((0, 1), (0, 1))):
    return form_bilinear(T, T, minor)


def int_det3(M):
    M = [[int(v) for v in row] for row in np.asarray(M)]
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def I6(T):
    return int_det3(form(T))


CROSS = np.einsum("ik,jl->ijkl", np.eye(2, dtype=np.int64), np.eye(2, dtype=np.int64))      # pairs 1-3 and 2-4
PAIR_12_34 = np.einsum("ij,kl->ijkl", np.eye(2, dtype=np.int64), np.eye(2, dtype=np.int64))
PAIR_14_23 = np.einsum("il,jk->ijkl", np.eye(2, dtype=np.int64), np.eye(2, dtype=np.int64))


def profile_exact(T):
    out = [exact_rank(np.moveaxis(T, ax, 0).reshape(2, 8)) for ax in range(4)]
    out.append(exact_rank(T.reshape(4, 4)))                           # 12|34
    out.append(exact_rank(T.transpose(0, 3, 1, 2).reshape(4, 4)))     # 14|23
    out.append(exact_rank(T.transpose(0, 2, 1, 3).reshape(4, 4)))     # 13|24
    return tuple(out)


def profiles_float(T):
    def rk(Ms):
        s = np.linalg.svd(Ms.astype(float), compute_uv=False)
        assert not ((s > 1e-9) & (s < 1e-4)).any()      # 0/1 matrices: no singular value in the gap
        return (s > 1e-6).sum(axis=-1)
    n = T.shape[0]
    out = [rk(np.moveaxis(T, 1 + ax, 1).reshape(n, 2, 8)) for ax in range(4)]
    out.append(rk(T.reshape(n, 4, 4)))
    out.append(rk(T.transpose(0, 1, 4, 2, 3).reshape(n, 4, 4)))
    out.append(rk(T.transpose(0, 1, 3, 2, 4).reshape(n, 4, 4)))
    return np.stack(out, axis=1)


# One ring-of-four witness (bond 2, entries -1,0,1; 'm' = -1) for each profile
# (R1,R2,R3,R4, R12|34, R14|23, R13|24); found by random search, verified exactly below.
WITNESS = {
    "1111111": ["0m100110", "000010mm", "mmmmm1mm", "00000m01"], "1122122": ["1000m0m1", "11010010", "m0mmm000", "00m0m01m"],
    "1212221": ["m01mm01m", "m10m000m", "1m1mm101", "0m0m1m1m"], "1221212": ["0m001100", "m0101mm1", "00mmmm00", "m1mm1m00"],
    "1222222": ["mm0mmm0m", "11m0mm0m", "m0010001", "m0mm1m0m"], "2112212": ["01000101", "00100110", "m000m000", "01101000"],
    "2121221": ["01m1m101", "10mm10mm", "0m0101m0", "1m00m1m0"], "2122222": ["1m100010", "0mm00110", "111000mm", "1mmmm11m"],
    "2211122": ["m001m011", "01mm1111", "01010101", "00m1111m"], "2212222": ["01m01000", "1mmmm001", "mm01110m", "1010m000"],
    "2221222": ["mm01111m", "0mm1001m", "1m1m100m", "00001m10"], "2222144": ["1m1110m1", "01000m0m", "01010m1m", "0100010m"],
    "2222222": ["1111m0m0", "111000m0", "m01m10mm", "mm0001m0"], "2222233": ["01m1000m", "m100m01m", "0m111000", "01mm0m01"],
    "2222244": ["mm01m100", "10101000", "m11m010m", "m1mm0mm0"], "2222323": ["m1m000m1", "011100m0", "0010mm00", "11m0101m"],
    "2222332": ["1100mmm0", "001m0m1m", "m1m1mm10", "10101mmm"], "2222333": ["0mm10m1m", "0mmm00m1", "1m0m1mmm", "m1101mmm"],
    "2222344": ["m1100m10", "1m111m00", "00mmm110", "mmm1mm1m"], "2222414": ["m00m0mmm", "011mmm1m", "m1m1mm10", "m101m0mm"],
    "2222424": ["1m0m1m10", "mmm110m1", "1mmmmmm1", "mm000m00"], "2222434": ["010mm1mm", "mmmmm00m", "m0mm000m", "110m101m"],
    "2222442": ["m0010001", "1010110m", "m1110mm1", "0mmm1m00"], "2222443": ["10001m1m", "0m001m01", "1m1m100m", "1m01m0m1"],
    "2222444": ["m0001m10", "01m0mmm1", "m0100mm0", "1m1mmm00"],
}


def lm_distance(target, seed, iters=150):
    """Float: Levenberg-Marquardt for min |ring(A,B,C,D) - target|^2 over complex 2x2 matrices."""
    r = np.random.default_rng(seed)
    shp = (2, 2, 2)

    def unpack(v):
        z = (v[:32] + 1j * v[32:]).reshape(4, *shp)
        return [z[0], z[1], z[2], z[3]]

    def resid(v):
        D = ring4(*unpack(v)) - target
        return np.concatenate([D.real.ravel(), D.imag.ravel()])

    def jac(v):
        mats = unpack(v)
        cols = np.zeros((32, 64))
        for part, off in ((1.0, 0), (1j, 32)):
            for s in range(4):
                for k in range(8):
                    E = np.zeros(8, dtype=complex)
                    E[k] = part
                    pert = list(mats)
                    pert[s] = E.reshape(shp)
                    Tp = ring4(*pert)
                    cols[:, off + 8 * s + k] = np.concatenate([Tp.real.ravel(), Tp.imag.ravel()])
        return cols

    v = r.normal(size=64) * 0.7
    f = resid(v)
    cost = f @ f
    lam = 1e-2
    for _ in range(iters):
        J = jac(v)
        g, H = J.T @ f, J.T @ J
        while lam < 1e12:
            step = np.linalg.solve(H + lam * np.eye(64), -g)
            f2 = resid(v + step)
            if f2 @ f2 < cost:
                v, f, cost, lam = v + step, f2, f2 @ f2, max(lam / 3, 1e-12)
                break
            lam *= 4
        else:
            break
    return cost


def check_ring_of_four():
    # D1. the sextic vanishes on ring states, not on the crossing
    for _ in range(300):
        T = ring4(rint((2, 2, 2), -3, 3), rint((2, 2, 2), -3, 3), rint((2, 2, 2), -3, 3), rint((2, 2, 2), -3, 3))
        F = form(T)
        assert int_det3(F) == 0 and exact_rank(F) <= 2
    assert [int(v) for v in form(CROSS).ravel()] == [1, 0, 0, 0, 2, 0, 0, 0, 1]
    assert I6(CROSS) == 2 and I6(PAIR_12_34) == 0 and I6(PAIR_14_23) == 0
    ghz = np.zeros((2, 2, 2, 2), dtype=np.int64)
    ghz[0, 0, 0, 0] = ghz[1, 1, 1, 1] = 1
    assert I6(ghz) == 0
    nonzero = sum(I6(rint((2, 2, 2, 2))) != 0 for _ in range(50))
    assert nonzero >= 45
    # I6 is the same polynomial when the roles of the two opposite pairs are exchanged (checked at random points)
    for _ in range(20):
        G = rint((2, 2, 2, 2), -3, 3)
        assert I6(G) == I6(G.transpose(1, 2, 3, 0))
    note(f"D1 I6 = det of the 3x3 form matrix: 0 on 300 random integer ring states (bond 2, qubits), "
         f"2 on the crossing, nonzero on {nonzero}/50 random tensors")

    # D2. the three flattening determinants are linearly dependent for every 4-qubit tensor
    syms = sp.symbols("t0:16")
    Ts = np.array(syms, dtype=object).reshape(2, 2, 2, 2)
    L = sp.Matrix(4, 4, list(Ts.reshape(16))).det(method="berkowitz")
    M = sp.Matrix(4, 4, list(Ts.transpose(0, 2, 1, 3).reshape(16))).det(method="berkowitz")
    N = sp.Matrix(4, 4, list(Ts.transpose(0, 3, 1, 2).reshape(16))).det(method="berkowitz")
    assert sp.expand(L - M + N) == 0
    note("D2 det(12|34) - det(13|24) + det(14|23) = 0 identically (sympy): exactly one full-rank pair cut is impossible")

    # D3. profiles: all 0/1 tensors against ring witnesses
    idx = np.arange(1 << 16, dtype=np.uint32)
    bits = ((idx[:, None] >> np.arange(16)) & 1).astype(np.int8).reshape(-1, 2, 2, 2, 2)
    general = set(map(tuple, profiles_float(bits).tolist())) - {(0,) * 7}
    ring = set()
    dec = {"m": -1, "0": 0, "1": 1}
    for key, sites in WITNESS.items():
        mats = [np.array([dec[c] for c in s], dtype=np.int64).reshape(2, 2, 2) for s in sites]
        p = profile_exact(ring4(*mats))
        assert "".join(map(str, p)) == key, (key, p)
        ring.add(p)
    assert profile_exact(CROSS) == (2, 2, 2, 2, 4, 4, 1)
    assert general - ring == {(2, 2, 2, 2, 4, 4, 1)} and ring <= general
    triples = {p[4:] for p in general}
    assert len(general) == 26 and len(triples) == 19
    assert all(sorted(t)[1] == sorted(t)[2] for t in triples)        # the two largest pair ranks coincide
    assert {p[4:] for p in ring} == triples - {(4, 4, 1)}
    note("D3 cut-rank profiles (4 singles, 3 pairs): 26 occur among the 65535 nonzero 0/1 tensors of 4 qubits "
         "(float SVD); the ring with bond 2 attains 25 (exact witnesses); missing: (2,2,2,2 | 4,4,1), the crossing. "
         "Pair triples: 19 general, 18 ring, missing (4,4,1); the single-cut bounds allow all 64")

    # D4. explicit exact representations of the crossing with other bonds
    e = np.eye(2, dtype=np.int64)
    A = np.zeros((2, 2, 4), dtype=np.int64)      # bonds (r12,r23,r34,r41) = (4,2,1,2)
    B = np.zeros((2, 4, 2), dtype=np.int64)
    C = np.zeros((2, 2, 1), dtype=np.int64)
    D = np.zeros((2, 1, 2), dtype=np.int64)
    for i in range(2):
        for b in range(2):
            A[i, b, 2 * i + b] = 1               # A_i[p,(a,b)] = [a=i][p=b]
            B[b, 2 * i + b, i] = 1               # B_j[(a,b),q] = [b=j][a=q]
        C[i, i, 0] = 1
        D[i, 0, i] = 1
    assert (ring4(A, B, C, D) == CROSS).all()
    A = np.zeros((2, 3, 3), dtype=np.int64)      # bonds (3,3,3,3): block (2,1,1,2) for i=0, block (1,2,2,1) for i=1
    B = np.zeros((2, 3, 3), dtype=np.int64)
    C = np.zeros((2, 3, 3), dtype=np.int64)
    D = np.zeros((2, 3, 3), dtype=np.int64)
    A[0, :2, :2] = e
    A[1, 2, 2] = 1
    C[0, 0, 0] = 1
    C[1, 1:, 1:] = e
    for j in range(2):
        B[j, j, 0] = 1                           # block 0: B_j = e_j (2x1)
        D[j, 0, j] = 1                           # block 0: D_l = e_l^T (1x2)
        B[j, 2, 1 + j] = 1                       # block 1: B_j = e_j^T (1x2)
        D[j, 1 + j, 2] = 1                       # block 1: D_l = e_l (2x1)
    assert (ring4(A, B, C, D) == CROSS).all()
    note("D4 the crossing is exactly a ring state with bonds (4,2,1,2) and with bonds (3,3,3,3)")

    # D5. how far the crossing is from bond 2 (float, local optimisation only)
    costs = [lm_distance(CROSS.astype(complex), seed) for seed in (0, 1, 2)]
    assert all(c > 0.9 for c in costs), costs
    near = CROSS.copy()
    near[1, 1, 1, 1] = 0
    assert I6(near) == 0 and int(((near - CROSS) ** 2).sum()) == 1
    note(f"D5 (float) least squared distance found from the crossing (squared norm 4) to bond-2 ring states: "
         f"{min(costs):.4f} over 3 starts; the crossing minus one basis term has I6 = 0 at squared distance 1")


def projected_square_ring6(T):
    """Ring of six qubits: antisymmetrise sites 2 and 5 of T (x) T, symmetrise the rest,
    flatten sites {3,4} against sites {6,1}."""
    eps = np.array([[0, 1], [-1, 0]], dtype=np.int64)
    L = np.einsum("abcdef,AxCDyF,bx,ey->aAcCdDfF", T, T, eps, eps)
    for ax in (0, 2, 4, 6):
        L = L + np.swapaxes(L, ax, ax + 1)
    return L.transpose(2, 3, 4, 5, 0, 1, 6, 7).reshape(16, 16)


def check_sign_sectors():
    # E1. parity lemma at one vertex with three bonds (dims 2,3,2) and a physical leg (dim 3)
    A = rint((2, 3, 2, 3)).astype(object)
    AA = np.einsum("abcp,ABCP->aAbBcCpP", A, A)

    def proj(X, axis, sign):
        return X + sign * np.swapaxes(X, axis, axis + 1)
    for signs in itertools.product((1, -1), repeat=4):
        X = AA
        for leg, s in enumerate(signs):
            X = proj(X, 2 * leg, s)
        zero = not np.any(X != 0)
        assert zero == (int(np.prod(signs)) == -1), signs
    note("E1 parity lemma: the component of A(x)A with sign pattern s on (3 bonds, physical leg) vanishes "
         "exactly when the product of signs is -1 (all 16 patterns, exact)")

    # E2. ring of four: rank of the form <= C(r23,2)C(r34,2) + C(r41,2)C(r12,2)
    cases = [((2, 2, 2, 2), (2, 2, 2, 2)), ((4, 2, 4, 2), (2, 2, 2, 2)), ((4, 3, 4, 3), (2, 2, 2, 2)),
             ((5, 2, 5, 2), (2, 3, 2, 3)), ((5, 2, 5, 2), (3, 2, 2, 3)), ((6, 2, 6, 2), (3, 3, 3, 3))]
    rows = []
    for d, (r12, r23, r34, r41) in cases:
        T = ring4(rint((d[0], r41, r12), -5, 5), rint((d[1], r12, r23), -5, 5),
                  rint((d[2], r23, r34), -5, 5), rint((d[3], r34, r41), -5, 5))
        bound = comb(r23, 2) * comb(r34, 2) + comb(r41, 2) * comb(r12, 2)
        rk = exact_rank(form(T))
        gen = exact_rank(form(rint(d)))
        naive = min(comb(d[0] + 1, 2), comb(d[2] + 1, 2), (r12 * r41) ** 2, (r23 * r34) ** 2)
        assert rk <= bound and gen > bound, (d, rk, bound, gen)
        rows.append(f"d={d} r={(r12, r23, r34, r41)}: {rk} <= {bound} (random tensor {gen}, single cut of the square {naive})")
    note("E2 sign-sector bound on the ring of four (rank of the 2x2-minor form):\n          " + "\n          ".join(rows))

    # E3. ring of six
    plain, squared = set(), set()
    for _ in range(5):
        T = ring_tensor([rint((2, 2, 2), -4, 4) for _ in range(6)])
        G = rint((2,) * 6)
        squared.add(exact_rank(projected_square_ring6(T)))
        assert exact_rank(projected_square_ring6(G)) == 9
        plain.add(exact_rank(T.transpose(2, 3, 0, 1, 4, 5).reshape(4, 16)))      # the plain cut {3,4}
    assert max(squared) == 2 and max(plain) == 4
    note("E3 ring of six qubits, bond 2, sites 2 and 5 antisymmetrised: rank across {3,4}|{6,1} is <= 2 "
         "(random tensor: 9), while the plain rank across {3,4}|rest reaches 4, its maximum")


def nullspace_int(M):
    M = np.asarray(M)
    X, nul = fmpz_mat(M.shape[0], M.shape[1], [int(v) for v in M.ravel()]).nullspace()
    return np.array([[int(X[i, j]) for j in range(nul)] for i in range(M.shape[1])], dtype=object).reshape(M.shape[1], nul)


def check_dimensions():
    # F. bond 2, qubits at sites 2 and 4: dim TNS from below (parametrisation) and above (equations rank(form) <= 2)
    expected = {(2, 2, 2, 2): 15, (2, 2, 3, 2): 20, (2, 2, 4, 2): 24, (3, 2, 3, 2): 24, (3, 2, 4, 2): 28, (4, 2, 4, 2): 32}
    out = []
    for d, dim in expected.items():
        N = int(np.prod(d))
        lower, upper = 0, N
        for _ in range(4):                   # any ring point gives valid bounds; keep the best of 4 integer points
            mats = [rint((d[s], 2, 2), -6, 6) for s in range(4)]
            T = ring4(*mats)
            cols = []
            for s in range(4):
                for idx in np.ndindex(d[s], 2, 2):
                    pert = list(mats)
                    E = np.zeros((d[s], 2, 2), dtype=np.int64)
                    E[idx] = 1
                    pert[s] = E
                    cols.append(ring4(*pert).ravel())
            lower = max(lower, exact_rank(np.array(cols)))
            F = form(T)
            if exact_rank(F) != 2:
                continue
            R = nullspace_int(F)                 # F R = 0
            Lk = nullspace_int(F.T).T            # Lk F = 0
            assert not np.any(F @ R != 0) and not np.any(Lk @ F != 0)
            rows = []
            for idx in np.ndindex(*d):
                E = np.zeros(d, dtype=np.int64)
                E[idx] = 1
                dF = form_bilinear(T, E) + form_bilinear(E, T)
                rows.append((Lk @ dF @ R).ravel())
            upper = min(upper, N - exact_rank(np.array(rows, dtype=object)))
            if lower == upper:
                break
        assert lower == upper == dim, (d, lower, upper)
        out.append(f"{d}: {lower} of {N}")
    note("F  dim TNS(ring of four, bond 2), lower (Jacobian of the parametrisation) = upper (tangent space of "
         "{rank form <= 2}), exact at integer points: " + "; ".join(out))


def check_triangle():
    res = []
    for d, expect in ((2, 8), (3, 25), (4, 37)):
        mats = [rint((d, 2, 2), -3, 3) for _ in range(3)]
        cols = []
        for s in range(3):
            for idx in np.ndindex(d, 2, 2):
                pert = list(mats)
                E = np.zeros((d, 2, 2), dtype=np.int64)
                E[idx] = 1
                pert[s] = E
                cols.append(ring_tensor(pert).ravel())
        rk = exact_rank(np.array(cols))
        assert rk == expect == min(3 * (d - 1) * 4 + 1, d ** 3), (d, rk)
        res.append(f"local dim {d}: {rk} of {d ** 3}")
    note("G  triangle, bond 2 (all three single-cut bounds are vacuous for local dim <= 4): Jacobian rank "
         + "; ".join(res) + " (= min{3(d-1)4+1, d^3}, the bound of Bernardi, De Lazzari, Gesmundo)")


def check_five_sites():
    # H. K_{2,3}: sites a1,a2 (0,1), b1,b2,b3 (2,3,4); unit log-bonds on the 6 edges; demands on the 4 non-edges
    edges = [(a, b) for a in (0, 1) for b in (2, 3, 4)]
    demands = [(0, 1), (2, 3), (2, 4), (3, 4)]
    ratios = []
    for k in range(1, 3):
        for X in itertools.combinations(range(5), k):
            cap = sum((u in X) != (v in X) for u, v in edges)
            dem = sum((u in X) != (v in X) for u, v in demands)
            if dem:
                ratios.append(Fraction(cap, dem))
    assert min(ratios) == 1                                  # every cut allows rate 1
    dist = {frozenset(p): 1 for p in edges}
    dist.update({frozenset(p): 2 for p in demands})
    assert Fraction(sum(dist[frozenset(e)] for e in edges), sum(dist[frozenset(p)] for p in demands)) == Fraction(3, 4)
    load = {frozenset(e): Fraction(0) for e in edges}
    f = Fraction(3, 4)
    for b in (2, 3, 4):                                      # a1-a2 through each b
        for a in (0, 1):
            load[frozenset((a, b))] += f / 3
    for (u, v) in demands[1:]:                               # b-b through each a
        for a in (0, 1):
            load[frozenset((a, u))] += f / 2
            load[frozenset((a, v))] += f / 2
    assert all(x == 1 for x in load.values())                # routing attains 3/4 with every edge full
    bvec = {0: -1, 1: -1, 2: 1, 3: 1, 4: 1}
    penta = sum(bvec[u] * bvec[v] * dist[frozenset((u, v))] for u, v in itertools.combinations(range(5), 2))
    assert penta == 2 > 0                                    # pentagonal inequality fails: not an l1 metric
    note("H  K_{2,3} with the 4 non-adjacent pairs as demands: every cut allows rate 1, routing gives exactly 3/4, "
         "and the certificate for 3/4 is the graph metric, which violates the pentagonal inequality (not l1)")


def main():
    check_single_cut()
    check_tree_exact()
    check_cut_polyhedron()
    check_ring_of_four()
    check_sign_sectors()
    check_dimensions()
    check_triangle()
    check_five_sites()
    note("done")
    print("ALL PASS")


if __name__ == "__main__":
    main()
