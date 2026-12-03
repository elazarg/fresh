"""Same as algtest but generators are normalised products of binomials in ALL bitwise expressions:
m0,m1,m2 and their complements (-1-m_c) = unions of two minterms."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import sys, itertools
from math import comb
import saturate as S
from gentest import gbinom, v2

def comps(tot, parts):
    if parts == 1:
        yield (tot,); return
    for i in range(tot + 1):
        for rest in comps(tot - i, parts - 1):
            yield (i,) + rest

def run(d, N, maxgen):
    pts = S.points(2, N)
    forms = []
    for p in pts:
        m = (-1 - p[0] - p[1], p[0], p[1])
        forms.append(m + tuple(-1 - x for x in m))
    nf = 6
    gens = {}
    allones = (1 << len(pts)) - 1
    basis = {}
    def add(mask):
        m0 = mask
        while mask:
            low = mask & -mask
            if low in basis: mask ^= basis[low]
            else:
                basis[low] = mask; return m0
        return None
    add(allones)
    span = {0: [allones]}
    rank = 1
    # cache binomial tables
    tab = [[[gbinom(f[c], i) for f in forms] for i in range(maxgen + 1)] for c in range(nf)]
    for tot in range(1, d + 1):
        new = []
        for e in range(1, tot + 1):
            for f in span[tot - e]:
                pass
        # first products of lower generators
        for e in range(1, tot):
            for g in gens.get(e, []):
                for f in span[tot - e]:
                    r = add(g & f)
                    if r is not None: new.append(r)
        gens[tot] = []
        if tot <= maxgen and rank + len(new) < comb(tot + 2, 2):
            for idx in comps(tot, nf):
                vals = [1] * len(pts)
                for c in range(nf):
                    if idx[c]:
                        vals = [x * y for x, y in zip(vals, tab[c][idx[c]])]
                nu = min(v2(x) for x in vals)
                mask = sum(1 << t for t, x in enumerate(vals) if (x >> nu) & 1)
                r = add(mask)
                if r is not None:
                    new.append(r); gens[tot].append(mask)
                    print("   new generator", idx, "nu", nu)
        span[tot] = new
        rank += len(new)
        print(tot, rank, comb(tot + 2, 2), "OK" if rank == comb(tot + 2, 2) else "DEFICIT", flush=True)

if __name__ == "__main__":
    run(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
