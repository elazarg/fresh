"""Enumerate the MINIMAL BAD oriented graphs on n vertices up to isomorphism.

bad  = some strongly connected component is neither a single vertex nor an induced directed cycle
minimal bad = bad, and every vertex-deleted subgraph is good  (then the graph is strongly connected).
By the reduction lemma (collisions lift from induced subgraphs) the conjecture has to be proved
exactly for the minimal bad graphs.
Output: one line per isomorphism class (canonical arrow list), also pickled to minimal_bad_<n>.pkl
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import itertools, sys, pickle

def closure(n, out, alive):
    reach = [ (out[i] & alive) | (1 << i) if (alive >> i) & 1 else 0 for i in range(n)]
    for k in range(n):
        rk = reach[k]
        if not rk: continue
        for i in range(n):
            if (reach[i] >> k) & 1: reach[i] |= rk
    return reach

def good(n, out, alive):
    """every SCC of the induced subgraph on `alive` is a vertex or an induced cycle"""
    reach = closure(n, out, alive)
    done = 0
    for i in range(n):
        if not (alive >> i) & 1 or (done >> i) & 1: continue
        comp = 0
        for j in range(n):
            if (reach[i] >> j) & 1 and (reach[j] >> i) & 1: comp |= 1 << j
        done |= comp
        size = bin(comp).count("1")
        if size > 1:
            edges = sum(bin(out[j] & comp).count("1") for j in range(n) if (comp >> j) & 1)
            if edges != size: return False
    return True

def strongly_connected(n, out):
    full = (1 << n) - 1
    reach = closure(n, out, full)
    return all(r == full for r in reach)

def canon(n, arrows):
    best = None
    for perm in itertools.permutations(range(n)):
        key = tuple(sorted((perm[a], perm[b]) for a, b in arrows))
        if best is None or key < best: best = key
    return best

def minimal_bad(n):
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    full = (1 << n) - 1
    found = {}
    for choice in itertools.product((0, 1, 2), repeat=len(pairs)):
        if sum(1 for c in choice if c) <= n: continue
        out = [0] * n; inn = [0] * n
        for (a, b), c in zip(pairs, choice):
            if c == 1: out[a] |= 1 << b; inn[b] |= 1 << a
            elif c == 2: out[b] |= 1 << a; inn[a] |= 1 << b
        if not all(out) or not all(inn): continue
        if not strongly_connected(n, out): continue
        if any(not good(n, out, full & ~(1 << v)) for v in range(n)): continue
        arrows = [(a, b) if c == 1 else (b, a) for (a, b), c in zip(pairs, choice) if c]
        found.setdefault(canon(n, arrows), arrows)
    return sorted(found)

if __name__ == "__main__":
    n = int(sys.argv[1])
    res = minimal_bad(n)
    pickle.dump(res, open(pathlib.Path(__file__).resolve().parent / "data" / f"minimal_bad_{n}.pkl", "wb"))
    print(f"n={n}: {len(res)} minimal bad graphs")
    for g in res: print("  ", len(g), "arrows", list(g))
