"""Search for a SELF-SIMILAR valuation ordering of D_2.

A sequence p_0 = 0, p_1, p_2, ... of distinct points is a valuation ordering (refining degree) if
its first C(d+2,2) terms are universal for every d.  It is self-similar if, for each colour c, the
subsequence of points whose lowest digit is c is  c.p_0, c.p_1, c.p_2, ...  (c.q = e_c + 2q); this
is the several-variable analogue of Bhargava's merge of p-orderings of residue classes.  Such a
sequence is determined by its class word w(n) = lowest digit of p_n:
        p_n = w(n) . p_k,   k = #{m < n : w(m) = w(n)}.
Depth-first search over class words (letters tried in the given order), pruned by the certified
F_2 independence test.  usage: selfsim.py dmax [letter order, e.g. 012] [node limit]
"""
import sys
import numpy as np
from core import *

def search(B, dmax, letters=(0, 1, 2), limit=10**7, verbose=True):
    nk = [B.n(k) for k in range(dmax + 1)]
    Ms = [[int("".join("1" if x else "0" for x in row[::-1]), 2) for row in B.M[c]] for c in range(3)]
    def apply(c, s):
        out = 0
        for i, row in enumerate(Ms[c]):
            if bin(row & s).count("1") & 1:
                out |= 1 << i
        return out
    sig0 = int("".join("1" if x else "0" for x in B.sig0[::-1]), 2)
    seq = [()]
    sigs = [sig0]
    word = [0]
    cnt = [1, 0, 0]
    nodes = 0
    best = 0
    # echelon bases per block are rebuilt at block start
    sys.setrecursionlimit(100000)
    def degree_of(n):
        return next(k for k in range(dmax + 1) if n < nk[k])
    def build(n, d):
        mask = (1 << nk[d]) - 1
        basis = {}
        for s in sigs[:n]:
            x = s & mask
            while x:
                low = x & -x
                if low in basis:
                    x ^= basis[low]
                else:
                    basis[low] = x
                    break
            else:
                return None
        return basis
    def rec(n, basis):
        nonlocal nodes, best
        if n == nk[dmax]:
            return True
        d = degree_of(n)
        if n == nk[d - 1]:
            basis = build(n, d)
            assert basis is not None
            if d - 1 > best:
                best = d - 1
                if verbose:
                    print(f"  reached degree {best} after {nodes} nodes", file=sys.stderr, flush=True)
        mask = (1 << nk[d]) - 1
        for c in letters:
            k = cnt[c]
            if k >= n:
                continue
            nodes += 1
            if nodes > limit:
                raise TimeoutError
            s = apply(c, sigs[k])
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
            seq.append((c,) + seq[k]); sigs.append(s); word.append(c); cnt[c] += 1
            if rec(n + 1, nb):
                return True
            seq.pop(); sigs.pop(); word.pop(); cnt[c] -= 1
        return False
    try:
        ok = rec(1, None)
    except TimeoutError:
        ok = None
    return ok, word[:], seq[:], nodes, best

if __name__ == "__main__":
    dmax = int(sys.argv[1])
    letters = tuple(int(x) for x in sys.argv[2]) if len(sys.argv) > 2 else (0, 1, 2)
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 10**7
    B = Basis(2, dmax)
    ok, word, seq, nodes, best = search(B, dmax, letters, limit)
    print(f"dmax={dmax} letters={letters}: result {ok}, nodes {nodes}, deepest complete degree {best}")
    if ok:
        print("class word:", "".join(map(str, word)))
        nk = [B.n(k) for k in range(dmax + 1)]
        for k in range(dmax + 1):
            lo = nk[k - 1] if k else 0
            print(k, " ".join("".join(map(str, s)) or "e" for s in seq[lo:nk[k]]))
