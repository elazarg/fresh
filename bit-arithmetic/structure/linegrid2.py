"""exhaustive version of linegrid.py: all line sequences (a_0..a_d), a_i < abound, such that every
prefix grid with b-values 'first numbers disjoint from a_i' is universal; counts per depth."""
import sys
from core import *
from candidates import pdep

dmax, abound = int(sys.argv[1]), int(sys.argv[2])
B = Basis(2, max(dmax, 8))
nk = [B.n(k) for k in range(dmax + 1)]
cache = {}
def sig(a, j):
    if (a, j) not in cache:
        b = pdep(j, lambda pos: not (a >> pos) & 1)
        cache[(a, j)] = pack_rows(B.sig((a, b)).reshape(1, -1))[0]
    return cache[(a, j)]
level = [()]
for d in range(dmax + 1):
    mask = (1 << nk[d]) - 1
    new = []
    for seq in level:
        for a in range(abound):
            if a in seq:
                continue
            s = seq + (a,)
            rows = [sig(s[i], j) & mask for i in range(d + 1) for j in range(d + 1 - i)]
            if rank2(rows) == nk[d]:
                new.append(s)
    print(f"d={d}: {len(new)} line sequences" + (f", e.g. {new[:6]}" if new else ""), flush=True)
    level = new
    if not new:
        break
