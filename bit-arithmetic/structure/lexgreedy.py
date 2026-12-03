"""Lex-greedy universal sets (canonical, recursive).

For a subspace U of V_d (rows in the basis b) and a colour order (c1,c2,c3) define
   G(U) = c1.G(T_c1 U)  u  c2.G(T_c2 (U ∩ ker T_c1))  u  c3.G(T_c3 (U ∩ ker T_c1 ∩ ker T_c2)),
   G(<1>) = {0},  G(0) = {}.
|G(U)| = dim U and U is faithfully represented on G(U); G(V_d) is the greedy basis for the
lexicographic order on colour strings (least significant digit first), hence nested in d.
deg(p) := least d with p in G(V_d).
The colour order must start with 0 (then G(<1>) = {0} is consistent with the recursion; for another
first colour c the consistent choice would be the 2-adic point c c c ...).
usage: lexgreedy.py d [colour order, default 012; 0123 selects r = 3]
"""
import sys
import numpy as np
from core import *
import f2

def lex_points(B, U, order=(0, 1, 2), depth=0):
    """list of colour strings (as lists of ints, LSB first) for the subspace U (rref rows)"""
    if len(U) == 0:
        return []
    if len(U) == 1 and U[0, 0] == 1 and not U[0, 1:].any():
        return [[]]
    assert depth < 60
    out = []
    W = U
    for c in order:
        if len(W) == 0:
            break
        img = f2.mul(W, B.M[c])
        R, _ = f2.rref(img)
        out += [[c] + s for s in lex_points(B, R, order, depth + 1)]
        K = f2.kernel(img)
        W = f2.mul(K, W)
    return out

def string_to_point(s, r=2):
    a = [0] * r
    for pos, c in enumerate(s):
        if c:
            a[c - 1] |= 1 << pos
    return tuple(a)

def lex_sets(B, order=(0, 1, 2)):
    I = np.eye(B.N, dtype=np.uint8)
    sets = []
    for k in range(B.d + 1):
        S = lex_points(B, I[:B.n(k)], order)
        sets.append([string_to_point(s, B.r) for s in S])
    return sets

if __name__ == "__main__":
    d = int(sys.argv[1])
    order = tuple(int(x) for x in sys.argv[2]) if len(sys.argv) > 2 else (0, 1, 2)
    r = len(order) - 1
    assert order[0] == 0, "colour 0 must come first: the constants are represented by the point 0"
    B = Basis(r, d)
    sets = lex_sets(B, order)
    prev = set()
    for k, S in enumerate(sets):
        assert len(S) == B.n(k) and is_universal(B, S, k), "not universal?!"
        new = [p for p in S if p not in prev]
        nested = prev <= set(S)
        print(k, "nested" if nested else "NOT NESTED", " ".join(to_string(p) for p in sorted(new, key=lambda p: to_string(p))))
        prev = set(S)
