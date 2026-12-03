"""Explicit witness: the unweighted linear integral representation is not faithful on K_4."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
from hk_terms import Sem
from hk import mat_gens, mul
n = 4
arrows = [(i, j) for i in range(n) for j in range(i + 1, n)]
S = Sem(n, arrows)
g = mat_gens(n, arrows)
I = tuple(tuple(int(r == c) for c in range(n)) for r in range(n))
# sequential application of letter i = left multiplication by g[i] (x -> g_i x)
seen = {S.init: ((), I)}; frontier = [S.init]; bymat = {}
while frontier:
    new = []
    for s in frontier:
        w, M = seen[s]
        for i in range(n):
            t = S.step(s, i)
            if t not in seen:
                seen[t] = (w + (i,), mul(g[i], M, False)); new.append(t)
    frontier = new
for s, (w, M) in seen.items():
    bymat.setdefault(M, []).append(w)
print("elements:", len(seen), " distinct unweighted matrices:", len(bymat))
for M, ws in bymat.items():
    if len(ws) > 1:
        print("collision:", ["".join(map(str, w)) for w in ws], "matrix", M)
