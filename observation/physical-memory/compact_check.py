"""Smaller programs for the curvature and dimension tests. See COMPACT.md.

.venv/bin/python -B observation/physical-memory/compact_check.py [--show] [--full]
(a few seconds; --full enumerates sizes nine and ten as well, about ten minutes on three cores)

Threads are A, B, C. A token Wx3 writes 3 to register x and Rx3 reads 3 there. The values
number the writes of a register in their landing order; 0 is the initial value.
"""
import random
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import acos, acosh, comb, cosh, dist, isqrt, pi, sin, sinh, sqrt
from pathlib import Path

from ladder_check import simulate

CURVED = [
    'Ry1 Wy2 Ry3 Rx0 Wy4 Wz1 Wy6 Rz2 Rx3 Wz3 Rz4 Rx5',
    'Rx1 Ry0 Wx2 Rx3 Ry1 Wx5 Rz1 Wz2 Ry3 Wx6 Wz4',
    'Wy1 Wx1 Wy3 Wx3 Ry4 Wx4 Wy5 Ry6 Rx5 Rz0 Rx6 Rz1',
]
CURVED_ORDER = {
    'x': 'A4 C2 B1 B3 C4 B4 A9 C6 B6 C9 A12 B10 C11',
    'y': 'B2 C1 A1 B5 A2 C3 A3 B9 A5 C5 C7 A7 C8',
    'z': 'C10 A6 B7 C12 B8 A8 A10 B11 A11',
}
CURVED_LOOPS = [
    'A6 B7 B8 A8 A9 B6 C9 C10',
    'A3 A4 C2 B1 B2 B3 C4 B4 B5 C3',
    'A1 A2 C3 A3 A4 C2 B1 B2 C1',
    'A8 A9 A10 B11 A11 A12 B10 C11 C12 B8',
    'A6 A7 C8 C9 C10',
    'A5 C5 C6 C7 A7 C8 C9 C10 A6 B7 B8 B9',
    'A2 C3 C4 B4 B5',
    'B8 B9 B10 C11 C12',
    'A5 C5 C6 B6 C9 C10 A6 B7 B8 B9',
    'A5 A6 B7 B8 B9',
    'A6 B7 B8 A8 A9 C6 C7 A7 C8 C9 C10',
]
# (i, j, c): c times the product of slack i and slack j. Slacks 0-10 are the loops, 11-19 the distances.
PRODUCTS = [
    (0, 11, '147/884'), (0, 16, '24/221'), (0, 19, '43/884'), (1, 11, '1/4'), (1, 14, '1/2'),
    (2, 12, '1/2'), (2, 15, '1/4'), (3, 10, '29/442'), (3, 11, '14/221'), (3, 13, '411/884'),
    (3, 17, '361/884'), (5, 15, '3/221'), (5, 16, '219/884'), (5, 18, '233/884'), (8, 15,
    '13/68'), (8, 17, '4/13'), (8, 19, '341/884'), (10, 16, '63/221'), (10, 18, '3/17'),
]
# Squares of these forms in d(A,x), d(A,y), d(A,z), d(B,x), ..., d(C,z), with coefficients.
SQUARES = [
    ('1 0 0 0 -1 0 0 0 0', '15/884'),
    ('1 -1 0 1 -1 0 0 0 0', '77/442'),
    ('1 0 1 0 -1 0 -1 0 0', '33/884'),
    ('1 0 0 0 -1 1 0 -1 0', '19/884'),
    ('1 1 0 -1 0 0 0 0 -1', '207/3536'),
    ('1 -1 0 1 0 0 0 0 -1', '33/3536'),
    ('1 0 1 0 0 0 -1 0 -1', '23/442'),
    ('1 0 1 0 0 0 0 -1 -1', '1/34'),
    ('1 0 -1 0 0 0 0 1 -1', '37/884'),
    ('1 0 0 0 0 1 0 -1 -1', '3/221'),
    ('0 1 0 -1 1 0 0 0 -1', '369/3536'),
    ('0 -1 0 1 1 0 0 0 -1', '543/3536'),
    ('0 0 1 0 1 0 0 -1 -1', '33/884'),
]
OPEN = [
    'Wba2 Wo1 Ro2 Wo4 Ro5 Wab1 Wo8 Wca2 Wac1 Wo10 Wo12 Rac2 Wac3 Rab2 Rac4',
    'Wo2 Wcb2 Wo3 Wab2 Wba1 Ro5 Wo6 Ro8 Rba2 Wbc1 Rbc2',
    'Wo5 Wac2 Wo7 Wbc2 Wcb1 Rcb2 Ro8 Wo9 Wac4 Wca1 Ro10 Rca2 Wo11 Ro12',
]
OPEN_ORDER = {
    'o': 'A2 B1 A3 B3 A4 C1 B6 A5 B7 C3 A7 B8 C7 C8 A10 C11 C13 A11 C14',
    'ab': 'A6 B4 A14',
    'ac': 'A9 C2 A12 A13 C9 A15',
    'ba': 'B5 A1 B9',
    'bc': 'B10 C4 B11',
    'ca': 'C10 A8 C12',
    'cb': 'C5 B2 C6',
}
OPEN_LOOPS = [
    'A1 A2 B1 A3 A4 C1 A5 A6 B4 B5',
    'A7 B8 B9 B10 C4 C5 B2 B3 C1 B6 B7',
    'A7 C7 C8 A10 C11 C12 C13 A11 A12 A13 C9 C10 A8 A9 C2 C3',
]
# Directions on the sphere and points in space: 11 threads, then the 4 singleton and 6 pair registers.
SPHERE = [
    [52, 34, 78], [58, -58, -58], [-58, 58, -58], [-58, -58, 58], [89, 33, -33], [-33, -33,
    -89], [-89, 33, 33], [0, 0, 100], [0, 100, 0], [0, -100, 0], [58, -58, 58], [40, 62, 68],
    [58, -58, -58], [-58, 58, -58], [-60, -52, 61], [89, 33, -33], [-33, -33, -89], [-89, 33,
    33], [0, 0, 100], [0, 100, 0], [0, -100, 0]
]
SPACE = [
    [26, 95, 34], [0, 0, 0], [-60, 20, -35], [0, 0, 0], [16, 10, -10], [-5, -4, -13], [-10, 3,
    5], [1, 2, 9], [-1, 11, 1], [2, -11, -1], [100, -11, 39], [14, 36, 27], [13, -27, -47],
    [-28, 8, -13], [-26, -20, 17], [17, 9, -8], [-2, -2, -12], [-7, 1, -1], [1, 2, 9], [-1, 11,
    1], [2, -11, -1]
]

