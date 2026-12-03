"""Commutative worlds (multisets): loops at a marking of a Petri net.

World = marking m in N^d.  Event = transition t = (pre, post), fireable at x iff x >= pre, then
x -> x - pre + post.  A net is "context-free" (BPP / communication-free) iff every pre is a unit
vector (one reactant).  Loop language  Loop(m) = { sigma in T* : m --sigma--> m }.

Theorem P (NOTES): Loop(m) is context-free  <=>  it is deterministic one-counter
                   <=>  SCC(m) contains no  s + N z1 + N z2  (z1, z2 independent in N^d)
                   <=>  SCC(m) is a finite set plus finitely many rays.

This script samples small nets and, for each (net, m):
  * computes SCC(m) inside a box [0,B]^d (paths confined to the box: a subset of the true SCC),
  * looks for a rank-2 witness (s, z1, z2) and turns it into the words x0,u1,u2,v1,v2,x4 of the proof;
    it then checks by exact simulation (no box) that
          x0 u1^i u2^j v1^k v2^l x4  in Loop(m)   <=>   i = k and j = l      (0 <= i,j,k,l <= 3),
  * otherwise checks the predicted "thin" shape: spheres of SCC(m) around m have bounded size and
    the number of SCC points in [0,r]^d grows at most linearly.
Only the non-CF verdicts are certificates (a witness found in the box is valid outside it).  The
labels trivial / finite / one-counter are statements about the boxed SCC: "no witness found".
It prints a cross-table  rule shape (BPP / general)  x  loop class (trivial / finite / one-counter / non-CF).

Usage: python petri_loops.py [samples=3000] [seed=1]
"""
import sys, random, itertools
from collections import deque, Counter


def add(x, y): return tuple(a + b for a, b in zip(x, y))
def sub(x, y): return tuple(a - b for a, b in zip(x, y))
def geq(x, y): return all(a >= b for a, b in zip(x, y))


def fire(net, x, t):
    pre, post = net[t]
    if not geq(x, pre):
        return None
    return add(sub(x, pre), post)


def run(net, x, word):
    for t in word:
        x = fire(net, x, t)
        if x is None:
            return None
    return x


def bfs(net, src, B, backward=False):
    """parents dict for BFS from src inside the box; backward follows transitions in reverse"""
    par = {src: None}
    q = deque([src])
    while q:
        x = q.popleft()
        for t, (pre, post) in enumerate(net):
            if backward:
                if not geq(x, post): continue
                y = add(sub(x, post), pre)
            else:
                if not geq(x, pre): continue
                y = add(sub(x, pre), post)
            if max(y) > B or y in par: continue
            par[y] = (x, t)
            q.append(y)
    return par


def path(par, y):
    w = []
    while par[y] is not None:
        y, t = par[y]
        w.append(t)
    return w[::-1]


def scc(net, m, B):
    f = bfs(net, m, B)
    b = bfs(net, m, B, backward=True)
    return set(f) & set(b), f, b


def path_between(net, S, a, b, B):
    """shortest word from a to b staying inside S (S is strongly connected inside the box)"""
    par = {a: None}; q = deque([a])
    while q:
        x = q.popleft()
        if x == b: return path(par, b)
        for t in range(len(net)):
            y = fire(net, x, t)
            if y is None or y not in S or y in par: continue
            par[y] = (x, t); q.append(y)
    return None


def independent(z1, z2):
    return any(z1[i] * z2[j] - z1[j] * z2[i] != 0 for i in range(len(z1)) for j in range(i + 1, len(z1)))


def rank2_witness(net, m, S, B):
    lim = B // 3
    small = sorted((s for s in S if max(s) <= lim), key=sum)
    for s in small[:60]:
        Z = [sub(t, s) for t in S if t != s and geq(t, s) and max(t) <= 2 * lim]
        Z.sort(key=sum)
        for z1 in Z[:6]:
            for z2 in Z:
                if independent(z1, z2):
                    return s, z1, z2
    return None


def check_witness(net, m, S, B, wit, E=3):
    s, z1, z2 = wit
    x0 = path_between(net, S, m, s, B); x4 = path_between(net, S, s, m, B)
    u1 = path_between(net, S, s, add(s, z1), B); v1 = path_between(net, S, add(s, z1), s, B)
    u2 = path_between(net, S, s, add(s, z2), B); v2 = path_between(net, S, add(s, z2), s, B)
    for i, j, k, l in itertools.product(range(E + 1), repeat=4):
        w = x0 + u1 * i + u2 * j + v1 * k + v2 * l + x4
        inL = (run(net, m, w) == m)
        if inL != (i == k and j == l):
            return False, (x0, u1, u2, v1, v2, x4)
    return True, (x0, u1, u2, v1, v2, x4)


