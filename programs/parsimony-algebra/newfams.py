"""For each generic valuation (family of types) f: does it separate two n-ary term operations that no
strictly smaller family separates?  ('new' families).  usage: newfams.py n"""
import sys, numpy as np
from generic import gens, famsize, free_generic
n = int(sys.argv[1])
types, fams, G, pack = gens(n)
M = free_generic(n)
N = len(M); P = len(fams); fs = famsize(fams)
def classes(keep):
    R = M & pack(keep); d = {}
    return np.array([d.setdefault(R[i].tobytes(), len(d)) for i in range(N)]), len(d)
def show(f):
    return "{" + ",".join("".join("xyzw"[i] for i in range(n) if (types[j] >> i) & 1) for j in range(len(types)) if (f >> j) & 1) + "}"
for k in range(1, max(fs) + 1):
    base, nb = classes(fs < k)
    new = []
    for p in np.nonzero(fs == k)[0]:
        keep = np.zeros(P, dtype=bool); keep[p] = True
        c, _ = classes(keep)
        # does f split some class of base?
        pairs = set(zip(base.tolist(), c.tolist()))
        if len(pairs) > nb: new.append(p)
    print(f"size {k}: {len(new)} new of {int((fs == k).sum())}:", " ".join(show(fams[p]) for p in new))
