"""Referee checks for math-beam/ (seed.md, seed_traces.md, arrow.md, absence.md, order.md, README closed branch).

Independent of the *_check.py scripts there.  State of the folder reviewed: 2026-11-25 ~21:20 UTC."""
import sys
sys.dont_write_bytecode = True
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, prod
import random

random.seed(20261125)
SECTION = sys.argv[1] if len(sys.argv) > 1 else "all"


def want(name):
    return SECTION in ("all", name)


# =====================================================================  SEED
def set_partitions_into_cells(objs, q):
    if not objs:
        yield ()
        return
    first = objs[0]
    for rest in combinations(objs[1:], q - 1):
        cell = (first,) + rest
        left = tuple(o for o in objs if o not in cell)
        for tail in set_partitions_into_cells(left, q):
            yield (cell,) + tail


def carry_encode(k, q, cells, slot):
    """Objects are numbered o = symbol*q + slot'; the slot picks the object in the sorted cell."""
    word = []
    for cell in cells:
        o = sorted(cell)[slot]
        sym, slot = divmod(o, q)
        word.append(sym)
    return tuple(word), slot


if want("seed"):
    # (a) carrying construction is a bijection on every context tuple, several (k,q)
    for k, q, nmax in [(3, 2, 3), (4, 2, 2), (3, 3, 2), (5, 2, 1), (4, 3, 1)]:
        ctxs = list(set_partitions_into_cells(tuple(range(k * q)), q))
        for n in range(1, nmax + 1):
            tuples = product(ctxs, repeat=n)
            if len(ctxs) ** n > 4000:
                tuples = [tuple(random.choice(ctxs) for _ in range(n)) for _ in range(1500)]
            for ct in tuples:
                outs = {carry_encode(k, q, cells, s) for cells in product(*ct) for s in range(q)}
                assert len(outs) == k ** n * q
        print(f"seed: carrying rule bijective for k={k}, q={q}, n<={nmax} ({len(ctxs)} contexts)")

    # (b) one-round exact selectors are stars: exhaustive for (k,q)=(3,2) and (4,2) via integer programming by hand
    def exact_selectors(k, q):
        objs = tuple(range(k * q))
        cells = list(combinations(objs, q))
        ctxs = list(set_partitions_into_cells(objs, q))
        size = comb(k * q, q) // k
        found = []
        # an exact selector is intersecting; grow intersecting families by DFS
        idx = {c: i for i, c in enumerate(cells)}
        disjoint = [[not set(a) & set(b) for b in cells] for a in cells]

        def rec(start, chosen):
            if len(chosen) == size:
                fam = set(chosen)
                if all(sum(idx[c] in fam for c in ctx) == 1 for ctx in ctxs):
                    found.append(frozenset(cells[i] for i in chosen))
                return
            if len(chosen) + (len(cells) - start) < size:
                return
            for i in range(start, len(cells)):
                if all(not disjoint[i][j] for j in chosen):
                    rec(i + 1, chosen + [i])

        rec(0, [])
        stars = {frozenset(c for c in cells if x in c) for x in objs}
        return set(found), stars

    for k, q in [(3, 2), (4, 2)]:
        sel, stars = exact_selectors(k, q)
        assert sel == stars, (k, q, len(sel))
        print(f"seed: one-round exact selectors for k={k}, q={q} are exactly the {len(stars)} stars (exhaustive)")
    # k=2 is excluded for a reason: complements
    sel, stars = exact_selectors(2, 2)
    print(f"seed: (k=2,q=2, outside the hypothesis k>=3): {len(sel)} selectors, {len(stars)} stars")

    # (c) kernel of the context-sum map mod d (heart of seed_traces.md), my own rank computation
    def rank_mod(rows, p):
        rows = [list(r) for r in rows]
        rank = 0
        ncol = len(rows[0])
        for col in range(ncol):
            piv = next((i for i in range(rank, len(rows)) if rows[i][col] % p), None)
            if piv is None:
                continue
            rows[rank], rows[piv] = rows[piv], rows[rank]
            inv = pow(rows[rank][col], -1, p)
            rows[rank] = [x * inv % p for x in rows[rank]]
            for i in range(len(rows)):
                if i != rank and rows[i][col] % p:
                    f = rows[i][col]
                    rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rank])]
            rank += 1
        return rank

    for k, q, d in [(4, 2, 2), (3, 2, 2), (3, 3, 3), (5, 2, 2)]:
        objs = tuple(range(k * q))
        cells = list(combinations(objs, q))
        ctxs = list(set_partitions_into_cells(objs, q))
        if len(ctxs) > 3000:
            ctxs = random.sample(ctxs, 3000)
        cidx = {c: i for i, c in enumerate(cells)}
        B = [[0] * len(cells) for _ in ctxs]
        for r, ctx in enumerate(ctxs):
            for c in ctx:
                B[r][cidx[c]] = 1
        nullity = len(cells) - rank_mod(B, d)
        # dimension of { c + sum_{x in E} t_x } with vanishing context sums, computed as a rank
        gens = [[1] * len(cells)] + [[int(x in c) for c in cells] for x in objs]
        fam_rank = rank_mod(gens, d)
        # impose the context-sum condition  k*c + sum_x t_x = 0 (mod d): basis of that hyperplane
        basis = []
        for x in range(1, len(objs)):                       # t_x = 1, t_0 = -1
            basis.append([(gens[1 + x][j] - gens[1][j]) % d for j in range(len(cells))])
        basis.append([(gens[0][j] - k * gens[1][j]) % d for j in range(len(cells))])   # c = 1, t_0 = -k
        for row in basis:
            assert all(sum(row[cidx[c]] for c in ctx) % d == 0 for ctx in ctxs)
        dim_ok = rank_mod(basis, d)
        assert dim_ok == nullity, (k, q, d, dim_ok, nullity)
        print(f"seed_traces: k={k}, q={q}, d={d}: kernel of context sums mod {d} has dimension {nullity} "
              f"= dimension of the affine family c+sum t_x (lemma confirmed)", flush=True)

    # (d) two-round selectors on eight cards: explicit twisted families, exactness and even traces
    objs = tuple(range(8))
    edges = list(combinations(objs, 2))
    pm = list(set_partitions_into_cells(objs, 2))
    assert len(pm) == 105
    tri = [tuple(combinations(t, 2)) for t in combinations(objs, 3)]

    def twisted(centre, cmap, flip):
        S = set()
        for j in objs:
            if j == centre:
                continue
            e1 = tuple(sorted((centre, j)))
            for m in objs:
                if m != cmap[j]:
                    e2 = tuple(sorted((cmap[j], m)))
                    S.add((e2, e1) if flip else (e1, e2))
        return S

    odd = 0
    for trial in range(40):
        centre = random.randrange(8)
        cmap = {j: random.randrange(8) for j in objs}
        S = twisted(centre, cmap, trial % 2)
        assert len(S) == 49
        assert all(sum((a, b) in S for a in M1 for b in M2) == 1 for M1 in random.sample(pm, 30) for M2 in pm)
        for T1 in tri:
            for T2 in tri:
                odd += sum((a, b) in S for a in T1 for b in T2) % 2
    assert odd == 0
    print("seed_traces: 40 random twisted two-round selectors on 8 cards are exact and have even trace on all 56x56 triangle products")
    print("   (16 fibres would have to share total trace 9 on one product: parity contradiction as stated)")
    # the conditions of the theorem as arithmetic
    for k in range(3, 9):
        for q in range(2, 9):
            assert k * q >= 2 * (q + 1)                      # third condition at n=2 with d=q
    assert not (9 >= 4 ** 2 + 4) and 3 == 3                  # k=q=3, n=3 falls outside, as the note says

