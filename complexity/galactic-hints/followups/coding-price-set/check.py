#!/usr/bin/env python3
"""Checks for README.md in this folder (which distances are prices for network coding, and the
4 x 4 grid instance of SURVEY.md section 5).

Run from the workspace root (about 15 s; 20 s when the machine is busy):

    .venv/bin/python -B complexity/galactic-hints/followups/coding-price-set/check.py

Optional, not part of the default run (one core, under 200 MB, minutes):

    ... check.py --census 4 101 1000        random permutations 0..999 of the stream with seed 101
    ... check.py --census 4 101 2000 1000   the next thousand (README section 5 uses 0..2999 of
                                            seeds 101 and 102)
    ... check.py --census 5 201 300         5 x 5 grid: the optimal dual of each permutation, by shape
    ... check.py --around 0 1500            best-first search around a permutation with a gap

What the default run checks, all in exact rational arithmetic:
 1. The instance: a routing of rate 11/24 (found by z3, then verified here without z3), and the
    least cut bound 1/2 (enumeration, imported from experiments/survey_probes.py).
 2. The map of the 16 sites onto the five vertices of K_{2,3}: every link goes to one vertex or to
    an edge of K_{2,3}; 11 links are not collapsed; the 16 demands have total K_{2,3}-distance 24.
    So no routing exceeds 11/24.  The optimal dual of the routing LP is unique (z3).
 3. The bookkeeping of the entropy proof of Theorem A (README section 2) on this instance and on
    400 random maps of random small networks: every transmission is charged its distance, and
    every message is counted (its distance + 1) times.  Soundness test: the bound that the
    bookkeeping implies is never exceeded by the best routing.
 4. Theorem A on the Okamura-Seymour instance gives 3/4, which a routing attains.
 5. The census: every listed permutation of the 4 x 4 grid whose routing rate is below all cut
    bounds comes with a map to K_{2,3} of the same ratio, and a routing attains it.  The first 24
    steps of the search around the survey instance are re-run.
 6. Two small arithmetic remarks used in the README.
"""
import itertools
import os
import random
import sys
import time
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'experiments'))
from survey_probes import best_cut, grid  # noqa: E402  (same grid numbering as the survey)
from z3 import Optimize, Or, Real, Solver, Sum, sat, unsat  # noqa: E402

PERM = [13, 0, 15, 6, 14, 1, 9, 4, 10, 12, 8, 3, 7, 2, 5, 11]
# site -> vertex of K_{2,3}; sides {A, C} and {B, D, E}
POINT = ['A', 'A', 'A', 'A',
         'A', 'A', 'B', 'B',
         'A', 'D', 'C', 'C',
         'E', 'C', 'C', 'C']
SIDE = {'A': 0, 'C': 0, 'B': 1, 'D': 1, 'E': 1}


def rho(point, side, u, v):
    """Distance in the complete multipartite graph between the images of u and v: 0 for the same
    vertex, 1 for vertices in different parts, 2 for different vertices of one part."""
    if point[u] == point[v]:
        return 0
    return 1 if side[point[u]] != side[point[v]] else 2


def sessions_of(perm):
    return [(s, t) for s, t in enumerate(perm) if s != t]


# ---------------------------------------------------------------- routing: primal and dual
def max_routing(n, edges, sessions):
    """Maximum common routing rate, with a flow that is re-verified here in exact arithmetic."""
    opt, lam = Optimize(), Real('lam')
    f = [[(Real(f'f{c}_{e}'), Real(f'g{c}_{e}')) for e in range(len(edges))] for c in range(len(sessions))]
    for c, (s, t) in enumerate(sessions):
        net = [[] for _ in range(n)]
        for e, (u, v) in enumerate(edges):
            a, b = f[c][e]
            opt.add(a >= 0, b >= 0)
            net[u].append(a - b)
            net[v].append(b - a)
        for v in range(n):
            opt.add(Sum(net[v]) == (lam if v == s else (-lam if v == t else 0)))
    for e in range(len(edges)):
        opt.add(Sum([x for c in range(len(sessions)) for x in f[c][e]]) <= 1)
    h = opt.maximize(lam)
    assert opt.check() == sat
    m = opt.model()
    val = lambda x: Fraction(str(m.eval(x, model_completion=True)))
    rate = val(lam)
    flow = [[(val(a), val(b)) for a, b in row] for row in f]
    verify_flow(n, edges, sessions, rate, flow)
    return rate