# ------------------------------------------------------------------ programs and replays

def parse(rows):
    return [[(op[0], op[1:].rstrip('0123456789'), int(op.lstrip('RWabcoxyz'))) for op in row.split()]
            for row in rows]


def replay(threads, times, delay):
    """Does every read return its value? times[i][k] and delay(i, k, register)."""
    ids = [(i, k) for i, ops in enumerate(threads) for k in range(len(ops))]
    ev = [(i, threads[i][k][0], threads[i][k][1]) for i, k in ids]
    t = [times[i][k] for i, k in ids]
    assert all(a < b for row in times for a, b in zip(row, row[1:]))
    m = [x + (1 if e[1] == 'W' else -1)*delay(i, k, e[2]) for x, e, (i, k) in zip(t, ev, ids)]
    result = simulate(ev, t, m)
    if result is None:
        return False
    return all((0 if w is None else threads[ids[w][0]][ids[w][1]][2])
               == threads[ids[r][0]][ids[r][1]][2] for r, w in result[0].items())


def least_times(size, edges):
    """Least t with t[b] >= t[a] + w, or None if some cycle is positive."""
    t = [0]*size
    for _ in range(size+1):
        change = False
        for a, b, w in edges:
            if t[a] + w > t[b]:
                t[b] = t[a] + w
                change = True
        if not change:
            return t
    return None