# =====================================================================  ARROW
def block_counts(word, L):
    n = len(word)
    dbl = word + word
    return Counter(dbl[i:i + L] for i in range(n))


def first_asym_length(word):
    n = len(word)
    for L in range(1, n + 1):
        c = block_counts(word, L)
        if any(c[v] != c[v[::-1]] for v in c):
            return L
    return None


def necklaces(n, k):
    for w in product(range(k), repeat=n):
        if all(w <= w[i:] + w[:i] for i in range(1, n)):
            yield w


if want("arrow"):
    # (a) all-period theorem: exhaustive, my own enumeration, plus the factor-count inequality of the proof
    for k, lo, hi in [(2, 3, 16), (3, 3, 10), (4, 3, 7), (5, 3, 6)]:
        for n in range(lo, hi + 1):
            best = 0
            for w in necklaces(n, k):
                L = first_asym_length(w)
                if L is None:
                    continue
                assert 2 <= L <= 2 * n // 3, (w, L)
                P = len(block_counts(w, L - 1))
                assert n >= P and 2 * P >= 3 * L, (w, L, P)     # n >= P(l+1) >= 3L/2
                best = max(best, L)
            if best:
                assert best == 2 * n // 3 or n < 6, (k, n, best)
        print(f"arrow: alphabet {k}, periods {lo}..{hi}: every chiral necklace has first asymmetric block "
              f"<= floor(2n/3), and P(L-1) >= 3L/2 as in the proof")
    # sharpness for n < 6 with two symbols is vacuous; record the first chiral binary length
    assert all(first_asym_length(w) is None for n in range(1, 6) for w in necklaces(n, 2))

    # (b) lazy walk + noise: forward/backward block laws by exact HMM recursion
    def lazy_block_law(marks, n, p, q, L):
        """law of (label(X_0),...,label(X_{L-1})) for the stationary lazy walk: +1 w.p. p, -1 w.p. q."""
        states = {(x, (marks[x],)): Fr(1, n) for x in range(n)}
        for _ in range(L - 1):
            new = {}
            for (x, w), m in states.items():
                for dx, pr in ((1, p), (-1, q), (0, 1 - p - q)):
                    y = (x + dx) % n
                    key = (y, w + (marks[y],))
                    new[key] = new.get(key, 0) + m * pr
            states = new
        law = Counter()
        for (x, w), m in states.items():
            law[w] += m
        return law

    def noisy(law, eps):
        out = Counter()
        for w, m in law.items():
            for o in product((0, 1), repeat=len(w)):
                fl = sum(a != b for a, b in zip(w, o))
                out[o] += m * eps ** fl * (1 - eps) ** (len(w) - fl)
        return out

    cases = [((1, 2, 3), Fr(1, 2), Fr(1, 5), Fr(1, 4)), ((1, 2, 3), Fr(1, 3), Fr(1, 2), Fr(1, 10)),
             ((2, 3, 6), Fr(3, 5), Fr(1, 5), Fr(1, 3)), ((1, 4, 6), Fr(1, 7), Fr(2, 7), Fr(0)),
             ((1, 3, 5), Fr(2, 5), Fr(1, 10), Fr(3, 4)), ((2, 3, 4), Fr(1, 2), Fr(1, 2), Fr(1, 8)),
             ((1, 2, 6), Fr(9, 10), Fr(1, 20), Fr(1, 2))]
    for (a, b, c), p, q, eps in cases:
        n, s = a + b + c, a + b
        marks = [int(x in (0, a, s)) for x in range(n)]
        for L in range(1, s + 2):
            law = lazy_block_law(marks, n, p, q, L)
            diff = {w: law[w] - law[w[::-1]] for w in set(law) | {w[::-1] for w in law}}
            if L <= s:
                assert not any(diff.values()), (a, b, c, L)
            else:
                nl = noisy(Counter({w: m for w, m in diff.items() if m}), eps)
                tvd = sum(abs(m) for m in nl.values()) / 2
                assert tvd == Fr(4, n) * abs(p ** s - q ** s) * abs(1 - 2 * eps) ** 3, (a, b, c)
                ones = tuple(int(j in (0, a, s)) for j in range(L))
                # signed all-one moment at offsets 0,a,s
                mom = sum(m for w, m in nl.items() if w[0] == w[a] == w[s] == 1)
                assert mom == (p ** s - q ** s) * (1 - 2 * eps) ** 3 / n
    print(f"arrow: lazy walk, silence below L=s+1 and TV = (4/n)|p^s-q^s||1-2eps|^3 at L, {len(cases)} parameter sets "
          "(incl. c=a+b, p<q, p=q, eps=0, eps=1/2, eps>1/2)")

    # (c) the same first length for ARBITRARY chiral labelings under the lazy walk (README's wording)
    tested = 0
    for n in (6, 7, 8, 9):
        ws = [w for w in necklaces(n, 2) if first_asym_length(w)]
        for w in random.sample(ws, min(6, len(ws))):
            Ldet = first_asym_length(w)
            p, q = Fr(1, 2), Fr(1, 5)
            for L in range(1, Ldet + 1):
                law = lazy_block_law(list(w), n, p, q, L)
                asym = any(law[v] != law[v[::-1]] for v in list(law))
                assert asym == (L == Ldet), (w, L)
            tested += 1
    print(f"arrow: for {tested} chiral binary labelings (n=6..9) the lazy walk first shows its direction at the "
          "same block length as the rotation")

    # (d) continuous time: exact Taylor coefficients of the three-time all-one probabilities
    def mat_mul(A, B):
        n = len(A)
        return [[sum(A[i][k] * B[k][j] for k in range(n) if A[i][k]) for j in range(n)] for i in range(n)]

    def series_exp(Q, scale, deg):
        """coefficients of exp(scale*t*Q) up to t^deg"""
        n = len(Q)
        I = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
        out = [I]
        cur = I
        for k in range(1, deg + 1):
            cur = mat_mul(cur, Q)
            out.append([[x * Fr(scale ** k, factorial(k)) for x in row] for row in cur])
        return out

    def three_time_series(n, marks, lam, mu, t1, t2, deg):
        Q = [[Fr(0)] * n for _ in range(n)]
        for x in range(n):
            Q[x][(x + 1) % n] += lam
            Q[x][(x - 1) % n] += mu
            Q[x][x] -= lam + mu
        E1, E2 = series_exp(Q, t1, deg), series_exp(Q, t2, deg)
        coeff = [Fr(0)] * (deg + 1)
        for i in range(deg + 1):
            for j in range(deg + 1 - i):
                tot = Fr(0)
                for x in range(n):
                    if not marks[x]:
                        continue
                    for y in range(n):
                        if marks[y] and E1[i][x][y]:
                            tot += E1[i][x][y] * sum(E2[j][y][z] for z in range(n) if marks[z])
                coeff[i + j] += tot / n
        return coeff

    for (a, b, c), lam, mu in [((1, 2, 3), 3, 2), ((1, 2, 4), 1, 5), ((2, 3, 5), 2, 7), ((1, 3, 4), 4, 1), ((1, 2, 6), 1, 3)]:
        n, s = a + b + c, a + b
        marks = [int(x in (0, a, s)) for x in range(n)]
        A_ = three_time_series(n, marks, Fr(lam), Fr(mu), 1, 2, s)      # times 0, t, 3t
        B_ = three_time_series(n, marks, Fr(lam), Fr(mu), 2, 1, s)      # times 0, 2t, 3t
        d = [x - y for x, y in zip(A_, B_)]
        assert all(x == 0 for x in d[:s]), (a, b, c, d)
        assert d[s] == Fr((lam ** s - mu ** s) * (2 ** b - 2 ** a), n * factorial(a) * factorial(b)), (a, b, c, d[s])
    print("arrow: continuous-time leading term (lam^s-mu^s)(2^b-2^a)/(n a! b!) t^s confirmed from exact series of exp(tQ), 5 cases")

