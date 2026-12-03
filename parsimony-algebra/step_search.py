"""Search for an induction step for the pigeonhole identities: ternary terms Phi, Psi in (p,q,x) with
 (a) Phi(p,p,x) = Psi(p,p,x) identically, (b) p < q (strict), x meets q  =>  Phi = Psi,
 (c) p < q, x disjoint from q  =>  Psi = q u x and Phi a proper subset."""
import sys, numpy as np
from generic import gens, famsize
from free import Closure
n = 3
types, fams, G, pack = gens(n)      # variables: bit0 = p, bit1 = q, bit2 = x
C = Closure(len(types), G.shape[2], 10**6); C.add_many(G); C.close(verbose=False)
M = C.M[:C.n]; N = C.n
size = [0] * N; term = [None] * N
for e in range(N):
    par = C.parent[e]
    if par is None: size[e] = 1; term[e] = "pqx"[e]
    else:
        d, i = par; size[e] = size[d] + size[i]; term[e] = f"({term[d]}{term[i]})"
P, Q, X = 1, 2, 4
def tset(f): return [types[j] for j in range(len(types)) if (f >> j) & 1]
kindA = []; 
for f in fams:
    ts = tset(f)
    same = all(((T & P) > 0) == ((T & Q) > 0) for T in ts)
    sub = all((T & Q) for T in ts if T & P) and any((T & Q) and not (T & P) for T in ts)
    meets = any((T & Q) and (T & X) for T in ts)
    kindA.append(same or (sub and meets))
kindA = np.array(kindA)
c_fam = fams.index(sum(1 << types.index(T) for T in (P | Q, Q, X)))
jPQ, jQ, jX = types.index(P | Q), types.index(Q), types.index(X)
def val(e, fam_idx):
    w, b = divmod(fam_idx, 64)
    return frozenset(j for j in range(len(types)) if (int(M[e, j, w]) >> b) & 1)
R = M & pack(kindA)
groups = {}
for e in range(N): groups.setdefault(R[e].tobytes(), []).append(e)
full = frozenset((jPQ, jQ, jX)); names = {jPQ: "p", jQ: "q\\p", jX: "x"}
res = []
for g in groups.values():
    vs = [(e, val(e, c_fam)) for e in g]
    psis = [e for e, v in vs if v == full]
    if not psis: continue
    psi = min(psis, key=lambda e: size[e])
    for e, v in vs:
        if v != full:
            res.append((size[e] + size[psi], term[e], term[psi], "+".join(names[j] for j in sorted(v))))
res.sort()
seen = set()
for r in res:
    if r[3] in seen: continue
    seen.add(r[3]); print(f"Phi = {r[1]}   Psi = {r[2]}   [{r[0]} leaves]  Phi at disjoint x: {r[3]}")
print(len(res), "pairs total")