def at_rest(threads, order, d, gap):
    """Issue times that give these landing orders on the table d[thread][register]."""
    ids = {e: n for n, e in enumerate((i, k) for i, ops in enumerate(threads) for k in range(len(ops)))}
    def shift(e):
        kind, x, _ = threads[e[0]][e[1]]
        return d[e[0]][x] if kind == 'W' else -d[e[0]][x]
    edges = [(ids[i, k], ids[i, k+1], gap) for i, ops in enumerate(threads) for k in range(len(ops)-1)]
    for line in order.values():
        line = [name(e) for e in line.split()]
        edges += [(ids[a], ids[b], shift(a)-shift(b)+gap) for a, b in zip(line, line[1:])]
    t = least_times(len(ids), edges)
    if t is None:
        return False
    if gap:
        times = [[t[ids[i, k]] for k in range(len(ops))] for i, ops in enumerate(threads)]
        assert replay(threads, times, lambda i, k, x: d[i][x])
    return True


def name(e):
    return 'ABC'.index(e[0]), int(e[1:])-1


def forced(threads):
    """Comparisons at the registers that follow from the values alone, for parts at rest."""
    writes = {(x, v): (i, k) for i, ops in enumerate(threads) for k, (kind, x, v) in enumerate(ops) if kind == 'W'}
    assert len(writes) == sum(kind == 'W' for ops in threads for kind, _, _ in ops)
    before = {w: set() for w in writes}
    for ops in threads:
        for (_, x, v), (_, y, w) in combinations(ops, 2):
            if x == y and v != w and v:         # later accesses of a thread see no older landing
                assert w
                before[x, v].add((x, w))
    for k in writes:
        for a in writes:
            if k in before[a]:
                before[a] |= before[k]
    assert all(w not in before[w] for w in writes)
    edges = {(writes[a], writes[b]) for a in writes for b in before[a]}
    for i, ops in enumerate(threads):
        for k, (kind, x, v) in enumerate(ops):
            if kind == 'R':
                if v and writes[x, v][0] != i:
                    edges.add((writes[x, v], (i, k)))
                later = before[x, v] if v else [w for w in writes if w[0] == x]
                edges |= {((i, k), writes[w]) for w in later}
    return edges


def loop_sum(threads, line, registers):
    """The distance sum along a loop of thread steps and forced comparisons. It must be < 0."""
    ops = [name(e) for e in line.split()]
    edges, total, local = forced(threads), dict.fromkeys(product(range(3), registers), 0), 0
    for a, b in zip(ops, ops[1:]+ops[:1]):
        if a[0] != b[0] or a[1]+1 != b[1]:
            assert (a, b) in edges, (line, a, b)
            continue
        local += 1
        for e, s in ((b, 1), (a, -1)):
            kind, x, _ = threads[e[0]][e[1]]
            total[e[0], x] += s if kind == 'W' else -s
    assert local                                # thread steps make the inequality strict
    return list(total.values())


def quadratic(terms):
    """Coefficients of a sum of c * u * v over linear forms u, v."""
    out = {}
    for c, u, v in terms:
        for (a, x), (b, y) in product(enumerate(u), enumerate(v)):
            if x and y:
                key = min(a, b), max(a, b)
                out[key] = out.get(key, 0) + F(c)*x*y
    return {k: v for k, v in out.items() if v}


def unit(*places, size=9):
    v = [0]*size
    for p, c in places:
        v[p] += c
    return v


# ------------------------------------------------------------------ curvature

