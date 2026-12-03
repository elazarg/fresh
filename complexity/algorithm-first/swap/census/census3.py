"""Follow-up lead (continued): all sets of up to three swap rules on three letters.

On three letters a set of rules fails to be jointly tree-like exactly when each of the
three splits {a}|{b,c} is broken by some rule, so minimal such sets have at most three
rules.  Both properties (universal; not tree-like) can only be gained by adding rules,
so checking all singles, pairs and triples settles every set of rules on three letters.

Run:  .venv/bin/python -B complexity/algorithm-first/swap/census/census3.py
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rules import all_rules
from rule_sets import gadgets
from sets_criterion import tree_like

rules = list(all_rules(3))
uni = {}
counts = {1: [0, 0], 2: [0, 0], 3: [0, 0]}
clashes = []
for k in (1, 2, 3):
    for combo in itertools.combinations(range(len(rules)), k):
        if any(uni.get(sub) for j in range(1, k) for sub in itertools.combinations(combo, j)):
            u = True  # a subset already has the gadgets
        else:
            u = gadgets([rules[i] for i in combo], 3) is not None
        uni[combo] = u
        t = tree_like(tuple(rules[i] for i in combo), range(3))
        counts[k][u] += 1
        if u == t:
            clashes.append(combo)
    print(f"sets of {k} rule(s) on three letters: {counts[k][1]} universal, {counts[k][0]} not; "
          f"disagreements with 'not jointly tree-like' so far: {len(clashes)}", flush=True)
for combo in clashes[:10]:
    print("   clash:", [sorted(rules[i]) for i in combo])
print("ALL PASS" if not clashes else "FAIL")
