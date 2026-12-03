"""Which value sizes are needed as test values in F_k?  usage: valueclasses.py k n [cap]
For each set Z of allowed cardinalities: number of distinct restrictions of the (portion of the) free algebra
to valuations whose values all have cardinality in Z."""
import sys, itertools, numpy as np
from free import free
k, n = int(sys.argv[1]), int(sys.argv[2]); cap = int(sys.argv[3]) if len(sys.argv) > 3 else 10**6
C, pts, ok = free(k, n, cap, verbose=False)
N = C.n; M = C.M[:N]; W = C.W; P = len(pts)
card = np.array([bin(v).count("1") for v in range(256)])
print(f"k={k} n={n}: {N} operations", "(whole free algebra)" if ok else "(breadth-first portion)")
for r in range(1, k + 1):
    for Z in itertools.combinations(range(1, k + 1), r):
        good = np.isin(card[pts], Z).all(axis=1)
        mask = np.packbits(np.concatenate([good, np.zeros(W * 64 - P, dtype=bool)]).astype(np.uint8), bitorder="little").view(np.uint64)
        R = M & mask
        print(f"   sizes {Z}: {len({R[i].tobytes() for i in range(N)})}")