def verify_flow(n, edges, sessions, rate, flow):
    load = [Fraction(0)] * len(edges)
    for c, (s, t) in enumerate(sessions):
        net = [Fraction(0)] * n
        for e, (u, v) in enumerate(edges):
            a, b = flow[c][e]
            assert a >= 0 and b >= 0
            net[u] += a - b
            net[v] += b - a
            load[e] += a + b
        for v in range(n):
            assert net[v] == (rate if v == s else (-rate if v == t else 0))
    assert all(x <= 1 for x in load)


def metric_ratio(n, edges, sessions, point, side):
    """(sum over links of distance) / (sum over demands of distance) for a map to K_{a,b}.
    The distance is a semimetric (checked), so the ratio bounds every routing rate."""
    pts = sorted(set(point))
    rep = {x: point.index(x) for x in pts}
    for x, y, z in itertools.product(pts, repeat=3):
        assert rho(point, side, rep[x], rep[z]) <= rho(point, side, rep[x], rep[y]) + rho(point, side, rep[y], rep[z])
    cap = sum(rho(point, side, u, v) for u, v in edges)
    dem = sum(rho(point, side, s, t) for s, t in sessions)
    return Fraction(cap, dem), cap, dem


def dual_is_unique(n, edges, sessions, lengths, cap, dem):
    """No other length function with sum of lengths = cap and sum of distances = dem (z3)."""
    s = Solver()
    ln = [Real(f'l{e}') for e in range(len(edges))]
    s.add([x >= 0 for x in ln])
    tot = []
    for i, (a, b) in enumerate(sessions):
        p = [Real(f'p{i}_{v}') for v in range(n)]
        s.add(p[a] == 0)
        for e, (u, v) in enumerate(edges):
            s.add(p[v] - p[u] <= ln[e], p[u] - p[v] <= ln[e])
        tot.append(p[b])
    s.add(Sum(tot) == dem, Sum(ln) == cap)
    assert s.check() == sat                       # the system itself is consistent
    s.add(Or([ln[e] != lengths[e] for e in range(len(edges))]))
    return s.check() == unsat


def check_instance():
    n, edges = grid(4)
    sessions = sessions_of(PERM)
    assert len(sessions) == 16 and len(edges) == 24
    rate = max_routing(n, edges, sessions)
    cut = best_cut(n, edges, [(min(a, b), max(a, b), 1) for a, b in sessions])
    assert (rate, cut) == (Fraction(11, 24), Fraction(1, 2))
    print(f"1  4 x 4 grid, the permutation of the survey: routing rate {rate} (flow verified), least cut {cut}")

    lengths = [rho(POINT, SIDE, u, v) for u, v in edges]
    assert set(lengths) <= {0, 1}                 # no link joins two different vertices of one side
    ratio, cap, dem = metric_ratio(n, edges, sessions, POINT, SIDE)
    assert (cap, dem, ratio) == (11, 24, rate)
    quotient = sorted({tuple(sorted((POINT[u], POINT[v]))) for u, v in edges if POINT[u] != POINT[v]})
    assert quotient == [('A', 'B'), ('A', 'D'), ('A', 'E'), ('B', 'C'), ('C', 'D'), ('C', 'E')]
    assert dual_is_unique(n, edges, sessions, lengths, cap, dem)
    print(f"2  map onto K_2,3: {cap} links not collapsed, demands at total distance {dem}, ratio {ratio};")
    print("     the optimal dual length function of the routing LP is unique and is this one")
    return n, edges, sessions


