"""Twisted self-similar valuation orderings: exhaustive search over all 72 types.

Type (t0,t1,t2), t_c in S_3 (permutations of the colours, acting on every digit of a colour
string), t0(0) = 0:   the points with lowest digit c are, in order,  c.t_c(p_0), c.t_c(p_1), ...
with p_0 = 0.  Points are allowed to be 2-adic (strings ending in 1^omega or 2^omega), which is
needed for twists that move colour 0.  (1,1,1) is the untwisted case of selfsim.py.
By S_3-symmetry this also covers orderings starting at the other two constant strings.
usage: selfsim2.py dmax [node limit per type] [one twist, e.g. 012,012,021]
"""
import sys
from itertools import permutations
import numpy as np
from core import *

S3 = list(permutations(range(3)))
def compose(s, t):            # (s o t)(x) = s[t[x]]
    return tuple(s[t[x]] for x in range(3))
IDX = {s: i for i, s in enumerate(S3)}

def search(B, dmax, twist, limit, rng=None):
    nk = [B.n(k) for k in range(dmax + 1)]
    N = nk[dmax]
    Ms = [[int("".join("1" if x else "0" for x in row[:N][::-1]), 2) for row in B.M[c][:N]] for c in range(3)]
    def apply(c, s):
        out = 0
        for i, row in enumerate(Ms[c]):
            if bin(row & s).count("1") & 1:
                out |= 1 << i
        return out
    def const_sig(c):
        v = B.sig0.astype(np.int64)
        for _ in range(4 * dmax + 40):
            v = (B.M[c].astype(np.int64) @ v) & 1
        w = (B.M[c].astype(np.int64) @ v) & 1
        assert (v == w).all()
        return int("".join("1" if x else "0" for x in v[:N][::-1]), 2)
    cs = [const_sig(c) for c in range(3)]
    # sigs[n][i] = sig(S3[i](p_n))
    sigs = [[cs[s[0]] for s in S3]]
    cnt = [1, 0, 0]
    word = [0]
    nodes = 0
    best = 0
    comp = [[IDX[compose(s, twist[c])] for s in S3] for c in range(3)]
    ID = IDX[(0, 1, 2)]
    def build(n, d):
        mask = (1 << nk[d]) - 1
        basis = {}
        for sg in sigs[:n]:
            x = sg[ID] & mask
            while x:
                low = x & -x
                if low in basis:
                    x ^= basis[low]
                else:
                    basis[low] = x
                    break
        return basis
    def rec(n, basis):
        nonlocal nodes, best
        if n == N:
            return True
        d = next(k for k in range(dmax + 1) if n < nk[k])
        if n == nk[d - 1]:
            basis = build(n, d)
            best = max(best, d - 1)
        mask = (1 << nk[d]) - 1
        order = [0, 1, 2]
        if rng is not None:
            rng.shuffle(order)
        for c in order:
            k = cnt[c]
            if k >= n:
                continue
            nodes += 1
            if nodes > limit:
                raise TimeoutError
            s = apply(c, sigs[k][comp[c][ID]])
            x = s & mask
            while x:
                low = x & -x
                if low in basis:
                    x ^= basis[low]
                else:
                    break
            if not x:
                continue
            nb = dict(basis)
            nb[x & -x] = x
            new = [None] * 6
            for i, sg in enumerate(S3):
                new[i] = s if i == ID else apply(sg[c], sigs[k][comp[c][i]])
            sigs.append(new); word.append(c); cnt[c] += 1
            if rec(n + 1, nb):
                return True
            sigs.pop(); word.pop(); cnt[c] -= 1
        return False
    sys.setrecursionlimit(100000)
    try:
        ok = rec(1, None)
    except TimeoutError:
        ok = None
    return ok, "".join(map(str, word)), nodes, best

if __name__ == "__main__":
    dmax = int(sys.argv[1])
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 3 * 10**6
    B = Basis(2, max(dmax, 8))
    summary = {}
    only = None
    if len(sys.argv) > 3:
        only = tuple(tuple(int(ch) for ch in part) for part in sys.argv[3].split(","))
    for t0 in S3:
        if t0[0] != 0:
            continue
        for t1 in S3:
            for t2 in S3:
                if only and (t0, t1, t2) != only:
                    continue
                ok, word, nodes, best = search(B, dmax, (t0, t1, t2), limit)
                res = {True: "EXISTS to dmax", False: "none", None: "undecided (node limit)"}[ok]
                print(f"twist {t0}{t1}{t2}: {res}; deepest complete degree {best}; nodes {nodes}"
                      + (f"; word {word}" if ok else ""), flush=True)
                summary[res] = summary.get(res, 0) + 1
    print("summary:", summary)
