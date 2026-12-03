"""Language states: exact entanglement data for uniform superpositions of the words of length n.

|L_n> = |L_n|^{-1/2} * sum_{w in L_n} |w>          (pure state on n sites, local dimension |Sigma|)
rho_cl = |L_n|^{-1}  * sum_{w in L_n} |w><w|       (the classical mixture = dephased |L_n>)

For a set A of positions the amplitude matrix M[a,b] = [word with restriction a on A and b on the
complement is in L_n] / sqrt|L_n| is the Hankel block / communication matrix of L_n.  We compute

  nrows  = number of distinct nonzero rows of M   (Myhill-Nerode classes of the cut; OBDD width)
  rank   = rank of M                               (Schmidt rank of |L_n>)
  S      = entanglement entropy of |L_n> across A  (bits)
  I      = classical mutual information I(A : complement) of the uniform distribution on L_n (bits)
  rect   = True iff the support of M is a disjoint union of rectangles (then S == I, see NOTES)

Rows/columns with equal support are merged first (exact: M = P_r R P_c^T with orthogonal P's), so
the SVD is done on a (classes x classes) matrix.

Run:  ../../../.venv/bin/python langstates.py [A B C D E F G H]     (all sections: about 2 minutes, < 300 MB)
Saved output: out/langstates.out
"""
import itertools
import math
import sys
from functools import lru_cache

import numpy as np

# ----------------------------------------------------------------------------- languages


def words_over(k, n):
    return itertools.product(range(k), repeat=n)


def is_dyck(w, op, cl):
    """Projection of w to {op, cl} is balanced."""
    h = 0
    for x in w:
        if x == op:
            h += 1
        elif x == cl:
            h -= 1
            if h < 0:
                return False
    return h == 0


def is_dyck2(w):
    st = []
    for x in w:
        if x in (0, 2):
            st.append(x)
        else:
            if not st or st[-1] != x - 1:
                return False
            st.pop()
    return not st


def L_reg_no11(n):
    return [w for w in words_over(2, n) if all(not (w[i] and w[i + 1]) for i in range(n - 1))]


def L_ghz(n):
    return [tuple([0] * n), tuple([1] * n)]


def L_even(n):
    return [w for w in words_over(2, n) if sum(w) % 2 == 0]


def L_dyck1(n):
    return [w for w in words_over(2, n) if is_dyck(w, 0, 1)]


def L_dyck2(n):  # two bracket types, properly nested: context-free
    return [w for w in words_over(4, n) if is_dyck2(w)]


def L_shuffle(n):  # shuffle of two one-bracket Dyck languages: two counters, not context-free
    return [w for w in words_over(4, n) if is_dyck(w, 0, 1) and is_dyck(w, 2, 3)]


def L_pal(n):  # w w^R
    m = n // 2
    return [w + w[::-1] for w in words_over(2, m)] if n % 2 == 0 else []


def L_copy(n):  # w w
    m = n // 2
    return [w + w for w in words_over(2, m)] if n % 2 == 0 else []


def L_noncopy(n):  # {xy : |x|=|y|, x != y}: context-free (complement of copy inside even lengths)
    m = n // 2
    return [w for w in words_over(2, n) if w[:m] != w[m:]] if n % 2 == 0 else []


def L_nonpal(n):  # {xy : |x|=|y|, y != x^R}: context-free (linear)
    m = n // 2
    return [w for w in words_over(2, n) if w[:m] != w[m:][::-1]] if n % 2 == 0 else []


