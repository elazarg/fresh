"""Staircase width of long words against their normal forms, for the ten length-preserving two-sided
cancellative one-relation monoids left undecided by the census.  By Theorem M3 bounded width is
equivalent to a context-free word problem for these.  [data only]
Usage: python thin_candidates.py [maxlen=32] [samples=120]"""
import sys, random
from bigon_width import width
from monoid_census import complete

CASES = [('baa', 'abb'), ('baaa', 'aabb'), ('baaa', 'abab'), ('baaa', 'abbb'), ('baba', 'aaab'), ('babb', 'aaaa'),
         ('babb', 'abaa'), ('bbaa', 'aaab'), ('bbab', 'aaaa'), ('bbab', 'aaba'), ('bbba', 'aaab'), ('ba', 'ab')]
maxlen = int(sys.argv[1]) if len(sys.argv) > 1 else 32
samples = int(sys.argv[2]) if len(sys.argv) > 2 else 120
for u, v in CASES:
    kb, order = complete(u, v)
    nfc = {}
    def nf(w):
        r = nfc.get(w)
        if r is None:
            r = kb.reduce(w); nfc[w] = r
        return r
    rng = random.Random(3)
    out = []
    for L in (8, 16, 24, maxlen):
        worst = 0; cache = {}
        for t in range(samples):
            alphabet = ('ab', 'aab', 'abb')[t % 3]
            w = ''.join(rng.choice(alphabet) for _ in range(L))
            worst = max(worst, width(nf, cache, w, nf(w), 8))
        out.append('L=%d:%s' % (L, worst if worst <= 8 else '>8'))
    print('%-5s = %-5s rules %-28s width of (w, nf(w)): %s' % (u, v, ' '.join('%s>%s' % r for r in list(kb.active_rules())[:3]), '  '.join(out)))
    sys.stdout.flush()
