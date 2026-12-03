"""Test of the description of T_0(V_d) (restrictions to the class 'lowest digit = 0').

On class 0 write the point as 2n, n = (n_1, n_2) in D_2, and w = n_1 n_2 / 2 (integer valued).
Claim tested:   T_0(V_d)  =  F_2-span of  C(n_c, i) C(w, j) mod 2,   c in {1,2},  2i + 3j <= d.
(dimension count: generating function (1+q^2)/((1-q^2)(1-q^3)), which is what facts.py F1 found.)
usage: classrestr.py D [dtest]   (D: degree of the cached basis used as ambient space)
"""
import sys
from math import comb
import numpy as np
from core import *
import f2

D = int(sys.argv[1])
dtest = int(sys.argv[2]) if len(sys.argv) > 2 else D
B = Basis(2, D)
nk = [B.n(k) for k in range(D + 1)]
inv = inv2(B.parP)
extra = [p for p in all_points(2, 7) if p not in set(B.P)][:1500]
sigX = B.evaluate(extra)

def as_vector(fun, deg):
    """coefficients in the basis b of the F_2 function fun (given on points), assumed in V_deg"""
    N = nk[deg]
    vals = np.array([fun(p) & 1 for p in B.P[:N]], dtype=np.uint8).reshape(1, -1)
    x = f2.mul(vals, inv2(B.parP[:N, :N]).T)
    vec = np.zeros(B.N, dtype=np.uint8); vec[:N] = x
    # check on extra points that the function really is this element of V_deg
    chk = f2.mul(sigX, vec.reshape(-1, 1)).ravel()
    ok = all(int(c) == (fun(p) & 1) for c, p in zip(chk, extra))
    return vec, ok

gens = {}
allok = True
for i in range(0, D + 1):
    for j in range(0, D + 1):
        if 2 * i + 3 * j > dtest or i + 2 * j > D:
            continue
        for c in (0, 1):
            if i == 0 and c == 1:
                continue
            fun = lambda p, i=i, j=j, c=c: comb(p[c], i) * comb(p[0] * p[1] // 2, j)
            vec, ok = as_vector(fun, i + 2 * j)
            allok &= ok
            gens[(c, i, j)] = vec
print("all C(n_c,i)C(w,j) lie in V_(i+2j) (checked on", len(extra), "extra points):", allok)
res = []
for d in range(dtest + 1):
    G = np.array([v for (c, i, j), v in gens.items() if 2 * i + 3 * j <= d], dtype=np.uint8)
    T = f2.rref(B.M[0][:nk[d]])[0]
    Gr = f2.rref(G)[0]
    res.append((d, len(Gr), len(T), Gr.shape == T.shape and bool((Gr == T).all())))
print("d, dim span, dim T_0(V_d), equal:")
print(" ".join(f"{d}:{a}/{b}{'=' if e else '!'}" for d, a, b, e in res))
print("ALL EQUAL" if all(r[3] for r in res) else "first failure at d = %d" % next(r[0] for r in res if not r[3]))
