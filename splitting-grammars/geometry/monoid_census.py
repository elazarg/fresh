"""Census of one-relation monoids <a,b | u = v> with short relators (the irreversible "class" reading:
worlds = histories modulo declared merges; multiverse = right Cayley graph).

For each presentation we try Knuth-Bendix (shortlex, both letter orders).  When it completes we get
normal forms and can compute, exactly or to a stated range:

  growth      polynomial degree / exponential: exact type from the automaton of irreducible words;
              marked '~' when only estimated from sphere sizes (systems completed by MiniKB).
              The printed exponential rate is always a ratio of two sphere sizes.
  CF+         certificate that the word problem  WP = {x # y^rev : x = y}  IS context-free:
                'monadic'  : the complete system has all right sides of length <= 1  (NOTES, Prop. M1)
                'suffix<=K': right multiplication only rewrites a suffix of length <= K of the normal
                             form, for all normal forms up to length N  => right Cayley graph is a
                             pushdown graph (NOTES, Prop. M2).  [verified to range N only]
  CF-         certificate that WP is NOT context-free: words x,y,z,t with
                 x^i y^j = t^l z^k   <=>   (k,l) = (alpha i, beta j)      for 1 <= i,j <= E
              ("crossing" bounded slice, e.g. a free commutative submonoid N^2 when t=y, z=x), or the
              same with l not affine in (i,j) (non-semilinear slice).  [verified to range E only]
  ends        number of unbounded components of (undirected right Cayley graph minus ball of radius r)
              that reach radius R -- a finite-range estimate
  indeg       max in-degree seen in the right Cayley graph ball (detects non-locally-finite graphs)

Usage: python monoid_census.py [maxlen=4] > census.tsv
"""
import sys, itertools, datetime
from collections import defaultdict
from libsemigroups_pybind11 import KnuthBendix, Presentation, presentation, congruence_kind, ReportGuard
import networkx as nx

_rg = ReportGuard(False)
UNDEF = None


def _tgt(g, s, l):
    t = g.target(s, l)
    return t if isinstance(t, int) else None


def words(maxlen, minlen=0):
    for n in range(minlen, maxlen + 1):
        for t in itertools.product('ab', repeat=n):
            yield ''.join(t)


def swap(w):
    return w.translate(str.maketrans('ab', 'ba'))


class MiniKB:
    """tiny Knuth-Bendix for a weighted-shortlex order (weight of a, weight of b), used when shortlex
    completion does not terminate (e.g. aaa = ab completes at once when oriented ab -> aaa)."""

    def __init__(self, u, v, wa, wb, max_rules=30, max_len=14):
        self.w = {'a': wa, 'b': wb}
        self.rules = {}
        self.ok = False
        pending = [(u, v)]
        steps = 0
        while pending:
            steps += 1
            if steps > 400 or len(self.rules) > max_rules:
                return
            p, q = pending.pop()
            p, q = self.reduce(p), self.reduce(q)
            if p == q:
                continue
            if self.key(p) < self.key(q):
                p, q = q, p
            if len(p) > max_len:
                return
            # remove rules whose lhs contains p
            for l in [l for l in self.rules if p in l]:
                pending.append((l, self.rules.pop(l)))
            self.rules[p] = q
            for l in list(self.rules):
                self.rules[l] = self.reduce(self.rules[l])
            # critical pairs with all rules
            for l1, r1 in list(self.rules.items()):
                for (x, rx), (y, ry) in (((p, q), (l1, r1)), ((l1, r1), (p, q))):
                    for k in range(1, min(len(x), len(y))):
                        if x[-k:] == y[:k]:
                            pending.append((rx + y[k:], x[:-k] + ry))
        self._cache = {}
        self.ok = True

    def key(self, w):
        return (sum(self.w[c] for c in w), len(w), w)

    def reduce(self, w):
        c = getattr(self, '_cache', None)
        if c is not None and w in c:
            return c[w]
        w0 = w
        changed = True
        while changed:
            changed = False
            for l, r in self.rules.items():
                i = w.find(l)
                if i >= 0:
                    w = w[:i] + r + w[i + len(l):]
                    changed = True
                    break
        if c is not None and len(c) < 400000:
            c[w0] = w
        return w

    def active_rules(self):
        return list(self.rules.items())

    gilman = None


