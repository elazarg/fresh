"""The '3's in the level table: for which degrees d is  gr_d(Lev_N)  spanned by the three pure
functions C(m_c, d) mod 2 = [binary digits of d are all of colour c]  (c = 0,1,2)?
Checks (i) the three are independent modulo V_{d-1}, (ii) the level-table entry is 3.
usage: tail3.py D N"""
import sys
import numpy as np
from core import *
import f2
from levels import tables

D, N = int(sys.argv[1]), int(sys.argv[2])
B = Basis(2, D)
level, _ = tables(D, N)
row = level[N]
out = []
for d in range(1, min(D, 2 ** N - 1) + 1):
    n1, n0 = B.n(d), B.n(d - 1)
    P = B.P[:n1]
    vals = np.array([[(p[0] & d) == d, (p[1] & d) == d, ((p[0] | p[1]) & d) == 0] for p in P], dtype=np.uint8).T
    x = f2.mul(vals, inv2(B.parP[:n1, :n1]).T)         # coefficients in b_0..b_{n1-1}
    indep = f2.rank(x[:, n0:]) == 3
    out.append((d, row[d], indep))
print(f"N={N}: degrees where the table entry is 3 and the three pure functions are independent mod V_(d-1):")
print("  ", [d for d, e, i in out if e == 3 and i])
print("   degrees where the entry is 3 but they are NOT independent:", [d for d, e, i in out if e == 3 and not i])
