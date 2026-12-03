"""Is Int(D_2) generated as an ALGEBRA by valuation-normalised products of minterm binomials
C(m0,i)C(m1,j)C(m2,k)/2^nu ?  Work mod 2 with bitmask value vectors on N-bit points."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import sys
from math import comb
import saturate as S
from gentest import gbinom, v2

def run(d, N, maxgen=None):
    pts = S.points(2, N)
    tri = [(-1 - p[0] - p[1], p[0], p[1]) for p in pts]
    gens = {}   # degree -> list of masks
    for tot in range(1, d + 1):
        gens[tot] = []
        if maxgen and tot > maxgen: continue
        for i in range(tot + 1):
            for j in range(tot + 1 - i):
                k = tot - i - j
                vals = [gbinom(t[0], i) * gbinom(t[1], j) * gbinom(t[2], k) for t in tri]
                nu = min(v2(x) for x in vals)
                gens[tot].append(sum(1 << t for t, x in enumerate(vals) if (x >> nu) & 1))
    allones = (1 << len(pts)) - 1
    basis = {}
    span = {0: [allones]}   # independent vectors first appearing at each degree
    def add(mask):
        m0 = mask
        while mask:
            low = mask & -mask
            if low in basis: mask ^= basis[low]
            else:
                basis[low] = mask; return m0
        return None
    add(allones)
    rank = 1
    for tot in range(1, d + 1):
        new = []
        # products g * (element of span_{tot-e})
        for e in range(1, tot + 1):
            for g in gens[e]:
                for f in span[tot - e]:
                    r = add(g & f)
                    if r is not None: new.append(r)
        span[tot] = new
        rank += len(new)
        print(tot, rank, comb(tot + 2, 2), "OK" if rank == comb(tot + 2, 2) else "DEFICIT", flush=True)

if __name__ == "__main__":
    d, N = int(sys.argv[1]), int(sys.argv[2])
    run(d, N, int(sys.argv[3]) if len(sys.argv) > 3 else None)