def spheres(net, m, S):
    dist = {m: 0}; q = deque([m])
    while q:
        x = q.popleft()
        for t in range(len(net)):
            y = fire(net, x, t)
            if y is None or y not in S or y in dist: continue
            dist[y] = dist[x] + 1; q.append(y)
    c = Counter(dist.values())
    return [c[r] for r in range(max(c) + 1)]


def classify(net, m, B):
    S, f, b = scc(net, m, B)
    d = len(m)
    if len(S) == 1:
        loops = any(fire(net, m, t) == m for t in range(len(net)))
        return ('finite' if loops else 'trivial'), None
    wit = rank2_witness(net, m, S, B)
    if wit:
        ok, words = check_witness(net, m, S, B, wit)
        return 'nonCF', (wit, ok, words)
    if max(max(s) for s in S) < B - 3:          # boxed SCC stays away from the box boundary.  NOT a proof of
        # finiteness: paths leaving the box are ignored.  Codex's counterexample: (1,0)->(6,0) and back,
        # m=(1,0), B=10 gives boxed SCC {(1,0),(6,0)} although the true SCC is {(1+5k,0)}.  With the sampled weights (<= 3) and B >= 13 I know of no failure.
        return 'finite', len(S)
    sph = spheres(net, m, S)
    n_half = sum(1 for s in S if max(s) <= B // 2)
    n_full = len(S)
    return 'one-counter', (max(sph[:max(1, len(sph) * 2 // 3)]), n_half, n_full)


def vectors(d, maxsum):
    return [v for v in itertools.product(range(maxsum + 1), repeat=d) if sum(v) <= maxsum]


def random_net(rng, d, ntrans, bpp):
    units = [tuple(int(i == j) for j in range(d)) for i in range(d)]
    pres_general = [v for v in vectors(d, 2) if sum(v) >= 1]
    posts = vectors(d, 3)
    net = []
    while len(net) < ntrans:
        pre = rng.choice(units) if bpp else rng.choice(pres_general)
        post = rng.choice(posts)
        if pre != post and (pre, post) not in net:
            net.append((pre, post))
    if not bpp and all(sum(p) == 1 for p, _ in net):
        return random_net(rng, d, ntrans, bpp)
    return net


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    table = Counter(); bad = []; examples = {}
    worst_sphere = 0; lin_ratio = []
    for it in range(N):
        d = rng.choice((2, 3))
        bpp = rng.random() < 0.5
        net = random_net(rng, d, rng.choice((2, 3, 4)), bpp)
        m = tuple(rng.choice((0, 1, 1, 2)) for _ in range(d))
        B = 36 if d == 2 else 13
        cls, info = classify(net, m, B)
        key = ('BPP' if bpp else 'general', d, cls)
        table[key] += 1
        if cls == 'nonCF':
            wit, ok, words = info
            if not ok: bad.append((net, m, wit))
        if cls == 'one-counter':
            worst_sphere = max(worst_sphere, info[0])
            lin_ratio.append(info[2] / max(1, info[1]))
        if key not in examples or (cls in ('nonCF', 'one-counter') and len(net) < len(examples[key][0])):
            examples[key] = (net, m, info if cls != 'nonCF' else (info[0], info[2]))
    print('samples', N)
    print('%-8s %-2s %8s %8s %12s %8s' % ('rules', 'd', 'trivial', 'finite', 'one-counter', 'non-CF'))
    for shape in ('BPP', 'general'):
        for d in (2, 3):
            print('%-8s %-2d %8d %8d %12d %8d' % (shape, d, table[(shape, d, 'trivial')], table[(shape, d, 'finite')],
                                                  table[(shape, d, 'one-counter')], table[(shape, d, 'nonCF')]))
    print('rank-2 witnesses whose crossing pattern FAILED the exact check:', len(bad))
    for b in bad[:5]: print('   ', b)
    print('one-counter class: largest sphere of SCC(m) seen (inner 2/3 of radii):', worst_sphere)
    if lin_ratio:
        print('one-counter class: |SCC in [0,B]^d| / |SCC in [0,B/2]^d|  max = %.2f (linear growth => about 2; quadratic => 4)'
              % max(lin_ratio))
    print('\nsmallest examples per cell:')
    for key in sorted(examples):
        net, m, info = examples[key]
        print(' ', key, 'm =', m)
        for pre, post in net: print('      ', pre, '->', post)
        if key[2] == 'nonCF':
            (s, z1, z2), words = info
            print('       witness s =', s, 'z1 =', z1, 'z2 =', z2, ' words x0,u1,u2,v1,v2,x4 =', words)


if __name__ == '__main__':
    main()
