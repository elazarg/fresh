import itertools
from check3 import *
n = 4
none = []
tot = 0
for rows in itertools.product(range(1 << n), repeat=n):
    children = [[j for j in range(n) if r >> j & 1] for r in rows]
    if not accessible(children):
        continue
    tot += 1
    decs = 0
    for part in set_partitions(range(n)):
        cls = {i: bi for bi, B in enumerate(part) for i in B}
        ok = True
        qrows = []
        for B in part:
            sg = {frozenset(cls[j] for j in children[i]) for i in B}
            if len(sg) != 1:
                ok = False
                break
            qrows.append(sg.pop())
        if not ok:
            continue
        q = S([0] * len(part), [{j: 1 for j in r} for r in qrows])
        if len(set(thm3_classes(q))) == len(part):
            decs += 1
            break
    if decs == 0:
        none.append(rows)
from math import factorial
print("accessible labelled (root 0) pictures on 4 nodes:", tot, "; with no decoration:", len(none), "labelled =", len(none) / factorial(3), "up to iso (if rigid)")
afa = [r for r in none if len(set(bisim([[j for j in range(n) if x >> j & 1] for x in r]))) == n]
print("  of which AFA-exact:", len(afa), " non-exact:", len(none) - len(afa))
for r in none[:6]:
    print("   ", [[j for j in range(n) if x >> j & 1] for x in r])
