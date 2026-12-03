"""Identities in n variables that hold at every generic valuation except the pairwise-disjoint one {x1},...,{xn}.
usage: disjoint_only.py n [cap]"""
import sys, numpy as np
from generic import gens, famsize
from free import Closure
n = int(sys.argv[1]); cap = int(sys.argv[2]) if len(sys.argv) > 2 else 10**6
types, fams, G, pack = gens(n)
C = Closure(len(types), G.shape[2], cap); C.add_many(G); ok = C.close(verbose=False)
print("closed" if ok else "capped", C.n)
M = C.M[:C.n]; N = C.n
size = [0] * N; term = [None] * N
for e in range(N):
    p = C.parent[e]
    if p is None: size[e] = 1; term[e] = "xyzw"[e]
    else:
        d, i = p; size[e] = size[d] + size[i]; term[e] = f"({term[d]}{term[i]})"
target = sum(1 << types.index(1 << i) for i in range(n))
p0 = fams.index(target)
keep = np.ones(len(fams), dtype=bool); keep[p0] = False
R = M & pack(keep)
groups = {}
for e in range(N): groups.setdefault(R[e].tobytes(), []).append(e)
out = []
for g in groups.values():
    if len(g) > 1:
        g.sort(key=lambda e: size[e]); out.append((size[g[0]] + size[g[1]], term[g[0]], term[g[1]], len(g)))
out.sort()
print(len(out), "classes split only by the disjoint valuation")
for o in out[:12]: print("   ", o[1], "=", o[2], f"[{o[0]} leaves; class of {o[3]}]")