# ---------------------------------------------------------------- bookkeeping of Theorem A
def proof_bookkeeping(n, edges, sessions, point, side, all_node_sets):
    """Follows the proof in README section 2 literally.  point[v] is the vertex of the complete
    multipartite graph that site v is mapped to, side[x] the part of vertex x (any number of parts).
    The universe is the set of directed transmissions and messages.  Rules used to close a set Z
    (both are functional dependences valid for every code):
      input-output:  transmissions into U and messages starting in U  ->  transmissions out of U
                     and messages ending in U;
      crypto:        transmissions into and out of U  ->  messages with exactly one end in U.
    Returns (number of times each link is charged, number of chain sets containing each message)."""
    arcs = [(u, v) for u, v in edges] + [(v, u) for u, v in edges]
    na = len(arcs)
    msg = lambda i: 1 << (na + i)
    labels = sorted(set(point))
    parts = sorted({side[x] for x in labels})
    fibre = {x: [v for v in range(n) if point[v] == x] for x in labels}

    def masks(nodes):
        inside = set(nodes)
        m_in = m_out = m_src = m_dst = m_sep = 0
        for i, (u, v) in enumerate(arcs):
            if u not in inside and v in inside:
                m_in |= 1 << i
            if u in inside and v not in inside:
                m_out |= 1 << i
        for i, (s, t) in enumerate(sessions):
            if s in inside:
                m_src |= msg(i)
            if t in inside:
                m_dst |= msg(i)
            if (s in inside) != (t in inside):
                m_sep |= msg(i)
        return m_in, m_out, m_src, m_dst, m_sep

    if all_node_sets:
        node_sets = [[v for v in range(n) if (b >> v) & 1] for b in range(1, (1 << n) - 1)]
    else:                                          # unions of fibres are enough
        node_sets = [sum((fibre[x] for x in c), []) for r in range(1, len(labels))
                     for c in itertools.combinations(labels, r)]
    rules = [masks(u) for u in node_sets]

    def close(z):
        while True:
            z0 = z
            for m_in, m_out, m_src, m_dst, m_sep in rules:
                if (m_in | m_src) & ~z == 0:
                    z |= m_out | m_dst
                if (m_in | m_out) & ~z == 0:
                    z |= m_sep
            if z == z0:
                return z

    def chain(family):
        """B_1, B_2, ...: B_k is the set of elements lying in at least k members of the family."""
        out = []
        for k in range(1, len(family) + 1):
            b_k = 0
            for combo in itertools.combinations(family, k):
                inter = -1
                for z in combo:
                    inter &= z
                b_k |= inter
            out.append(b_k)
        return out

    gen = {}
    for x in labels:
        m_in, _, m_src, _, _ = masks(fibre[x])
        gen[x] = m_in | m_src                      # G_x of the README
    within = {j: 0 for j in parts}                 # E_j: transmissions between two vertices of part j
    for i, (u, v) in enumerate(arcs):
        if point[u] != point[v] and side[point[u]] == side[point[v]]:
            within[side[point[u]]] |= 1 << i
    charged = [sum((gen[x] >> i) & 1 for x in labels) + sum((within[j] >> i) & 1 for j in parts)
               for i in range(na)]
    assert all(sum((gen[x] >> (na + i)) & 1 for x in labels) == 1 for i in range(len(sessions)))
    assert all(charged[i] == charged[i + len(edges)] for i in range(len(edges)))

    counted = [0] * len(sessions)

    def count(z):
        z = close(z)
        for i in range(len(sessions)):
            counted[i] += (z >> (na + i)) & 1

    second = []
    for j in parts:                                # first chain, inside each part
        b = chain([close(gen[x]) for x in labels if side[x] == j])   # the sets A_x = Dom(G_x)
        second.append(b[0])                        # B^j_1
        for b_k in b[1:]:
            count(b_k)
        second.append(within[j])                   # E_j
    for d_k in chain(second):                      # second chain, across the parts
        count(d_k)
    return charged[:len(edges)], counted


def check_proof(n, edges, sessions):
    charged, counted = proof_bookkeeping(n, edges, sessions, POINT, SIDE, all_node_sets=True)
    assert charged == [rho(POINT, SIDE, u, v) for u, v in edges] and sum(charged) == 11
    assert all(c == rho(POINT, SIDE, s, t) + 1 for (s, t), c in zip(sessions, counted))
    assert sum(counted) - len(sessions) == 24
    rng = random.Random(5)
    for trial in range(400):
        m = rng.randint(3, 8)
        pairs = [(u, v) for u in range(m) for v in range(u + 1, m)]
        e2 = rng.sample(pairs, rng.randint(m - 1, len(pairs)))
        s2 = [tuple(rng.sample(range(m), 2)) for _ in range(rng.randint(1, 6))]
        npts = rng.randint(2, m)
        point = [rng.randrange(npts) for _ in range(m)]
        nparts = 2 if trial < 200 else rng.randint(1, 4)
        side = {x: rng.randrange(nparts) for x in range(npts)}
        charged, counted = proof_bookkeeping(m, e2, s2, point, side, all_node_sets=False)
        assert charged == [rho(point, side, u, v) for u, v in e2]
        assert all(c >= rho(point, side, s, t) + 1 for (s, t), c in zip(s2, counted))
        # Soundness: the bookkeeping proves (sum of charges) >= rate * (sum of counts - 1) for every
        # code with unit capacities.  A routing is a code, so the best routing must obey it.
        if trial % 4 == 0 and sum(counted) > len(s2):
            assert max_routing(m, e2, s2) * (sum(counted) - len(s2)) <= sum(charged)
    print("3  Theorem A bookkeeping: on the instance each link is charged its K_2,3 length (total 11) and each")
    print("     message is counted exactly distance + 1 times; on 400 random maps (200 with two parts, 200 with")
    print("     one to four parts) at least distance + 1 times, and the bound it implies is never beaten by routing")


