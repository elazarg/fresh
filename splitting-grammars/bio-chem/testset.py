"""Test-set bound for order-independence (Theorem A, corollary).

A system of radius k (all |l|,|r| <= k) has a unique final cut set on every string iff it has one on every
string of length <= 3k-1.  Here: (1) the bound is attained for k = 2,3,4 by single rules;
(2) cross-check on random systems that 'no conflict up to length 3k-1' agrees with brute force on longer strings.
"""
import random, sys
from digest import *

def shortest_conflict_len(rules):
    L = [len(c) for c, i, j in critical_overlaps(rules) if not enabled_given(i, {j}, windows(c, rules)[i])]
    return min(L) if L else None

for k in (2, 3, 4):
    best = (0, None)
    for l in words("ab", 1, k):
        for r in words("ab", 1, k):
            m = shortest_conflict_len([(l, r)])
            if m and m > best[0]:
                best = (m, (l, r))
    print(f"k={k}: longest shortest-conflict string over single rules on {{a,b}}: {best[0]} (3k-1 = {3*k-1}), rule {best[1][0]}|{best[1][1]}")

rnd = random.Random(7)
R = all_rules("ab", 3, 3)
bad = 0
for t in range(1500):
    rules = rnd.sample(R, rnd.randint(1, 5))
    ok, _ = persistent(rules)
    short = all(conflict_in(w, rules) is None for w in words("ab", 2, 8))
    longer = all(len(final_cutsets(w, rules)) == 1 for w in words("ab", 9, 10))
    if not (ok == short and (not ok or longer)):
        bad += 1
print("random radius-3 systems: 1500 checked; disagreements between criterion, strings<=8, and unique final cut set on lengths 9-10:", bad)
