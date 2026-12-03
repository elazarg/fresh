"""Exhaustive checks of 'not persistent => two different final digests (as multisets)' in three more families.

usage: census2.py unary | ab3 | abc2
"""
import sys, time
from itertools import combinations, product
from digest import *

def shortest_witness(rules, strings):
    for w in strings:
        if len(final_digests(w, rules)) > 1:
            return w
    return None

mode = sys.argv[1]
t0 = time.time()
if mode == "unary":
    # a unary system is determined by the down-closed set of minimal (p,q); enumerate all subsets of
    # {(a^p,a^q): 1<=p,q<=4} (65535 systems), strings a^n, n<=30
    P = [(p, q) for p in range(1, 5) for q in range(1, 5)]
    seen = {}
    for mask in range(1, 1 << len(P)):
        S = [P[t] for t in range(len(P)) if mask >> t & 1]
        mins = tuple(sorted(x for x in S if not any(y != x and y[0] <= x[0] and y[1] <= x[1] for y in S)))
        seen[mins] = 1
    npers = nnon = 0; worst = 0; bad = []
    for mins in seen:
        rules = [("a" * p, "a" * q) for p, q in mins]
        ok, _ = persistent(rules)
        if ok:
            npers += 1; continue
        nnon += 1
        w = shortest_witness(rules, ("a" * n for n in range(2, 31)))
        if w is None: bad.append(mins)
        else: worst = max(worst, len(w))
    print(f"unary, p,q<=4: {len(seen)} distinct systems, {npers} persistent, {nnon} not; without multiset witness up to a^30: {bad}; longest shortest witness {worst}")
else:
    A, K, N = ("ab", 3, 11) if mode == "ab3" else ("abc", 2, 8)
    R = all_rules(A, K, K)
    STR = list(words(A, 2, N))
    for size in (1, 2):
        npers = nnon = 0; bad = []; hist = {}
        for rules in combinations(R, size):
            ok, _ = persistent(rules)
            if ok:
                npers += 1; continue
            nnon += 1
            w = shortest_witness(rules, STR)
            if w is None: bad.append(rules)
            else: hist[len(w)] = hist.get(len(w), 0) + 1
        print(f"{A} radius<={K} size {size}: persistent {npers}, not {nnon}, shortest-witness lengths {dict(sorted(hist.items()))}, "
              f"no witness up to length {N}: {len(bad)} {[show(b) for b in bad[:10]]}  [{time.time()-t0:.0f}s]", flush=True)