def complete(u, v, ms=300):
    """return (kb, order) with kb confluent, or (None, None)"""
    for order in ('ab', 'ba'):
        p = Presentation(order)
        p.contains_empty_word(True)
        presentation.add_rule(p, u, v)
        kb = KnuthBendix(congruence_kind.twosided, p)
        kb.run_for(datetime.timedelta(milliseconds=ms))
        if kb.finished() and kb.confluent():
            return kb, order
    for wa, wb in ((1, 3), (3, 1), (1, 4), (4, 1), (2, 3), (3, 2)):
        kb = MiniKB(u, v, wa, wb)
        if kb.ok:
            return kb, 'ab'
    return None, None


def growth_empirical(kb, order, L=18, cap=200000):
    level = ['']; counts = [1]
    for n in range(1, L + 1):
        level = [w + x for w in level for x in order if kb.reduce(w + x) == w + x]
        counts.append(len(level))
        if len(level) > cap or not level:
            break
    if counts[-1] == 0:
        return ('poly', -1)
    if counts[-1] > 1.2 * counts[-3] and counts[-1] > 4 * len(counts):
        return ('exp', round(counts[-1] / counts[-2], 3))
    import math
    d = round(math.log(counts[-1] / counts[len(counts) // 2]) / math.log((len(counts) - 1) / (len(counts) // 2)))
    return ('poly', d)


def growth_type(kb):
    """growth of the language of irreducible words = growth of the monoid. Returns ('poly', d) or ('exp', rate)"""
    if isinstance(kb, MiniKB):
        return growth_empirical(kb, 'ab')
    g = kb.gilman_graph()
    n = g.number_of_nodes()
    G = nx.MultiDiGraph()
    G.add_nodes_from(range(n))
    for s in range(n):
        for l in range(2):
            t = _tgt(g, s, l)
            if t != UNDEF:
                G.add_edge(s, t)
    # restrict to nodes reachable from 0 (all states accepting)
    reach = nx.descendants(G, 0) | {0}
    G = G.subgraph(reach)
    sccs = list(nx.strongly_connected_components(G))
    comp = {}
    for i, c in enumerate(sccs):
        for x in c:
            comp[x] = i
    kind = {}
    for i, c in enumerate(sccs):
        H = G.subgraph(c)
        e = H.number_of_edges()
        if e == 0:
            kind[i] = 0  # trivial
        elif e == len(c):
            kind[i] = 1  # a single cycle
        else:
            kind[i] = 2  # two cycles through a vertex -> exponential
    if any(k == 2 for k in kind.values()):
        # estimate rate
        cnt = defaultdict(int); cnt[0] = 1; tot = []
        for _ in range(40):
            new = defaultdict(int)
            for s, c in cnt.items():
                for l in range(2):
                    t = _tgt(g, s, l)
                    if t != UNDEF: new[t] += c
            cnt = new; tot.append(sum(cnt.values()))
        return ('exp', round(tot[-1] / tot[-2], 3))
    C = nx.condensation(G, scc=sccs)
    best = {}
    for i in reversed(list(nx.topological_sort(C))):
        best[i] = kind[i] + max([best[j] for j in C.successors(i)], default=0)
    d = best[comp[0]]
    return ('poly', d - 1 if d > 0 else -1)  # number of words of length n ~ n^(d-1); -1 = finite


def ball(kb, order, R, cap=40000):
    """normal forms up to length R with right Cayley edges"""
    nf = lambda w: kb.reduce(w)
    level = ['']; seen = {''}; edges = []; byl = {'': 0}
    for r in range(R):
        nxt = []
        for w in level:
            for x in order:
                t = nf(w + x)
                edges.append((w, x, t))
                if t not in seen:
                    seen.add(t); nxt.append(t); byl[t] = r + 1
        level = nxt
        if len(seen) > cap:
            break
    return seen, edges, byl


def suffix_bound(edges):
    K = 0
    for w, x, t in edges:
        l = 0
        m = min(len(w), len(t))
        while l < m and w[l] == t[l]:
            l += 1
        K = max(K, len(w) - l)
    return K


def suffix_bound_by_len(edges, lens):
    out = []
    for L in lens:
        K = 0
        for w, x, t in edges:
            if len(w) <= L:
                l = 0; m = min(len(w), len(t))
                while l < m and w[l] == t[l]: l += 1
                K = max(K, len(w) - l)
        out.append(K)
    return out


def ends_estimate(seen, edges, byl, r):
    R = max(byl.values())
    G = nx.Graph()
    G.add_nodes_from(w for w in seen if byl[w] > r)
    for w, x, t in edges:
        if byl[w] > r and t in byl and byl[t] > r:
            G.add_edge(w, t)
    return sum(1 for c in nx.connected_components(G) if any(byl[w] >= R for w in c))


def n2_search(kb, order, u, v, wl=4, E=8):
    """commuting pair x,y generating a free commutative monoid of rank 2.
    Rigorous ('N2!') when u,v have different first letters and different last letters: then M embeds
    in the one-relator group G = <a,b | u v^-1> (Adjan), whose relator is not a proper power, so G is
    torsion-free, commuting x,y generate Z or Z^2, and the rank is 1 iff x^p = y^q for the single
    pair (p,q) fixed by the abelianisation (NOTES, Lemma N2).  Otherwise ('N2~') we only check that
    x^i y^j are pairwise distinct for 0 <= i,j <= E."""
    nf = lambda w: kb.reduce(w)
    canc = bool(v) and u[0] != v[0] and u[-1] != v[-1]
    # abelianisation weights: a -> wa, b -> wb with weight(u) = weight(v); (0,0) means Z^2
    ua, ub, va, vb = u.count('a'), u.count('b'), v.count('a'), v.count('b')
    wa, wb = vb - ub, ua - va
    W = [w for w in words(wl, 1) if nf(w) == w]
    W = [w for w in W if len({nf(w * i) for i in range(1, 7)}) == 6]
    from math import gcd
    for x, y in sorted(itertools.combinations(W, 2), key=lambda p: len(p[0]) + len(p[1])):
        if nf(x + y) != nf(y + x):
            continue
        wx = wa * x.count('a') + wb * x.count('b')
        wy = wa * y.count('a') + wb * y.count('b')
        g = gcd(abs(wx), abs(wy)) or 1
        P, Q = abs(wy) // g, abs(wx) // g          # collisions can only happen along (P, -+Q)
        if (wa, wb) == (0, 0):
            # homogeneous relation: the Parikh map M -> N^2 is a homomorphism, so independent Parikh
            # vectors of commuting x,y force rank 2 (no cancellativity needed)
            dx = (x.count('a'), x.count('b')); dy = (y.count('a'), y.count('b'))
            if dx[0] * dy[1] - dx[1] * dy[0] != 0:
                return ('N2!', x, y)
        if canc:
            if (wa, wb) == (0, 0):
                dx = (x.count('a'), x.count('b')); dy = (y.count('a'), y.count('b'))
                P, Q = (dy[0] or dy[1]), (dx[0] or dx[1])
                if nf(x * P) != nf(y * Q):
                    return ('N2!', x, y)
                continue
            if wx == 0 and wy == 0:
                pass                                   # undecided by weights: range check below
            elif wx == 0 or wy == 0:
                return ('N2!', x, y)
            elif wx * wy > 0:
                if nf(x * P) != nf(y * Q):
                    return ('N2!', x, y)
                continue
            else:
                if nf(x * P + y * Q) != '':
                    return ('N2!', x, y)
                continue
        else:
            bad = False
            if wx * wy > 0:
                bad = any(nf(x * (i + P) + y * j) == nf(x * i + y * (j + Q)) for i in range(3) for j in range(3))
            elif wx * wy < 0:
                bad = any(nf(x * (i + P) + y * (j + Q)) == nf(x * i + y * j) for i in range(3) for j in range(3))
            if bad:
                continue
        if len({nf(x * i + y * j) for i in range(E + 1) for j in range(E + 1)}) == (E + 1) ** 2:
            return ('N2~', x, y)
    return None


def crossing_cert(kb, order, E=3, wl=3, Emax=26):
    """look for x,y,z,t (words of length <= wl) with
           x^i y^j = t^l z^k   <=>   (k,l) = (alpha i, beta j)        for all 1 <= i,j <= E
    (solutions searched in 0 <= k <= 4E, 0 <= l <= Emax, |t^l z^k| <= 80), or the same with k = alpha i and l a
    non-affine function of i (non-semilinear slice).  Returns a tuple or None."""
    nf = lambda w: kb.reduce(w)
    W = [w for w in words(wl, 1)]
    inf = [w for w in W if len({nf(w * i) for i in range(1, 9)}) == 8]
    left = {}
    for x, y in itertools.product(inf, repeat=2):
        tab = {(i, j): nf(x * i + y * j) for i in range(1, E + 1) for j in range(1, E + 1)}
        if len(set(tab.values())) == E * E:
            left[(x, y)] = tab
    right = {}
    for z, t in itertools.product(inf, repeat=2):
        tab = defaultdict(list)
        for l in range(0, Emax + 1):
            for k in range(0, 4 * E + 1):
                w = t * l + z * k
                if len(w) <= 80:
                    tab[nf(w)].append((k, l))
        right[(z, t)] = tab
    best = None
    for (x, y), ltab in sorted(left.items(), key=lambda kv: len(kv[0][0]) + len(kv[0][1])):
        for (z, t), rtab in right.items():
            f = {}
            ok = True
            for ij, n in ltab.items():
                s = rtab.get(n)
                if s is None or len(s) != 1:
                    ok = False; break
                f[ij] = s[0]
            if not ok:
                continue
            k1, l1 = f[(1, 1)]
            if k1 >= 1 and l1 >= 1 and all(f[(i, j)] == (k1 * i, l1 * j) for (i, j) in f):
                return ('cross', x, y, z, t, k1, l1)
            if k1 >= 1 and all(f[(i, j)][0] == k1 * i for (i, j) in f):
                ls = [f[(i, 1)][1] for i in range(1, E + 1)]
                d = [ls[i + 1] - ls[i] for i in range(len(ls) - 1)]
                if len(set(d)) > 1 and best is None:
                    best = ('nonlin', x, y, z, t, 'l(i,1)=' + ','.join(map(str, ls)))
    return best


def suffix_cert(kb, order, rules, Lmax=11, cap=60000):
    """rigorous finite check (NOTES Prop. M2): find K0 with: every irreducible s of length exactly
    L = K0 + m (m = max left side) and every letter x has nf(sx) agreeing with s on its first m letters.
    Then right multiplication is suffix rewriting of bounded depth."""
    nf = lambda w: kb.reduce(w)
    m = max(len(a) for a, b in rules)
    level = ['']
    for L in range(1, Lmax + 1):
        level = [w + x for w in level for x in order if nf(w + x) == w + x]
        if len(level) > cap or not level:
            return None
        K0 = L - m
        if K0 < 0:
            continue
        good = True
        for s in level:
            for x in order:
                t = nf(s + x)
                if t[:m] != s[:m]:
                    good = False; break
            if not good: break
        if good:
            return K0
    return None


def analyse(u, v, heavy=True, wl=4):
    kb, order = complete(u, v)
    if kb is None:
        return None
    rules = [(a, b) for a, b in kb.active_rules()]
    gt = growth_type(kb)
    R = 10 if gt[0] == 'poly' else 9
    seen, edges, byl = ball(kb, order, R)
    cfp = ''
    if gt == ('poly', -1):
        cfp = 'finite'
    elif all(len(b) <= 1 for a, b in rules):
        cfp = 'special' if all(len(b) == 0 for a, b in rules) else 'monadic'
    else:
        K0 = suffix_cert(kb, order, rules)
        if K0 is not None:
            cfp = 'suffix<=%d' % K0
    indeg = defaultdict(int)
    for w, x, t in edges:
        indeg[t] += 1
    cfm = None
    if heavy and not cfp:
        cfm = n2_search(kb, order, u, v, wl=wl)
        if cfm is None:
            cfm = crossing_cert(kb, order)
        if cfm is None:
            cfm = n2_search(kb, order, u, v, wl=7)
    en = [ends_estimate(seen, edges, byl, r) for r in (2, 3, 4)] if gt != ('poly', -1) else ['-'] * 3
    return dict(rules=rules, order=order, growth=gt, cfp=cfp, cfm=cfm, ends=en, indeg=max(indeg.values()),
                est=isinstance(kb, MiniKB))


def tietze(u, v):
    """x = w with the letter x not in w: the generator x is redundant, M is free on the other letter"""
    for p, q in ((u, v), (v, u)):
        if len(p) == 1 and p not in q:
            return True
    return False


def main():
    maxlen = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    seen_pres = set()
    print('\t'.join(['u', 'v', 'verdict', 'why', 'ball_growth', 'ends(r=2,3,4)', 'max_indeg', 'lcanc', 'rcanc',
                     'rev:ball_growth', 'rev:ends', 'rev:max_indeg', 'rules']))
    for u in words(maxlen, 1):
        for v in words(len(u)):
            if (len(v), v) >= (len(u), u):
                continue
            su, sv = swap(u), swap(v)
            if (len(sv), sv) > (len(su), su): su, sv = sv, su     # re-normalise after the swap
            key = min((u, v), (su, sv))
            if key in seen_pres:
                continue
            seen_pres.add(key)
            lc = bool(v) and u[0] != v[0]
            rc = bool(v) and u[-1] != v[-1]
            A = analyse(u, v)
            B = analyse(u[::-1], v[::-1])     # the opposite monoid: same WP class (CFL closed under cyclic shift)
            verdict, why = '?', ''
            if tietze(u, v):
                verdict, why = 'CF', 'tietze(free monoid on one letter)'
            for tag, X in (('', A), ('rev:', B)):
                if X and X['cfp'] and verdict == '?':
                    verdict, why = 'CF', tag + X['cfp']
            for tag, X in (('', A), ('rev:', B)):
                if X and X['cfm'] and verdict == '?':
                    verdict, why = 'nonCF', tag + ' '.join(map(str, X['cfm']))
            if A is None and B is None and verdict == '?':
                why = 'KB failed'

            def g(X):
                if X is None: return ('KBfail', '-', '-')
                k, d = X['growth']
                gr = 'finite' if d == -1 else ('n^%d' % (d + 1) if k == 'poly' else 'exp %.3f' % d)
                if X['est']: gr += '~'      # '~' = growth type estimated from finitely many spheres (no automaton)
                return (gr, ','.join(map(str, X['ends'])), str(X['indeg']))
            ga, gb = g(A), g(B)
            rules = ' '.join('%s>%s' % (a, b or '1') for a, b in (A['rules'][:5] if A else []))
            print('\t'.join([u, v or '1', verdict, why, ga[0], ga[1], ga[2], str(int(lc)), str(int(rc)),
                             gb[0], gb[1], gb[2], rules]))
            sys.stdout.flush()


if __name__ == '__main__':
    main()
