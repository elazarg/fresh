"""M = <a,b | baa = abb>: checks for Theorem M4 (NOTES).

(1) Cascade claim: for every word w with normal form n (rule baa -> abb) and every i,
        w[:i] = n[:i]   or   w[:i] a = n[:i] b   or   w[:i] aa = n[:i] bb        (in M)
    i.e. the difference w[:i]^-1 n[:i] lies in D = {1, a b^-1, b^-1 a}.   All words of length <= L1.
(2) Equality automaton: state of a pair of equal-length words (p,q) :=
        S(p,q) = {(alpha,beta) : |alpha| = |beta| <= 2, p alpha = q beta in M}.
    Check that S(px,qy) is a function of (S(p,q),x,y) on all pairs met, that the number of non-empty
    states is small, and that "run stays in non-empty states and ends in a state containing (1,1)"
    decides u = v for ALL pairs of words of equal length <= L2.
(3) Geometry of the right Cayley graph: ends estimate, in-degree, common right multiples.
(4) The flat of the group is invisible: irreducible words commuting with ba, up to length 16.
(5) Finite certificate (table and transitivity check supplied by Codex's review):
    the explicit 5-state synchronous automaton; it agrees with the states computed in (2); it accepts
    (baa,abb) and (abb,baa); and the reachable part of the triple product shows that the accepted
    relation is transitive.  With the hand-checked invariant "p alpha = q beta for the completion
    pair of the state" this proves that the automaton recognises exactly equality in M.

Usage: python thin_baa_abb.py [L1=15] [L2=9]
"""
import sys, itertools
from collections import defaultdict
import networkx as nx
from monoid_census import complete, ball, ends_estimate

kb, order = complete('baa', 'abb')
assert list(kb.active_rules()) == [('baa', 'abb')]
_c = {}
def nf(w):
    r = _c.get(w)
    if r is None:
        r = kb.reduce(w); _c[w] = r
    return r

L1 = int(sys.argv[1]) if len(sys.argv) > 1 else 15
L2 = int(sys.argv[2]) if len(sys.argv) > 2 else 9

# (1)
bad = 0; seen = defaultdict(int)
for n in range(1, L1 + 1):
    for t in itertools.product('ab', repeat=n):
        w = ''.join(t); m = nf(w)
        for i in range(n + 1):
            p, q = w[:i], m[:i]
            if nf(p) == nf(q): seen['1'] += 1
            elif nf(p + 'a') == nf(q + 'b'): seen['a b^-1'] += 1
            elif nf(p + 'aa') == nf(q + 'bb'): seen['b^-1 a'] += 1
            else: bad += 1
print('(1) words of length <= %d: violations of the cascade claim: %d; differences seen: %s' % (L1, bad, dict(seen)))

# (2)
AB = [(x, y) for k in range(3) for x in map(''.join, itertools.product('ab', repeat=k))
      for y in map(''.join, itertools.product('ab', repeat=k))]
def S(p, q):
    return frozenset((x, y) for x, y in AB if nf(p + x) == nf(q + y))
trans = {}; states = set(); functional = True; wrong = 0; pairs = 0
start = S('', '')
level = {('', ''): start}
for n in range(L2):
    nxt = {}
    for (p, q), s in level.items():
        for x in 'ab':
            for y in 'ab':
                s2 = S(p + x, q + y)
                key = (s, x, y)
                if key in trans and trans[key] != s2: functional = False
                trans[key] = s2
                if s2:
                    states.add(s2); nxt[(p + x, q + y)] = s2
                    pairs += 1
                    if ((('', '') in s2) != (nf(p + x) == nf(q + y))): wrong += 1
                else:
                    # dead state: the words must be unequal for every continuation; spot-check equality now
                    if nf(p + x) == nf(q + y): wrong += 1
    level = nxt
print('(2) live states: %d; transition function well defined: %s; live pairs followed: %d; wrong verdicts: %d'
      % (len(states), functional, pairs, wrong))
