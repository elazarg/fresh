"""Transfer test (KFOL intro: reset terms <-> antimatroids; here: cut orders <-> antimatroids).

For a string w and a final cut set F:
  (H) every subset of a reachable cut set is reachable (reachable cut sets form a simplicial complex);
  (A) the family  T_F = { F \\ S : S a state from which F can still be reached }  contains the empty set, is closed
      under union and is accessible, i.e. it is an antimatroid on F; the cut orders that produce F are exactly
      the reversed maximal chains of T_F.
"""
import random
from itertools import combinations
from digest import *

rnd = random.Random(9); R = all_rules("ab", 3, 3)
nH = nA = badH = badA = 0
for trial in range(400):
    rules = rnd.sample(R, rnd.randint(1, 5))
    for w in rnd.sample(list(words("ab", 4, 10)), 5):
        W = windows(w, rules)
        reach = reachable_cutsets(w, rules)
        nH += 1
        if any(frozenset(S - {x}) not in reach for S in reach for x in S):
            badH += 1
        for F in final_cutsets(w, rules):
            # states S subset of F from which F is reachable: backward search from F
            co = {F}; stack = [F]
            while stack:
                S = stack.pop()
                for x in S:
                    S2 = S - {x}
                    if S2 not in co and enabled_given(x, S2, W[x]):
                        co.add(S2); stack.append(S2)
            T = {F - S for S in co}
            nA += 1
            ok = frozenset() in T and all((a | b) in T for a in T for b in T) and all(any((t - {x}) in T for x in t) for t in T if t)
            if not ok: badA += 1
print(f"(H) reachable cut sets hereditary: {nH} strings, failures {badH}")
print(f"(A) antimatroid of each final cut set: {nA} final cut sets, failures {badA}")