# =====================================================================  ABSENCE
if want("absence"):
    import numpy as np

    def absence_table(m):
        N = 2 * m
        units = [d for d in range(1, m) if gcd(d, N) == 1]
        full = (1 << N) - 1
        by_size = {}
        chunk = 1 << 22
        for lo in range(0, 1 << N, chunk):
            I = np.arange(lo, min(lo + chunk, 1 << N), dtype=np.uint32)
            pat = np.zeros(len(I), dtype=np.uint8)
            for bit, d in enumerate(units):
                rot = ((I << np.uint32(d)) | (I >> np.uint32(N - d))) & np.uint32(full)
                pat |= ((rot & I) == 0).astype(np.uint8) << np.uint8(bit)
            pc = np.zeros(len(I), dtype=np.uint8)
            x = I.copy()
            while x.any():
                pc += (x & np.uint32(1)).astype(np.uint8)
                x >>= np.uint32(1)
            for size_I in np.unique(pc):
                vals = np.unique(pat[pc == size_I])
                by_size.setdefault(N - int(size_I), set()).update(int(v) for v in vals)
        return units, by_size

    # definition-level check (translations of the probe against the hole pair) on small rings
    for m in (3, 4, 5, 6):
        N = 2 * m
        units, table = absence_table(m)
        for _ in range(300):
            Q = {x for x in range(N) if random.random() < random.choice((0.3, 0.5, 0.7))}
            for bit, d in enumerate(units):
                present = any(all((x + t) % N not in (0, d) for x in Q) for t in range(N))
                I = sum(1 << x for x in range(N) if x not in Q)
                rot = ((I << d) | (I >> (N - d))) & ((1 << N) - 1)
                assert present == bool(rot & I)
    print("absence: 'present iff complement contains x, x+d' agrees with trying all translations (2m=6..12)")

    for m in (3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13):
        units, table = absence_table(m)
        Ncls = len(units)
        allmask = (1 << Ncls) - 1
        for size in range(0, m):
            assert table[size] == {0}, (m, size)
        assert table[m] == ({0, allmask} if Ncls else {0}), (m, table[m])
        singles = {1 << i for i in range(Ncls)}
        assert table[m + 1] == {0, allmask} | singles, (m, table[m + 1])
        msg = f"absence: 2m={2*m}: sizes<m constant, size m only parity classes, size m+1 exactly singletons"
        if all(m % dd for dd in range(2, m)) and m > 2:
            attain = set(table[m])
            for r in range(1, m - 1):
                attain |= table[m + r]
                smax = (r + 1) // 2
                expect = {allmask} | {v for v in range(allmask + 1) if bin(v).count("1") <= smax}
                assert attain == expect, (m, r)
            msg += "; prime budget law (subsets of size <= floor((r+1)/2)) exact for all r"
        else:
            # composite: where does the prime formula first fail?
            attain = set(table[m])
            fail = None
            for r in range(1, m - 1):
                attain |= table[m + r]
                smax = (r + 1) // 2
                expect = {allmask} | {v for v in range(allmask + 1) if bin(v).count("1") <= smax}
                if attain != expect and fail is None:
                    fail = (r, sorted(bin(v).count("1") for v in attain - expect)[-1:] , len(expect - attain))
            msg += f"; composite: prime formula first fails at r={fail[0]} (extra set of size {fail[1]}, {fail[2]} expected sets missing)" if fail else "; composite: prime formula happens to hold"
        print(msg, flush=True)
    # 20-site example
    N = 20
    E = set(range(0, N, 2))
    Icomp = (E - {0, 2, 10, 12}) | {1, 11}
    absent = [d for d in (1, 3, 7, 9) if not any((x + d) % N in Icomp for x in Icomp)]
    assert N - len(Icomp) == 12 and absent == [1, 9]
    # size-two counts
    for m in (4, 5, 7, 9):
        N = 2 * m
        for d in [d for d in range(1, N) if gcd(d, N) == 1]:
            for x in range(1, N):
                valid = sum(1 for t in range(N) if t % N not in (0, d) and (x + t) % N not in (0, d))
                assert valid == (N - 3 if x in (d, N - d) else N - 4)
    print("absence: 20-site counterexample and size-two counts 2m-3 / 2m-4 confirmed")