# exhaustive: no equal pair ever passes through an empty state (pairs of equal length <= L2)
viol = 0; eq = 0
for n in range(1, L2 + 1):
    cl = defaultdict(list)
    for t in itertools.product('ab', repeat=n):
        w = ''.join(t); cl[nf(w)].append(w)
    for c in cl.values():
        for u in c:
            for v in c:
                eq += 1
                if any(not S(u[:i], v[:i]) for i in range(n + 1)): viol += 1
print('    equal pairs of length <= %d: %d; pairs leaving the live states: %d' % (L2, eq, viol))

# (3)
seen_, edges, byl = ball(kb, order, 14, cap=10**6)
print('(3) right Cayley ball of radius 14: %d elements; ends estimate after removing radius r=2..7: %s; max in-degree %d'
      % (len(seen_), [ends_estimate(seen_, edges, byl, r) for r in range(2, 8)],
         max(defaultdict(int, __import__('collections').Counter(t for _, _, t in edges)).values())))
elems = [w for w in seen_ if len(w) <= 5]
def right_mults(w, k):
    s = {w}; fr = {w}
    for _ in range(k):
        fr = {nf(z + x) for z in fr for x in 'ab'}; s |= fr
    return s
worst = 0; fail = 0
for u in elems:
    for v in elems:
        if len(u) > len(v): continue
        found = None
        for k in range(0, 9):
            if right_mults(u, k + len(v) - len(u)) & right_mults(v, k):
                found = k; break
        if found is None: fail += 1
        else: worst = max(worst, found)
print('    common right multiples for all %d pairs of elements of length <= 5: missing %d (search depth 8), max extra length needed %d'
      % (len(elems) * (len(elems) + 1) // 2, fail, worst))

# (4)
level = ['']; others = []
for L in range(1, 17):
    level = [w + x for w in level for x in 'ab' if 'baa' not in w + x]
    for w in level:
        if nf(w + 'ba') == nf('ba' + w) and w != 'ba' * (L // 2):
            others.append(w)
print('(4) elements of length <= 16 commuting with ba, other than powers of ba: %d %s' % (len(others), others[:5]))

# (5)
TABLE = ((0, 1, 2, 0), (-1, -1, 3, -1), (-1, 4, -1, -1), (1, -1, 0, 1), (2, 0, -1, 2))   # columns aa ab ba bb
COMPLETION = [('', ''), ('bb', 'aa'), ('aa', 'bb'), ('b', 'a'), ('a', 'b')]
REPS = [('', ''), ('a', 'b'), ('b', 'a'), ('ab', 'ba'), ('ba', 'ab')]
def step(state, l, r):
    return -1 if state == -1 else TABLE[state][2 * l + r]
st = [S(*r) for r in REPS]
agree = all(c in st[i] for i, c in enumerate(COMPLETION))
level = {('', ''): 0}
for n in range(L2):
    nxt = {}
    for (p, q), s in level.items():
        for i, x in enumerate('ab'):
            for j, y in enumerate('ab'):
                tt = TABLE[s][2 * i + j]; s2 = S(p + x, q + y)
                if tt == -1: agree &= (not s2)
                else:
                    agree &= (s2 == st[tt]); nxt[(p + x, q + y)] = tt
    level = nxt
agenda = [(0, 0, 0)]; seen3 = set(agenda); transitive = True
for i, j, k in agenda:
    if i == 0 and j == 0 and k != 0: transitive = False
    for x, y, z in itertools.product(range(2), repeat=3):
        suc = (step(i, x, y), step(j, y, z), step(k, x, z))
        if suc not in seen3:
            seen3.add(suc); agenda.append(suc)
def run(u, v):
    s = 0
    for x, y in zip(u, v): s = step(s, 'ab'.index(x), 'ab'.index(y))
    return s
print('(5) explicit table agrees with computed states to length %d: %s; accepts the relation both ways: %s; '
      'transitive: %s (%d reachable triples)' % (L2, agree, run('baa', 'abb') == 0 and run('abb', 'baa') == 0,
                                                 transitive, len(seen3)))
