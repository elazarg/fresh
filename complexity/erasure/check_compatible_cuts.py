"""ER180–182. Reconstruct conflict graphs from laws and test joint budgets."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import ceil, log2


def conflicts(rows, h):
    # Map each row to the partial table of residual laws for h-letter buffers.
    tables = {}
    for row, observations in rows.items():
        groups = defaultdict(Counter)
        for word, weight in observations.items():
            groups[word[:h]][word[h:]] += weight
        tables[row] = {
            b: {w: Fraction(p, sum(law.values())) for w, p in law.items()}
            for b, law in groups.items()
        }
    return {(u, v) for u, v in combinations(tables, 2)
            if any(tables[u][b] != tables[v][b] for b in tables[u].keys() & tables[v].keys())}


def branches(rows, x):
    return {u: {w[1:]: p for w, p in law.items() if w[0] == x} for u, law in rows.items()}


def source(q, h):
    args = list(product(range(2), repeat=h-1))
    m = q**len(args)
    rows = {}
    for rank, f in enumerate(product(range(q), repeat=len(args))):
        for i, y in enumerate(args):
            law = Counter()
            for b in range(2):
                law[(0,)+y+(0,b)] = Fraction(f[i]+1 if b else q-f[i], q+1)
                law[(1,)+args[0]+(b,0)] = Fraction(rank+1 if b else m-rank, m+1)
            assert sum(law.values()) == 2
            rows[f, i] = law
    assert conflicts(rows, h) == {(u,v) for u,v in combinations(rows, 2) if u[0] != v[0]}
    assert not conflicts(branches(rows, 1), h)
    nxt = conflicts(branches(rows, 0), h)
    assert nxt == {(u,v) for u,v in combinations(rows, 2)
                   if u[1] == v[1] and u[0][u[1]] != v[0][v[1]]}
    collapsed = {(u[0],v[0]) for u,v in nxt}
    assert len(collapsed) == m*(m-1)//2
    return rows, nxt


def colorable(nodes, edges, k):
    neighbors = {u: set() for u in nodes}
    for u,v in edges:
        neighbors[u].add(v)
        neighbors[v].add(u)
    colors = {}

    def search(used):
        if len(colors) == len(nodes):
            return True
        u = max(neighbors.keys()-colors.keys(), key=lambda w: len(neighbors[w]))
        excluded = {colors[v] for v in neighbors[u] if v in colors}
        for c in range(min(k,used+1)):
            if c not in excluded:
                colors[u] = c
                if search(max(used,c+1)):
                    return True
                del colors[u]
        return False
    return search(0)


def tradeoff(q):
    rows, edges = source(q, 2)
    pairs = list(product(range(q), repeat=2))
    for s in range(q*q+1):
        best = max(q,q*q-s)
        attained = False
        for split in combinations(pairs, s):
            # Every compatible previous partition splits just these pairs.
            node = {u: (u[0], u[1] if u[0] in split else -1) for u in rows}
            graph = {(node[u],node[v]) for u,v in edges}
            verts = set(node.values())
            assert not colorable(verts, graph, best-1)
            attained |= colorable(verts, graph, best)
        assert attained


def robust(r):
    # Reconstruct the deterministic core of the robust example.
    width = int(log2(r))

    def encode(pair):
        return tuple(int(b) for x in pair for b in format(x, f"0{width}b"))

    rows = {}
    for i,j,v,t in product(range(r), range(r), range(r), range(2)):
        rows[i,j,v,t] = {(0,t,0)+encode(((i,j)[t],v)): 1, (1,0,0)+encode((i,j)): 1}
    prev = conflicts(rows,2)
    assert all((u,v) in prev for u,v in combinations(rows,2) if u[-1] == v[-1])
    assert all(u[:3] != v[:3] for u,v in prev)
    nxt = conflicts(branches(rows,0),2)
    assert all(u[3] == v[3] and (u[u[3]],u[2]) != (v[v[3]],v[2]) for u,v in nxt)
    assert all(u[:2] != v[:2] for u,v in conflicts(branches(rows,1),2))
    # Minimum classes pair one prefix per J and must preserve G.
    # Exhaust all pairings for r=2, then check the diagonal pairing.
    if r == 2:
        for flips in product(range(2),repeat=4):
            node = {(i,j,v,t): (i,j,v ^ (t & flips[2*i+j])) for i,j,v,t in rows}
            assert len({frozenset((node[u], node[v])) for u,v in nxt}) == 28
    n = 5*width+5
    eta = 2**(-32-ceil(log2(n+1)))
    assert eta*n+(n+1)*eta*(log2(1/eta)+2) < 5e-5
    delta = 2e-4
    assert 16*delta+2*(delta*0.694)**0.5 < 0.5


if __name__ == "__main__":
    for q in (2,3):
        tradeoff(q)
    for h,q in ((1,4),(3,2),(3,3)):
        source(q,h)
    for r in (2,4):
        robust(r)
    print("Successive conflict graphs at h=1,2,3, all 528 split choices and robust cores at r=2,4 passed")
