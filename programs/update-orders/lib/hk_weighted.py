"""Weighted path representation: e_i : x_i <- sum_{i->j} w_ij x_j with generic weights."""
import itertools, random, sys
from hk import hk_size, closure, canon, check_relations

def wgens(n, arrows, w):
    gens = []
    for i in range(n):
        M = [[int(r == c) for c in range(n)] for r in range(n)]
        M[i] = [0] * n
        for (a, b) in arrows:
            if a == i: M[i][b] = w[(a, b)]
        gens.append(tuple(map(tuple, M)))
    return gens

if __name__ == "__main__":
    random.seed(3)
    nmax = int(sys.argv[1])
    for n in range(2, nmax + 1):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        seen = set(); bad = 0; total = 0
        for mask in range(1 << len(pairs)):
            arrows = [pairs[t] for t in range(len(pairs)) if (mask >> t) & 1]
            c = canon(n, arrows)
            if c in seen: continue
            seen.add(c); total += 1
            size = hk_size(n, arrows)
            w = {e: random.randrange(10**6, 10**7) for e in arrows}
            g = wgens(n, arrows, w)
            if not check_relations(n, arrows, g):
                g = [tuple(zip(*m)) for m in g]
                assert check_relations(n, arrows, g)
            sW = closure(g, False)
            if size != sW:
                bad += 1
                print(f"n={n} arrows={arrows}: |HK|={size} |weighted rep|={sW}", flush=True)
        print(f"n={n}: {total} DAGs, weighted rep unfaithful for {bad}", flush=True)
