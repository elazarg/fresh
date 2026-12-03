"""Closed-form candidates for universal sets, tested with the certified F_2 criterion.
usage: candidates.py dmax"""
import sys
import numpy as np
from core import *

def pdep(j, mask_free):
    """deposit the bits of j into the positions where mask_free(pos) is true (lowest first)"""
    out = 0; pos = 0
    while j:
        while not mask_free(pos):
            pos += 1
        if j & 1:
            out |= 1 << pos
        j >>= 1; pos += 1
    return out

def grid_pdep(d):
    """(i, j-th natural number disjoint from i), i + j <= d"""
    return [(i, pdep(j, lambda pos, i=i: not (i >> pos) & 1)) for i in range(d + 1) for j in range(d + 1 - i)]

def concat(d):
    return [(i, j << i.bit_length()) for i in range(d + 1) for j in range(d + 1 - i)]

def base3_prefix(d):
    N = (d + 1) * (d + 2) // 2
    out = []
    for n in range(N):
        s = []
        while n:
            s.append(n % 3); n //= 3
        out.append(tuple(sum(1 << k for k, c in enumerate(s) if c == col) for col in (1, 2)))
    return out

def interleave(d):
    """i on even positions, j on odd positions"""
    sp = lambda x, off: sum(((x >> k) & 1) << (2 * k + off) for k in range(x.bit_length()))
    return [(sp(i, 0), sp(j, 1)) for i in range(d + 1) for j in range(d + 1 - i)]

CANDS = {"grid_pdep": grid_pdep, "concat": concat, "base3_prefix": base3_prefix, "interleave": interleave}

if __name__ == "__main__":
    dmax = int(sys.argv[1])
    B = Basis(2, dmax)
    for name, f in CANDS.items():
        res = []
        for d in range(1, dmax + 1):
            P = f(d)
            assert len(set(P)) == B.n(d) and all(a & b == 0 for a, b in P)
            rk = rank_on(B, P, d)
            res.append(B.n(d) - rk)
        print(f"{name:14s} rank deficit for d=1..{dmax}: {res}")
