"""Behaviours available for literal gadgets of a coNP-hardness reduction (exploration for NOTES section 9).
Variables (y, f, g).  Intended valuations in F_2 = {a, b, ab} (masks 1, 2, 3):  f = a, y_false = b, y_true in {a, ab}.
positive literal: pair (alpha, beta) with alpha = beta at EVERY generic valuation where y, f are disjoint;
negative literal: alpha = beta at EVERY generic valuation where y meets f.
Prints, for each intended (y_true, g), the triples (alpha, beta at the 'literal true' valuation ; common value at the
'literal false' valuation) with alpha != beta, and a shortest term pair for each."""
import numpy as np, itertools
from generic import gens
from free import Closure
n = 3
types, fams, G, pack = gens(n)          # bit0 = y, bit1 = f, bit2 = g
C = Closure(len(types), G.shape[2], 10**6); C.add_many(G); C.close(verbose=False)
M = C.M[:C.n]; N = C.n
size = [0] * N; term = [None] * N
for e in range(N):
    par = C.parent[e]
    if par is None: size[e] = 1; term[e] = "yfg"[e]
    else:
        d, i = par; size[e] = size[d] + size[i]; term[e] = f"({term[d]}{term[i]})"
Y, F, Gv = 1, 2, 4
def tset(f): return [types[j] for j in range(len(types)) if (f >> j) & 1]
tindex = {T: j for j, T in enumerate(types)}; findex = {f: q for q, f in enumerate(fams)}
def value(e, val):
    ty = [sum(1 << i for i in range(3) if (val[i] >> s) & 1) for s in range(2)]
    fam = 0
    for T in ty:
        if T: fam |= 1 << tindex[T]
    w, b = divmod(findex[fam], 64)
    return sum(1 << s for s in range(2) if ty[s] and (int(M[e, tindex[ty[s]], w]) >> b) & 1)
disj = np.array([not any((T & Y) and (T & F) for T in tset(f)) for f in fams])
def groups(R):
    g = {}
    for e in range(N): g.setdefault(R[e].tobytes(), []).append(e)
    return [v for v in g.values() if len(v) > 1]
Gd, Gm = groups(M & pack(disj)), groups(M & pack(~disj))
a, b, ab = 1, 2, 3
nm = {1: "a", 2: "b", 3: "ab"}
for yT, g in itertools.product((a, ab), (a, b, ab)):
    vt, vf = (yT, a, g), (b, a, g)
    for name, GG, vtrue, vfalse in (("positive", Gd, vt, vf), ("negative", Gm, vf, vt)):
        beh = {}
        for grp in GG:
            vals = [(value(e, vtrue), value(e, vfalse), e) for e in grp]
            for p, c, e1 in vals:
                for q, c2, e2 in vals:
                    if p != q:
                        assert c == c2
                        key = (nm[p], nm[q], nm[c]); cand = (size[e1] + size[e2], term[e1], term[e2])
                        if key not in beh or cand < beh[key]: beh[key] = cand
        print(f"y_true={nm[yT]} g={nm[g]} {name}:")
        for key in sorted(beh): print("     ", key, beh[key])
