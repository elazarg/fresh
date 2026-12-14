"""Exact lamp transcript tests. All probabilities use common denominators."""
from collections import deque
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm


def primitive(v):
    g = gcd(*v)
    return tuple(x // g for x in v) if g else v


def acts(matrix, x):
    return tuple(sum(a*b for a, b in zip(row, x, strict=True)) for row in matrix)


def distinguishes(menus, lamp, labels):
    """Close paired ordinary suffix likelihoods under all calls and readings.

    Matrices are scaled by matching positive constants on the two sides.
    The empty suffix has likelihood one. The initial state is uniform.
    """
    n = len(lamp)
    basis = {}
    queue = deque([(1,)*(2*n)])
    while queue:
        v = queue.popleft()
        if sum(v[:n]) != sum(v[n:]):
            return True
        for i, w in basis.items():
            if v[i]:
                v = primitive(tuple(w[i]*x-v[i]*y for x, y in zip(v, w, strict=True)))
        if not any(v):
            continue
        basis[next(i for i, x in enumerate(v) if x)] = v
        # A dark observation is the difference of the identity and light.
        queue.append(tuple(x*y for x, y in zip(v, lamp*2, strict=True)))
        for a in labels:
            queue.append(acts(menus[0][a], v[:n])+acts(menus[1][a], v[n:]))
    return False


def paths(size, minimal, directed=False, simple=False):
    """Integer numerators for the rank-one construction, shared root at 0."""
    edges, loops = [], []
    end = 0
    for path in minimal:
        prev = 0
        steps = 2 if directed else 1
        assert (len(path)-1) % steps == 0
        for i in range(0, len(path)-1, steps):
            end += 1
            edges.extend(((path[i], prev, end), (path[i+steps-1], end, prev)))
            prev = end
        loops.append((path[-1], prev, prev))
    n = end+2
    vs = [(n-1,)+(-1,)*(n-1)]
    for j in range(1, n-1):
        vs.append((0,)+(1,)*j+(-j,)+(0,)*(n-j-2))
    base = 4*n*n*(1+len(edges)+len(loops))
    if simple:
        # Distinct diagonal eigenvalues on the centered directions.
        norms = [sum(x*x for x in v) for v in vs]
        unit = lcm(*norms)
        diagonal = [2*(i+1)*unit for i in range(n-1)]
        assert diagonal[-1]+norms[-1] < 2*unit*base*n
        base *= 2*unit
    menus = []
    for terms in (edges, edges+loops):
        mats = [[[base]*n for _ in range(n)] for _ in range(size)]
        if simple:
            for mat in mats:
                for v, norm, val in zip(vs, norms, diagonal, strict=True):
                    for h, row in enumerate(mat):
                        for t in range(n):
                            row[t] += (val//norm)*v[h]*v[t]
        for label, i, j in terms:
            for h, row in enumerate(mats[label]):
                for t in range(n):
                    row[t] += vs[j][h]*vs[i][t]
        for mat in mats:
            assert all(min(row) > 0 and sum(row) == n*base for row in mat)
            assert all(sum(col) == n*base for col in zip(*mat))
            if not directed:
                assert mat == list(map(list, zip(*mat)))
        menus.append(mats)
    return menus, (1,)+(0,)*(n-1)


def subsets(n):
    return [s for j in range(n+1) for s in combinations(range(n), j)]


def all_families():
    # All antichains of nonempty subsets of four letters.
    sets = subsets(4)
    count = 0
    for r in range(7):
        for minimal in combinations(sets[1:], r):
            if any(set(x) <= set(y) for x, y in combinations(minimal, 2)):
                continue
            menus, lamp = paths(4, minimal)
            for s in sets:
                expected = any(set(a) <= set(s) for a in minimal)
                assert distinguishes(menus, lamp, s) == expected
            count += 1
    assert count == 167
    return count


def tight():
    for n in range(2, 9):
        for directed, simple in ((False, False), (True, False), (True, True)):
            labels = tuple(range(2*n-3 if directed else n-1))
            menus, lamp = paths(len(labels), [labels], directed, simple)
            assert len(lamp) == n and distinguishes(menus, lamp, labels)
            for i in labels:
                assert not distinguishes(menus, lamp, set(labels)-{i})
            if directed:
                seq = labels[:-1:2]+labels[-1:]+labels[-2::-2]
            else:
                seq = labels+labels[-2::-1]
            assert len(seq) == 2*n-3
            gap = []
            for menu in menus:
                v = lamp
                for i in seq:
                    v = acts(menu[i], v)
                gap.append(v[0])
            assert gap[1] > gap[0]


def switches(k, change):
    moves = []
    for i in range(k):
        def apply(x):
            value = x >> 1
            bit = (value >> i) if i < k-1 else value.bit_count() ^ change
            return x ^ (bit & 1)
        moves.append(tuple(map(apply, range(1 << k))))
    return moves, tuple(x & 1 for x in range(1 << k))


def cycle(k, change, c):
    n = c*k
    moves = []
    for i in range(k):
        perm = list(range(n))
        for j in range(2*k):
            if j//2 not in (i, (i+1) % k):
                perm[j], perm[j+2*k] = j+2*k, j
        for sheet in (0, 1):
            x = 2*i+sheet
            y = 2*((i+1) % k)+(sheet ^ (change and i == k-1))
            perm[x], perm[y] = y, x
        moves.append(tuple(perm))
    return moves, tuple(int(x < 2*k and x != 1) for x in range(n))


def step(mass, perm, p):
    # Unnormalized forward law for an involution with uniform reset.
    n = len(perm)
    total = sum(mass)
    return [(p.denominator-p.numerator)*total+n*p.numerator*mass[j] for j in perm]


def check_reset(k, build, p, parity):
    pairs = [build(k, t) for t in (0, 1)]
    lamp = pairs[0][1]
    n = len(lamp)
    denom = n*(n*p.denominator)**k
    counts = []
    for moves, b in pairs:
        assert b == lamp
        assert all(all(a[a[x]] == x for x in range(n)) for a in moves)
        mass = lamp
        for move in moves:
            mass = step(mass, move, p)
            if not parity:
                mass = [a*w for a, w in zip(mass, b, strict=True)]
        counts.append(sum(x*y for x, y in zip(mass, lamp, strict=True)))
    gap = Fraction(counts[0]-counts[1], denom)
    assert gap == p**k / (2 if parity else n)
    if not parity:
        # Direct propagation checks the false alarm estimate for these c,p.
        assert Fraction(counts[0], denom) <= 12*p**k/n
    if n <= 32:
        menus = [[[[int(i == a[j]) for j in range(n)] for i in range(n)]
                  for a in moves] for moves, _ in pairs]
        for i in range(k):
            assert not distinguishes(menus, lamp, set(range(k))-{i})


def checkpoints(k):
    # FC32 at p = 1/2. Only the final vertex in the array has large mass.
    times = [0, 1, 2]
    while times[-1] < k:
        t = times[-1]  # even until k
        times.append(min(k, max(2*t, 1 << (t//2))))
    lit = {0} | {2*t+s for t in times[1:-1] for s in (0, 1)}
    m, n = len(lit), 4*k+1
    denom = 100*k*m*m*(1 << k)
    weights = [1]*(4*k)+[denom-4*k]
    probs = []
    for changed in (0, 1):
        moves, _ = cycle(k, changed, 5)
        # Drop all but one of the idle states from the uniform example.
        mass = [int(i in lit) for i in range(n)]
        cost = Fraction()
        scale = m
        for t, move in enumerate(moves, 1):
            total = sum(mass)
            cost += Fraction(total, scale)
            mass = [denom*mass[move[i]]+weights[i]*total for i in range(n)]
            scale *= 2*denom
            if t in times:
                mass = [v if i in lit else 0 for i, v in enumerate(mass)]
        assert cost <= sum(Fraction(j-i, 1 << i) for i, j in zip(times, times[1:]))+Fraction(k*m, denom)
        probs.append(Fraction(sum(mass), scale))
    assert probs[0]-probs[1] == Fraction(1, m << k)
    assert probs[1] <= Fraction(m, denom)


def exact_tv(k, p):
    # Enumerate every k-call word, recording every lamp value.
    for word in product(range(k), repeat=k):
        laws = []
        for t in (0, 1):
            moves, lamp = switches(k, t)
            masses = [lamp, tuple(1-x for x in lamp)]
            for a in word:
                post = [step(v, moves[a], p) for v in masses]
                masses = [[x*(l == b) for x, l in zip(v, lamp, strict=True)]
                          for v in post for b in (0, 1)]
            laws.append(list(map(sum, masses)))
        diff = sum(abs(x-y) for x, y in zip(*laws, strict=True))
        n = len(lamp)
        assert Fraction(diff, 2*n*(n*p.denominator)**k) == (p**k if len(set(word)) == k else 0)


if __name__ == "__main__":
    tight()
    count = all_families()
    for k in range(1, 5):
        exact_tv(k, Fraction(2, 3))
    for p in (Fraction(1, 3), Fraction(1, 2), Fraction(3, 4)):
        for k in range(1, 10):
            check_reset(k, switches, p, True)
        c = int(12*(1-p)/p)
        for k in (*range(3, 10), 16, 33, 64):
            check_reset(k, lambda j, t: cycle(j, t, c), p, False)
    for k in (3, 4, 7, 11, 16, 33, 64):
        checkpoints(k)
    print(f"Transcript spans passed through 8 states, all {count} four-button families, "
          "reset probabilities, uniform and rare starts through 64 buttons")
