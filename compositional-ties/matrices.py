"""Enumerate small integer cost matrices (zero diagonal) and decide whether the bare
argmin set composes; compare with optimum-supportedness (OS) and report class counts."""
import sys, itertools
from collections import Counter, defaultdict
from parsimony import analyse
from alg import Blowup

def canon(c):
    k = len(c)
    best = None
    for p in itertools.permutations(range(k)):
        m = tuple(tuple(c[p[i]][p[j]] for j in range(k)) for i in range(k))
        if best is None or m < best:
            best = m
    return best

def run(k, vals, symmetric=False):
    pos = [(i, j) for i in range(k) for j in range(k) if i != j and (not symmetric or i < j)]
    seen = {}
    for choice in itertools.product(vals, repeat=len(pos)):
        c = [[0] * k for _ in range(k)]
        for (i, j), x in zip(pos, choice):
            c[i][j] = x
            if symmetric:
                c[j][i] = x
        # skip matrices that are a multiple of a smaller one
        from math import gcd
        g = 0
        for x in choice:
            g = gcd(g, x)
        if g != 1:
            continue
        cc = canon(c)
        if cc in seen:
            continue
        r = analyse([list(r) for r in cc], cap=30000)
        seen[cc] = (r["bare"], r["OS"], r["u_fn_of_A"], r["n_sets"], r["n_classes"])
    return seen

if __name__ == "__main__":
    k = int(sys.argv[1]); vmax = int(sys.argv[2]); sym = len(sys.argv) > 3 and sys.argv[3] == "sym"
    seen = run(k, range(1, vmax + 1), sym)
    cnt = Counter((v[0], v[1], v[2]) for v in seen.values())
    print(f"k={k} off-diagonal in 1..{vmax} symmetric={sym}: {len(seen)} matrices up to permutation (gcd 1)")
    print("  (bare, OS, u=f(A)) -> count:", dict(cnt))
    print("  bare ones:")
    for c, v in sorted(seen.items()):
        if v[0]:
            tri = all(c[i][j] <= c[i][l] + c[l][j] for i in range(k) for j in range(k) for l in range(k))
            print("   ", c, "sets", v[3], "classes", v[4], "OS", v[1], "triangle-ineq", tri)
    mx = max(seen.items(), key=lambda kv: kv[1][4])
    print("  largest syntactic index:", mx)
