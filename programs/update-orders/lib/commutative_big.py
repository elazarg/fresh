"""Leaner collision search for dense graphs (matrices kept only for the current BFS level)."""
import sys
from hk_terms import Sem

def explore_lean(n, arrows, L, limit):
    S = Sem(n, arrows); E = {e: i for i, e in enumerate(arrows)}; ne = len(arrows)
    init_mat = tuple(frozenset({((a, (0,) * ne), 1)}) for a in range(n))
    seen = {S.init}
    by_hash = {hash(init_mat): ()}
    frontier = [(S.init, (), [dict(r) for r in init_mat])]
    for length in range(1, L + 1):
        new = []
        for s, w, mat in frontier:
            for a in range(n):
                t = S.step(s, a)
                if t in seen: continue
                seen.add(t)
                row = {}
                for b in S.out[a]:
                    ei = E[(a, b)]
                    for (k, ex), c in mat[b].items():
                        key = (k, ex[:ei] + (ex[ei] + 1,) + ex[ei + 1:])
                        row[key] = row.get(key, 0) + c
                m2 = mat[:a] + [row] + mat[a + 1:]
                h = hash(tuple(frozenset(r.items()) for r in m2))
                w2 = w + (a,)
                if h in by_hash:
                    return length, (by_hash[h], w2), len(seen)
                by_hash[h] = w2
                new.append((t, w2, m2))
        frontier = new
        print(f"  length {length}: {len(seen)} elements", flush=True)
        if len(seen) > limit: return None, None, len(seen)
    return None, None, len(seen)

def verify(n, arrows, u, v):
    """recompute both matrices exactly and compare (the search only compared hashes)"""
    S = Sem(n, arrows); E = {e: i for i, e in enumerate(arrows)}; ne = len(arrows)
    def mat_of(w):
        mat = [{(a, (0,) * ne): 1} for a in range(n)]
        for a in w:
            row = {}
            for b in S.out[a]:
                ei = E[(a, b)]
                for (k, ex), c in mat[b].items():
                    key = (k, ex[:ei] + (ex[ei] + 1,) + ex[ei + 1:]); row[key] = row.get(key, 0) + c
            mat[a] = row
        return mat
    return S.run(u) != S.run(v) and mat_of(u) == mat_of(v)

if __name__ == "__main__":
    graphs = [
        [(0, 1), (0, 2), (0, 3), (4, 0), (1, 2), (1, 3), (4, 1), (2, 3), (2, 4), (3, 4)],
        [(0, 1), (0, 2), (0, 3), (4, 0), (1, 2), (3, 1), (1, 4), (2, 3), (2, 4), (3, 4)],
        [(0, 1), (0, 2), (0, 3), (4, 0), (1, 2), (3, 1), (1, 4), (2, 3), (2, 4), (4, 3)],
        [(0, 1), (0, 2), (3, 0), (4, 0), (1, 2), (1, 3), (4, 1), (2, 3), (2, 4), (3, 4)],
    ]
    for g in graphs[int(sys.argv[1]):int(sys.argv[2])]:
        print(g, flush=True)
        length, pair, size = explore_lean(5, g, 16, int(sys.argv[3]))
        if pair:
            u, v = pair
            print("  collision at length", length, "".join(map(str, u)), "vs", "".join(map(str, v)), "verified:", verify(5, g, u, v), flush=True)
        else:
            print("  none found among", size, "elements", flush=True)
