"""Random-tree comparison of THP outcome sets and admissible-SPE outcome sets (via the two
validated recursions), K = 4, 5, 6."""
import random, sys
from games import thp_algebra, admissible_algebra, eval_alg, trees
rng = random.Random(7)
def rtree(K, n):
    if n == 1: return rng.randrange(K)
    a = rng.randint(1, n - 1)
    return (rng.randrange(K), rtree(K, a), rtree(K, n - a))
for K in (4, 5, 6):
    A, B = thp_algebra(K), admissible_algebra(K)
    bad = None; cnt = 0
    it = list(trees(K, 1)) + list(trees(K, 2)) + list(trees(K, 3)) + (list(trees(K, 4)) if K == 4 else [])
    for t in it + [rtree(K, rng.randint(4, 14)) for _ in range(40000)]:
        cnt += 1
        if eval_alg(A, t)[0] != B[2](eval_alg(B, t)):
            if bad is None or len(str(t)) < len(str(bad)): bad = t
    print(f"K={K}: {cnt} trees; THP set == admissible set:", bad is None, "" if bad is None else ("counterexample %s THP %s adm %s" % (bad, sorted(eval_alg(A, bad)[0]), sorted(B[2](eval_alg(B, bad))))))
