"""Summarise out/census4.tsv (output of monoid_census.py): dedupe presentations up to a<->b, cross-tabulate.
Usage: python census_summary.py [out/census4.tsv]"""
import sys, csv
from collections import Counter, defaultdict

def swap(w): return w.translate(str.maketrans('ab', 'ba'))
def norm(u, v):
    return (u, v) if (len(u), u) > (len(v), v) else (v, u)

rows = {}
for r in csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else __import__('pathlib').Path(__file__).resolve().parent / 'out' / 'out/census4.tsv'), delimiter='\t'):
    u, v = r['u'], ('' if r['v'] == '1' else r['v'])
    key = min(norm(u, v), norm(swap(u), swap(v)))
    rows.setdefault(key, r)
R = list(rows.values())
print('presentations <a,b | u=v>, |v|<=|u|<=4, up to a<->b:', len(R))
print('verdicts:', dict(Counter(r['verdict'] for r in R)))
why = Counter()
for r in R:
    w = r['why'].replace('rev:', '')
    w = w.split()[0] if w else 'none'
    if w.startswith('suffix'): w = 'pushdown (suffix-bounded)'
    why[(r['verdict'], w)] += 1
for k, c in sorted(why.items()): print('   %-6s %-28s %d' % (k[0], k[1], c))

def gclass(g):
    g = g.rstrip('~')          # '~' marks an estimated growth type
    return 'exp' if g.startswith('exp') else g
print('\nverdict x growth of balls (right Cayley graph):')
tab = Counter((r['verdict'], gclass(r['ball_growth'])) for r in R)
gs = sorted({g for _, g in tab})
print('%-8s' % '', ''.join('%-9s' % g for g in gs))
for v in ('CF', 'nonCF', '?'):
    print('%-8s' % v, ''.join('%-9d' % tab[(v, g)] for g in gs))

def eclass(e):
    if e in ('-', ''): return 'n/a'
    a = [int(x) for x in e.split(',')]
    return '1' if a == [1, 1, 1] else ('2' if a == [2, 2, 2] else ('grows' if a[2] > a[0] else str(a)))
print('\nverdict x ends estimate of right Cayley graph (r=2,3,4), finite monoids excluded:')
tab = Counter((r['verdict'], eclass(r['ends(r=2,3,4)'])) for r in R if r['ball_growth'] != 'finite')
es = sorted({e for _, e in tab})
print('%-8s' % '', ''.join('%-9s' % e for e in es))
for v in ('CF', 'nonCF', '?'):
    print('%-8s' % v, ''.join('%-9d' % tab[(v, e)] for e in es))

print('\ntwo-sided cancellative (Adjan: group-embeddable) only:')
C = [r for r in R if r['lcanc'] == '1' and r['rcanc'] == '1']
print('  ', dict(Counter(r['verdict'] for r in C)))
print('   CF ones:', [(r['u'], r['v'], r['why'], r['ball_growth'], r['ends(r=2,3,4)']) for r in C if r['verdict'] == 'CF'])

print('\nCF with one end and infinite (in either the right or the left Cayley graph):')
for r in R:
    if r['verdict'] == 'CF' and r['ball_growth'].rstrip('~') != 'finite' and (eclass(r['ends(r=2,3,4)']) == '1' or eclass(r['rev:ends']) == '1'):
        print('   %s = %s  %-22s right: %s ends %s indeg %s | left: %s ends %s indeg %s' % (
            r['u'], r['v'], r['why'], r['ball_growth'], r['ends(r=2,3,4)'], r['max_indeg'],
            r['rev:ball_growth'], r['rev:ends'], r['rev:max_indeg']))

print('\n"context-free shaped" relations  letter = word:')
L = [r for r in R if len(r['v']) == 1 and r['v'] != '1']
print('  ', dict(Counter(r['verdict'] for r in L)))
for r in L:
    if r['verdict'] != 'CF': print('   %s = %s  %s  %s' % (r['v'], r['u'], r['verdict'], r['why']))

print('\nundecided:')
for r in R:
    if r['verdict'] == '?':
        print('   %s = %s  %-10s growth %s ends %s canc %s%s' % (r['u'], r['v'], r['why'], r['ball_growth'],
              r['ends(r=2,3,4)'], r['lcanc'], r['rcanc']))
