"""2-adic saturation: regular basis of Int(D_m, Z_(2)), where
D_m = { (a_1..a_m) in N^m : pairwise disjoint binary supports }  ("carry-free" tuples).

Basis of Q[a_1..a_m] used: products of binomials  prod_c C(a_c, i_c), ordered by total degree.
Output: for each multi-index i, the exponent e(i) and the polynomial
   P_i = (C(a,i) + lower combination) / 2^e(i)   integer-valued on D_m.
"""
import itertools, sys
from fractions import Fraction
from math import comb

def points(m, N):
    """all colourings of N bit positions by {0..m}; colour c>0 puts the bit in a_c."""
    pts = []
    for col in itertools.product(range(m + 1), repeat=N):
        a = [0] * m
        for pos, c in enumerate(col):
            if c:
                a[c - 1] |= 1 << pos
        pts.append(tuple(a))
    return pts

def multi_indices(m, d):
    out = []
    for tot in range(d + 1):
        idx = [i for i in itertools.product(range(tot + 1), repeat=m) if sum(i) == tot]
        idx.sort(reverse=True)
        out += idx
    return out

def saturate(m, d, N, pts=None, verbose=False):
    pts = pts or points(m, N)
    idx = multi_indices(m, d)
    cols = []      # integer value vectors
    coefs = []     # coefficient dicts in binomial basis (Fractions)
    exps = []
    piv = {}       # lowest set bit -> (mask, column number)
    for k, i in enumerate(idx):
        v = [1] * len(pts)
        for c in range(m):
            if i[c]:
                v = [x * comb(p[c], i[c]) for x, p in zip(v, pts)]
        co = {k: Fraction(1)}
        e = 0
        while True:
            mask = 0
            for t, x in enumerate(v):
                if x & 1:
                    mask |= 1 << t
            used = []
            mm = mask
            while mm:
                low = mm & -mm
                if low in piv:
                    pm, pj = piv[low]
                    mm ^= pm
                    used.append(pj)
                else:
                    break
            if mm:
                # independent mod 2: but piv masks must be stored in reduced form
                piv[mm & -mm] = (mm, k)
                # store the reduced representative as the column itself
                for j in used:
                    v = [x + y for x, y in zip(v, cols[j])]
                    for kk, cc in coefs[j].items():
                        co[kk] = co.get(kk, 0) + cc
                break
            for j in used:
                v = [x + y for x, y in zip(v, cols[j])]
                for kk, cc in coefs[j].items():
                    co[kk] = co.get(kk, 0) + cc
            assert all(x % 2 == 0 for x in v)
            if not any(v):
                raise RuntimeError(f"column {i} dependent on points; need more points")
            v = [x // 2 for x in v]
            co = {kk: cc / 2 for kk, cc in co.items()}
            e += 1
        cols.append(v); coefs.append(co); exps.append(e)
        if verbose:
            print(i, e, flush=True)
    return idx, exps, coefs

if __name__ == "__main__":
    m, d, N = map(int, sys.argv[1:4])
    idx, exps, coefs = saturate(m, d, N)
    from math import factorial
    def v2(n):
        return (n & -n).bit_length() - 1
    bydeg = {}
    for i, e in zip(idx, exps):
        base = sum(v2(factorial(x)) for x in i)
        bydeg.setdefault(sum(i), []).append((i, e, base))
    for tot, lst in bydeg.items():
        print(tot, "extra:", [e for _, e, _ in lst], " sum extra", sum(e for _, e, _ in lst),
              " total val", sum(e + b for _, e, b in lst))
