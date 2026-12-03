"""Twisted self-similar valuation orderings, block-level search (to find deep examples).

Same objects as selfsim2.py, but the search chooses, for each degree block, only HOW MANY points
of each class are added (x_0,x_1,x_2), and orders the block by a fixed rule:
   'class'  : class 0 first, then 1, then 2          'parent' : by parent index, then class
   'rclass' : class 2,1,0
This is not exhaustive over orderings, so a failure proves nothing; a success is an explicit
self-similar ordering (certified by the F_2 criterion block by block).
usage: selfsim3.py dmax rule [twist as three permutations e.g. 012,012,021] [node limit]
"""
import sys
from itertools import permutations
import numpy as np
from core import *

S3 = list(permutations(range(3)))
IDX = {s: i for i, s in enumerate(S3)}
def compose(s, t):
    return tuple(s[t[x]] for x in range(3))

def search(B, dmax, twist, rule, limit=200000, verbose=False):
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
        return int("".join("1" if x else "0" for x in v[:N][::-1]), 2)
    cs = [const_sig(c) for c in range(3)]
    ID = IDX[(0, 1, 2)]
    comp = [[IDX[compose(s, twist[c])] for s in S3] for c in range(3)]
    sigs = [[cs[s[0]] for s in S3]]
    word = [0]
    blocks = [(1, 0, 0)]
    cnt = [1, 0, 0]
    nodes = 0
    best = (0, None)
    def rec(d):
        nonlocal nodes, best
        if d > dmax:
            return True
        n0 = nk[d - 1]
        mask = (1 << nk[d]) - 1
        base = {}
        for sg in sigs:
            x = sg[ID] & mask
            while x:
                low = x & -x
                if low in base:
                    x ^= base[low]
                else:
                    base[low] = x
                    break
        for x0 in range(d + 1, -1, -1):
            for x1 in range(d + 1 - x0, -1, -1):
                x2 = d + 1 - x0 - x1
                xs = (x0, x1, x2)
                nodes += 1
                if nodes > limit:
                    raise TimeoutError
                # the block as (class, parent index) in the chosen order
                items = [(c, cnt[c] + t) for c in range(3) for t in range(xs[c])]
                if rule == "parent":
                    items.sort(key=lambda it: (it[1], it[0]))
                elif rule == "rclass":
                    items.sort(key=lambda it: (-it[0], it[1]))
                # parents must already exist when the point is placed
                ok = True
                basis = dict(base)
                added = 0
                for pos, (c, k) in enumerate(items):
                    if k >= len(sigs):
                        ok = False; break
                    s = apply(c, sigs[k][comp[c][ID]])
                    x = s & mask
                    while x:
                        low = x & -x
                        if low in basis:
                            x ^= basis[low]
                        else:
                            break
                    if not x:
                        ok = False; break
                    basis[x & -x] = x
                    new = [s if i == ID else apply(sg[c], sigs[k][comp[c][i]]) for i, sg in enumerate(S3)]
                    sigs.append(new); word.append(c); added += 1
                if ok:
                    for c in range(3):
                        cnt[c] += xs[c]
                    blocks.append(xs)
                    if d > best[0]:
                        best = (d, list(blocks))
                        if verbose:
                            print(f"   degree {d} reached, nodes {nodes}", file=sys.stderr, flush=True)
                    if rec(d + 1):
                        return True
                    blocks.pop()
                    for c in range(3):
                        cnt[c] -= xs[c]
                for _ in range(added):
                    sigs.pop(); word.pop()
        return False
    sys.setrecursionlimit(10000)
    try:
        ok = rec(1)
    except TimeoutError:
        ok = None
    return ok, "".join(map(str, word)), list(blocks), nodes, best

if __name__ == "__main__":
    dmax = int(sys.argv[1]); rule = sys.argv[2]
    B = Basis(2, dmax)
    if len(sys.argv) > 3 and sys.argv[3] != "all":
        twists = [tuple(tuple(int(ch) for ch in part) for part in sys.argv[3].split(","))]
    else:
        twists = [(a, b, c) for a in S3 if a[0] == 0 for b in S3 for c in S3]
    limit = int(sys.argv[4]) if len(sys.argv) > 4 else 20000
    for tw in twists:
        ok, word, blocks, nodes, best = search(B, dmax, tw, rule, limit)
        name = ",".join("".join(map(str, t)) for t in tw)
        if ok:
            print(f"twist {name} rule {rule}: FOUND to degree {dmax}; block counts {blocks}; word {word}", flush=True)
        else:
            print(f"twist {name} rule {rule}: {'exhausted' if ok is False else 'node limit'}; best degree {best[0]}", flush=True)
