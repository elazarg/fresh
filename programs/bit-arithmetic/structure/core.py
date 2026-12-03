"""Core tool for programs/bit-arithmetic/structure: a certified, degree-adapted basis of Int_d(D_r) with mod-2 data.

D_r = r-tuples of pairwise AND-disjoint naturals (colour strings: position j has colour c in
0..r, colour c>0 puts bit j into coordinate c-1).  Int_d = polynomials of degree <= d that are
2-integral on D_r.

Method (column saturation as in programs/bit-arithmetic/universal.py, in numpy uint64 limbs with tracked precision,
certified a posteriori by digit closure as in mba_digit_certificate.py):

  * b_k = (C_k + sum of earlier b_j) / 2^(e_k) is built so that the b_k are 2-integral on a sample
    and unitriangular mod 2 on pivot points P (one per basis element).  Only the VALUES of b_k on
    the sample are kept (mod 2^(64 L)); they are exact modulo 2^(64 L - D_k), where D_k counts the
    halvings along the worst dependency chain.  The code refuses to continue if D_k > 64 L - 4.
  * certificate: the final sample contains 0, P and every child e_c + 2p (p in P, c = 0..r), and
    all b_k are 2-integral there by construction.  The dual of span(b_k) is span(ev_p : p in P)
    (unitriangular), it contains ev_0 and is closed under the digit maps ev_q -> ev_(e_c+2q),
    hence it is the whole lattice L_d spanned by all evaluations, and the b_k are a Z_(2)-basis of
    Int_d (the argument of Codex's certificate).  check_codex.py re-verifies P with Codex's exact
    python-flint script.

The basis is ordered by degree, so its first C(r+k,k) elements are a basis of Int_k for all k<=d,
and the first C(r+k,k) pivots are a universal point set for degree k (a valuation ordering
refining the degree).
"""
import itertools
import pickle
import sys
from math import comb
from pathlib import Path

import numpy as np

MASK = (1 << 64) - 1
U = np.uint64
CACHE = Path(__file__).resolve().parent / "cache"


def multi_indices(r, d):
    """degree-ascending; same order as programs/bit-arithmetic/universal.py"""
    out = []
    for tot in range(d + 1):
        idx = [i for i in itertools.product(range(tot + 1), repeat=r) if sum(i) == tot]
        idx.sort(reverse=True)
        out += idx
    return out


def all_points(r, n):
    """all points whose colour string has length n (positions < n), as tuples"""
    pts = []
    for col in itertools.product(range(r + 1), repeat=n):
        a = [0] * r
        for pos, c in enumerate(col):
            if c:
                a[c - 1] |= 1 << pos
        pts.append(tuple(a))
    return sorted(set(pts), key=lambda t: (sum(t), t))


def to_string(p, n=None):
    """colour string of a point, least significant position first"""
    L = max([x.bit_length() for x in p] + [0])
    if n is not None:
        L = max(L, n)
    s = []
    for j in range(L):
        c = 0
        for i, x in enumerate(p):
            if (x >> j) & 1:
                c = i + 1
        s.append(str(c))
    return "".join(s) if s else "e"


def from_string(s, r=2):
    a = [0] * r
    if s == "e":
        return tuple(a)
    for pos, ch in enumerate(s):
        c = int(ch)
        if c:
            a[c - 1] |= 1 << pos
    return tuple(a)


def child(p, c):
    """prepend colour c: e_c + 2p"""
    return tuple(2 * x + (1 if i + 1 == c else 0) for i, x in enumerate(p))


def cvals_limbs(points, idx, d, L):
    """(L, S, N) uint64 limbs of the binomial monomials C(p,i) mod 2^(64 L)"""
    r = len(idx[0])
    K = (1 << (64 * L)) - 1
    I = np.array(idx)
    out = None
    for c in range(r):
        cache = {}
        rows = []
        for p in points:
            a = p[c]
            if a not in cache:
                cache[a] = [comb(a, i) & K for i in range(d + 1)]
            rows.append(cache[a])
        tab = np.array(rows, dtype=object)[:, I[:, c]]
        out = tab if out is None else (out * tab) & K
    limbs = np.empty((L,) + out.shape, dtype=U)
    for l in range(L):
        limbs[l] = ((out >> (64 * l)) & MASK).astype(U)
    return limbs