def check_okamura_seymour():
    # K_{2,3}: sites 0, 1 on one side, 2, 3, 4 on the other; demands 0-1, 2-3, 3-4, 4-2
    n, edges = 5, [(a, b) for a in (0, 1) for b in (2, 3, 4)]
    sessions = [(0, 1), (2, 3), (3, 4), (4, 2)]
    point, side = list(range(5)), {0: 0, 1: 0, 2: 1, 3: 1, 4: 1}
    ratio, _, _ = metric_ratio(n, edges, sessions, point, side)
    assert ratio == Fraction(3, 4) == max_routing(n, edges, sessions)
    assert best_cut(n, edges, [(min(a, b), max(a, b), 1) for a, b in sessions]) == 1
    print("4  Okamura-Seymour instance on K_2,3: Theorem A gives 3/4, routing attains 3/4, least cut 1")


# ---------------------------------------------------------------- census of 4 x 4 permutations
# Permutations of the 4 x 4 grid with routing rate below every cut bound, found among random
# permutations (random.Random(seed).shuffle, see run_census), each with a map to K_{a,b}.
# Entries: (seed, index in the batch, permutation, rate, least cut, point of each site, side of each point)
CENSUS = [
    (101, 1625, [13, 15, 1, 2, 5, 6, 8, 14, 3, 11, 0, 9, 12, 4, 7, 10],
     '5/11', '1/2', ['P', 'P', 'Q', 'Q', 'P', 'P', 'Q', 'Q', 'R', 'R', 'S', 'Q', 'R', 'R', 'R', 'T'],
     {'P': 0, 'S': 0, 'T': 0, 'Q': 1, 'R': 1}),
    (102, 373, [7, 1, 15, 2, 4, 13, 8, 3, 9, 6, 5, 14, 0, 12, 11, 10],
     '11/18', '5/8', ['P', 'P', 'P', 'Q', 'P', 'P', 'Q', 'Q', 'R', 'R', 'S', 'Q', 'R', 'R', 'R', 'T'],
     {'P': 0, 'S': 0, 'T': 0, 'Q': 1, 'R': 1}),
    (102, 1243, [9, 0, 2, 4, 14, 10, 3, 7, 5, 15, 13, 8, 12, 1, 11, 6],
     '5/9', '3/5', ['P', 'Q', 'Q', 'Q', 'P', 'Q', 'Q', 'Q', 'R', 'S', 'Q', 'Q', 'R', 'R', 'T', 'T'],
     {'P': 0, 'S': 0, 'T': 0, 'Q': 1, 'R': 1}),
]
CENSUS_BATCHES = [(101, 3000, 1), (102, 3000, 2)]   # (seed, permutations examined, number with a gap)
AROUND_SAMPLE = (24, 8, 8)   # (evaluations, gaps, K_2,3 pullbacks) expected from run_around(0, 24)


def routable(n, edges, sessions, rate):
    s = Solver()
    load = [[] for _ in edges]
    for c, (a, b) in enumerate(sessions):
        net = [[] for _ in range(n)]
        for e, (u, v) in enumerate(edges):
            f, g = Real(f'f{c}_{e}'), Real(f'g{c}_{e}')
            s.add(f >= 0, g >= 0)
            net[u].append(f - g)
            net[v].append(g - f)
            load[e] += [f, g]
        for v in range(n):
            s.add(Sum(net[v]) == (rate if v == a else (-rate if v == b else 0)))
    for e in range(len(edges)):
        s.add(Sum(load[e]) <= 1)
    return s.check() == sat


