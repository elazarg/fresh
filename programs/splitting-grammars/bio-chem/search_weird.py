"""Random search for a cut system that is NOT persistent but whose final digest (as a multiset of
fragments) is nevertheless unique on every string tested.  Also records, for non-persistent systems,
whether some string has final cut sets of different cardinalities.

usage: search_weird.py alphabet maxradius trials maxlen seed
"""
import sys, random, time
from digest import *

A = sys.argv[1]; K = int(sys.argv[2]); T = int(sys.argv[3]); N = int(sys.argv[4]); seed = int(sys.argv[5])
rnd = random.Random(seed)
RULES = all_rules(A, K, K)
STR = [w for w in words(A, 2, N)]
t0 = time.time()
nonp = weird = nocard = 0
maxfirst = 0
for t in range(T):
    size = rnd.randint(1, 8)
    rules = tuple(rnd.sample(RULES, size))
    ok, wit = persistent(rules)
    if ok:
        continue
    nonp += 1
    found = card = None
    for w in STR:
        F = final_cutsets(w, rules)
        if len(F) > 1:
            if found is None and len({digest(w, S) for S in F}) > 1:
                found = w
            if card is None and len({len(S) for S in F}) > 1:
                card = w
            if found and card:
                break
    if found is None:
        weird += 1
        print("CANDIDATE", show(rules), "conflict", wit, flush=True)
    else:
        maxfirst = max(maxfirst, len(found))
    if card is None:
        nocard += 1
        if found is not None and nocard <= 5:
            print("  no string up to", N, "with final cut sets of different sizes:", show(rules), "; digests differ on", found)
print(f"alphabet {A} radius<={K}: {T} random systems, {nonp} non-persistent, {weird} multiset-confluent up to length {N}, "
      f"{nocard} without a size difference; longest shortest-witness {maxfirst}; {time.time()-t0:.0f}s")
