"""Faster scan of graph path metrics: decide only whether the bare tie set composes.
Non-compositionality is certified by an explicit one-step witness found during closure
(two reachable states with equal tie set, and a reachable t giving different tie sets
after node(., t)); compositionality is certified by full closure + kernel_is_congruence.
usage: graphs_fast.py nmax"""
import sys, time, itertools
import networkx as nx
from networkx.generators.atlas import graph_atlas_g
from parsimony import make_algebra
from alg import kernel_is_congruence
from graphs import dist_matrix, quasi_median, weakly_modular, is_median, has_induced


def fast_bare(c, cap=3000):
    consts, ops, obs = make_algebra(c)
    f = ops["N"][1]
    order = []
    seen = set()
    byA = {}
    suspects = []          # pairs with same A, different u

    def add(s):
        if s in seen:
            return
        seen.add(s)
        order.append(s)
        g = byA.setdefault(s[0], [])
        if g:
            suspects.append((g[0], s))
        g.append(s)

    for s in consts.values():
        add(s)
    i = 0
    while i < len(order):
        x = order[i]
        for j in range(i + 1):
            add(f(x, order[j]))
        i += 1
        if suspects and (i % 20 == 0 or i == len(order)):
            for (a, b) in suspects:
                for t in order[:i]:
                    if f(a, t)[0] != f(b, t)[0]:
                        return False, len(order)
        if len(order) > cap:
            return None, len(order)
    ok, w = kernel_is_congruence(order, ops, obs)
    return ok, len(order)


if __name__ == "__main__":
    nmax = int(sys.argv[1])
    t0 = time.time()
    rows = []
    for G in graph_atlas_g():
        n = G.number_of_nodes()
        if n < 2 or n > nmax or not nx.is_connected(G):
            continue
        c = dist_matrix(G)
        bare, ns = fast_bare(c)
        rows.append((G, n, bare, ns, quasi_median(G, c), weakly_modular(G, c), is_median(G, c)))
    print("time", round(time.time() - t0, 1), flush=True)
    print("n -> (#connected graphs, #bare, #quasi-median, #median, #weakly modular, #undecided)")
    for n in range(2, nmax + 1):
        R = [r for r in rows if r[1] == n]
        print("  ", n, len(R), sum(r[2] is True for r in R), sum(r[4] for r in R), sum(r[6] for r in R),
              sum(r[5] for r in R), sum(r[2] is None for r in R))
    print("quasi-median but not bare:", [(r[1], sorted(r[0].edges)) for r in rows if r[4] and r[2] is not True])
    print("bare but not weakly modular:", [(r[1], sorted(r[0].edges)) for r in rows if r[2] and not r[5]][:10])
    bad = [r[0] for r in rows if r[2] is False]
    minimal = []
    for G in sorted(bad, key=lambda g: (g.number_of_nodes(), g.number_of_edges())):
        if not any(has_induced(G, H) for H in minimal):
            minimal.append(G)
    print("non-bare graphs containing no smaller non-bare graph as induced subgraph:", len(minimal))
    for H in minimal:
        print("   n=%d m=%d %s" % (H.number_of_nodes(), H.number_of_edges(), sorted(H.edges)))
    viol = [(r[1], sorted(r[0].edges)) for r in rows
            if r[2] is True and any(has_induced(r[0], H) for H in minimal)]
    print("bare graphs that contain an induced non-bare graph:", len(viol), viol[:5])
    small = [H for H in minimal if H.number_of_nodes() <= 5]
    mism = [(r[1], sorted(r[0].edges), r[2]) for r in rows
            if (r[2] is True) != (not any(has_induced(r[0], H) for H in small))]
    print("graphs where bare != (no induced non-bare graph on <=5 vertices):", len(mism))
    for m in mism[:12]:
        print("   ", m)
