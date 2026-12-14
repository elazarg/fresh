"""Check FC57/60 with matching and rank oracles, plus masked conflicts."""
from functools import cache
from itertools import combinations
from random import Random

from score_decoder import compatible_batches, learn_scores, locate_conflicts


def rank_oracle(n, edges):
    rows = [0]*n
    for a, b in edges:
        rows[a] |= 1 << b
        rows[b] |= 1 << a

    def rank(s):
        mask = sum(1 << i for i in s)
        basis = {}
        for i in s:
            v = rows[i] & mask
            while v:
                j = v.bit_length()
                if j not in basis:
                    basis[j] = v
                    break
                v ^= basis[j]
        # Alternating matrices have even rank, so normalize pair scores to one.
        assert len(basis) % 2 == 0
        return len(basis)//2

    return rank


def matching_oracle(labels, edges):
    """Exact maximum weight matching on the selected hidden vertices."""
    adj = [{} for _ in labels]
    for (a, b), w in edges.items():
        adj[a][b] = adj[b][a] = w

    @cache
    def optimum(vertices):
        if not vertices:
            return 0
        a = min(vertices)
        rest = vertices-{a}
        return max([optimum(rest)] + [w + optimum(rest-{b})
                                      for b, w in adj[a].items() if b in rest])

    return lambda s: optimum(frozenset(i for i, a in enumerate(labels) if a in s))


def check_oracle(n, d, query, truth):
    calls = 0

    def hidden(s):
        nonlocal calls
        assert len(s) <= n-4
        calls += 1
        return query(s)

    assert learn_scores(n, d, hidden, fallback=False) == truth
    full = calls
    calls = 0
    assert learn_scores(n, d, hidden) == truth
    return full, calls


def masked():
    # Full and split readings agree although vertex 0 reaches both targets.
    adj = {(0, 2): 1, (0, 3): 1, (1, 2): 1}
    h = matching_oracle(range(4), adj)
    a, b = {0, 1}, {2, 3}
    alpha, groups = compatible_batches(a, b, h)
    assert groups == [a]
    assert h(a | b) == h(a | {2}) + h(a | {3}) == 2
    assert locate_conflicts(a, b, h, alpha, [dict(enumerate(range(4)))]) == {0}

    # A larger saturated block. Every row has its diagonal edge. Some
    # rows have an extra edge revealed only by a suitable digit.
    m = 64
    a, b = set(range(m)), set(range(m, 2*m))
    bad = {i for i in a if i % 3 == 0}
    support = {(i, i+m) for i in a} | {(i, m+(i+1) % m) for i in bad}
    score = rank_oracle(2*m, support)
    alpha, batches = compatible_batches(a, b, score)
    assert batches == [a]
    # Several stages with explicitly chosen binary tests.
    code = [{x: (x % m >> i) & 1 for x in a | b} for i in range(6)]
    assert locate_conflicts(a, b, score, alpha, code) == bad


def exhaustive():
    # All bipartite supports on two triples. Include two isolated names.
    edges = list(product_edges(3))
    for mask in range(512):
        present = {e: 1 for i, e in enumerate(edges) if mask >> i & 1}
        check_oracle(8, 3, rank_oracle(8, present), present)
        check_oracle(8, 3, matching_oracle(range(8), present), present)


def product_edges(m):
    return ((a, b) for a in range(m) for b in range(m, 2*m))


def random_hidden(rng):
    n = rng.randrange(8, 17)
    labels = [i for i in range(n) for _ in range(rng.randint(1, 3))]
    edges = {(a, b): rng.randint(1, 4) for a, b in combinations(range(len(labels)), 2)
             if labels[a] != labels[b] and rng.random() < 0.11}
    query = matching_oracle(labels, edges)
    weights = {(a, b): query({a, b}) for a, b in combinations(range(n), 2)}
    truth = {e: w for e, w in weights.items() if w}
    d = max(sum(w for e, w in truth.items() if i in e) for i in range(n))
    # Supply a deliberately loose upper bound and no individual degrees.
    check_oracle(n, d+1, query, truth)


def sparse():
    # Unknown 2-regular bipartite cycle with deliberately poor initial coloring.
    # No pair is isolated by the unsplit bipartition.
    m = 80
    edges = {(i, m+j) for i in range(m) for j in (i, (i+1) % m)}
    truth = {e: 1 for e in edges}
    return check_oracle(2*m, 2, rank_oracle(2*m, edges), truth)


if __name__ == "__main__":
    masked()
    exhaustive()
    rng = Random(7543)
    for _ in range(50):
        random_hidden(rng)
    full, calls = sparse()
    print("Hidden degrees: 512 supports under two oracles, 50 weighted grouped graphs,",
          f"160-name rank oracle ({calls} calls, {full} without fallback).")
