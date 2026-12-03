"""Canonical (greedy) universal sets.  For a total order < on the points of D_2, put
   deg(p) = least d such that ev_p is not in the F_2-span of {ev_q : q < p} on V_d.
Then G_d = {p : deg(p) <= d} is universal for every d (nested), with exactly d+1 points of each
degree.  This prints deg(p) for several natural orders."""
import sys
import numpy as np
from core import *

def greedy_degrees(B, pts):
    """pts in the chosen order; returns list of deg (None if dependent up to B.d)"""
    par = B.evaluate(pts)
    nk = [B.n(k) for k in range(B.d + 1)]
    bases = [dict() for _ in range(B.d + 1)]
    full = [False] * (B.d + 1)
    out = []
    masks = pack_rows(par)
    for p, m in zip(pts, masks):
        deg = None
        for k in range(B.d + 1):
            if full[k]:
                continue
            x = m & ((1 << nk[k]) - 1)
            bs = bases[k]
            while x:
                low = x & -x
                if low in bs:
                    x ^= bs[low]
                else:
                    bs[low] = x
                    break
            if x:
                if deg is None:
                    deg = k
                if len(bs) == nk[k]:
                    full[k] = True
        out.append(deg)
    return out

def base3(p):
    s = to_string(p)
    return 0 if s == "e" else sum(int(ch) * 3 ** j for j, ch in enumerate(s))

ORDERS = {
    "base3": base3,                                   # numeric value of the colour string in base 3
    "mask": lambda p: (p[0] | p[1], p[0]),            # by support mask a|b, then a
    "sum": lambda p: (p[0] + p[1], p[1]),
    "light": lambda p: (bin(p[0] | p[1]).count("1"), p[0] | p[1], p[0]),
}

if __name__ == "__main__":
    d = int(sys.argv[1]); n = int(sys.argv[2]); name = sys.argv[3]
    B = Basis(2, d)
    pts = sorted(all_points(2, n), key=ORDERS[name])
    degs = greedy_degrees(B, pts)
    bydeg = {}
    for p, g in zip(pts, degs):
        bydeg.setdefault(g, []).append(to_string(p))
    for g in sorted(k for k in bydeg if k is not None):
        flag = "" if len(bydeg[g]) == g + 1 else f"   (only {len(bydeg[g])} of {g+1} found among {n}-digit points)"
        print(g, " ".join(bydeg[g]), flag)
    print("unused points:", len(bydeg.get(None, [])))