def _mask(par):
    return int.from_bytes(np.packbits(par, bitorder="little").tobytes(), "little")


class SampleTooSmall(Exception):
    pass


class PrecisionTooSmall(Exception):
    pass


def saturate(Cv, maxe=None, return_cols=False):
    """Cv: (L, S, N) limbs.  Column saturation; values of the basis on the sample are exact
    modulo 2^(64L - D_k), D_k = number of halvings along the worst dependency chain."""
    L, S, N = Cv.shape
    K = 64 * L
    maxe = maxe or K - 4
    cols = np.zeros((N, L, S), dtype=U)
    par = np.zeros((S, N), dtype=np.uint8)
    dens = [0] * N
    exps = [0] * N
    piv = {}
    pivrow = [0] * N
    one = U(1)
    s63 = U(63)
    for k in range(N):
        v = np.ascontiguousarray(Cv[:, :, k]).copy()
        D = 0
        e = 0
        while True:
            pv = (v[0] & one).astype(np.uint8)
            mm = _mask(pv)
            used = []
            while mm:
                low = mm & -mm
                if low in piv:
                    pm, pj = piv[low]
                    mm ^= pm
                    used.append(pj)
                else:
                    break
            for j in used:
                w = cols[j]
                carry = None
                for l in range(L):
                    t = v[l] + w[l]
                    c1 = t < w[l]
                    if carry is not None:
                        t2 = t + carry
                        c1 |= t2 < t
                        t = t2
                    v[l] = t
                    carry = c1.astype(U)
                if dens[j] > D:
                    D = dens[j]
            if mm:
                low = mm & -mm
                piv[low] = (mm, k)
                pivrow[k] = low.bit_length() - 1
                break
            for l in range(L - 1):
                v[l] = (v[l] >> one) | (v[l + 1] << s63)
            v[L - 1] >>= one
            D += 1
            e += 1
            if D > K - 4:
                raise PrecisionTooSmall(k)
            if e > maxe:
                raise SampleTooSmall(k)
        cols[k] = v
        par[:, k] = (v[0] & one).astype(np.uint8)
        dens[k] = D
        exps[k] = e
    if return_cols:
        return par, dens, exps, pivrow, cols
    return par, dens, exps, pivrow


