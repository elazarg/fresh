"""Level table and restriction table from the transfer matrices (certified basis, pure F_2 algebra).

level  h_N(d) = dim { phi in V_d : phi depends only on the first N digits }
       Lev_0 = <1>,  Lev_N = { phi : T_c phi in Lev_{N-1} for c = 0,1,2 }   (exact, no sampling)
restr  g_N(d) = rank of V_d restricted to the 3^N points with digits in positions < N (zero padded)
usage: levels.py d Nmax
"""
import sys
import numpy as np
from core import *
import f2

def tables(d, Nmax, r=2):
    B = Basis(r, d)
    nk = [B.n(k) for k in range(d + 1)]
    I = np.eye(B.N, dtype=np.uint8)
    # constants: the function 1 is b_0 (C-monomial of degree 0)
    lev = I[:1]
    level, restr = {}, {}
    for N in range(1, Nmax + 1):
        # Lev_N = intersection over c of preimage of Lev_{N-1} under x -> x @ M[c]
        # preimage of row space W under A: {x : x A in W}
        cur = I
        for c in range(r + 1):
            A = f2.mul(cur, B.M[c])                    # images of current basis
            # x (in cur coords) with x A in span(lev): left kernel of A modulo lev
            R, piv = f2.rref(lev)
            # reduce A modulo lev: project out pivot columns
            A2 = A.copy()
            for i, p in enumerate(piv):
                rows = np.nonzero(A2[:, p])[0]
                A2[rows] ^= R[i]
            K = f2.kernel(A2)
            cur = f2.mul(K, cur)
        lev = f2.rref(cur)[0]
        tot = len(lev)
        cum = [tot - f2.rank(lev[:, nk[k]:]) if nk[k] < B.N else tot for k in range(d + 1)]
        level[N] = [cum[0]] + [cum[i] - cum[i - 1] for i in range(1, d + 1)]
        pts = all_points(r, N)
        par = B.evaluate(pts)
        cum = [f2.rank(par[:, :nk[k]]) for k in range(d + 1)]
        restr[N] = [cum[0]] + [cum[i] - cum[i - 1] for i in range(1, d + 1)]
    return level, restr

if __name__ == "__main__":
    d, Nmax = int(sys.argv[1]), int(sys.argv[2])
    level, restr = tables(d, Nmax)
    for N in level:
        print(f"N={N} level {level[N]}  sum {sum(level[N])}")
        print(f"N={N} restr {restr[N]}  sum {sum(restr[N])}")
