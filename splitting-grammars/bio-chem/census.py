"""Census of small cut systems over {a,b}: persistence criterion vs brute force,
positional confluence vs multiset confluence.

usage: census.py [maxsize=3] [maxlen_multiset=10]
"""
import sys, time
from itertools import combinations
from digest import *

maxsize = int(sys.argv[1]) if len(sys.argv) > 1 else 3
N = int(sys.argv[2]) if len(sys.argv) > 2 else 10
A = "ab"
RULES = all_rules(A, 2, 2)
STR = {n: list(words(A, n, n)) for n in range(1, N + 1)}
t0 = time.time()

stats = {}
weird = []          # non-persistent but multiset-confluent up to N
mism = 0
first_fail_len = {}
for size in range(1, maxsize + 1):
    npers = nnon = nweird = 0
    for rules in combinations(RULES, size):
        ok, wit = persistent(rules)
        if size <= 2:
            # cross-check Theorem A: unique final cut set on all strings of length <= 7  <=>  criterion
            bf = all(len(final_cutsets(w, rules)) == 1 for n in range(2, 8) for w in STR[n])
            if bf != ok:
                mism += 1
                print("MISMATCH", show(rules), ok, bf)
        if ok:
            npers += 1
            continue
        nnon += 1
        # look for a string with two different final digests (as multisets)
        found = None
        for n in range(2, N + 1):
            for w in STR[n]:
                if len(final_digests(w, rules)) > 1:
                    found = w
                    break
            if found:
                break
        if found is None:
            nweird += 1
            weird.append(rules)
        else:
            first_fail_len[len(found)] = first_fail_len.get(len(found), 0) + 1
    stats[size] = (npers, nnon, nweird)
    print(f"size {size}: persistent {npers}, non-persistent {nnon}, of which multiset-confluent up to length {N}: {nweird}   [{time.time()-t0:.0f}s]", flush=True)
print("criterion/brute-force mismatches (sizes<=2, strings<=7):", mism)
print("length of the shortest string with two different digests (non-persistent systems):", dict(sorted(first_fail_len.items())))
print("non-persistent but multiset-confluent candidates:")
for r in weird[:60]:
    c, i, j = persistent(r)[1]
    print("  ", show(r), "  conflict string", c, "sites", i, j, " final cut sets:", sorted(map(sorted, final_cutsets(c, r))))
print(len(weird), "candidates")
