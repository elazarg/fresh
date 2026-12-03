"""n = 3: which restricted classes of valuations test all identities?  Uses the saved free algebra (generic.py 3)."""
import numpy as np, itertools
from generic import gens, famsize, free_generic
n = 3
types, fams, G, pack = gens(n)
M = free_generic(n)
N = len(M); fs = famsize(fams)
def count(keep):
    R = M & pack(np.array(keep)); return len({R[i].tobytes() for i in range(N)})
def tset(f): return [types[j] for j in range(len(types)) if (f >> j) & 1]
varsize = np.array([[sum(1 for T in tset(f) if (T >> i) & 1) for i in range(n)] for f in fams])   # |v(x_i)| at the generic valuation
maxtype = np.array([max(bin(T).count("1") for T in tset(f)) for f in fams])
print("free algebra size", N)
print("value-size tests (all k at once): valuations with every |v(x)| <= c")
for c in range(1, 5): print(f"   c={c}: {count((varsize <= c).all(axis=1))}")
print("per k: all valuations in F_k / those avoiding the top set [k] / those with all |v(x)| <= 2")
for k in range(2, 8):
    inK = fs <= k
    # a valuation of F_k is a blow-up of a generic family of size j<=k; it can avoid the top iff no variable lies in all types,
    # or the family has size < k (then blow up... no: blow-up keeps 'x in every type' = x is the whole support; but the support may be a proper subset of [k])
    topfree = inK & ((varsize < fs[:, None]).all(axis=1) | (fs < k))
    print(f"   k={k}: {count(inK)} / {count(topfree)} / {count(inK & (varsize <= 2).all(axis=1))}")
print("type-size tests: every state lies in at most c of the sets")
for c in range(1, 4): print(f"   c={c}: {count(maxtype <= c)}")
# ternary approval (Hartigan's rule for three ballots) as a function on generic valuations: is it a term operation?
A3 = np.zeros((len(types), G.shape[2]), dtype=np.uint64)
for j, T in enumerate(types):
    bits = []
    for f in fams:
        ts = tset(f); m = max(bin(U).count("1") for U in ts)
        bits.append(T in ts and bin(T).count("1") == m)
    A3[j] = pack(np.array(bits))
S = {M[i].tobytes() for i in range(N)}
print("ternary approval rule A3 is a term operation:", A3.tobytes() in S)
