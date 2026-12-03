"""Staircase (bigon) width of a monoid word problem -- a necessary condition for context-freeness.

Lemma B (NOTES): if WP(M) = {u # v^rev : u =_M v} is context-free, there is a constant K such that
every pair u =_M v admits a *K-staircase*: prefixes (p_0,q_0) = (1,1), ..., (p_N,q_N) = (u,v), each
step lengthening exactly one of p, q (by any amount), with
        p_k alpha_k  =_M  q_k beta_k     for some words alpha_k, beta_k of length <= K.
width(u,v) = least such K;  W(n) = max width over pairs of equal words of length <= n.
If W(n) is unbounded, WP(M) is not context-free.
The script SAMPLES pairs, so what it prints is a lower bound on W(n); a value '>Kmax' is a cutoff
flag, not a width.  Bounded output proves nothing by itself.

This script computes W(n) (pairs sampled inside each congruence class of words of length <= n) for
<a,b | u = v> with a finite complete rewriting system.

Usage: python bigon_width.py u v [nmax=11] [Kmax=6]
       python bigon_width.py --census out/census4.tsv [nmax=10]     (all undecided rows with a complete system)
"""
import sys, itertools, random, csv
from collections import defaultdict
from monoid_census import complete, words


def width(nf, cache, u, v, Kmax):
    def R(p, K):
        key = (p, K)
        if key not in cache:
            s = {nf(p)}
            frontier = {nf(p)}
            for _ in range(K):
                frontier = {nf(w + x) for w in frontier for x in 'ab'} - s
                s |= frontier
            cache[key] = s
        return cache[key]
    for K in range(0, Kmax + 1):
        Ru = [R(u[:i], K) for i in range(len(u) + 1)]
        Rv = [R(v[:j], K) for j in range(len(v) + 1)]
        ok = [[not Ru[i].isdisjoint(Rv[j]) for j in range(len(v) + 1)] for i in range(len(u) + 1)]
        reach = [[False] * (len(v) + 1) for _ in range(len(u) + 1)]
        reach[0][0] = True
        colany = [False] * (len(v) + 1)
        for i in range(len(u) + 1):
            rowany = False
            for j in range(len(v) + 1):
                if (i, j) != (0, 0):
                    reach[i][j] = ok[i][j] and (rowany or colany[j])
                if reach[i][j]:
                    rowany = True
            for j in range(len(v) + 1):
                if reach[i][j]: colany[j] = True
        if reach[len(u)][len(v)]:
            return K
    return Kmax + 1


def W_table(u, v, nmax, Kmax, rng, pairs_per_class=12, max_classes=400):
    kb, order = complete(u, v)
    if kb is None:
        return None
    nfc = {}
    def nf(w):
        r = nfc.get(w)
        if r is None:
            r = kb.reduce(w); nfc[w] = r
        return r
    cache = {}
    classes = defaultdict(list)
    out = []
    for n in range(1, nmax + 1):
        for t in itertools.product('ab', repeat=n):
            w = ''.join(t)
            classes[nf(w)].append(w)
        best = (0, None)
        cl = [c for c in classes.values() if len(c) > 1 and max(map(len, c)) == n]
        rng.shuffle(cl)
        for c in cl[:max_classes]:
            longest = [w for w in c if len(w) == n]
            cand = set()
            c_sorted = sorted(c)
            cand.add((c_sorted[0], c_sorted[-1]))
            cand.add((min(c, key=lambda w: (len(w), w)), longest[-1]))
            for _ in range(pairs_per_class):
                a, b = rng.choice(longest), rng.choice(c)
                if a != b: cand.add((a, b))
            for a, b in cand:
                k = width(nf, cache, a, b, Kmax)
                if k > best[0]:
                    best = (k, (a, b))
        out.append((n, best[0], best[1]))
    return out


def fmt(k, Kmax):
    return ('>%d' % Kmax) if k > Kmax else str(k)


def main():
    rng = random.Random(0)
    if sys.argv[1] == '--census':
        nmax = int(sys.argv[3]) if len(sys.argv) > 3 else 10
        Kmax = 6
        seen = set()
        for r in csv.DictReader(open(sys.argv[2]), delimiter='\t'):
            u, v = r['u'], ('' if r['v'] == '1' else r['v'])
            if r['verdict'] not in sys.argv[4:] and r['verdict'] != '?':
                continue
            if r['ball_growth'] == 'KBfail':
                continue
            t = W_table(u, v, nmax, Kmax, rng, pairs_per_class=6, max_classes=150)
            print('%-5s = %-5s %-6s sampled lower bound on W(n), n=1..%d: %s   worst: %s' % (
                u, v or '1', r['verdict'], nmax, ' '.join(fmt(k, Kmax) for _, k, _ in t), t[-1][2]))
            sys.stdout.flush()
        return
    u, v = sys.argv[1], sys.argv[2]
    v = '' if v == '1' else v
    nmax = int(sys.argv[3]) if len(sys.argv) > 3 else 11
    Kmax = int(sys.argv[4]) if len(sys.argv) > 4 else 6
    for n, k, pair in W_table(u, v, nmax, Kmax, rng):
        print('n=%2d  W=%s  %s' % (n, fmt(k, Kmax), pair))


if __name__ == '__main__':
    main()