def check_census():
    n, edges = grid(4)
    for seed, index, perm, rate, cut, point, side in CENSUS:
        rate, cut = Fraction(rate), Fraction(cut)
        sessions = sessions_of(perm)
        assert sorted(perm) == list(range(n)) and rate < cut
        assert best_cut(n, edges, [(min(a, b), max(a, b), 1) for a, b in sessions]) == cut
        ratio, _, _ = metric_ratio(n, edges, sessions, point, side)
        assert ratio == rate                       # no routing and (Theorem A) no code exceeds it
        assert routable(n, edges, sessions, rate)  # and a routing attains it
        assert sorted(sum(1 for x in set(point) if side[x] == j) for j in (0, 1)) == [2, 3]
    total = sum(b[1] for b in CENSUS_BATCHES)
    assert sum(b[2] for b in CENSUS_BATCHES) == len(CENSUS)
    print(f"5  census: {len(CENSUS)} permutations with routing below all cuts (found among {total} random ones,")
    print("     not re-run here); each has a map to K_2,3 of ratio equal to its routing rate, which a routing attains")
    limit, gaps, certified = AROUND_SAMPLE
    assert run_around(0, limit, quiet=True) == (limit, gaps, certified, {(2, 3): certified})
    print(f"     search around the survey instance, first {limit} evaluations: {gaps} with a gap, all {certified} K_2,3 pullbacks")


def dual_lengths(n, edges, sessions):
    """An optimal dual of the routing LP: lengths with total demand distance 1 and least sum."""
    opt = Optimize()
    ln = [Real(f'l{e}') for e in range(len(edges))]
    opt.add([x >= 0 for x in ln])
    tot = []
    for i, (a, b) in enumerate(sessions):
        p = [Real(f'p{i}_{v}') for v in range(n)]
        opt.add(p[a] == 0)
        for e, (u, v) in enumerate(edges):
            opt.add(p[v] - p[u] <= ln[e], p[u] - p[v] <= ln[e])
        tot.append(p[b])
    opt.add(Sum(tot) == 1)
    opt.minimize(Sum(ln))
    assert opt.check() == sat
    m = opt.model()
    return [Fraction(str(m.eval(x, model_completion=True))) for x in ln]


def complete_bipartite_map(n, edges, lengths):
    """If the shortest-path distance of the lengths is a multiple of a pullback of some K_{a,b},
    return (point of each site, side of each point); otherwise None."""
    big = Fraction(10 ** 9)
    d = [[big] * n for _ in range(n)]
    for v in range(n):
        d[v][v] = Fraction(0)
    for (u, v), w in zip(edges, lengths):
        d[u][v] = d[v][u] = min(d[u][v], w)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] + d[k][j] < d[i][j]:
                    d[i][j] = d[i][k] + d[k][j]
    point = [min(w for w in range(n) if d[v][w] == 0) for v in range(n)]
    pts = sorted(set(point))
    positive = sorted({d[a][b] for a in pts for b in pts if a != b})
    if not positive or not {x / positive[0] for x in positive} <= {1, 2}:
        return None
    far = lambda a, b: a != b and d[a][b] == 2 * positive[0]
    side = {}
    for a in pts:
        if a not in side:
            side[a] = len(set(side.values()))
            for b in pts:
                if far(a, b):
                    side[b] = side[a]
    if len(set(side.values())) > 2 or any((side[a] == side[b]) != far(a, b) for a in pts for b in pts if a != b):
        return None
    return point, side


def run_census(k, seed, count, first=0):
    """Permutations number first .. count-1 of the stream random.Random(seed).shuffle on the k x k
    grid.  For k <= 4 the least cut is computed and the permutations with routing below it are
    listed with their map.  For k >= 5 cuts are not enumerated; the optimal dual returned by z3 is
    classified instead (shape (1, 1) is a cut distance)."""
    from collections import Counter
    n, edges = grid(k)
    rng = random.Random(seed)
    gaps, shapes, start = 0, Counter(), time.time()
    for index in range(count):
        perm = list(range(n))
        rng.shuffle(perm)
        sessions = sessions_of(perm)
        if index < first or not sessions:
            continue
        lengths = dual_lengths(n, edges, sessions)
        rate = sum(lengths)
        found = complete_bipartite_map(n, edges, lengths)
        if k <= 4:
            cut = best_cut(n, edges, [(min(a, b), max(a, b), 1) for a, b in sessions])
            if rate == cut:
                continue
            assert rate < cut
            gaps += 1
            if found is not None:
                print(f"    {(seed, index, perm, str(rate), str(cut), found[0], found[1])},", flush=True)
        if found is None:
            shapes['none'] += 1
            print(f"   NOT CERTIFIED by this optimal dual: {(seed, index, perm, str(rate))}", flush=True)
        else:
            point, side = found
            shapes[tuple(sorted(sum(1 for x in set(point) if side[x] == j) for j in set(side.values())))] += 1
    what = f"{gaps} with routing below all cuts, their duals" if k <= 4 else "optimal duals"
    print(f"census: grid {k} x {k}, seed {seed}, permutations {first} to {count - 1}, {what} by shape "
          f"{dict(shapes)}, {time.time() - start:.0f} s")


