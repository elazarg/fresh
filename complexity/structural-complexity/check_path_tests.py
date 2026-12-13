"""DT76-77. Exact finite checks for path extension and constancy tests."""
from itertools import combinations, product
from collections import deque


def literals(n):
    for i in range(n):
        yield 1<<i
    for i,j in combinations(range(n),2):
        yield (1<<i)|(1<<j)


def projection(n):
    # Represent a clause by the partial word it excludes.
    masks = list(literals(n))
    models = range(1<<n)
    families = []
    for mask in range(1,1<<len(models)):
        words = [w for w in models if mask>>w&1]
        small = {m:{x&m for x in words} for m in masks}
        if any(all(x&m in small[m] for m in masks) for x in models if not(mask>>x&1)):
            continue
        for subset in models:
            legal = {w&subset for w in words}
            inferred = {w&subset for w in models
                        if all(w&m in small[m] for m in masks if not(m&~subset))}
            assert legal == inferred
        families.append(words)
    return families


def find_path(adj,src,dst):
    routes = {src:[src]}
    todo = deque([src])
    while todo:
        u = todo.popleft()
        if u == dst:
            return routes[u]
        for v in adj[u]:
            if v not in routes:
                routes[v] = routes[u]+[v]
                todo.append(v)


def conflicting_clauses():
    # Every 2-CNF on two bits, including units and an empty clause set.
    clauses = [(m,x) for m in literals(2) for x in range(4) if x&m == x]
    count = 0
    for active in product((False,True),repeat=len(clauses)):
        selected = [c for c,on in zip(clauses,active) if on]
        if any(all(w&m!=x for m,x in selected) for w in range(4)):
            continue
        adj = {i:{} for i in range(4)}
        for m,x in selected:
            excluded = [2*i+((x>>i)&1) for i in range(2) if m>>i&1]
            a,b = excluded[0],excluded[-1]
            adj[a][b^1] = adj[b][a^1] = (m,x)
        for i in (0,2):
            paths = [find_path(adj,i+j,i+1-j) for j in range(2)]
            if all(paths):
                break
        assert all(paths)
        for actual in range(4):
            def true(lit):
                return actual>>(lit//2)&1 == lit%2
            path = paths[not true(i)]
            while len(path)>2:
                pivot = len(path)//2
                path = path[pivot:] if true(path[pivot]) else path[:pivot+1]
            m,x = adj[path[0]][path[1]]
            assert actual&m == x
            count += 1
    return count


def path_lists():
    # Every Boolean table on three coordinates. Each private order
    # reads the shortest monochromatic prefix at the same base.
    from itertools import permutations
    domains = projection(3)
    words = range(8)
    records = [(sum(1<<x for x in dom),c) for dom in domains for c in (0,1)]
    compatible = {(b,m):{j for j,dom in enumerate(domains)
                          if any(x&m == b&m for x in dom)}
                  for b,m in product(words,repeat=2)}
    checks = 0
    for f in range(256):
        allowed = [i for i,(mask,c) in enumerate(records)
                   if (mask&f)==(mask if c else 0)]
        for b in words:
            g = (f>>b)&1
            correct = [i for i in allowed if i%2 != g]
            for order in permutations(range(3)):
                m = 0
                for a in order:
                    if all(f>>x&1==g for x in words if x&m==b&m):
                        break
                    m |= 1<<a
                # Simulate tests only on incompatible records.
                observed = [i for i in allowed if i%2 != g and i//2 not in compatible[b,m]]
                assert observed == correct
                checks += 1
    print('DT76 projected domains, private order lists, failed clauses',
          len(domains),checks,conflicting_clauses())


def polynomials():
    n = 4
    monomials = [i for i in range(1<<n) if i.bit_count()<=2]
    # Weight <=2 is an explicit hitting set on these four variables.
    count = 0
    for coeff in product((0,1), repeat=len(monomials)):
        if not any(coeff):
            continue
        values = [sum(c for c,m in zip(coeff,monomials) if x&m == m)%2
                  for x in range(1<<n)]
        degree = max(m.bit_count() for m,c in zip(monomials,coeff) if c)
        assert sum(values)>=1<<(n-degree)
        assert any(values[m] for m in monomials)
        for j in range(n):
            flips = sum(v!=values[x^(1<<j)] for x,v in enumerate(values))
            assert not flips or flips >= 1<<(n-degree+1)
        count += 1
    print('DT77 nonzero polynomials', count)


def matched_data():
    checks = 0
    for n in (1,2,3):
        N = 1<<n
        for h in range(N):
            for x in range(1<<N):
                y = [((x>>(h^v))&1)^(((h^v)&v).bit_count()&1) for v in range(N)]
                for u in range(N):
                    v = u^h
                    assert (x>>u)&1 == y[v]^((u&v).bit_count()&1)
                    checks += 1
    print('DT77 matched data comparisons',checks)


if __name__ == '__main__':
    path_lists()
    polynomials()
    matched_data()
