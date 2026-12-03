"""Nested product-form valuation orderings:  lines a_0, a_1, ... and on line i a sequence
b_{i,0}, b_{i,1}, ... (disjoint from a_i) such that  P_d = {(a_i, b_{i,j}) : i + j <= d}  is
universal for every d.  For Z_2^2 the grid (i, j) is one; candidates.grid_pdep (a_i = i,
b_{i,j} = j-th number disjoint from i) fails at d = 4.  Depth-first search, smallest values first.
usage: nestedgrid.py dmax bits [node limit]"""
import sys
from core import *

def search(B, dmax, bits, limit=2 * 10**6):
    nk = [B.n(k) for k in range(dmax + 1)]
    cache = {}
    def sig(p):
        if p not in cache:
            cache[p] = pack_rows(B.sig(p).reshape(1, -1))[0]
        return cache[p]
    lines = []          # a_i
    rows = []           # rows[i] = list of b's on line i
    nodes = 0
    best = 0
    def stage(d, i, basis, mask):
        """place the new point of line i (i = d: new line) at stage d"""
        nonlocal nodes, best
        if i > d:
            best = max(best, d)
            if d == dmax:
                return True
            m2 = (1 << nk[d + 1]) - 1
            nb = {}
            for li, a in enumerate(lines):
                for b in rows[li]:
                    x = sig((a, b)) & m2
                    while x:
                        low = x & -x
                        if low in nb:
                            x ^= nb[low]
                        else:
                            nb[low] = x
                            break
            return stage(d + 1, 0, nb, m2)
        cands = []
        if i == d:
            for a in range(1 << bits):
                if a not in lines:
                    cands += [(a, b) for b in range(1 << bits) if a & b == 0]
        else:
            a = lines[i]
            cands = [(a, b) for b in range(1 << bits) if a & b == 0 and b not in rows[i]]
        for (a, b) in cands:
            nodes += 1
            if nodes > limit:
                raise TimeoutError
            x = sig((a, b)) & mask
            while x:
                low = x & -x
                if low in basis:
                    x ^= basis[low]
                else:
                    break
            if not x:
                continue
            nb = dict(basis); nb[x & -x] = x
            if i == d:
                lines.append(a); rows.append([b])
            else:
                rows[i].append(b)
            if stage(d, i + 1, nb, mask):
                return True
            if i == d:
                lines.pop(); rows.pop()
            else:
                rows[i].pop()
        return False
    sys.setrecursionlimit(100000)
    try:
        ok = stage(0, 0, {}, 1)
    except TimeoutError:
        ok = None
    return ok, list(lines), [list(r) for r in rows], nodes, best

if __name__ == "__main__":
    dmax, bits = int(sys.argv[1]), int(sys.argv[2])
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 2 * 10**6
    B = Basis(2, dmax)
    ok, lines, rows, nodes, best = search(B, dmax, bits, limit)
    print(f"dmax={dmax}, values < 2^{bits}: {ok}; nodes {nodes}; deepest complete degree {best}")
    if ok:
        for a, r in zip(lines, rows):
            print(f"  a={a:3d}: b = {r}")