def run_around(start, limit, quiet=False):
    """Best-first search by transpositions of the destinations, starting from the survey instance
    (start = 0) or the k-th entry of CENSUS (start = k).  Only permutations with a gap are
    expanded, the one with the largest (least cut) / (routing rate) first.  Deterministic."""
    import heapq
    from collections import Counter
    n, edges = grid(4)
    first = tuple(([PERM] + [c[2] for c in CENSUS])[start])

    def evaluate(perm):
        sessions = sessions_of(perm)
        cut = best_cut(n, edges, [(min(a, b), max(a, b), 1) for a, b in sessions])
        lengths = dual_lengths(n, edges, sessions)
        rate = sum(lengths)
        if rate == cut:
            return None
        assert rate < cut
        return cut / rate, complete_bipartite_map(n, edges, lengths)

    seen, heap, shapes = {first}, [], Counter()
    evaluated = gaps = certified = pushed = 0
    largest = Fraction(1)

    def record(perm):
        nonlocal evaluated, gaps, certified, pushed, largest
        evaluated += 1
        res = evaluate(perm)
        if res is None:
            return
        ratio, found = res
        gaps += 1
        largest = max(largest, ratio)
        heapq.heappush(heap, (-ratio, pushed, perm))
        pushed += 1
        if found is None:
            print(f"   NOT CERTIFIED by this optimal dual: {list(perm)}", flush=True)
        else:
            point, side = found
            certified += 1
            shapes[tuple(sorted(sum(1 for x in set(point) if side[x] == j) for j in set(side.values())))] += 1

    record(first)
    while heap and evaluated < limit:
        _, _, p = heapq.heappop(heap)
        for i, j in itertools.combinations(range(n), 2):
            q = list(p)
            q[i], q[j] = q[j], q[i]
            q = tuple(q)
            if q in seen:
                continue
            seen.add(q)
            record(q)
            if evaluated >= limit:
                break
    if not quiet:
        print(f"around start {start}: {evaluated} permutations evaluated, {gaps} with routing below all cuts, "
              f"{certified} of them closed by a complete bipartite pullback, shapes {dict(shapes)}, "
              f"largest cut/routing {largest}")
    return evaluated, gaps, certified, dict(shapes)


# ---------------------------------------------------------------- small remarks
def check_remarks():
    # The 182-vertex bipartite graph of Braverman and He has 735 links; a planar bipartite graph
    # on v >= 3 vertices has at most 2v - 4.
    assert 735 > 2 * 182 - 4
    # Their routing bound: 735 links, 157 demands at distance at least 5.
    assert Fraction(735, 157 * 5) == Fraction(147, 157)
    # The 4-cycle with unit sides is a sum of two cut distances (so it is a price for coding), and
    # it violates "squared diagonals at most squared sides" (the inequality of tensor prices).
    cyc = lambda i, j: min((i - j) % 4, (j - i) % 4)
    cut1 = lambda i, j: int((i in (0, 1)) != (j in (0, 1)))
    cut2 = lambda i, j: int((i in (1, 2)) != (j in (1, 2)))
    assert all(cyc(i, j) == cut1(i, j) + cut2(i, j) for i in range(4) for j in range(4))
    assert cyc(0, 2) ** 2 + cyc(1, 3) ** 2 > sum(cyc(i, (i + 1) % 4) ** 2 for i in range(4))
    print("6  remarks: 735 > 2*182 - 4 (the 182-vertex counterexample is not planar); the 4-cycle is a sum")
    print("     of two cut distances and has squared diagonals 8 > squared sides 4")


if __name__ == '__main__':
    if len(sys.argv) in (5, 6) and sys.argv[1] == '--census':
        run_census(*[int(x) for x in sys.argv[2:]])
        sys.exit(0)
    if len(sys.argv) == 4 and sys.argv[1] == '--around':
        run_around(int(sys.argv[2]), int(sys.argv[3]))
        sys.exit(0)
    t0 = time.time()
    inst = check_instance()
    check_proof(*inst)
    check_okamura_seymour()
    check_census()
    check_remarks()
    print(f"({time.time() - t0:.1f} s)")
    print("ALL PASS")