def L_anbn(n):
    return [tuple([0] * (n // 2) + [1] * (n // 2))] if n % 2 == 0 else []


def L_anbncn(n):
    return [tuple([0] * (n // 3) + [1] * (n // 3) + [2] * (n // 3))] if n % 3 == 0 else []


def L_anbn_pad(n):  # a^k b^k c^m, 2k+m=n : context-free, not regular
    return [tuple([0] * k + [1] * k + [2] * (n - 2 * k)) for k in range(n // 2 + 1)]


def L_anbncn_pad(n):  # a^k b^k c^k d^m, 3k+m=n : not context-free
    return [tuple([0] * k + [1] * k + [2] * k + [3] * (n - 3 * k)) for k in range(n // 3 + 1)]


def L_cross(n):  # a^i b^j c^i d^j, i,j>=1 : crossing dependencies, not context-free
    m = n // 2
    return [tuple([0] * i + [1] * (m - i) + [2] * i + [3] * (m - i)) for i in range(1, m)] if n % 2 == 0 else []


def L_nest(n):  # a^i b^j c^j d^i, i,j>=1 : nested dependencies, context-free
    m = n // 2
    return [tuple([0] * i + [1] * (m - i) + [2] * (m - i) + [3] * i) for i in range(1, m)] if n % 2 == 0 else []


def L_eq2(n):  # #0 = #1 : one counter, context-free (the Dicke state)
    return [w for w in words_over(2, n) if 2 * sum(w) == n]


def L_mix3(n):  # #a = #b = #c : MIX, not context-free
    return [w for w in words_over(3, n) if w.count(0) == w.count(1) == w.count(2)]


LANGS = {
    "REG no-11": (L_reg_no11, "regular"),
    "GHZ {0^n,1^n}": (L_ghz, "regular (finite per n)"),
    "EVEN parity": (L_even, "regular"),
    "a^k b^k": (L_anbn, "CF"),
    "a^k b^k c^k": (L_anbncn, "not CF"),
    "a^k b^k c^m": (L_anbn_pad, "CF"),
    "a^k b^k c^k d^m": (L_anbncn_pad, "not CF"),
    "NEST a^i b^j c^j d^i": (L_nest, "CF"),
    "CROSS a^i b^j c^i d^j": (L_cross, "not CF"),
    "EQ2 #0=#1": (L_eq2, "CF (one counter)"),
    "MIX3 #a=#b=#c": (L_mix3, "not CF (2 counters)"),
    "DYCK1": (L_dyck1, "CF (one counter)"),
    "DYCK2": (L_dyck2, "CF (stack)"),
    "SHUFFLE D1 x D1": (L_shuffle, "not CF (2 counters)"),
    "PAL w w^R": (L_pal, "CF"),
    "COPY w w": (L_copy, "not CF"),
    "NONPAL": (L_nonpal, "CF"),
    "NONCOPY": (L_noncopy, "CF"),
}

# ----------------------------------------------------------------------------- one cut


def H(ps):
    ps = np.asarray(ps, dtype=float)
    ps = ps[ps > 1e-15]
    return float(-(ps * np.log2(ps)).sum())


def rank_mod_p(R, p=2_147_483_629):
    """Rank of an integer matrix over GF(p): a certified LOWER bound for the rank over Q."""
    A = [[int(x) % p for x in row] for row in R]
    rk, rows, cols = 0, len(A), len(A[0]) if len(A) else 0
    for c in range(cols):
        piv = next((r for r in range(rk, rows) if A[r][c]), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][c], p - 2, p)
        A[rk] = [(x * inv) % p for x in A[rk]]
        for r in range(rows):
            if r != rk and A[r][c]:
                f = A[r][c]
                A[r] = [(x - f * y) % p for x, y in zip(A[r], A[rk])]
        rk += 1
        if rk == rows:
            break
    return rk


def rank_rational(R):
    """Exact rank over Q by Gaussian elimination with Fractions (small matrices only)."""
    from fractions import Fraction
    A = [[Fraction(int(x)) for x in row] for row in R]
    rk, rows, cols = 0, len(A), len(A[0]) if len(A) else 0
    for c in range(cols):
        piv = next((r for r in range(rk, rows) if A[r][c]), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        for r in range(rk + 1, rows):
            if A[r][c]:
                f = A[r][c] / A[rk][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[rk])]
        rk += 1
        if rk == rows:
            break
    return rk


def rank_certified(R):
    """Exact rank over Q of the compressed 0/1 support matrix.
    GF(p) rank is a lower bound and min(shape) an upper bound; if they differ, eliminate over Q."""
    lo = rank_mod_p(R)
    if lo == min(R.shape):
        return lo
    return rank_rational(R)


def cut(words, A, certify_rank=False):
    """Entanglement data of |L_n> across A | complement.  words: list of equal-length tuples."""
    N = len(words)
    n = len(words[0])
    Aset = set(A)
    B = [i for i in range(n) if i not in Aset]
    rows = {}
    for w in words:
        a = tuple(w[i] for i in A)
        b = tuple(w[i] for i in B)
        rows.setdefault(a, set()).add(b)
    # merge equal rows
    rclass = {}
    for a, bs in rows.items():
        rclass.setdefault(frozenset(bs), []).append(a)
    rsup = list(rclass.keys())
    rmult = np.array([len(rclass[s]) for s in rsup], dtype=float)
    # merge equal columns
    colsig = {}
    for i, s in enumerate(rsup):
        for b in s:
            colsig.setdefault(b, []).append(i)
    cclass = {}
    for b, sig in colsig.items():
        cclass.setdefault(tuple(sig), []).append(b)
    csig = list(cclass.keys())
    cmult = np.array([len(cclass[s]) for s in csig], dtype=float)
    R = np.zeros((len(rsup), len(csig)))
    for j, sig in enumerate(csig):
        R[list(sig), j] = 1.0
    Mt = np.sqrt(rmult)[:, None] * R * np.sqrt(cmult)[None, :] / math.sqrt(N)
    sv = np.linalg.svd(Mt, compute_uv=False)
    lam = sv**2
    S = H(lam)
    rank = int((sv > 1e-9 * max(sv[0], 1e-300)).sum())
    if certify_rank:  # replace the thresholded SVD rank by an exact one (and check they agree)
        rq = rank_certified(R)
        assert rq == rank, (rq, rank)
        rank = rq
    # classical mutual information of the uniform distribution on the words
    pa = np.array([len(bs) for bs in rows.values()], dtype=float) / N
    cb = {}
    for bs in rows.values():
        for b in bs:
            cb[b] = cb.get(b, 0) + 1
    pb = np.array(list(cb.values()), dtype=float) / N
    HA, HB = H(pa), H(pb)
    I = HA + HB - math.log2(N)
    rect = all(len(sig) == 1 for sig in csig)
    return dict(S=S, rank=rank, nrows=len(rsup), ncols=len(csig), I=I, HA=HA, HB=HB, rect=rect, lam=lam)


# ----------------------------------------------------------------------------- all bipartitions


def all_subsets(words, certify_rank=False):
    """For every subset X of positions (bitmask): S[X] = von Neumann entropy of the reduced state of
    |L_n> on X;  Hm[X] = Shannon entropy of the marginal of the uniform distribution on X;
    I[X] = Hm[X] + Hm[X^c] - log2|L_n| = classical mutual information across the cut;  Rk[X] = rank."""
    n = len(words[0])
    full = (1 << n) - 1
    S = np.zeros(1 << n)
    Hm = np.zeros(1 << n)
    Rk = np.ones(1 << n, dtype=int)
    Hm[full] = math.log2(len(words))
    for X in range(1, full):
        comp = full ^ X
        if comp < X:
            continue
        d = cut(words, [i for i in range(n) if X >> i & 1], certify_rank=certify_rank)
        S[X] = S[comp] = d["S"]
        Rk[X] = Rk[comp] = d["rank"]
        Hm[X], Hm[comp] = d["HA"], d["HB"]
    I = np.array([Hm[X] + Hm[full ^ X] - Hm[full] for X in range(1 << n)])
    return S, Hm, I, Rk


def interval_mask(i, j):  # positions i..j inclusive
    return ((1 << (j + 1)) - 1) ^ ((1 << i) - 1)


def width_prefix(val, n):
    """Matrix-product (comb) width: max over prefix cuts."""
    return max(val[interval_mask(0, k)] for k in range(n - 1))


def width_contiguous_tree(val, n):
    """min over binary trees whose subtrees span intervals of max_{spans} val(span)."""
    @lru_cache(None)
    def f(i, j):
        v = val[interval_mask(i, j)]
        if i == j:
            return v
        return max(v, min(max(f(i, k), f(k + 1, j)) for k in range(i, j)))
    return f(0, n - 1)


def width_any_tree(val, n):
    """min over all binary trees with leaves = sites in any arrangement of max_{subtree} val(leaf set)."""
    full = (1 << n) - 1
    f = np.zeros(1 << n)
    order = sorted(range(1, full + 1), key=lambda x: bin(x).count("1"))
    for X in order:
        if X & (X - 1) == 0:
            f[X] = val[X]
            continue
        low = X & -X
        best = math.inf
        Y = (X - 1) & X
        while Y:
            if Y & low:  # each unordered split once
                Z = X ^ Y
                if Z:
                    c = max(f[Y], f[Z])
                    if c < best:
                        best = c
            Y = (Y - 1) & X
        f[X] = max(val[X], best)
    return f[full]


def pair_mi(val, n):
    Mi = np.zeros((n, n))
    for i in range(n):
        for j in range(i + 1, n):
            Mi[i, j] = Mi[j, i] = val[1 << i] + val[1 << j] - val[(1 << i) | (1 << j)]
    return Mi


def crossing_fraction(Mi):
    """Pairwise-mutual-information graph on the line.  Weight of a pair of disjoint edges e,f is
    min(w_e, w_f); returns (weight of crossing pairs i<k<j<l) / (weight of all pairs of disjoint edges),
    a number in [0,1] (nan if there are no two disjoint edges with positive weight)."""
    n = len(Mi)
    edges = [(i, j, Mi[i, j]) for i in range(n) for j in range(i + 1, n) if Mi[i, j] > 1e-12]
    cr = tot = 0.0
    for x in range(len(edges)):
        i, j, w = edges[x]
        for y in range(x + 1, len(edges)):
            k, l, v = edges[y]
            if len({i, j, k, l}) < 4:
                continue
            m = min(w, v)
            tot += m
            if i < k < j < l or k < i < l < j:
                cr += m
    return cr / tot if tot > 0 else float("nan")


# ----------------------------------------------------------------------------- reports


def report_contiguous(maxwords=60000):
    print("=" * 100)
    print("A. Contiguous cuts.  For the largest n computed: per cut k = |prefix|:  rank / #rows / S / I_cl")
    print("=" * 100)
    sizes = {
        "REG no-11": [8, 12, 16, 20], "GHZ {0^n,1^n}": [8, 16], "EVEN parity": [8, 14],
        "a^k b^k": [8, 16], "a^k b^k c^k": [9, 18],
        "a^k b^k c^m": [12, 24, 48], "a^k b^k c^k d^m": [12, 24, 48],
        "NEST a^i b^j c^j d^i": [12, 24, 48], "CROSS a^i b^j c^i d^j": [12, 24, 48],
        "EQ2 #0=#1": [8, 12, 16], "MIX3 #a=#b=#c": [6, 9, 12],
        "DYCK1": [8, 12, 16, 18], "DYCK2": [6, 8, 10, 12], "SHUFFLE D1 x D1": [6, 8, 10, 12],
        "PAL w w^R": [8, 12, 16, 20], "COPY w w": [8, 12, 16, 20],
        "NONPAL": [8, 12, 16], "NONCOPY": [8, 12, 16],
    }
    summary = []
    for name, (gen, cls) in LANGS.items():
        for n in sizes[name]:
            ws = gen(n)
            if not ws:
                continue
            res = [cut(ws, list(range(k)), certify_rank=(len(ws) <= 3000)) for k in range(1, n)]
            mid = res[n // 2 - 1]
            summary.append((name, cls, n, len(ws), max(r["rank"] for r in res), max(r["nrows"] for r in res),
                            mid["S"], mid["I"], all(r["rect"] for r in res),
                            max(abs(r["S"] - r["I"]) for r in res), min(r["S"] - r["I"] for r in res)))
            if n == sizes[name][-1]:
                print(f"\n{name}  [{cls}]  n={n}  |L_n|={len(ws)}")
                print("  k    : " + " ".join(f"{k:6d}" for k in range(1, n)))
                print("  rank : " + " ".join(f"{r['rank']:6d}" for r in res))
                print("  rows : " + " ".join(f"{r['nrows']:6d}" for r in res))
                print("  S    : " + " ".join(f"{r['S']:6.3f}" for r in res))
                print("  I_cl : " + " ".join(f"{r['I']:6.3f}" for r in res))
    print("\n" + "-" * 100)
    print("Summary over contiguous cuts (S, I at the middle cut; maxima over all cuts)")
    print(f"{'language':24s} {'class':22s} {'n':>3s} {'|L_n|':>7s} {'maxrank':>7s} {'maxrows':>7s} "
          f"{'S_mid':>7s} {'I_mid':>7s} {'rect':>5s} {'max|S-I|':>9s} {'min(S-I)':>9s}")
    for s in summary:
        print(f"{s[0]:24s} {s[1]:22s} {s[2]:3d} {s[3]:7d} {s[4]:7d} {s[5]:7d} {s[6]:7.3f} {s[7]:7.3f} "
              f"{str(s[8]):>5s} {s[9]:9.2e} {s[10]:9.2e}")


def report_all_bipartitions():
    print("\n" + "=" * 100)
    print("B. All bipartitions.  width = min over binary trees of max over subtree leaf-sets X of f(X)")
    print("   f = S (entanglement entropy, bits), I (classical mutual information across the cut), lg rank")
    print("   mps = caterpillar tree, prefix cuts only;  ctree = trees whose subtrees span intervals;")
    print("   atree = arbitrary trees (leaves in any order: invariant under permuting the sites)")
    print("   crossQ / crossCl = fraction of crossing pairs of edges in the pairwise mutual-information graph")
    print("   (quantum: I(i:j) = S_i + S_j - S_ij of |L_n>;  classical: Shannon I(i:j) of the uniform law)")
    print("=" * 100)
    sizes = {
        "REG no-11": 12, "GHZ {0^n,1^n}": 12, "EVEN parity": 10, "a^k b^k c^m": 12, "a^k b^k c^k d^m": 12,
        "NEST a^i b^j c^j d^i": 12, "CROSS a^i b^j c^i d^j": 12, "EQ2 #0=#1": 10, "MIX3 #a=#b=#c": 9,
        "DYCK1": 12, "DYCK2": 8, "SHUFFLE D1 x D1": 8, "PAL w w^R": 12, "COPY w w": 12,
        "NONPAL": 10, "NONCOPY": 10,
    }
    print(f"{'language':22s} {'class':20s} {'n':>3s} | {'S: mps':>6s} {'ctree':>6s} {'atree':>6s} | "
          f"{'I: mps':>6s} {'ctree':>6s} {'atree':>6s} | {'lgrk: mps':>9s} {'ctree':>6s} {'atree':>6s} | "
          f"{'crossQ':>6s} {'crossCl':>7s} | {'S==I':>5s} {'max S-I':>8s} {'min S-I':>8s}")
    store = {}
    for name, n in sizes.items():
        gen, cls = LANGS[name]
        ws = gen(n)
        S, Hm, I, Rk = all_subsets(ws, certify_rank=True)
        lg = np.log2(Rk)
        store[name] = (S, Hm, I, lg, n)
        cq = crossing_fraction(pair_mi(S, n))
        cc = crossing_fraction(pair_mi(Hm, n))
        print(f"{name:22s} {cls:20s} {n:3d} | {width_prefix(S, n):6.3f} {width_contiguous_tree(S, n):6.3f} "
              f"{width_any_tree(S, n):6.3f} | {width_prefix(I, n):6.3f} {width_contiguous_tree(I, n):6.3f} "
              f"{width_any_tree(I, n):6.3f} | {width_prefix(lg, n):9.3f} {width_contiguous_tree(lg, n):6.3f} "
              f"{width_any_tree(lg, n):6.3f} | {cq:6.3f} {cc:7.3f} | {str(np.allclose(S, I, atol=1e-9)):>5s} "
              f"{(S - I).max():8.1e} {(S - I).min():8.1e}", flush=True)
    # PAL vs COPY: same multiset of subset entropies, related by reversing the second half
    S1, n = store["PAL w w^R"][0], store["PAL w w^R"][4]
    S2 = store["COPY w w"][0]
    print("\nPAL vs COPY, n=%d: sorted list of all 2^n subset entropies identical: %s" %
          (n, np.allclose(np.sort(S1), np.sort(S2))))
    m = n // 2
    perm = list(range(m)) + list(range(n - 1, m - 1, -1))
    ok = True
    for X in range(1 << n):
        Y = 0
        for i in range(n):
            if X >> i & 1:
                Y |= 1 << perm[i]
        ok &= abs(S1[X] - S2[Y]) < 1e-9
    print("   S_PAL(X) == S_COPY(sigma X) for every X, sigma = reverse second half: %s" % ok)
    print("   prefix-cut entropies equal for PAL and COPY at every cut: %s" %
          all(abs(S1[interval_mask(0, k)] - S2[interval_mask(0, k)]) < 1e-9 for k in range(n - 1)))
    for mm in range(2, 7):
        n2 = 2 * mm
        val = np.zeros(1 << n2)
        for i in range(n2):
            for j in range(i, n2):
                L = j - i + 1
                val[interval_mask(i, j)] = min(L, n2 - L)
        print("   COPY, 2m=%2d: interval-tree width (pairs cut) = %d,  ceil(2m/3) = %d"
              % (n2, width_contiguous_tree(val, n2), -(-n2 // 3)))
    print("   interval data: entry (i,j), j>=i, is for the interval [i..j]:  entropy S (bits) | log2 rank")
    for nm in ("PAL w w^R", "COPY w w", "NONPAL", "NONCOPY", "DYCK1"):
        S, _, _, lg, n = store[nm]
        print("   " + nm)
        for i in range(n):
            print("     " + " ".join(f"{S[interval_mask(i, j)]:5.2f}" if j >= i else "     " for j in range(n))
                  + "   |  " + " ".join(f"{lg[interval_mask(i, j)]:4.1f}" if j >= i else "    " for j in range(n)))
    for nm in ("NONCOPY", "NONPAL", "DYCK1", "CROSS a^i b^j c^i d^j", "NEST a^i b^j c^j d^i"):
        S, Hm, _, _, n = store[nm]
        for lab, arr in (("quantum", S), ("classical", Hm)):
            Mi = pair_mi(arr, n)
            print(f"   pairwise {lab} mutual information I(i:j) for {nm}, n={n} (bits):")
            for i in range(n):
                print("     " + " ".join(f"{Mi[i, j]:8.2e}" for j in range(n)))
    return store


def report_matchings():
    """Bell-pair (matching) states: contiguous tree width 1 iff the matching is non-crossing."""
    print("\n" + "=" * 100)
    print("C. All perfect matchings on 2m points (state = one Bell pair per arc).  S(X) = #arcs cut by X.")
    print("=" * 100)

    def matchings(pts):
        if not pts:
            yield []
            return
        a = pts[0]
        for k in range(1, len(pts)):
            for rest in matchings(pts[1:k] + pts[k + 1:]):
                yield [(a, pts[k])] + rest

    for m in (2, 3, 4, 5, 6):
        n = 2 * m
        tot = nonc = agree = 0
        hist = {}
        for mt in matchings(list(range(n))):
            tot += 1
            crossing = any(a < c < b < d or c < a < d < b for (a, b) in mt for (c, d) in mt)
            masks = [(1 << a) | (1 << b) for a, b in mt]

            def val(i, j):
                X = interval_mask(i, j)
                return sum(1 for q in masks if (q & X) and (q & ~X))

            @lru_cache(None)
            def f(i, j):
                v = val(i, j)
                if i == j:
                    return v
                return max(v, min(max(f(i, k), f(k + 1, j)) for k in range(i, j)))
            w = f(0, n - 1)
            hist[(crossing, w)] = hist.get((crossing, w), 0) + 1
            nonc += not crossing
            agree += (w <= 1) == (not crossing)
        print(f"  2m={n:2d}: matchings {tot:6d}, non-crossing {nonc:4d} (Catalan), "
              f"[ctree width<=1 <=> non-crossing] holds for {agree}/{tot};  (crossing?, width): count = "
              + ", ".join(f"{k}:{v}" for k, v in sorted(hist.items())))


# ------------------------------------------------- exact middle-cut scaling from rectangle formula


def ballot(k):
    """N[h] = number of +-1 paths of length k from 0 staying >= 0 and ending at h."""
    N = [0] * (k + 2)
    N[0] = 1
    for _ in range(k):
        M = [0] * (k + 2)
        for h in range(k + 1):
            if N[h]:
                M[h + 1] += N[h]
                if h:
                    M[h - 1] += N[h]
        N = M
    return N


def ent_from_weights(pairs):
    """pairs: list of (multiplicity, integer weight); distribution = weights / total. Returns bits."""
    tot = sum(mu * w for mu, w in pairs)
    S = 0.0
    for mu, w in pairs:
        if w:
            S -= float(mu * w / tot) if False else 0.0
    # do it in logs to survive huge integers
    lt = math.log2(tot) if tot < 1 << 1000 else tot.bit_length() - 1 + math.log2(tot >> (tot.bit_length() - 53)) - 52
    for mu, w in pairs:
        if w and mu:
            lw = math.log2(w) if w < 1 << 1000 else w.bit_length() - 1 + math.log2(w >> (w.bit_length() - 53)) - 52
            lmu = math.log2(mu) if mu < 1 << 1000 else mu.bit_length() - 1 + math.log2(mu >> (mu.bit_length() - 53)) - 52
            p = 2.0 ** (lw - lt)          # probability of one class
            S -= 2.0 ** (lmu + lw - lt) * (lw - lt)
    return S


def mid_dyck(n, colours=1):
    """Half-chain entropy of the uniform superposition of colours-coloured Dyck words of length n."""
    k = n // 2
    N1, N2 = ballot(k), ballot(n - k)
    pairs = []
    for h in range(k + 1):
        if N1[h] and N2[h] and (k - h) % 2 == 0:
            a = N1[h] * colours ** ((k - h) // 2)          # prefixes reaching one given stack of height h
            b = N2[h] * colours ** ((n - k - h) // 2)
            pairs.append((colours ** h, a * b))
    return ent_from_weights(pairs)


def mid_shuffle(n):
    """Half-chain entropy for the shuffle of two Dyck-1 languages (classes = pairs of heights)."""
    k = n // 2
    bal = [ballot(j) for j in range(k + 1)]
    cnt = {}
    for j in range(k + 1):
        c = math.comb(k, j)
        for h1 in range(j + 1):
            if not bal[j][h1]:
                continue
            for h2 in range(k - j + 1):
                if bal[k - j][h2]:
                    cnt[(h1, h2)] = cnt.get((h1, h2), 0) + c * bal[j][h1] * bal[k - j][h2]
    return ent_from_weights([(1, v * v) for v in cnt.values()])  # n even, cut in the middle: a=b


def mid_Zd(n, d):
    """Word problem of Z^d with generators +-e_i: half-chain entropy = entropy of the bridge midpoint."""
    k = n // 2
    # 1-d counts
    one = [[math.comb(j, (j + x) // 2) if (j + x) % 2 == 0 and abs(x) <= j else 0 for x in range(-k, k + 1)]
           for j in range(k + 1)]
    if d == 1:
        return ent_from_weights([(1, v * v) for v in one[k]])
    if d == 2:  # rotation trick: N_k(x,y) = C(k,(k+x+y)/2) C(k,(k+x-y)/2)
        pairs = []
        for u in range(-k, k + 1, 1):
            for v in range(-k, k + 1, 1):
                if (k + u) % 2 == 0 and (k + v) % 2 == 0:
                    c = math.comb(k, (k + u) // 2) * math.comb(k, (k + v) // 2)
                    pairs.append((1, c * c))
        return ent_from_weights(pairs)
    raise ValueError


def mid_free(n, r=2):
    """Word problem of the free group F_r, generators and inverses (2r letters)."""
    k = n // 2
    q = 2 * r
    D = [0] * (k + 2)   # D[d] = number of words of length j whose reduced form has length d
    D[0] = 1
    for _ in range(k):
        E = [0] * (k + 2)
        for d in range(k + 1):
            if D[d]:
                if d == 0:
                    E[1] += q * D[0]
                else:
                    E[d + 1] += (q - 1) * D[d]
                    E[d - 1] += D[d]
        D = E
    pairs = []
    for d in range(k + 1):
        if D[d]:
            sphere = 1 if d == 0 else q * (q - 1) ** (d - 1)
            per = D[d] // sphere
            assert per * sphere == D[d]
            pairs.append((sphere, per * per))
    return ent_from_weights(pairs)


def report_scaling():
    print("\n" + "=" * 100)
    print("D. Half-chain entropy S(n/2) = I_cl(n/2) (bits), exact from class counts (rectangle formula)")
    print("=" * 100)
    # cross-check the formulas against brute force
    for n in (8, 10, 12):
        b1 = cut(L_dyck1(n), list(range(n // 2)))["S"]
        assert abs(b1 - mid_dyck(n, 1)) < 1e-9
    for n in (6, 8, 10):
        assert abs(cut(L_dyck2(n), list(range(n // 2)))["S"] - mid_dyck(n, 2)) < 1e-9
        assert abs(cut(L_shuffle(n), list(range(n // 2)))["S"] - mid_shuffle(n)) < 1e-9
    for n in (4, 6, 8):
        wz2 = [w for w in words_over(4, n) if w.count(0) == w.count(1) and w.count(2) == w.count(3)]
        assert abs(cut(wz2, list(range(n // 2)))["S"] - mid_Zd(n, 2)) < 1e-9

        def red(w):
            st = []
            for x in w:
                if st and st[-1] == x ^ 1:
                    st.pop()
                else:
                    st.append(x)
            return not st
        wf = [w for w in words_over(4, n) if red(w)]
        assert abs(cut(wf, list(range(n // 2)))["S"] - mid_free(n, 2)) < 1e-9
        wz1 = [w for w in words_over(2, n) if 2 * sum(w) == n]
        assert abs(cut(wz1, list(range(n // 2)))["S"] - mid_Zd(n, 1)) < 1e-9
    print("formulas agree with brute-force SVD for small n: True")
    ns = [16, 32, 64, 128, 256, 512, 1024]
    cols = [("DYCK1 (CF)", lambda n: mid_dyck(n, 1)), ("DYCK2 (CF)", lambda n: mid_dyck(n, 2)),
            ("SHUFFLE (not CF)", mid_shuffle if True else None),
            ("WP(Z) (CF)", lambda n: mid_Zd(n, 1)), ("WP(Z^2) (not CF)", lambda n: mid_Zd(n, 2)),
            ("WP(F_2) (CF)", lambda n: mid_free(n, 2))]
    tab = {}
    print(f"{'n':>6s} " + " ".join(f"{c[0]:>17s}" for c in cols))
    for n in ns:
        row = []
        for nm, fn in cols:
            if nm.startswith("SHUFFLE") and n > 256:
                row.append(float("nan"))
            else:
                row.append(fn(n))
        tab[n] = row
        print(f"{n:6d} " + " ".join(f"{x:17.4f}" for x in row))
    print("increments S(2n)-S(n)   [c*log n law => constant = c ;  sqrt(n) law => grows by factor sqrt 2]")
    for a, b in zip(ns, ns[1:]):
        print(f"{a:4d}->{b:<5d}" + " ".join(f"{tab[b][i] - tab[a][i]:17.4f}" for i in range(len(cols))))
    print("S(n)/sqrt(n):")
    for n in ns:
        print(f"{n:6d} " + " ".join(f"{x / math.sqrt(n):17.4f}" for x in tab[n]))


# ------------------------------------------------- Bell / contextuality checks on tiny language states


def report_bell():
    print("\n" + "=" * 100)
    print("E. Bell tests on the smallest language states (superposition vs classical mixture)")
    print("=" * 100)
    X = np.array([[0, 1], [1, 0]], dtype=complex)
    Y = np.array([[0, -1j], [1j, 0]])
    Z = np.diag([1.0, -1.0]).astype(complex)

    def state(words, n):
        v = np.zeros(2 ** n, dtype=complex)
        for w in words:
            v[int("".join(map(str, w)), 2)] = 1
        return v / np.linalg.norm(v)

    def kron(*ops):
        out = np.array([[1.0 + 0j]])
        for o in ops:
            out = np.kron(out, o)
        return out
    # PAL_2 = COPY_2 = {00, 11}: the Bell state.
    psi = state(L_pal(2), 2)
    rho_q = np.outer(psi, psi.conj())
    rho_c = np.diag(np.diag(rho_q))
    A0, A1 = Z, X
    B0, B1 = (Z + X) / math.sqrt(2), (Z - X) / math.sqrt(2)
    chsh = kron(A0, B0) + kron(A0, B1) + kron(A1, B0) - kron(A1, B1)
    print("  PAL_2 = COPY_2 = GHZ_2 = {00,11} (regular, hence context-free):")
    print("    CHSH value, superposition      : %.6f   (local bound 2, Tsirelson 2*sqrt2 = %.6f)"
          % (np.trace(rho_q @ chsh).real, 2 * math.sqrt(2)))
    print("    CHSH value, classical mixture  : %.6f   (max over all settings is <= 2: separable state)"
          % np.trace(rho_c @ chsh).real)
    # GHZ_3 = {000,111}: Mermin
    psi = state(L_ghz(3), 3)
    rho_q = np.outer(psi, psi.conj())
    rho_c = np.diag(np.diag(rho_q))
    mer = kron(X, X, X) - kron(X, Y, Y) - kron(Y, X, Y) - kron(Y, Y, X)
    print("  GHZ_3 = {000,111} (regular):")
    print("    Mermin value, superposition    : %.6f   (non-contextual bound 2, algebraic max 4)"
          % np.trace(rho_q @ mer).real)
    print("    Mermin value, classical mixture: %.6f" % np.trace(rho_c @ mer).real)
    # a non-context-free language whose state is a product state
    w = L_anbncn(9)
    print("  a^3 b^3 c^3 (slice of a non-context-free language): %d word -> product state, all entropies 0"
          % len(w))
    # computational-basis statistics are identical for superposition and mixture, for every language
    print("  Z-basis statistics of |L_n> and of the mixture coincide by construction (same diagonal).")


def report_cfg_check():
    """NONCOPY is generated by S -> A B | B A, A -> x A y | 0, B -> x B y | 1 (x,y in {0,1})."""
    from functools import lru_cache as lc

    @lc(None)
    def odd_centre(w, c):
        return len(w) % 2 == 1 and w[len(w) // 2] == c
    ok = True
    for n in (2, 4, 6, 8, 10):
        m = n // 2
        for w in words_over(2, n):
            gen = any((odd_centre(w[:i], 0) and odd_centre(w[i:], 1)) or (odd_centre(w[:i], 1) and odd_centre(w[i:], 0))
                      for i in range(1, n, 2))
            ok &= gen == (w[:m] != w[m:])
    print("\nF. Grammar check: {uv : u,v odd length with different centre letters} == NONCOPY for n<=10:", ok)


def report_amplitudes():
    """Same support, different amplitudes: the language does not fix the entanglement."""
    print("\n" + "=" * 100)
    print("G. Support Sigma^n (a regular language, in fact everything), two amplitude choices, then an interference example, n = 2m")
    print("=" * 100)
    for m in (2, 4, 6):
        d = 2 ** m
        Had = np.array([[(-1) ** bin(u & v).count("1") for v in range(d)] for u in range(d)], dtype=float)
        for lab, M in (("all +1 (uniform)", np.ones((d, d))), ("(-1)^(u.v)", Had)):
            sv = np.linalg.svd(M / np.linalg.norm(M), compute_uv=False)
            print(f"  m={m}: amplitudes {lab:18s} half-chain entropy = {H(sv ** 2):6.3f} bits, rank = "
                  f"{int((sv > 1e-9).sum())}")
    # interference: Moore-Crutchfield's example.  amplitude(w) = [w in L1] - [w in L2],
    # L1 = a^i b^i c^j, L2 = a^i b^j c^j ; support = symmetric difference (not context-free).
    for n in (6, 9, 12):
        L1 = {tuple([0] * i + [1] * i + [2] * (n - 2 * i)) for i in range(n // 2 + 1)}
        L2 = {tuple([0] * (n - 2 * j) + [1] * j + [2] * j) for j in range(n // 2 + 1)}
        both = L1 & L2
        print(f"  n={n}: |L1|={len(L1)} |L2|={len(L2)} words in both (amplitudes cancel): {sorted(both)}"
              f" -> support size {len(L1 ^ L2)}")


def report_interval_widths():
    """Contiguous-tree widths need only interval cuts, so they can be pushed to larger n."""
    print("\n" + "=" * 100)
    print("H. Order-aware widths vs n (interval cuts only): mps = prefixes, ctree = interval trees")
    print("=" * 100)
    plan = {
        "NEST a^i b^j c^j d^i": [8, 16, 24, 32, 40], "CROSS a^i b^j c^i d^j": [8, 16, 24, 32, 40],
        "PAL w w^R": [8, 12, 16], "COPY w w": [8, 12, 16],
        "NONPAL": [8, 12, 14], "NONCOPY": [8, 12, 14],
        "DYCK1": [8, 12, 16], "EQ2 #0=#1": [8, 12, 14],
        "DYCK2": [6, 8, 10], "SHUFFLE D1 x D1": [6, 8, 10],
    }
    print(f"{'language':24s} {'class':20s} {'n':>3s} {'|L_n|':>7s} | {'S: mps':>7s} {'ctree':>7s} | "
          f"{'lg rank: mps':>12s} {'ctree':>7s}")
    for name, ns in plan.items():
        gen, cls = LANGS[name]
        for n in ns:
            ws = gen(n)
            S = {}
            R = {}
            for i in range(n):
                for j in range(i, n):
                    if i == 0 and j == n - 1:
                        S[(i, j)] = 0.0
                        R[(i, j)] = 0.0
                        continue
                    d = cut(ws, list(range(i, j + 1)))
                    S[(i, j)] = d["S"]
                    R[(i, j)] = math.log2(d["rank"])

            def width(val):
                @lru_cache(None)
                def f(i, j):
                    v = val[(i, j)]
                    if i == j:
                        return v
                    return max(v, min(max(f(i, k), f(k + 1, j)) for k in range(i, j)))
                return f(0, n - 1)
            mpsS = max(S[(0, k)] for k in range(n - 1))
            mpsR = max(R[(0, k)] for k in range(n - 1))
            print(f"{name:24s} {cls:20s} {n:3d} {len(ws):7d} | {mpsS:7.3f} {width(S):7.3f} | "
                  f"{mpsR:12.3f} {width(R):7.3f}", flush=True)


if __name__ == "__main__":
    which = sys.argv[1:] or ["A", "B", "C", "D", "E", "F", "G", "H"]
    if "A" in which:
        report_contiguous()
    if "B" in which:
        report_all_bipartitions()
    if "C" in which:
        report_matchings()
    if "D" in which:
        report_scaling()
    if "E" in which:
        report_bell()
    if "F" in which:
        report_cfg_check()
    if "G" in which:
        report_amplitudes()
    if "H" in which:
        report_interval_widths()
