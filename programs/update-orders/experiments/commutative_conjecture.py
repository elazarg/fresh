"""Data for the conjecture: commuting edge weights are faithful on HK_Gamma  <=>  every strongly
connected component of Gamma is a single vertex or a single directed cycle.
('<=' is proved in NOTES.md.)  All oriented graphs on 4 vertices up to isomorphism, plus samples
on 5; for graphs violating the condition we search for a collision by word length."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import itertools, random, sys, io, contextlib
import networkx as nx
from commutative_cycles import explore

def canon(n, arrows):
    best = None
    for perm in itertools.permutations(range(n)):
        key = tuple(sorted((perm[a], perm[b]) for a, b in arrows))
        if best is None or key < best: best = key
    return best

def condition(n, arrows):
    G = nx.DiGraph(); G.add_nodes_from(range(n)); G.add_edges_from(arrows)
    for comp in nx.strongly_connected_components(G):
        H = G.subgraph(comp)
        if len(comp) > 1 and H.number_of_edges() != len(comp):
            return False            # strongly connected with more arrows than vertices: >= 2 cycles
    return True

def search(n, arrows, L, limit):
    with contextlib.redirect_stdout(io.StringIO()):
        col = explore(n, arrows, L, limit=limit)
    return col

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    seen = set(); stats = {"ok-graphs, no collision": 0, "bad-graphs, collision found": 0, "bad-graphs, none found": 0, "VIOLATION": 0}
    lens = []
    for choice in itertools.product((0, 1, 2), repeat=len(pairs)):
        arrows = [(a, b) if c == 1 else (b, a) for (a, b), c in zip(pairs, choice) if c]
        key = canon(n, arrows)
        if key in seen: continue
        seen.add(key)
        G = nx.DiGraph(); G.add_nodes_from(range(n)); G.add_edges_from(arrows)
        if nx.is_directed_acyclic_graph(G): continue
        ok = condition(n, arrows)
        col = search(n, arrows, (13 if ok else 16) if n <= 4 else (10 if ok else 17), 150000)
        if ok:
            stats["ok-graphs, no collision" if not col else "VIOLATION"] += 1
        elif col:
            stats["bad-graphs, collision found"] += 1; lens.append(len(col[0][0]))
        else:
            stats["bad-graphs, none found"] += 1; print("  no collision found for", arrows, flush=True)
    print(f"{n} vertices, cyclic oriented graphs up to isomorphism:", stats)
    print("  shortest collision lengths:", sorted(lens))
