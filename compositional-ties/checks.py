"""Machine checks behind NOTES.md (sections P and C).  Run: python checks.py"""
import itertools, random
from math import gcd
import networkx as nx
from parsimony import analyse, brute_roots, dp_roots, parse, explicit_counterexample, norm, relax, make_algebra, INF
from alg import close, nerode, kernel_is_congruence
from treedp import Problem

rng = random.Random(11)

# (a) Sankoff DP == exhaustive minimisation over internal labelings, all trees with <= 4 leaves
def all_trees(k, n):
    if n == 1:
        for a in range(k):
            yield a
        return
    for i in range(1, n):
        for L in all_trees(k, i):
            for R in all_trees(k, n - i):
                yield (L, R)

mats = {"unit3": [[0, 1, 1], [1, 0, 1], [1, 1, 0]], "asym": [[0, 1, 3], [2, 0, 1], [1, 4, 0]],
        "line3": [[0, 1, 2], [1, 0, 1], [2, 1, 0]], "tstv": [[0, 1, 2, 2], [1, 0, 2, 2], [2, 2, 0, 1], [2, 2, 1, 0]]}
cnt = 0
for name, c in mats.items():
    for n in range(1, 5 if len(c) == 3 else 4):
        for t in all_trees(len(c), n):
            assert brute_roots(c, t) == dp_roots(c, t), (name, t)
            cnt += 1
print(f"(a) Sankoff DP = exhaustive search on {cnt} trees (4 matrices)")

# (b) k=2: index of the syntactic congruence = p+q+1 for costs (p,q) coprime
for p in range(1, 8):
    for q in range(p, 8):
        if gcd(p, q) == 1:
            r = analyse([[0, p], [q, 0]])
            assert r["n_classes"] == p + q + 1 == r["n_states"], (p, q, r["n_classes"])
            assert r["bare"] == (p == q)
print("(b) k=2, costs (p,q) coprime, p<=q<=7: syntactic index = p+q+1; bare set composes iff p=q")

# (c) tree metrics: random weighted trees, all vertices are states
def is_path_set(T, S):
    H = T.subgraph(S)
    return nx.is_connected(H) and all(d <= 2 for _, d in H.degree())
ntm = 0
for _ in range(60):
    n = rng.randint(2, 8)
    T = nx.Graph()
    T.add_node(0)
    for i in range(1, n):
        T.add_edge(i, rng.randrange(i), weight=rng.randint(1, 4))
    d = dict(nx.all_pairs_dijkstra_path_length(T))
    c = [[d[i][j] for j in range(n)] for i in range(n)]
    r = analyse(c)
    assert r["bare"] and r["OS"] and r["n_classes"] == r["n_sets"]
    sets = {s[0] for s in r["states"]}
    assert all(is_path_set(T, S) for S in sets)
    npaths = n + n * (n - 1) // 2
    assert len(sets) == npaths, (len(sets), npaths)
    for s in r["states"]:                     # relaxed slack = distance to the tie set
        assert s[1] == tuple(min(c[i][j] for j in s[0]) for i in range(n))
    ntm += 1
print(f"(c) {ntm} random weighted trees (<= 8 vertices): tie sets compose, optimum-supported, "
      "reachable tie sets = all paths, relaxed slack = distance to the tie set")

# (d) Corollary C3: unit-Lipschitz integer tables => tie sets compose with the Boolean rule
nd = 0
for _ in range(300):
    nq = rng.randint(2, 4)
    Q = list(range(nq))
    h = [rng.randint(0, 3) for _ in Q]
    table = {(q, a, b): h[q] + rng.randint(0, 1) for q in Q for a in Q for b in Q}
    consts = {f"c{i}": tuple(rng.choice([0, 0, 1, 2, 5, INF]) for _ in Q) for i in range(2)}
    consts = {n: v for n, v in consts.items() if min(v) < INF}
    if not consts:
        continue
    P = Problem("rand", Q, consts, table, Q)
    cs, ops, obs = P.algebra(None)
    cs = {n: v for n, v in cs.items()}
    # exact slack vectors are bounded here: f(D) - min has entries <= max h - min h + 2
    states, wit = close(cs, ops, 5000)
    ok, w = kernel_is_congruence(states, ops, obs)
    assert ok
    for x in states:
        for y in states:
            A, B = obs(x), obs(y)
            pred = [min(table[(q, a, b)] for a in A for b in B) for q in Q]
            m = min(pred)
            assert obs(ops["g"][1](x, y)) == frozenset(q for q in Q if pred[q] == m)
            assert P.graft_raw(x, y) == tuple(pred)      # optimum-supported: whole vector
    nd += 1
print(f"(d) {nd} random unit-Lipschitz tables (2-4 states): tie sets compose, equal to the Boolean rule, "
      "and the whole slack vector is the Boolean-run value")

# (d') same tables with swing 2: typically fails
bad = 0
tot = 0
for _ in range(300):
    nq = 3
    Q = list(range(nq))
    table = {(q, a, b): rng.randint(0, 2) for q in Q for a in Q for b in Q}
    consts = {"c0": (0, INF, INF), "c1": (INF, 0, INF), "c2": (INF, INF, 0)}
    P = Problem("rand", Q, consts, table, Q)
    cs, ops, obs = P.algebra(None)
    states, wit = close(cs, ops, 5000)
    ok, w = kernel_is_congruence(states, ops, obs)
    tot += 1
    bad += (not ok)
print(f"(d') random tables with entries in 0..2 (swing 2), 3 states: tie sets fail to compose in {bad} of {tot}")

# (e) explicit counterexamples, brute-force checked
ex = {"ts/tv 1:2 on (A,G,C,T)": mats["tstv"], "k=2 costs 1,2": [[0, 1], [2, 0]]}
for nm, G in (("C5", nx.cycle_graph(5)), ("K_{2,3}", nx.complete_bipartite_graph(2, 3)),
              ("K5 minus an edge", nx.complete_multipartite_graph(2, 1, 1, 1))):
    d = dict(nx.all_pairs_shortest_path_length(G))
    ex[nm] = [[d[i][j] for j in range(len(G))] for i in range(len(G))]
print("(e) counterexamples (term, optimal root states, cost, check):")
for nm, c in ex.items():
    r = analyse(c)
    assert not r["bare"]
    rows = explicit_counterexample(c, r)
    print(f"   {nm}: sets {r['n_sets']}, syntactic classes {r['n_classes']}")
    for row in rows:
        print("      ", row)