def positive():
    threads = parse(CURVED)
    n = sum(map(len, threads))
    sums = [loop_sum(threads, line, 'xyz') for line in CURVED_LOOPS]
    slack = [[-c for c in s] for s in sums] + [unit((i, 1)) for i in range(9)]
    left = [(1, unit((4*i, 1)), unit((4*i, 1))) for i in range(3)]
    for i, j in combinations(range(3), 2):
        e = unit((3*i+j, 1), (3*j+i, 1))
        left.append((-1, e, e))
    right = [(c, slack[i], slack[j]) for i, j, c in PRODUCTS]
    right += [(c, v, v) for s, c in SQUARES for v in [list(map(int, s.split()))]]
    assert quadratic(left) == quadratic(right) and all(F(c) > 0 for c, _, _ in right)
    assert any(i < 11 and j < 11 for i, j, _ in PRODUCTS)

    def table(diagonal, side):
        return [{x: diagonal if 'xyz'.index(x) == i else side for x in 'xyz'} for i in range(3)]
    # Loops are linear in the table: weak at the flat hexagon, strict at one point of the ray.
    assert at_rest(threads, CURVED_ORDER, table(2, 1), 0)
    assert not at_rest(threads, CURVED_ORDER, table(2, 1), F(1, 10**6))
    for side in (F(1, 2), F(2, 3), F(9, 10), F(999, 1000)):         # 2/3: six points on a circle
        assert at_rest(threads, CURVED_ORDER, table(2, side), F(1, 10**6))
    # Regular hexagons of radius r on the unit sphere, down to small ones.
    for r in (pi/2, 1, .5, .1):
        side = acos(1 - sin(r)**2/2)
        assert at_rest(threads, CURVED_ORDER, table(2*r, side), 1e-3*(2*r-2*side)/n)
    rng = random.Random(1)
    for _ in range(400):
        dim = rng.choice((1, 2, 3))
        p = [[rng.gauss(0, 1) for _ in range(dim)] for _ in range(6)]
        if rng.random() < .5:                    # near the flat hexagon
            p = [[c + rng.gauss(0, .05) for c in q] for q in HEXAGON]
        d = [{x: dist(p[i], p[3+j]) for j, x in enumerate('xyz')} for i in range(3)]
        assert not at_rest(threads, CURVED_ORDER, d, 1e-9)
    print(f'{n} operations: possible iff some sectional curvature is positive (simply connected).')
    print(f'  {len(sums)} loops, identity with {len(right)} terms, hexagons on a sphere and on a circle')


HEXAGON = [(1, 0), (-.5, sqrt(3)/2), (-.5, -sqrt(3)/2), (-1, 0), (.5, -sqrt(3)/2), (.5, sqrt(3)/2)]


def negative():
    threads, registers = parse(OPEN), ['o', 'ab', 'ac', 'ba', 'bc', 'ca', 'cb']
    n = sum(map(len, threads))
    at = {(i, x): 7*i+j for i in range(3) for j, x in enumerate(registers)}
    def form(**c):
        return unit(*((at['ABC'.index(k[0]), k[1:]], v) for k, v in c.items()), size=21)
    # The sums of the three loops, read as 4a < 2AB, 4b < 2BC and 5c - a < 3CA.
    wanted = [form(Ao=4, Aab=1, Aba=-1, Bab=-1, Bba=1), form(Bo=4, Bbc=1, Bcb=-1, Cbc=-1, Ccb=1),
              form(Ao=-1, Aac=2, Aca=-1, Co=5, Cac=-2, Cca=1)]
    assert [loop_sum(threads, line, registers) for line in OPEN_LOOPS] == wanted
    # 9*(48 AB^2 + 30 BC^2 + 40 CA^2 - 19*(8a^2 + 6b^2 + 5c^2)) at AB = 2a, BC = 2b, 3CA = 5c-a.
    a, b, c = ([int(i == j) for j in range(3)] for i in range(3))
    ca, square = [-1, 0, 5], [2, 0, -1]
    left = [(9*48*4 - 9*19*8, a, a), (9*30*4 - 9*19*6, b, b), (40, ca, ca), (-9*19*5, c, c)]
    assert quadratic(left) == quadratic([(100, square, square), (45, c, c), (54, b, b)])
    r = (16, 18, 20)
    box = [(r[i]+r[j]-F(1, 2), r[i]+r[j]) for i, j in ((0, 1), (0, 2), (1, 2))]
    for s in product(*box):                      # schedules form a convex set, so corners suffice
        side = dict(zip(('ab', 'ac', 'bc'), s))
        d = [{x: r[i] if x == 'o' else 0 if x[0] == 'abc'[i]
              else side[''.join(sorted(x[0]+'abc'[i]))] for x in registers} for i in range(3)]
        assert at_rest(threads, OPEN_ORDER, d, F(1, 1000))
    for (i, j), (lo, hi) in zip(((0, 1), (0, 2), (1, 2)), box):
        assert lo < acosh(cosh(r[i])*cosh(r[j]) + sinh(r[i])*sinh(r[j])/2) < hi
    print(f'{n} operations: possible in the hyperbolic plane, impossible in every Euclidean space')


