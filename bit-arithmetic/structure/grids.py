"""Triangular grids on parallel lines (the classical unisolvent configuration).

A set of C(d+2,2) points of D_2 is a triangular grid in direction 'a' if it lies on lines
a = a_0, ..., a = a_d carrying d+1, d, ..., 1 of its points (over Q such a set is always
unisolvent for degree d; it is the classical configuration).  The j-th-number-disjoint-from-i
grid of candidates.py is one.  Question: is some universal set of degree d such a grid?

V_d consists of functions of the first n digits (n = least level with full level-table row up to
d), so only the residues mod 2^n matter: a universal set has C(d+2,2) distinct residues, lines
a = const fall into 2^n residue lines S (S = set of positions of colour 1), and several lines may
share a residue line.  So the question is: is there a load vector (l_S) that splits {d+1,...,1}
into groups summing to l_S, and a universal set with l_S residues on residue line S?  By Rado's
theorem the latter holds iff  rank(V_d on the union of the residue lines in X) >= sum_{S in X} l_S
for every set X of residue lines.  Exhaustive.   usage: grids.py d n
"""
import sys
from itertools import product
import numpy as np
from core import *

def run(d, n, colour=1):
    B = Basis(2, max(d, 8))
    N = B.n(d)
    pts = all_points(2, n)
    par = B.evaluate(pts)[:, :N]
    assert rank_mat(par) == N, "n too small: V_d is not faithful on n-digit points"
    rows = pack_rows(par)
    def key(p):               # positions of the chosen colour
        return p[colour - 1] if colour else ((1 << n) - 1) & ~(p[0] | p[1])
    lines = {}
    for p, x in zip(pts, rows):
        lines.setdefault(key(p), []).append(x)
    names = sorted(lines)
    m = len(names)
    size = [len(lines[s]) for s in names]
    # rank of every union of residue lines
    rho = [0] * (1 << m)
    for X in range(1, 1 << m):
        rho[X] = rank2([x for i in range(m) if (X >> i) & 1 for x in lines[names[i]]])
    # achievable load vectors: assign parts d+1, d, ..., 1 to residue lines
    loads = {tuple([0] * m)}
    for part in range(d + 1, 0, -1):
        new = set()
        for L in loads:
            for i in range(m):
                if L[i] + part <= min(size[i], rho[1 << i]):
                    M = list(L); M[i] += part; new.add(tuple(M))
        loads = new
    good = []
    for L in loads:
        if all(rho[X] >= sum(L[i] for i in range(m) if (X >> i) & 1) for X in range(1, 1 << m)):
            good.append(L)
    return names, size, len(loads), good

if __name__ == "__main__":
    d, n = int(sys.argv[1]), int(sys.argv[2])
    for colour in (1, 2, 0):
        names, size, nl, good = run(d, n, colour)
        print(f"d={d}, lines of constant minterm {colour}: {len(names)} residue lines of sizes {size}; "
              f"{nl} load vectors; realisable by a universal set: {len(good)}")
        for L in good[:3]:
            print("    e.g. loads", dict((names[i], L[i]) for i in range(len(L)) if L[i]))