class Basis:
    """Certified degree-adapted basis b_0..b_{N-1} of Int_d(D_r), known through its mod-2 data:

      P        pivot points (first C(r+k,k) of them: universal for degree k)
      parP     b_k(p) mod 2, p in P                       (N x N, invertible over F_2)
      M[c]     matrix of T_c : phi -> phi(e_c + 2 .) on V_d = Int_d/2 in the basis b:
               sig(e_c + 2q) = M[c] @ sig(q) mod 2,  sig(q) = (b_k(q) mod 2)_k
      sig0     sig of the zero point
      exps     e_k: b_k = (C_k + lower)/2^e_k ;  dens: tracked denominators D_k
    """

    def __init__(self, r, d, L=None, n0=None, verbose=False, cache=True):
        self.r, self.d = r, d
        self.idx = multi_indices(r, d)
        self.N = len(self.idx)
        self.degs = [sum(i) for i in self.idx]
        f = CACHE / f"basis_r{r}_d{d}.pkl"
        if cache and f.exists():
            self.__dict__.update(pickle.loads(f.read_bytes()))
            return
        if L is None:
            L = 1 if d <= 16 else (2 if d <= 24 else 4)
        if n0 is None:
            n0 = max(2, d.bit_length() + 1)
        zero = (0,) * r
        sample = list(all_points(r, n0))
        rounds = 0
        grown = False
        while True:
            rounds += 1
            Cv = cvals_limbs(sample, self.idx, d, L)
            try:
                par, dens, exps, pivrow = saturate(Cv)
            except (SampleTooSmall, PrecisionTooSmall) as err:
                # a column that never becomes odd means either a dependent sample or too few
                # limbs; alternate between enlarging the sample and doubling the precision
                if isinstance(err, PrecisionTooSmall) and grown:
                    L *= 2
                    grown = False
                else:
                    n0 += 1
                    seen = set(sample)
                    sample += [p for p in all_points(r, n0) if p not in seen]
                    grown = True
                continue
            P = [sample[t] for t in pivrow]
            kids = [child(p, c) for c in range(r + 1) for p in P]
            need = list(dict.fromkeys(P + [zero] + kids))
            have = set(sample)
            missing = [q for q in need if q not in have]
            if verbose:
                print(f"  round {rounds}: sample {len(sample)}, max D {max(dens)}, "
                      f"children missing from sample {len(missing)}", file=sys.stderr, flush=True)
            if not missing:
                break
            sample = need
        # certified: every b_k is integral on the sample, which contains 0, P and all children of P
        pos = {p: t for t, p in enumerate(sample)}
        self.P = P
        self.exps, self.dens, self.maxD, self.rounds, self.limbs = exps, dens, max(dens), rounds, L
        self.parP = par[[pos[p] for p in P]]
        self.sig0 = par[pos[zero]].copy()
        inv = inv2(self.parP)
        self.M = []
        for c in range(r + 1):
            X = par[[pos[child(p, c)] for p in P]]            # X[p,k] = b_k(child(p,c))
            self.M.append(((inv.astype(np.int64) @ X.astype(np.int64)) & 1).astype(np.uint8).T)
        if cache:
            CACHE.mkdir(exist_ok=True)
            keep = {k: getattr(self, k) for k in
                    ("P", "exps", "dens", "maxD", "rounds", "limbs", "parP", "sig0", "M")}
            f.write_bytes(pickle.dumps(keep))

    def sig(self, p):
        """(b_k(p) mod 2)_k for an arbitrary point p of D_r, via the digit recursion"""
        s = to_string(p)
        v = self.sig0.astype(np.int64)
        if s != "e":
            for ch in reversed(s):
                v = (self.M[int(ch)].astype(np.int64) @ v) & 1
        return v.astype(np.uint8)

    def evaluate(self, points):
        return np.array([self.sig(p) for p in points], dtype=np.uint8).reshape(len(points), self.N)

    def n(self, k):
        return comb(self.r + k, k)

    def extra_by_degree(self):
        out = [0] * (self.d + 1)
        for dg, e in zip(self.degs, self.exps):
            out[dg] += e
        return out


# ---------- F_2 linear algebra on 0/1 numpy matrices (rows packed into python ints) ----------

def pack_rows(M):
    return [_mask(np.ascontiguousarray(row)) for row in np.asarray(M, dtype=np.uint8)]


def rank2(rows):
    basis = {}
    rk = 0
    for x in rows:
        while x:
            low = x & -x
            if low in basis:
                x ^= basis[low]
            else:
                basis[low] = x
                rk += 1
                break
    return rk


def rank_mat(M):
    return rank2(pack_rows(M))


def inv2(M):
    """inverse of a square 0/1 matrix over F_2 (numpy uint8)"""
    M = np.array(M, dtype=np.uint8) & 1
    n = M.shape[0]
    A = np.concatenate([M, np.eye(n, dtype=np.uint8)], axis=1)
    for i in range(n):
        p = i + int(np.argmax(A[i:, i]))
        if A[p, i] == 0:
            raise ValueError("singular")
        if p != i:
            A[[i, p]] = A[[p, i]]
        rows = np.nonzero(A[:, i])[0]
        rows = rows[rows != i]
        A[rows] ^= A[i]
    return A[:, n:]


def is_universal(B, points, d=None):
    """F_2 criterion: points universal for degree d iff the basis of Int_d mod 2 is injective on them"""
    d = B.d if d is None else d
    N = B.n(d)
    if len(points) != N or len(set(points)) != N:
        return False
    par = B.evaluate(list(points))
    return rank_mat(par[:, :N]) == N


def rank_on(B, points, d=None):
    d = B.d if d is None else d
    N = B.n(d)
    par = B.evaluate(list(points))
    return rank_mat(par[:, :N])


if __name__ == "__main__":
    import time
    r = int(sys.argv[1]); d = int(sys.argv[2])
    t = time.time()
    B = Basis(r, d, verbose=True, cache="--nocache" not in sys.argv)
    print(f"r={r} d={d}: N={B.N}, rounds={B.rounds}, limbs={B.limbs}, max D={B.maxD}, "
          f"time {time.time()-t:.1f}s")
    print("extra index per degree:", B.extra_by_degree())
    print("max digits of pivots:", max(max(p).bit_length() for p in B.P))