# ------------------------------------------------------------------ inclusion orders

def lattice(n, chains):
    """One thread per chain of subsets of 1..n, sizes 2 to n-1, and one per singleton.

    Returns the threads and the operation that stands for each subset."""
    threads = [[('W', (i,), 1)] for i in range(1, n+1)]
    event = {(i,): (i-1, 0) for i in range(1, n+1)}
    for chain in chains:
        ops = []
        for k, s in enumerate(chain):
            skip = chain[k-1] if k else None
            assert not skip or skip in set(combinations(s, len(s)-1))
            assert s not in event
            ops += [('R', c, 1) for c in combinations(s, len(s)-1) if c != skip]
            if len(s) < n-1:
                ops.append(('W', s, 1))
            else:
                ops.append(('R', tuple(set(range(1, n+1))-set(s)), 0))
            event[s] = len(threads), len(ops)-1
        threads.append(ops)
    assert len(event) == 2**n-2
    return threads, event


def singles(n, taken=()):
    used = {s for c in taken for s in c}
    return list(taken) + [(s,) for k in range(2, n) for s in combinations(range(1, n+1), k) if s not in used]


def visit(threads, event, when, step):
    """Issue times for threads that do everything for a subset just before when[subset]."""
    times = []
    for i, ops in enumerate(threads):
        ends = sorted((k, s) for s, (j, k) in event.items() if j == i)
        row = []
        for k, s in ends:
            row += [when(s) - step*(k-m) for m in range(len(row), k+1)]
        times.append(row)
    return times


def owner(event):
    """Which subset an operation works for."""
    out = {}
    for s, (i, k) in event.items():
        out.setdefault(i, []).append((k, s))
    return lambda i, k: min(x for x in out[i] if x[0] >= k)[1]


def moving(n, chains, place, when, d, step):
    threads, event = lattice(n, chains)
    who = owner(event)
    times = visit(threads, event, when, step)
    for i, chain in enumerate(chains, n):        # slower than signals between its stops
        for s, t in zip(chain, chain[1:]):
            assert d(place(s), place(t)) < times[i][event[s][1]+1] - when(s)
    assert replay(threads, times, lambda i, k, x: d(place(who(i, k)), place(x)))
    return sum(map(len, threads))


TETRAHEDRON = [tuple(c/sqrt(3) for c in v) for v in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]


def angle(u, v):
    c = sum(a*b for a, b in zip(u, v))/sqrt(sum(a*a for a in u)*sum(b*b for b in v))
    return acos(max(-1, min(1, c)))


def four_subsets():
    merged = [((1, 2), (1, 2, 3)), ((2, 3), (2, 3, 4)), ((3, 4), (1, 3, 4)), ((1, 4), (1, 2, 4))]
    def centre(s, scale):
        return tuple(scale*sum(TETRAHEDRON[i-1][a] for i in s) for a in range(3))
    size = moving(4, singles(4, merged), lambda s: centre(s, 1), lambda s: len(s)-1, angle, .001)
    assert size == moving(4, singles(4, merged), lambda s: centre(s, 1 if len(s) < 3 else 3),
                          lambda s: (0, 1.15, 3.8)[len(s)-1], dist, .001) == 34
    # Everything at rest. The third triple gets its own thread.
    rest = [((1, 2), (1, 2, 3)), ((2, 3), (2, 3, 4)), ((3, 4), (1, 3, 4)), ((1, 4),), ((1, 3),), ((2, 4),), ((1, 2, 4),)]
    return size, rest


