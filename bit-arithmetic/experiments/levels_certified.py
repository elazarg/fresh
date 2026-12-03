"""Level table (NOTES.md section 3) recomputed on a certified lattice.

levels.py saturates on all 7-bit inputs only, which gives a lattice that may be strictly larger
than Int_d.  Here the sample is Light(d, W) (which certifies the lattice, see universal.py)
together with the full grid of Nb-bit inputs (on which 'depends only on the lowest N positions'
is tested).  Residual caveat: a function that looks level-N on the Nb-bit grid could still depend
on positions >= Nb, so entries are upper bounds for the cumulative counts unless stable in Nb."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import sys, itertools
from math import factorial
import universal as U

def run(d, Nb, r=2):
    W = max(2, U.v2(factorial(d)) + 1)
    grid = []
    for col in itertools.product(range(r + 1), repeat=Nb):
        t = [0] * r
        for pos, c in enumerate(col):
            if c: t[c - 1] |= 1 << pos
        grid.append(tuple(t))
    while True:
        light = [p for p in U.light_points(r, d, W) if p not in set(grid)]
        pts = grid + light
        idx, exps, _, cols = U.saturate_on(r, d, pts)
        need = max(U.saturate_on.last_dens) + U.v2(factorial(d))
        if W >= need: break
        W = need
    G = len(grid)
    degs = [sum(i) for i in idx]
    masks = [sum(1 << t for t in range(G) if c[t] & 1) for c in cols]
    table = {}
    for N in range(0, Nb + 1):
        block = (r + 1) ** (Nb - N)             # grid is ordered with position 0 slowest
        basis = {}; rank = 0; row = []; cnt = 0; cur = 0
        for k, mk in enumerate(masks):
            if degs[k] != cur:
                row.append(cnt - rank); cur = degs[k]
            cnt += 1
            x = 0
            for b in range((r + 1) ** N):
                seg = (mk >> (b * block)) & ((1 << block) - 1)
                if seg & 1: seg ^= (1 << block) - 1
                x |= seg << (b * block)
            while x:
                low = x & -x
                if low in basis: x ^= basis[low]
                else: basis[low] = x; rank += 1; break
        row.append(cnt - rank)
        table[N] = [row[0]] + [row[i] - row[i - 1] for i in range(1, len(row))]
    return table, W, len(pts)

if __name__ == "__main__":
    d, Nb = int(sys.argv[1]), int(sys.argv[2])
    table, W, npts = run(d, Nb)
    print(f"degree <= {d}, grid {Nb} bits, certified with W = {W}, {npts} sample points")
    for N, row in table.items():
        print(f"N={N}: {row}")
