"""Is the family {T_c V_k} closed under the digit operators?  For each d: is T_c'(T_0 V_d) equal
to T_c'(V_k) for some k (c' = 0 and c' = 1)?  Also dimensions.   usage: closure.py d"""
import sys
import numpy as np
from core import *
import f2
d = int(sys.argv[1])
B = Basis(2, d)
nk = [B.n(k) for k in range(d + 1)]
TV = {c: [f2.rref(B.M[c][:nk[k]])[0] for k in range(d + 1)] for c in range(3)}
for cp in (0, 1):
    out = []
    for k in range(d + 1):
        img = f2.rref(f2.mul(TV[0][k], B.M[cp]))[0]
        match = [j for j in range(d + 1) if TV[cp][j].shape == img.shape and (TV[cp][j] == img).all()]
        out.append((k, len(img), match[0] if match else None))
    print(f"T_{cp} T_0 V_d: (d, dim, k with T_{cp} T_0 V_d = T_{cp} V_k or None)")
    print("  ", out)
