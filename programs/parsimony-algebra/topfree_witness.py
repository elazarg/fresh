"""Explicit 4-variable identity that holds at every valuation of F_3 avoiding the top set {0,1,2} but fails in F_3."""
import numpy as np
from free import free
k, n = 3, 4
C, pts, ok = free(k, n, 20000, verbose=False)
N = C.n; M = C.M[:N]
size = [0] * N; term = [None] * N
for e in range(N):
    par = C.parent[e]
    if par is None: size[e] = 1; term[e] = "xyzw"[e]
    else:
        d, i = par; size[e] = size[d] + size[i]; term[e] = f"({term[d]}{term[i]})"
good = (pts != 7).all(axis=1)
W = C.W; P = len(pts)
mask = np.packbits(np.concatenate([good, np.zeros(W * 64 - P, dtype=bool)]).astype(np.uint8), bitorder="little").view(np.uint64)
R = M & mask; groups = {}
for e in range(N): groups.setdefault(R[e].tobytes(), []).append(e)
out = []
for g in groups.values():
    if len(g) > 1:
        g.sort(key=lambda e: size[e]); out.append((size[g[0]] + size[g[1]], term[g[0]], term[g[1]]))
out.sort()
print(len(out), "classes split only by valuations using the top")
for o in out[:5]: print("   ", o[1], "=", o[2], f"[{o[0]} leaves]")
