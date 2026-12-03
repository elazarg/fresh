"""Path metrics of small connected graphs as parsimony cost matrices:
for which graphs does the bare set of optimal root states compose?"""
import sys, time, itertools
import networkx as nx
from networkx.generators.atlas import graph_atlas_g
from parsimony import analyse, explicit_counterexample
from alg import Blowup


def dist_matrix(G):
    n = G.number_of_nodes()
    d = dict(nx.all_pairs_shortest_path_length(G))
    return [[d[i][j] for j in range(n)] for i in range(n)]


def has_induced(G, H):
    from networkx.algorithms.isomorphism import GraphMatcher
    return GraphMatcher(G, H).subgraph_is_isomorphic()


K4e = nx.complete_graph(4); K4e.remove_edge(0, 1)
K23 = nx.complete_bipartite_graph(2, 3)


def weakly_modular(G, d):
    V = list(G.nodes)
    for u in V:
        for v, w in G.edges:
            if d[u][v] == d[u][w]:
                k = d[u][v]
                if not any(d[u][x] == k - 1 for x in set(G[v]) & set(G[w])):
                    return False
        for z in V:
            k = d[u][z] - 1
            if k < 1:
                continue
            nb = [v for v in G[z] if d[u][v] == k]
            for v, w in itertools.combinations(nb, 2):
                if not G.has_edge(v, w):
                    if not any(d[u][x] == k - 1 for x in set(G[v]) & set(G[w])):
                        return False
    return True


def quasi_median(G, d):
    return weakly_modular(G, d) and not has_induced(G, K4e) and not has_induced(G, K23)


def is_median(G, d):
    V = list(G.nodes)
    for a, b, c in itertools.combinations(V, 3):
        m = [x for x in V if d[a][x] + d[x][b] == d[a][b] and d[b][x] + d[x][c] == d[b][c]
             and d[a][x] + d[x][c] == d[a][c]]
        if len(m) != 1:
            return False
    return True


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    cap = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
    rows = []
    t0 = time.time()
    for G in graph_atlas_g():
        n = G.number_of_nodes()
        if n < 2 or n > nmax or not nx.is_connected(G):
            continue
        c = dist_matrix(G)
        try:
            r = analyse(c, cap)
            bare, OS, ns, ncl, nsets = r["bare"], r["OS"], r["n_states"], r["n_classes"], r["n_sets"]
        except Blowup:
            bare = OS = None; ns = ncl = nsets = -1
        qm = quasi_median(G, c)
        rows.append((n, G.number_of_edges(), sorted(G.edges), bare, OS, qm, is_median(G, c), nsets, ncl, ns))
    print("time", round(time.time() - t0, 1))
    from collections import Counter
    print("by n: (n, bare, OS, quasi-median) -> count")
    cnt = Counter((r[0], r[3], r[4], r[5]) for r in rows)
    for key in sorted(cnt, key=str):
        print("  ", key, cnt[key])
    print("graphs with bare=True:")
    for r in rows:
        if r[3]:
            print("  n=%d m=%d sets=%d classes=%d median=%s qm=%s edges=%s" % (r[0], r[1], r[7], r[8], r[6], r[5], r[2]))
    print("disagreements bare vs quasi-median:")
    for r in rows:
        if r[3] != r[5]:
            print("  ", r)
    print("disagreements bare vs OS:")
    for r in rows:
        if r[3] != r[4]:
            print("  ", r)
    print("graphs with bare=False (n<=5):")
    for r in rows:
        if r[3] is False and r[0] <= 5:
            print("  n=%d m=%d sets=%d classes=%d edges=%s" % (r[0], r[1], r[7], r[8], r[2]))
    print("unknown (cap):", sum(1 for r in rows if r[3] is None))
