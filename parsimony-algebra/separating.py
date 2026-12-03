"""Shortest (in BFS-tree size) identities that hold in F_k but fail in F_{k+1}, n variables.  usage: separating.py n"""
import sys, numpy as np
from generic import gens, famsize
from free import Closure
n = int(sys.argv[1]); cap = int(sys.argv[2]) if len(sys.argv) > 2 else 10**6
types, fams, G, pack = gens(n)
C = Closure(len(types), G.shape[2], cap); C.add_many(G); ok = C.close(verbose=False)
M = C.M[:C.n]; N = C.n
size = [0] * N; term = [None] * N
for e in range(N):
    p = C.parent[e]
    if p is None: size[e] = 1; term[e] = "xyzw"[e]
    else:
        d, i = p; size[e] = size[d] + size[i]; term[e] = f"({term[d]}{term[i]})"
fs = famsize(fams)
for k in range(1, len(types)):
    mask = pack(fs <= k); R = M & mask
    groups = {}
    for e in range(N): groups.setdefault(R[e].tobytes(), []).append(e)
    mask2 = pack(fs <= k + 1); R2 = M & mask2
    best = []
    for g in groups.values():
        sub = {}
        for e in g: sub.setdefault(R2[e].tobytes(), []).append(e)
        if len(sub) > 1:
            reps = sorted((min(v, key=lambda e: size[e]) for v in sub.values()), key=lambda e: size[e])
            best.append((size[reps[0]] + size[reps[1]], term[reps[0]], term[reps[1]]))
    best.sort()
    print(f"hold in F_{k}, fail in F_{k+1}: {len(best)} classes split;", "shortest:" if best else "")
    for b in best[:6]: print("     ", b[1], "=", b[2], f"  [{b[0]} leaves]")
