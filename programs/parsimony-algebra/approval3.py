"""Shortest term (in the BFS tree) for Hartigan's ternary rule A3(x,y,z) = states lying in the largest number of x,y,z,
and the fully symmetric ternary term operations."""
import numpy as np
from generic import gens
from free import Closure
n = 3
types, fams, G, pack = gens(n)
C = Closure(len(types), G.shape[2], 10**6); C.add_many(G); C.close(verbose=False)
M = C.M[:C.n]; N = C.n
size = [0] * N; term = [None] * N
for e in range(N):
    par = C.parent[e]
    if par is None: size[e] = 1; term[e] = "xyz"[e]
    else:
        d, i = par; size[e] = size[d] + size[i]; term[e] = f"({term[d]}{term[i]})"
def tset(f): return [types[j] for j in range(len(types)) if (f >> j) & 1]
def from_rule(rule):
    A = np.zeros((len(types), G.shape[2]), dtype=np.uint64)
    for j, T in enumerate(types):
        A[j] = pack(np.array([T in rule(tset(f)) for f in fams]))
    return A
def a3(ts):
    m = max(bin(U).count("1") for U in ts); return [U for U in ts if bin(U).count("1") == m]
idx = {M[i].tobytes(): i for i in range(N)}
i = idx.get(from_rule(a3).tobytes())
print("A3:", None if i is None else (term[i], size[i]))
perms = [(0,1,2),(1,0,2),(0,2,1)]
def permute_type(T, p): return sum(1 << p[i] for i in range(3) if (T >> i) & 1)
tindex = {T: j for j, T in enumerate(types)}; findex = {f: q for q, f in enumerate(fams)}
def act(e, p):
    out = []
    for f in fams:
        ts = tset(f)
        pf = sum(1 << tindex[permute_type(T, p)] for T in ts)
        w, b = divmod(findex[pf], 64)
        out.append(frozenset(T for T in ts if (int(M[e, tindex[permute_type(T, p)], w]) >> b) & 1))
    return tuple(out)
sym = []
for e in range(N):
    base = act(e, perms[0])
    if all(act(e, p) == base for p in perms[1:]): sym.append(e)
print(len(sym), "fully symmetric ternary term operations; smallest terms:")
for e in sorted(sym, key=lambda e: size[e])[:10]: print("   ", term[e], size[e], "<-- A3" if e == i else "")
