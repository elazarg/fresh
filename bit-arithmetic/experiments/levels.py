"""dim( Fil_d  ∩  Lev_N ): mod-2 reductions of integer-valued polys of degree<=d on D_2
that depend only on the lowest N bit positions."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import sys, itertools
from math import comb
import saturate as S

def run(m, d, Nbits):
    pts = S.points(m, Nbits)
    idx = S.multi_indices(m, d)
    # re-run the saturation but keep value vectors
    cols = []; piv = {}; degs = []
    for k, i in enumerate(idx):
        v = [1] * len(pts)
        for c in range(m):
            if i[c]:
                v = [x * comb(p[c], i[c]) for x, p in zip(v, pts)]
        while True:
            mask = sum(1 << t for t, x in enumerate(v) if x & 1)
            used = []; mm = mask
            while mm:
                low = mm & -mm
                if low in piv:
                    pm, pj = piv[low]; mm ^= pm; used.append(pj)
                else:
                    break
            for j in used:
                v = [x + y for x, y in zip(v, cols[j])]
            if mm:
                piv[mm & -mm] = (mm, k); break
            v = [x // 2 for x in v]
        cols.append(v); degs.append(sum(i))
    masks = [sum(1 << t for t, x in enumerate(v) if x & 1) for v in cols]
    # points are ordered by itertools.product over positions 0..N-1; position 0 is the slowest index.
    # level-N functions: constant on classes of equal first N colours.
    res = {}
    for N in range(0, Nbits + 1):
        block = (m + 1) ** (Nbits - N)
        nblocks = (m + 1) ** N
        # constraint: f(pt) == f(first pt in block): build linear functionals; compute dims by
        # row-reducing the functions restricted to "differences"
        def diffvec(mask):
            out = 0; bit = 0
            for b in range(nblocks):
                base = (mask >> (b * block)) & 1
                seg = (mask >> (b * block)) & ((1 << block) - 1)
                if base:
                    seg ^= (1 << block) - 1
                out |= seg << (b * block)
            return out
        # dim(Fil_d ∩ Lev_N) = (#cols of degree<=d) - rank(diffvecs of those cols)
        basis = {}
        rank = 0; row = []
        cnt = 0; cur = 0
        for k, mk in enumerate(masks):
            if degs[k] != cur:
                row.append(cnt - rank); cur = degs[k]
            cnt += 1
            x = diffvec(mk)
            while x:
                low = x & -x
                if low in basis:
                    x ^= basis[low]
                else:
                    basis[low] = x; rank += 1; break
        row.append(cnt - rank)
        res[N] = row
    return res

if __name__ == "__main__":
    m, d, Nbits = map(int, sys.argv[1:4])
    res = run(m, d, Nbits)
    for N, row in res.items():
        inc = [row[0]] + [row[i] - row[i - 1] for i in range(1, len(row))]
        print(f"N={N}: cumulative {row}\n      new per degree {inc}")