def fixed_chains(n):
    # Pair each eligible subset not containing n with its extension by n.
    joined = [(s, s+(n,)) for k in range(2, n-1) for s in combinations(range(1, n), k)]
    assert len(joined) == sum(comb(n-1, k) for k in range(2, n-1))
    return singles(n, joined)


def savings(n):
    # Column elimination over the field with two elements. Check the
    # upper bound on simultaneous joins at each pair of consecutive levels.
    rank = 0
    for k in range(2, n-1):
        rows = list(combinations(range(n), k))
        pivots = {}
        for col in combinations(range(n), k+1):
            mask = sum(1 << rows.index(s) for s in combinations(col, k))
            while mask:
                j = mask.bit_length()-1
                if j not in pivots:
                    pivots[j] = mask
                    break
                mask ^= pivots[j]
        assert len(pivots) == comb(n-1, k)
        rank += len(pivots)
    base = 2**n-2 + n*(2**(n-1)-2)
    moving_bound = base - (2**n-2-n-comb(n, n//2))
    return moving_bound, base-rank


def check_chains(n, chains, place, when, stationary):
    """All order and trajectory comparisons are integer squared-distance tests."""
    full = set(range(1, n+1))
    sets = [(i,) for i in range(1, n+1)] + [s for chain in chains for s in chain]
    assert len(set(sets)) == len(sets) == 2**n-2
    joins = sum(len(c)-1 for c in chains)
    if stationary:
        assert joins == sum(comb(n-1, k) for k in range(2, n-1))
        assert all(len({place(s) for s in c}) == 1 for c in chains)
    else:
        assert len(chains) == comb(n, n//2)

    def squared(s, t):
        return sum((x-y)**2 for x, y in zip(place(s), place(t)))
    for t in sets:
        if len(t) > 1:
            for s in combinations(t, len(t)-1):
                # All incoming reads fit within the last 0.1 time units.
                gap = 10*(when(t)-when(s))-1
                assert gap > 0 and gap**2 > 100*squared(s, t)
        if len(t) == n-1:
            s = tuple(full-set(t))
            assert (when(t)-when(s))**2 < squared(s, t)

    # Replay with distances rounded down to 1/1000. The strict comparisons
    # above apply directly to the actual distances without any rounding.
    def distance(x, y):
        return F(isqrt(10**6*sum((a-b)**2 for a, b in zip(x, y))), 1000)
    return moving(n, chains, place, when, distance, F(1, 100))


def five_places():
    vectors = [(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)]
    # Entries (scale, fourth coordinate, time), by size outside {5}.
    rows = [(30905, 88305, -98586), (402, -19881, 21916),
            (666, -22537, 24740), (0, -97786, 100000),
            (0, 87974, -85759), (460, -16679, 18899),
            (402, -19881, 22186), (666, -22537, 25009)]
    def row(s):
        return rows[len(s)-1+4*(5 in s)]
    def place(s):
        a, h, _ = row(s)
        return tuple(a*sum(vectors[i-1][j] for i in s if i != 5) for j in range(3))+(h,)
    return place, lambda s: row(s)[2]


def five_fixed():
    return check_chains(5, fixed_chains(5), *five_places(), True)


def five_subsets():
    # Integer coordinates in the four-dimensional plane of coordinate sum zero.
    scale, at = (10000, 3812, 4742, 30000), (0, 36000, 56000, 177000)
    def place(s):
        return tuple(scale[len(s)-1]*(5*(i in s)-len(s)) for i in range(1, 6))
    chains = [c for c in bracket_chains(5) if c]
    return check_chains(5, chains, place, lambda s: at[len(s)-1], False)


def rest_schedule(threads, position, d, gap):
    """Threads and registers fixed. Hits and misses of single writers leave a difference system."""
    ids = {e: n for n, e in enumerate((i, k) for i, ops in enumerate(threads) for k in range(len(ops)))}
    writer = {x: (i, k) for i, ops in enumerate(threads) for k, (kind, x, _) in enumerate(ops) if kind == 'W'}
    edges = [(ids[i, k], ids[i, k+1], gap) for i, ops in enumerate(threads) for k in range(len(ops)-1)]
    for i, ops in enumerate(threads):
        for k, (kind, x, v) in enumerate(ops):
            if kind == 'R':
                w = writer[x]
                trip = d(position(w[0]), position(x)) + d(position(x), position(i))
                edges.append((ids[w], ids[i, k], trip+gap) if v else (ids[i, k], ids[w], gap-trip))
    t = least_times(len(ids), edges)
    assert t is not None
    times = [[t[ids[i, k]] for k in range(len(ops))] for i, ops in enumerate(threads)]
    assert replay(threads, times, lambda i, k, x: d(position(i), position(x)))
    return sum(map(len, threads))


def inclusion():
    size, rest = four_subsets()
    # The stored placements list the pairs in this order and miss 4, 1, 2, then 3.
    threads, _ = lattice(4, rest)
    pairs = [s for c in rest for s in c if len(s) == 2]
    registers = [(i,) for i in range(1, 5)] + pairs
    for points, d in ((SPHERE, angle), (SPACE, dist)):
        def position(p):
            return points[p] if isinstance(p, int) else points[11+registers.index(p)]
        scale = 1 if d is angle else 100
        fixed = rest_schedule(threads, position, d, .001*scale)
        assert (size, fixed) == savings(4) == (34, 35)
    print(f'{size} operations with moving threads, {fixed} at rest: possible on the round sphere and in 3-space, '
          'impossible in the plane even with motion')
    assert (five_subsets(), five_fixed()) == savings(5) == (85, 90)
    print('85 operations with moving threads, 90 at rest in 4-space, impossible in 3-space even with motion')

    # The identities behind the obstruction, on integer points.
    rng = random.Random(3)
    def q(u, v):
        return sum((a-b)**2 for a, b in zip(u[1:], v[1:])) - (u[0]-v[0])**2
    for d in (1, 2, 3, 4):
        for _ in range(50):
            p, t, a, b, c = ([rng.randrange(-9, 10) for _ in range(d+1)] for _ in range(5))
            h = lambda e: q(p, e) - q(t, e)
            mid = [x+y-z for x, y, z in zip(a, b, c)]
            assert h(mid) == h(a)+h(b)-h(c)      # affine in the event

    # Six elements: a program for a network that fits no Euclidean space (Meyer).
    cube = lambda s, t: 100*len(set(s) ^ set(t))
    chains = [c for c in bracket_chains(6) if c]
    assert len(chains) == comb(6, 3)
    move = moving(6, chains, lambda s: s, lambda s: 110*len(s), cube, 1)
    # At rest, drop coordinate 6 and shift events containing 6 by ten units.
    def base(s):
        return tuple(i for i in s if i != 6)
    def time(s):
        return 101*len(base(s)) + 10*(6 in s)
    joined = fixed_chains(6)
    assert all(len({base(s) for s in c}) == 1 for c in joined)
    fixed = moving(6, joined, base, time, cube, F(1,10))
    assert (move, fixed) == savings(6) == (206, 217)
    print(f'{move} operations with moving threads, {fixed} at rest: possible in a network, '
          'impossible in every Euclidean space even with motion')


def witnessed(threads, n, order):
    """One writer for w and then all the single elements, and every (n-1)-set also misses w."""
    out = [[('W', 'w', 1)] + [('W', (i,), 1) for i in order]]
    for ops in threads[n:]:
        out.append(ops + [('R', 'w', 0)]*(ops[-1][0] == 'R' and ops[-1][2] == 0))
    assert sum(op == ('R', 'w', 0) for ops in out for op in ops) == n
    return out


def beyond_the_sphere():
    """The inclusion orders with one more event that is unrelated to all others."""
    _, rest = four_subsets()
    threads, _ = lattice(4, rest)
    registers = [(i,) for i in range(1, 5)] + [s for c in rest for s in c if len(s) == 2]
    new = witnessed(threads, 4, (2, 1, 4, 3))
    def position(p):                             # the writer at the centre and w far away
        return ((0, 0, 0) if p == 0 else SPACE[p+3]) if isinstance(p, int) else \
            (1000, 0, 0) if p == 'w' else SPACE[11+registers.index(p)]
    assert rest_schedule(new, position, dist, .1) == 40

    # Four dimensions: the 90 operations at rest, with the times and places of five_fixed.
    place, when = five_places()
    chains = fixed_chains(5)
    threads, event = lattice(5, chains)
    step = F(1, 100)
    times = visit(threads, event, when, step)
    who = owner(event)
    def d(x, y):
        return F(isqrt(10**6*sum((a-b)**2 for a, b in zip(x, y))), 1000)
    centre, far = (0, 0, 0, 0), (10**7, 0, 0, 0)
    start = {(i,): when((i,)) - d(centre, place((i,))) for i in range(1, 6)}
    order = sorted(start, key=start.get)
    for a, b in zip(order, order[1:]):           # equal starts are moved apart a little
        start[b] = max(start[b], start[a] + F(1, 10**4))
    new = witnessed(threads, 5, [i for (i,) in order])
    late = [[start[order[0]]-1] + [start[s] for s in order]]
    where = [lambda k: centre]
    for i, ops in enumerate(threads[5:], 5):
        late.append(times[i] + [times[i][-1]+step]*(len(new[i-4])-len(ops)))
        where.append(lambda k, i=i, last=len(ops)-1: place(who(i, min(k, last))))
    assert replay(new, late, lambda i, k, x: d(where[i](k), far if x == 'w' else place(x)))
    assert sum(map(len, new)) == 96
    print('40 operations at rest in 3-space, impossible on the round sphere, in the plane and in the hyperbolic plane; '
          '96 for one dimension more')


def bracket_chains(n):
    """Symmetric chains of subsets (de Bruijn, Tengbergen and Kruyswijk), sizes 2 to n-1 only."""
    chains = {}
    for s in product((0, 1), repeat=n):
        stack, matched = [], set()
        for i, bit in enumerate(s):              # match 0 with a later 1
            if not bit:
                stack.append(i)
            elif stack:
                matched |= {i, stack.pop()}
        key = tuple((i, s[i]) for i in sorted(matched))
        chains.setdefault(key, []).append(tuple(i+1 for i in range(n) if s[i]))
    return [tuple(x for x in sorted(c, key=len) if 2 <= len(x) < n) for c in chains.values()]


# ------------------------------------------------------------------ small sizes

def enumerate_small(limit):
    source = Path(__file__).with_name('short_search.cpp')
    expected = {6: (23, 13), 7: (491, 315), 8: (23973, 16897), 9: (550599, 408420), 10: (14197327, 11022609)}
    with tempfile.TemporaryDirectory() as folder:
        exe = str(Path(folder)/'search')
        subprocess.run(['g++', '-O3', '-std=c++20', str(source), '-o', exe], check=True)
        def part(job):
            r = subprocess.run([exe, '--plane', *map(str, job)], check=True, capture_output=True, text=True)
            assert not r.stdout
            words = r.stderr.split()
            assert words[words.index('fail')+1] == '0'
            return int(words[words.index('mobile')+1]), int(words[words.index('nontrivial')+1])
        for n in range(6, limit+1):
            parts = {9: 3, 10: 12}.get(n, 1)
            with ThreadPoolExecutor(3) as pool:
                counts = list(pool.map(part, [(n, p, parts) for p in range(parts)]))
            assert tuple(map(sum, zip(*counts))) == expected[n], (n, counts)
            print(f'{n} operations at rest: {sum(c[1] for c in counts)} nontrivial executions, all fit the plane or no metric')


if __name__ == '__main__':
    positive()
    negative()
    inclusion()
    beyond_the_sphere()
    enumerate_small(10 if '--full' in sys.argv else 8)
    if '--show' in sys.argv:
        for title, rows in (('Positive curvature', CURVED), ('Hyperbolic plane', OPEN)):
            print(title)
            for thread, row in zip('ABC', rows):
                print(f'  {thread}  {row}')
