"""Width-independent minimal test sets for polynomial MBA identities, with a certificate.

For r pairwise-disjoint free variables and degree d put N = C(r+d, d).  universal_points(r, d)
returns N disjoint tuples P such that, for EVERY width n,

    a polynomial of degree <= d (odd-denominator coefficients allowed) vanishes mod 2^n on all
    n-bit disjoint inputs   <=>   it vanishes mod 2^n at the N points of P.

(Existence and optimality of N: Codex's review, via a minimal-valuation determinant.  This file
makes the points explicit and certifies them.)

How.  Saturate the lattice of polynomials on the sample set  Light(d, W) = { inputs whose active
positions J satisfy |J| <= d, sum(J) < W }.  The result is a triangular basis b_k = (C-monomial_k +
lower)/2^e_k of the polynomials of degree <= d that are 2-integral on the sample.  Let 2^D_k be
the true denominator of b_k in the binomial basis (D_k can exceed e_k, because b_k is built from
earlier, already divided, basis elements).  If
W >= max D_k + v_2(d!), then 2^w b_k has 2-integral coefficients for some w <= W and vanishes mod
2^w on all light inputs of width w, so by the light test-set theorem (NOTES.md, Thm B) b_k is
integer valued on ALL disjoint tuples: the basis is a basis of Int_d(D_r) exactly.  The pivot rows
of the saturation are then N sample points on which the basis is unitriangular mod 2, i.e. the
evaluations at those points are a Z_(2)-basis of the dual lattice.
"""
import itertools
from functools import lru_cache
from math import comb, factorial
from mbatool import light_sets

def v2(n):
    return (n & -n).bit_length() - 1

def multi_indices(r, d):
    out = []
    for tot in range(d + 1):
        idx = [i for i in itertools.product(range(tot + 1), repeat=r) if sum(i) == tot]
        idx.sort(reverse=True)
        out += idx
    return out

def light_points(r, d, W):
    pts = set()
    for J in light_sets(W, d):
        for cols in itertools.product(range(r), repeat=len(J)):
            t = [0] * r
            for j, c in zip(J, cols):
                t[c] |= 1 << j
            pts.add(tuple(t))
    return sorted(pts, key=lambda t: (sum(t), t))

def saturate_on(r, d, pts):
    """returns (indices, exponents, pivot point per basis element, basis value columns)"""
    idx = multi_indices(r, d)
    cols = []; exps = []; piv = {}; pivpt = []
    dens = []          # dens[k]: 2^dens[k] * b_k has integer coefficients in the binomial basis
    for k, i in enumerate(idx):
        v = [1] * len(pts)
        for c in range(r):
            if i[c]:
                v = [x * comb(p[c], i[c]) for x, p in zip(v, pts)]
        e = 0; D = 0
        while True:
            mask = sum(1 << t for t, x in enumerate(v) if x & 1)
            used = []; mm = mask
            while mm:
                low = mm & -mm
                if low in piv:
                    pm, pj = piv[low]; mm ^= pm; used.append(pj)
                else:
                    break
            for j in used:
                v = [x + y for x, y in zip(v, cols[j])]
                D = max(D, dens[j])            # inherited denominators (pointed out by Codex)
            if mm:
                low = mm & -mm
                piv[low] = (mm, k); pivpt.append(pts[low.bit_length() - 1]); break
            v = [x // 2 for x in v]; e += 1; D += 1
            if not any(v) or e > 8 * d + 16:
                # the column is (2-adically) in the span of the earlier ones on this sample
                raise RuntimeError("sample too small: monomials are dependent on it")
        cols.append(v); exps.append(e); dens.append(D)
    saturate_on.last_dens = dens
    return idx, exps, pivpt, cols

@lru_cache(maxsize=None)
def universal_points(r, d):
    """certified universal test set; returns (points, max denominator exponent, W used)"""
    W = max(2, v2(factorial(d)) + 1)
    while True:
        pts = light_points(r, d, W)
        try:
            idx, exps, pivpt, _ = saturate_on(r, d, pts)
        except RuntimeError:
            W += 1; continue
        need = max(saturate_on.last_dens) + v2(factorial(d))
        if W >= need:
            return tuple(pivpt), need, W
        W = need

def index_by_degree(r, d):
    """sum of extra exponents per degree (the index of the binomial lattice in Int_d), certified"""
    P, need, W = universal_points(r, d)
    idx, exps, _, _ = saturate_on(r, d, light_points(r, d, W))
    out = {}
    for i, e in zip(idx, exps):
        out[sum(i)] = out.get(sum(i), 0) + e
    return [out[t] for t in range(d + 1)]

if __name__ == "__main__":
    import sys
    for r, dmax in ((1, 8), (2, 8), (3, 5), (7, 3)):
        for d in range(1, dmax + 1):
            P, need, W = universal_points(r, d)
            assert len(P) == comb(r + d, d) == len(set(P))
            big = max(max(p) for p in P)
            print(f"r={r} d={d}: N={len(P)} points, entries <= {big}, certified with sample width W={W} (needed {need})", flush=True)
    print("extra index per degree, r=2 (certified):", index_by_degree(2, 8))
    for r, d in ((2, 2), (2, 3), (3, 2)):
        print(f"r={r} d={d}:", universal_points(r, d)[0])
