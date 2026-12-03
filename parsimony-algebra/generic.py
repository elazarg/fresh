"""Free algebras of the Fitch varieties through *generic valuations*.
States of a valuation v of x_1..x_n are grouped by type  T(a) = {i : a in v(x_i)}  (a nonempty subset of [n]);
t(v) is the blow-up of t evaluated at the generic valuation of the family of occurring types (NOTES, Prop. 3).
So an n-ary term operation of all F_k at once = a function  family -> nonempty subfamily, where a family is a
set of nonempty subsets ("types") of [n] covering [n];   x_i(fam) = {T in fam : i in T}.
Bit layout: one plane per type T (2^n - 1 planes), one bit per family.
usage: generic.py n [cap]"""
import sys, itertools, numpy as np
from free import Closure, mul

def setup(n):
    types = list(range(1, 1 << n))                       # type = bitmask of variables
    nt = len(types)
    fams = [f for f in range(1, 1 << nt)
            if all(any((f >> j) & 1 and (types[j] >> i) & 1 for j in range(nt)) for i in range(n))]
    return types, fams

def gens(n):
    types, fams = setup(n)
    nt = len(types); P = len(fams); W = (P + 63) // 64
    farr = np.array(fams, dtype=np.int64)
    def pack(bits):
        bits = np.concatenate([bits.astype(np.uint8), np.zeros(W * 64 - P, dtype=np.uint8)])
        return np.packbits(bits, bitorder="little").view(np.uint64)
    G = np.zeros((n, nt, W), dtype=np.uint64)
    for i in range(n):
        for j, T in enumerate(types):
            if (T >> i) & 1:
                G[i, j] = pack((farr >> j) & 1)
    return types, fams, G, pack

def famsize(fams):
    return np.array([bin(f).count("1") for f in fams])

def free_generic(n, cap=10**6):
    """bit-planes (N, 2^n-1, W) of the free algebra F_V(n) of the variety of all F_k (closed for n <= 3)"""
    types, fams, G, pack = gens(n)
    C = Closure(len(types), G.shape[2], cap); C.add_many(G); C.close(verbose=False)
    return C.M[:C.n]

if __name__ == "__main__":
    n = int(sys.argv[1]); cap = int(sys.argv[2]) if len(sys.argv) > 2 else 10**6
    types, fams, G, pack = gens(n)
    C = Closure(len(types), G.shape[2], cap)
    C.add_many(G)
    ok = C.close()
    print(f"n={n}: {len(fams)} generic valuations; free algebra of the variety of all F_k has size {C.n}",
          "(closed)" if ok else "(CAPPED)")
    fs = famsize(fams)
    M = C.M[:C.n]
    for k in range(1, len(types) + 1):
        mask = pack(fs <= k)
        R = M & mask
        print(f"   k={k}: |F_V(F_k)({n})| = {len({R[i].tobytes() for i in range(C.n)})}")