# =====================================================================  ORDER + README closed branch
if want("order"):
    def cubic_graphs():
        K4 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
        K33 = [(i, j) for i in range(3) for j in range(3, 6)]
        prism = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]
        return {"K4": (4, K4), "K33": (6, K33), "prism": (6, prism)}

    for name, (nv, edges) in cubic_graphs().items():
        flags_at = {v: [e for e in edges if v in e] for v in range(nv)}
        # vertex first: labels 0..2 distinct at each vertex; cost = #edges whose two flags disagree
        best_v = None
        for assign in product(permutations(range(3)), repeat=nv):
            lab = {(v, e): assign[v][i] for v in range(nv) for i, e in enumerate(flags_at[v])}
            bad = sum(lab[(e[0], e)] != lab[(e[1], e)] for e in edges)
            best_v = bad if best_v is None else min(best_v, bad)
        # d by brute force: fewest edges to delete so the rest is properly 3-edge-colourable
        def colourable(sub):
            def rec(i, col):
                if i == len(sub):
                    return True
                e = sub[i]
                for c in range(3):
                    if all(col.get(f) != c for f in sub[:i] if set(f) & set(e)):
                        col[e] = c
                        if rec(i + 1, col):
                            return True
                        del col[e]
                return False
            return rec(0, {})
        dmin = next(r for r in range(len(edges) + 1)
                    if any(colourable([e for e in edges if e not in rem]) for rem in combinations(edges, r)))
        assert best_v == dmin
        # edge first: orientation bits; defect per vertex 2m(k-m)/k^2
        best_e = None
        for bits in product((0, 1), repeat=len(edges)):
            tot = Fr(0)
            for v in range(nv):
                mm = sum((bits[i] if e[0] == v else 1 - bits[i]) for i, e in enumerate(edges) if v in e)
                tot += Fr(2 * mm * (3 - mm), 9)
            tot /= nv
            best_e = tot if best_e is None else min(best_e, tot)
        def bip(vs):
            sub = [e for e in edges if e[0] in vs and e[1] in vs]
            for colors in product((0, 1), repeat=len(vs)):
                c = dict(zip(vs, colors))
                if all(c[a] != c[b] for a, b in sub):
                    return True
            return False
        tau = next(r for r in range(nv + 1) if any(bip([v for v in range(nv) if v not in rem]) for rem in combinations(range(nv), r)))
        assert best_e == Fr(4 * tau, 9 * nv)
        print(f"order: {name}: vertex-first optimum {Fr(best_v, 2*len(edges))} = d/(2|E|) with d={dmin}; "
              f"edge-first optimum {best_e} = 4 tau/(9|V|) with tau={tau}")
    # hypergraph example
    triples = [(1, 2, 'a'), (3, 4, 'b'), (1, 3, 'a'), (2, 4, 'b'), (1, 4, 'a'), (2, 3, 'b')]
    verts = [1, 2, 3, 4, 'a', 'b']
    assert all(sum(v in t for t in triples) == 3 for v in verts)
    # edge first needs a vertex labelling with every triple rainbow
    assert not any(all(len({lab[verts.index(v)] for v in t}) == 3 for t in triples) for lab in product(range(3), repeat=6))
    # vertex first: triple colouring proper at each vertex
    assert any(all(len({col[i] for i, t in enumerate(triples) if v in t}) == 3 for v in verts) for col in product(range(3), repeat=6))
    # three views on F_2^2
    views = [lambda h: h[0], lambda h: h[1], lambda h: h[0] ^ h[1]]
    H = list(product((0, 1), repeat=2))
    assert not any(all(sum(bit[H.index(h)] for h in H if f(h) == val) == 1 for f in views for val in (0, 1)) for bit in product((0, 1), repeat=4))
    print("order: hypergraph example (vertex-first possible, edge-first impossible) and the three-view F_2^2 obstruction confirmed")
    # odd-cycle repetition argument, n = 2 on a triangle and a 5-cycle: no labelling of vertex pairs
    for Lc in (3, 5):
        vt = list(product(range(Lc), repeat=2))
        et = list(product(range(Lc), repeat=2))          # edge i = {i, i+1}
        # need f: vertex tuples -> [4] with every edge tuple's four vertex tuples receiving all labels
        # necessary: each label class meets every edge tuple once -> |class| * 4 = Lc^2, impossible for odd Lc
        assert (Lc ** 2) % 4 != 0
    print("order: odd-cycle counting obstruction 2^n | L^n fails for odd L (arithmetical)")

