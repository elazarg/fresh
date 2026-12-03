"""Test: is Int(D_2) spanned (2-locally) by  C(m0,i) C(m1,j) C(m2,k) / 2^nu(i,j,k),
nu = min 2-adic valuation over complete 3-colourings?   m0 = -1-a-b, m1=a, m2=b.
Check by F_2-rank of value vectors on N-bit points vs C(d+2,2)."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import sys, itertools
from math import comb
import saturate as S

def gbinom(x, k):
    # generalized binomial for possibly negative integer x
    num = 1
    for t in range(k):
        num *= (x - t)
    f = 1
    for t in range(2, k+1): f *= t
    assert num % f == 0
    return num // f

def v2(n):
    return (n & -n).bit_length() - 1 if n else 10**9

def run(d, N):
    pts = S.points(2, N)
    full = (1 << N) - 1
    # work with truncated m0 = full - a - b  (nonneg, same low N bits as -1-a-b); binomials differ but
    # 2-adically C(m0 trunc, i) vs C(-1-a-b, i) differ.  Use the genuine 2-adic value: -1-a-b.
    tri = [(-1 - p[0] - p[1], p[0], p[1]) for p in pts]
    basis = {}; rank = 0; nus = {}
    report = []
    for tot in range(d + 1):
        for i in range(tot + 1):
            for j in range(tot + 1 - i):
                k = tot - i - j
                vals = [gbinom(t[0], i) * gbinom(t[1], j) * gbinom(t[2], k) for t in tri]
                nu = min(v2(x) for x in vals)
                nus[(i, j, k)] = nu
                mask = sum(1 << t for t, x in enumerate(vals) if (x >> nu) & 1)
                while mask:
                    low = mask & -mask
                    if low in basis: mask ^= basis[low]
                    else:
                        basis[low] = mask; rank += 1; break
        report.append((tot, rank, comb(tot + 2, 2)))
    return report, nus

if __name__ == "__main__":
    d, N = int(sys.argv[1]), int(sys.argv[2])
    rep, nus = run(d, N)
    for r in rep: print(r, "OK" if r[1] == r[2] else "DEFICIT")
    if len(sys.argv) > 3:
        for key in sorted(nus, key=lambda t: (sum(t), t)):
            if sum(key) <= int(sys.argv[3]): print(key, nus[key])
