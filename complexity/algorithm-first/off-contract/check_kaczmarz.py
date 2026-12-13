"""Measure limiting edge corrections by exact full sweeps and compare with genus."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from random import Random


def cycle_basis(n, edges):
    tree = [[] for _ in range(n)]
    basis = []
    for i, (u, v) in enumerate(edges):
        paths = {v: []}
        todo = [v]
        while todo and u not in paths:
            w = todo.pop()
            for z, edge, sign in tree[w]:
                if z not in paths:
                    paths[z] = paths[w] + [(edge, sign)]
                    todo.append(z)
        if u in paths:
            cycle = [0] * len(edges)
            cycle[i] = 1
            for edge, sign in paths[u]:
                cycle[edge] = sign
            basis.append(cycle)
        else:
            tree[u].append((v, i, 1))
            tree[v].append((u, i, -1))
    if len(edges) - len(basis) != n-1:
        return None
    return basis


def sweep(edges, order, x, data, weights=None):
    x = list(map(Q, x))
    transfers = [0] * len(edges)
    for e in order:
        u, v = edges[e]
        divisor = 2 if weights is None else 1 + weights[e]
        t = (data[e] - (x[v]-x[u])) / divisor
        x[u] -= t
        x[v] += t
        transfers[e] = t
    return x, transfers


def reduce_rows(rows, ncols):
    a = [list(map(Q, row)) for row in rows]
    rank = 0
    for col in range(ncols):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        scale = a[rank][col]
        a[rank] = [v / scale for v in a[rank]]
        for i, row in enumerate(a):
            if i != rank and row[col]:
                a[i] = [v - row[col] * w for v, w in zip(row, a[rank])]
        rank += 1
    return rank, a


def response(n, edges, order, basis, weights=None):
    # Solve the boundary fixed point of a literal sweep with x[0]=0.
    hom = []
    for i in range(1, n):
        x = [int(j == i) for j in range(n)]
        y, _ = sweep(edges, order, x, [0]*len(edges), weights)
        hom.append([a-b for a, b in zip(x[1:], y[1:])])
    offsets = [sweep(edges, order, [0]*n, h, weights)[0][1:] for h in basis]
    rank, reduced = reduce_rows(zip(*hom, *offsets), n-1)
    assert rank == n-1
    results = []
    for j, h in enumerate(basis):
        x = [Q(0)] + [r[n-1+j] for r in reduced]
        y, q = sweep(edges, order, x, h, weights)
        energy = sum(z*z for z in q) if weights is None else sum(w*z*z for w,z in zip(weights,q))
        assert x == y and energy == sum(z*w for z,w in zip(q,h))
        results.append(q)
    return results


def count_cycles(perm):
    remaining = set(perm)
    count = 0
    while remaining:
        i = next(iter(remaining))
        while i in remaining:
            remaining.remove(i)
            i = perm[i]
        count += 1
    return count


def topology(n, edges, order):
    labels = list(range(n))
    stars = [[] for _ in range(n)]
    for e in order:
        u, v = edges[e]
        stars[u].append(2*e)
        stars[v].append(2*e+1)
        labels[u], labels[v] = labels[v], labels[u]
    successor = [0] * (2*len(edges))
    for star in stars:
        for here, later in zip(star, star[1:] + star[:1]):
            successor[here ^ 1] = later
    faces = count_cycles(successor)
    assert faces == count_cycles(labels)
    return 2 - n + len(edges) - faces


def check_order(n, edges, order, basis):
    q = response(n, edges, order, basis)
    discrepancy = [[u-v for u,v in zip(a,h)] for a,h in zip(q,basis)]
    rank, _ = reduce_rows(discrepancy, len(edges))
    assert rank == topology(n, edges, order)
    return q


def subdivision_ranks(n, edges):
    subdivided = []
    stars = [[] for _ in range(n)]
    for e, (u, v) in enumerate(edges):
        midpoint = n + e
        stars[u].append(len(subdivided))
        subdivided.append((u, midpoint))
        stars[v].append(len(subdivided))
        subdivided.append((midpoint, v))

    # Anchor each cyclic order at its first edge, then enumerate all rotations.
    choices = [[(star[0],) + rest for rest in permutations(star[1:])] for star in stars]
    vertices = n + len(edges)
    basis = cycle_basis(vertices, subdivided)
    ranks = set()
    for rotations in product(*choices):
        order = tuple(e for star in rotations for e in star)
        forward = response(vertices, subdivided, order, basis)
        backward = response(vertices, subdivided, order[::-1], basis)
        differences = [[a - b for a, b in zip(f, r)] for f, r in zip(forward, backward)]
        rank, _ = reduce_rows(differences, len(subdivided))
        assert rank == topology(vertices, subdivided, order)
        ranks.add(rank)
    return ranks


def check_diamond_residuals(edges):
    data = [1, 0, 0, 0, 0]

    def residual(x):
        return [b - (x[v] - x[u]) for b, (u, v) in zip(data, edges)]

    minimax = residual([0, Q(2, 3), Q(1, 3), Q(1, 3)])
    triangle_mean = Q(sum(data[:3]), 3)
    assert max(map(abs, minimax)) == triangle_mean == Q(1, 3)
    least_squares = residual([0, Q(1, 2), Q(1, 4), Q(1, 4)])
    divergence = [0] * 4
    for (u, v), r in zip(edges, least_squares):
        divergence[u] -= r
        divergence[v] += r
    assert divergence == [0] * 4 and max(map(abs, least_squares)) == Q(1, 2)


def main():
    edges = [(0,1),(1,2),(2,0),(1,3),(3,0)]
    check_diamond_residuals(edges)
    basis = [[1,1,1,0,0], [1,0,0,1,1]]
    planar = check_order(4, edges, (1,0,2,3,4), basis)
    torus = check_order(4, edges, (0,1,2,3,4), basis)
    assert planar == basis
    assert torus[0] == [Q(2,3),1,1,Q(-1,3),Q(-1,3)]
    print("Diamond: planar transfer equals input; torus transfer is (2/3,1,1,-1/3,-1/3).")
    edges = [(0,1),(1,2),(2,0),(0,3),(3,4),(4,0)]
    basis = [[1,1,1,0,0,0], [0,0,0,1,1,1]]
    block_order = (0,1,2,3,4,5)
    interleaved = (0,3,1,2,4,5)
    assert check_order(5, edges, block_order, basis) == basis
    for order, q2 in ((interleaved, Q(-3,10)), (interleaved[::-1], Q(3,10))):
        assert check_order(5, edges, order, basis)[0] == [Q(9,10)]*3 + [q2]*3
    print("Two triangles: interleaving gives second transfer -3/10; reversal gives +3/10.")
    total = 0
    for n in (2,3,4):
        possible = tuple(combinations(range(n), 2))
        for m in range(n-1, len(possible)+1):
            for edges in combinations(possible, m):
                basis = cycle_basis(n, edges)
                if basis is None:
                    continue
                for order in permutations(range(m)):
                    check_order(n, edges, order, basis)
                    total += 1
    print(f"Literal transfer ranks and both genus counts agree for all {total} connected edge-ordered labeled graphs on 2–4 vertices.")
    rng = Random(174)
    for n in range(5,9):
        for _ in range(30):
            edges = sorted(set((i-1,i) for i in range(1,n)) |
                           {e for e in combinations(range(n),2) if rng.random()<0.35})
            order = list(range(len(edges)))
            rng.shuffle(order)
            check_order(n, edges, order, cycle_basis(n, edges))
    print("Also passed 120 seeded connected graphs on 5–8 vertices.")
    assert subdivision_ranks(4, list(combinations(range(4), 2))) == {0, 2}
    assert subdivision_ranks(6, [(u, v) for u in range(3) for v in range(3, 6)]) == {2, 4}
    print("Forward/reverse rank spectra over all subdivided rotations: K4 {0,2}; K3,3 {2,4}.")


if __name__ == '__main__':
    main()
