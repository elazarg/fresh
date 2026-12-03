"""Width-independent minimal test sets (suggested by Codex's review).

A set P of N = C(r+d, d) pairwise-disjoint tuples is a UNIVERSAL test set for degree <= d if the
evaluations at P form a Z_(2)-basis of the dual of Int_d(D_r); then for every width n, a degree-d
polynomial is null mod 2^n on n-bit inputs iff it is null mod 2^n at the points of P (reduced mod
2^n).  Criterion used here: P is universal iff the regular basis of Int_d(D_r) (from saturate.py),
reduced mod 2 and evaluated on P, is an invertible N x N matrix over F_2.

Candidate family tested: CONCATENATION points.  For exponents (i_1..i_r) with sum <= d, write the
binary strings of i_1, i_2, ... one above the other (i_1 in the lowest bits, i_2 shifted past the
top bit of i_1, ...).  For r = 1 this is {0..d}, the classical test set.
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import itertools, sys
from math import comb
import saturate as S

def regular_basis_values(m, d, pts_eval, Nbits):
    """saturate on all Nbits-bit points, carrying along value vectors on the extra points"""
    pts = S.points(m, Nbits) + list(pts_eval)
    npts0 = len(pts) - len(pts_eval)
    idx = S.multi_indices(m, d)
    cols = []; piv = {}
    for k, i in enumerate(idx):
        v = [1] * len(pts)
        for c in range(m):
            if i[c]:
                v = [x * comb(p[c], i[c]) for x, p in zip(v, pts)]
        while True:
            mask = sum(1 << t for t, x in enumerate(v[:npts0]) if x & 1)
            used = []; mm = mask
            while mm:
                low = mm & -mm
                if low in piv:
                    pm, pj = piv[low]; mm ^= pm; used.append(pj)
                else:
                    break
            for j in used:
                v = [x + y for x, y in zip(v, cols[j])]
            if mm:
                piv[mm & -mm] = (mm, k); break
            assert all(x % 2 == 0 for x in v), "extra point witnesses non-integrality: need more bits"
            v = [x // 2 for x in v]
        cols.append(v)
    return [[c[npts0 + t] & 1 for c in cols] for t in range(len(pts_eval))]

def rank2(rows):
    rows = [sum(b << i for i, b in enumerate(r)) for r in rows]
    rk = 0; basis = {}
    for x in rows:
        while x:
            low = x & -x
            if low in basis: x ^= basis[low]
            else: basis[low] = x; rk += 1; break
    return rk

def concat_points(m, d, order=None):
    pts = []
    for e in S.multi_indices(m, d):
        t = [0] * m; shift = 0
        for c in (order or range(m)):
            t[c] = e[c] << shift
            shift += e[c].bit_length()
        pts.append(tuple(t))
    return pts

def codex_quadratic(m):
    pts = [tuple([0] * m)]
    for i in range(m):
        for mult in (1, 2):
            t = [0] * m; t[i] = mult; pts.append(tuple(t))
    for i in range(m):
        for j in range(i + 1, m):
            t = [0] * m; t[i] = 1; t[j] = 2; pts.append(tuple(t))
    return pts

if __name__ == "__main__":
    for m in (2, 3):
        P = codex_quadratic(m)
        N = comb(m + 2, 2)
        print(f"r={m} d=2: Codex's quadratic rule, {len(P)} points, F2-rank {rank2(regular_basis_values(m, 2, P, 4))} of {N}")
    for m, dmax, Nb in ((1, 12, 5), (2, 12, 7), (3, 6, 5)):
        for d in range(1, dmax + 1):
            P = concat_points(m, d)
            N = comb(m + d, d)
            assert len(set(P)) == N
            rk = rank2(regular_basis_values(m, d, P, Nb))
            print(f"r={m} d={d}: concatenation points F2-rank {rk} of {N}  {'UNIVERSAL' if rk == N else 'not universal'}", flush=True)