if want("cut"):
    # README closed branch: rarity exponent = minimum vertex cut, all 4096 graphs with m = 4
    m = 4
    pairs = [(i, j) for i in range(m) for j in range(m) if i != j]
    total = 0
    for mask in range(1 << len(pairs)):
        arcs = {pairs[b] for b in range(len(pairs)) if mask >> b & 1}        # arc i->j  <=> edge L_i R_j
        # independent sets: choose for each pair none / L / R ; forbidden L_i with R_j when arc i->j
        best = {}
        for st in product((0, 1, 2), repeat=m):                              # 1 = L occupied, 2 = R occupied
            if any(st[i] == 1 and st[j] == 2 for i, j in arcs):
                continue
            size = sum(1 for x in st if x)
            for i, j in pairs:
                if (i, j) not in arcs and st[i] == 1 and st[j] == 2:
                    if size > best.get((i, j), -1):
                        best[(i, j)] = size
        for i, j in pairs:
            if (i, j) in arcs:
                continue
            others = [v for v in range(m) if v not in (i, j)]
            cut = None
            for r in range(len(others) + 1):
                for rem in combinations(others, r):
                    alive = set(range(m)) - set(rem)
                    reach = {i}
                    grow = True
                    while grow:
                        grow = False
                        for a, b in arcs:
                            if a in reach and b in alive and b not in reach:
                                reach.add(b)
                                grow = True
                    if j not in reach:
                        cut = r
                        break
                if cut is not None:
                    break
            assert m - best[(i, j)] == cut, (mask, i, j)
            total += 1
    assert total == 24576
    print(f"README closed branch: rarity exponent = min vertex cut on all {total} opposite-side nonedges of the 4096 graphs (m=4)")
    # extreme example
    for m in (3, 4, 5):
        sigma = list(range(1, m)) + [0]                    # deleted matching L_i R_sigma(i)
        ind = []
        for st in product((0, 1), repeat=2 * m):
            L = [i for i in range(m) if st[i]]
            R = [j for j in range(m) if st[m + j]]
            if all(sigma[i] == j for i in L for j in R):
                ind.append((L, R))
        assert max(len(L) + len(R) for L, R in ind if 0 in L and sigma[0] in R) == 2
        assert all(not L or not R for L, R in ind if len(L) + len(R) > 2)
    print("README: K_{m,m} minus a perfect matching: deleted pairs coexist only with each other (exponent m-2); states of size >2 are one-sided")
