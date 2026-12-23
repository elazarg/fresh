"""Schedules as potentials on a graph of delays.  (NETWORKS.md)

Checked here:

  * set-once programs (every write writes 1): the model's reads reduce to "some write has
    arrived" and "no write has arrived", a system of AND and OR lower bounds;
  * a reduction from the max-atom problem, which is equivalent to mean-payoff games, to
    outcomes of set-once programs with all threads at one point and every bit at its own
    distance: the outcome is possible exactly when the system is satisfiable;
  * timing tolerance: the largest gap that can be kept between consecutive operations of
    every thread is the least ratio of slack to program-order steps over the cycles of the
    execution;
  * inertial observers flying apart from one event: in the logarithm of proper time their
    delays are the distances of their velocities in hyperbolic space, and the schedule of
    the 171-operation curvature program consists of light signals in flat spacetime;
  * on a line, world lines of constant acceleration are graphs of fractional linear maps of
    the null coordinates;
  * three inertial parts on a line that did not all meet at one event: one program of 20
    operations has a schedule there, checked signal by signal, and is impossible for parts
    at rest with any table of delays.

Run:  .venv/bin/python -B observation/physical-memory/network_check.py
"""
import math
import random
from fractions import Fraction as F
from itertools import permutations, product

import z3

import complete_check
import optical_check
from acceleration_check import experiment
from ladder_check import read_cases, simulate


# ---- the model, with every part at a given place

def number(x):
    return z3.RealVal(str(F(x)))


def events(prog):
    ev, val = [], []
    for i, ops in prog:
        for kind, bit, v in ops:
            ev.append((i, kind, bit))
            val.append(v)
    return ev, val


def by_the_model(prog, out, back):
    """Can every read return its value?  out(i, x) is the delay from thread i to bit x and
    back(x, i) the delay from the bit to the thread.  All landing orders and sources are tried."""
    ev, val = events(prog)
    n = len(ev)
    t = z3.RealVector('t', n)
    m = [t[e] + number(out(ev[e][0], ev[e][2])) if ev[e][1] == 'W' else t[e] - number(back(ev[e][2], ev[e][0]))
         for e in range(n)]
    s = z3.Solver()
    s.add([t[a] < t[a + 1] for a in range(n - 1) if ev[a][0] == ev[a + 1][0]])
    for x in sorted({e[2] for e in ev}):
        writes = [e for e in range(n) if ev[e][1:] == ('W', x)]
        reads = [e for e in range(n) if ev[e][1:] == ('R', x)]
        sources = [[w for w in writes if val[w] == val[r]] + ([None] if val[r] == 0 else []) for r in reads]
        options = []
        for order in permutations(writes):
            for choice in product(*sources):
                cases = read_cases(ev, dict(zip(reads, choice)), {x: order})
                if cases is None:
                    continue
                parts = [m[a] < m[b] for a, b in zip(order, order[1:])]
                parts += [z3.Or([z3.And([m[a] < m[b] if strict else m[a] <= m[b] for a, b, strict in alt])
                                 for alt in case]) for case in cases]
                options.append(z3.And(parts))
        s.add(z3.Or(options))
    return s.check() == z3.sat


# ---- set-once programs as AND and OR lower bounds

def bounds(prog, out, back):
    """For a program whose writes all write 1: strict bounds t[b] > t[a] + c, and for each
    read of 1 the alternatives (w, c) of which one must hold, t[r] >= t[w] + c.  None if a
    read contradicts an earlier write of its own thread or has nothing to read."""
    ev, val = events(prog)
    assert all(v == 1 for e, v in zip(ev, val) if e[1] == 'W')
    ands = [(a, a + 1, 0) for a in range(len(ev) - 1) if ev[a][0] == ev[a + 1][0]]
    ors = []
    for r, (i, kind, x) in enumerate(ev):
        if kind != 'R':
            continue
        own = any(ev[w] == (i, 'W', x) for w in range(r))
        others = [(w, out(ev[w][0], x) + back(x, i)) for w in range(len(ev)) if ev[w][1:] == ('W', x) and ev[w][0] != i]
        if val[r] == 1 and not own:
            if not others:
                return None
            ors.append((r, others))
        if val[r] == 0:
            if own:
                return None
            ands += [(r, w, -c) for w, c in others]     # the read misses the write
    return len(ev), ands, ors


def satisfiable(n, ands, ors):
    """Some choice of one alternative per OR bound leaves no cycle of bounds with a
    positive sum, or with sum zero and a strict bound."""
    for choice in product(*[alts for _, alts in ors]):
        edges = [(a, b, (F(c), 1)) for a, b, c in ands]
        edges += [(w, r, (F(c), 0)) for (r, _), (w, c) in zip(ors, choice)]
        far = [(F(0), 0)] * n
        for _ in range(n + 1):
            changed = False
            for a, b, (c, s) in edges:
                new = (far[a][0] + c, far[a][1] + s)
                if new > far[b]:
                    far[b], changed = new, True
            if not changed:
                return True
    return False


def by_the_bounds(prog, out, back):
    system = bounds(prog, out, back)
    return system is not None and satisfiable(*system)


def random_set_once(rng):
    threads = rng.randint(2, 3)
    prog = tuple((i, tuple((kind, bit, 1 if kind == 'W' else rng.randint(0, 1))
                           for kind, bit in (rng.choice([('W', 'x'), ('W', 'y'), ('R', 'x'), ('R', 'y')])
                                             for _ in range(rng.randint(1, 3)))))
                 for i in range(threads))
    d = complete_check.table(rng, threads + 2, rng.random() < 0.5, top=4)
    if rng.random() < 0.3:
        d = complete_check.clone(rng, d)
    place = {'x': threads, 'y': threads + 1}
    return prog, (lambda i, x: d[i][place[x]]), (lambda x, i: d[place[x]][i])


# ---- the max-atom problem: Z >= min(X, Y) + c with integers c

def atoms_satisfiable(n, atoms):
    """Brute force over the branch of every minimum, then longest paths.  Returns a
    solution in integers or None."""
    for choice in product((0, 1), repeat=len(atoms)):
        edges = [((x, y)[pick], z, c) for (z, x, y, c), pick in zip(atoms, choice)]
        far = [0] * n
        for _ in range(n + 1):
            changed = False
            for a, b, c in edges:
                if far[a] + c > far[b]:
                    far[b], changed = far[a] + c, True
            if not changed:
                assert all(far[z] >= min(far[x], far[y]) + c for z, x, y, c in atoms)
                return far
    return None


def atoms_program(n, atoms):
    """All threads at one point, bit k at distance half[k] from it.  Each variable is a
    thread that first does its arrivals and then its departures."""
    scale = 4 * (n + 1)
    arrive, depart, half = {}, {}, {}
    helper = n
    for j, (z, x, y, c) in enumerate(atoms):
        writers = sorted({x, y})
        if c >= 1:                                       # Z >= min(X, Y) + c scale - 1
            half['p', j] = F(c * scale - 1, 2)
            for w in writers:
                depart.setdefault(w, []).append(('W', ('p', j), 1))
            arrive.setdefault(z, []).append(('R', ('p', j), 1))
        else:                                            # A >= min(X, Y), then Z > A + c scale - 1
            half['q', j], half['l', j] = F(0), F(-c * scale + 1, 2)
            for w in writers:
                depart.setdefault(w, []).append(('W', ('q', j), 1))
            arrive.setdefault(helper, []).append(('R', ('q', j), 1))
            depart.setdefault(helper, []).append(('R', ('l', j), 0))
            arrive.setdefault(z, []).append(('W', ('l', j), 1))
            helper += 1
    threads = sorted(set(arrive) | set(depart))
    prog = tuple((v, tuple(arrive.get(v, []) + depart.get(v, []))) for v in threads)
    return prog, half, {v: len(arrive.get(v, [])) for v in threads}


def atoms_schedule(n, atoms, solution, prog, arrivals):
    """Times for the program from a solution of the atoms; None if two landings coincide."""
    scale, room = 4 * (n + 1), F(1, 4)
    value = {v: F(scale * solution[v]) for v in range(n)}
    helper = n
    for z, x, y, c in atoms:
        if c < 1:
            value[helper] = min(value[x], value[y]) + 2 * room
            helper += 1
    rows = []
    for v, ops in prog:
        before, after = arrivals[v], len(ops) - arrivals[v]
        nudge = F(v + 5, v + 6)
        for k, (kind, bit, bitvalue) in enumerate(ops):
            if k < before:
                time = value[v] - room * nudge * F(before - k, before + 1)
            else:
                time = value[v] + room * nudge * F(k - before + 1, after + 1)
            rows.append((v, time, kind, bit, bitvalue))
    return rows


def replay_star(rows, half):
    ev = [(i, kind, bit) for i, _, kind, bit, _ in rows]
    seen = [t + half[bit] if kind == 'W' else t - half[bit] for _, t, kind, bit, _ in rows]
    result = simulate(ev, [r[1] for r in rows], seen)
    if result is None:
        return None
    return all((0 if w is None else rows[w][4]) == rows[r][4] for r, w in result[0].items())


def games(rng):
    same = total = 0
    for _ in range(400):
        prog, out, back = random_set_once(rng)
        answer = by_the_bounds(prog, out, back)
        assert answer == by_the_model(prog, out, back), prog
        total += 1
        same += answer
    print(f'set-once programs: on {total} random programs and tables the AND and OR bounds agree with the model '
          f'({same} outcomes possible)')

    yes = no = replayed = modelled = 0
    while yes < 60 or no < 60:
        n = rng.randint(2, 4)
        atoms = [(rng.randrange(n), rng.randrange(n), rng.randrange(n), rng.randint(-2, 2))
                 for _ in range(rng.randint(2, 5))]
        solution = atoms_satisfiable(n, atoms)
        if (yes >= 60 and solution) or (no >= 60 and not solution):
            continue
        prog, half, arrivals = atoms_program(n, atoms)
        out = lambda i, x: half[x]
        back = lambda x, i: half[x]
        assert by_the_bounds(prog, out, back) == (solution is not None), atoms
        if (yes + no) % 4 == 0:
            assert by_the_model(prog, out, back) == (solution is not None), atoms
            modelled += 1
        if solution:
            ok = replay_star(atoms_schedule(n, atoms, solution, prog, arrivals), half)
            assert ok is not False
            replayed += ok is True
            yes += 1
        else:
            no += 1
    print(f'max-atom systems: {yes} satisfiable and {no} unsatisfiable random systems give programs whose outcome is '
          f'possible exactly in the first case; {replayed} schedules replayed from solutions, '
          f'{modelled} programs also decided by the model')


# ---- timing tolerance as a cycle ratio

def constraint_graphs(ev, rf, mo, out, back):
    """One list of bounds (a, b, c, strict, step) per choice of forwarding: t[b] - t[a] is at
    least c, plus the gap h if the bound is a program-order step."""
    shift = [out(i, x) if kind == 'W' else -back(x, i) for i, kind, x in ev]
    base = [(a, a + 1, F(0), False, True) for a in range(len(ev) - 1) if ev[a][0] == ev[a + 1][0]]
    base += [(a, b, shift[a] - shift[b], True, False) for order in mo.values() for a, b in zip(order, order[1:])]
    for choice in product(*read_cases(ev, rf, mo)):
        yield base + [(a, b, shift[a] - shift[b], strict, False) for part in choice for a, b, strict in part]


def least_ratio(n, edges):
    """Least slack per program-order step over the simple cycles; None if some cycle
    without such a step already fails."""
    best = [None]
    out = {}
    for a, b, c, strict, step in edges:
        out.setdefault(a, []).append((b, c, strict, step))

    def walk(start, node, seen, total, strict, steps):
        for b, c, s, step in out.get(node, []):
            if b == start:
                tot, st, k = total + c, strict or s, steps + step
                if k == 0:
                    if tot > 0 or (tot == 0 and st):
                        best[0] = F(-1)
                elif best[0] is None or -tot / k < best[0]:
                    best[0] = -tot / k
            elif b > start and b not in seen:
                walk(start, b, seen | {b}, total + c, strict or s, steps + step)
    for v in range(n):
        walk(v, v, {v}, F(0), False, 0)
    return best[0]


def with_gap(ev, rf, mo, out, back, h):
    """Exact test: is there a schedule with at least h between consecutive operations?"""
    for edges in constraint_graphs(ev, rf, mo, out, back):
        t = z3.RealVector('t', len(ev))
        s = z3.Solver()
        for a, b, c, strict, step in edges:
            low = t[a] + number(c + (h if step else 0))
            s.add(t[b] > low if strict else t[b] >= low)
        if s.check() == z3.sat:
            return True
    return False


def tolerance(name, ev, rf, mo, out, back, expected):
    ratios = [least_ratio(len(ev), edges) for edges in constraint_graphs(ev, rf, mo, out, back)]
    best = max(r for r in ratios if r is not None)
    assert best == expected, (name, best)
    assert with_gap(ev, rf, mo, out, back, best * F(999, 1000))
    assert not with_gap(ev, rf, mo, out, back, best * F(1001, 1000))
    return best


def from_walk(blocks, d):
    rows, home = complete_check.experiment(blocks, d)
    rows.sort(key=lambda r: (r[0], r[1]))
    ev = [(i, kind, bit) for i, _, kind, bit, _ in rows]
    seen = [t + d[i][home[bit]] if kind == 'W' else t - d[home[bit]][i] for i, t, kind, bit, _ in rows]
    rf, mo = simulate(ev, [r[1] for r in rows], seen)
    return ev, rf, mo, (lambda i, x: d[i][home[x]]), (lambda x, i: d[home[x]][i])


def tolerances():
    tri = [[F(0), F(3), F(5)], [F(3), F(0), F(4)], [F(5), F(4), F(0)]]
    got = tolerance('compare', *from_walk([complete_check.comparison(0, 1, 0, 2, 1, 1)], tri), F(1))
    print(f'ten-operation comparison with d01 = 3, d02 = 5: largest gap {got} = (d02 - d01) / 2')

    turn = [(0, 1, 'M'), (1, 2, 'M'), (2, 0, 'M'), (0, 1, 'L'), (1, 2, 'L'), (2, 0, 'L')]
    ring = [[F(0), F(1), F(2)], [F(2), F(0), F(1)], [F(1), F(2), F(0)]]
    got = tolerance('turn', *from_walk([complete_check.even(turn)], ring), F(1, 2))
    print(f'fifteen-operation loop program with loops 3 and 6: largest gap {got} = (6 - 3) / 6')

    rng, compared, turned = random.Random(5), 0, 0
    while compared < 12 or turned < 12:
        symmetric = compared < 12
        d = complete_check.table(rng, 3, symmetric)
        if symmetric and d[0][2] > d[0][1]:
            tolerance('compare', *from_walk([complete_check.comparison(0, 1, 0, 2, 1, 1)], d), F(d[0][2] - d[0][1], 2))
            compared += 1
        if not symmetric and complete_check.gain(turn, d) > 0:
            tolerance('turn', *from_walk([complete_check.even(turn)], d), F(complete_check.gain(turn, d), 6))
            turned += 1
    print(f'the same two formulas hold on {compared} and {turned} random tables')

    # the loop test of MOTION.md: A reads y, writes y, reads x, writes x; B writes x, writes y, reads x, reads y
    ev = [('A', 'R', 'y'), ('A', 'W', 'y'), ('A', 'R', 'x'), ('A', 'W', 'x'),
          ('B', 'W', 'x'), ('B', 'W', 'y'), ('B', 'R', 'x'), ('B', 'R', 'y')]
    rf, mo = {0: 5, 2: None, 6: 3, 7: 5}, {'x': (4, 3), 'y': (5, 1)}
    leg = {('A', 'x'): F(1), ('x', 'B'): F(1), ('B', 'y'): F(1), ('y', 'A'): F(1),
           ('A', 'y'): F(4), ('y', 'B'): F(4), ('B', 'x'): F(5, 2), ('x', 'A'): F(5, 2)}
    alpha, beta = leg['A', 'x'] + leg['x', 'B'], leg['B', 'y'] + leg['y', 'A']
    gamma, delta = leg['A', 'y'] + leg['y', 'B'], leg['B', 'x'] + leg['x', 'A']
    expected = min(delta - beta, gamma - alpha) / 3
    got = tolerance('loop', ev, rf, mo, lambda i, x: leg[i, x], lambda x, i: leg[x, i], expected)
    print(f'eight-operation loop test: largest gap {got}, the value min(delta - beta, gamma - alpha) / 3 of MOTION.md')

    block = complete_check.comparison(0, 1, 0, 2, 1, 5)                     # 5 d02 > d01
    far = [[F(0), F(1), F(5)], [F(1), F(0), F(5)], [F(5), F(5), F(0)]]
    ev, rf, mo, out, back = from_walk([block], far)
    ratios = [least_ratio(len(ev), edges) for edges in constraint_graphs(ev, rf, mo, out, back)]
    best, whole = max(ratios), F(2 * 5 * 5 - 2 * 1, 2 * 6)
    assert best < whole and with_gap(ev, rf, mo, out, back, best * F(999, 1000))
    assert not with_gap(ev, rf, mo, out, back, best * F(1001, 1000))
    print(f'comparison 5 d02 > d01 with d01 = 1, d02 = 5: largest gap {best}, less than the {whole} that the '
          'main cycle alone would allow')


# ---- inertial observers flying apart from one event

def velocity(rng, top=0.9):
    while True:
        v = [rng.uniform(-top, top) for _ in range(3)]
        if sum(x * x for x in v) < top * top:
            g = 1 / math.sqrt(1 - sum(x * x for x in v))
            return [g] + [g * x for x in v]


def interval(p, q):
    return -(p[0] - q[0]) ** 2 + sum((a - b) ** 2 for a, b in zip(p[1:], q[1:]))


def rapidity(u, w):
    return math.acosh(max(1.0, u[0] * w[0] - sum(a * b for a, b in zip(u[1:], w[1:]))))


def arrival(u, w, tau):
    """Proper time at which the observer with velocity w receives light sent at tau by u."""
    late = lambda s: (s * w[0] - tau * u[0]) - math.sqrt(sum((s * a - tau * b) ** 2 for a, b in zip(w[1:], u[1:])))
    low, high = tau, tau
    while late(high) < 0:
        high *= 2
    for _ in range(200):
        mid = (low + high) / 2
        low, high = (mid, high) if late(mid) < 0 else (low, mid)
    return high


def flying_apart(rng):
    worst = 0.0
    for _ in range(500):
        u, w, x = velocity(rng), velocity(rng), velocity(rng)
        tau = rng.uniform(0.1, 10)
        worst = max(worst, abs(math.log(arrival(u, w, tau) / tau) - rapidity(u, w)))
        assert rapidity(u, x) <= rapidity(u, w) + rapidity(w, x) + 1e-9
    assert worst < 1e-9
    print(f'500 pairs of inertial observers through one event: log of the ratio of proper times of arrival and '
          f'emission equals the rapidity between them (largest error {worst:.1e})')

    scale = 0.0008                                       # rapidity per unit of the schedule
    centre = [1.0, 0.0, 0.0, 0.0]
    corner = []
    for (x, y), radius in zip(optical_check.CORNERS, optical_check.RADII):
        a, chi = math.atan2(y, x), scale * radius
        corner.append([math.cosh(chi), math.sinh(chi) * math.cos(a), math.sinh(chi) * math.sin(a), 0.0])
    sides = [rapidity(corner[i], corner[(i + 1) % 3]) / scale for i in range(3)]
    excess = [s - want for s, want in zip(sides, optical_check.SIDES)]
    assert optical_check.negative_program(excess) == (171, 57)
    exact = tuple(F(e).limit_denominator(10 ** 12) for e in excess)
    rows, lengths = experiment(optical_check.RADII, optical_check.RATIOS, exact)
    legs, worst = 0, 0.0
    for i, t, op in rows:
        kind, x = op[0], op[1:-1]
        line = centre if x == 'O' else corner['ABC'.index(x[0])]
        if x == 'O':
            d = optical_check.RADII[i]
        else:
            a, b = map('ABC'.index, x)
            d = 0 if i == a else lengths[a if b == (a + 1) % 3 else b]
        if d == 0:
            continue
        here = [math.exp(scale * float(t)) * c for c in corner[i]]
        there = [math.exp(scale * float(t + d if kind == 'W' else t - d)) * c for c in line]
        size = abs(here[0] - there[0]) ** 2
        worst = max(worst, abs(interval(here, there)) / size)
        legs += 1
    assert worst < 1e-6 and legs > 100
    print(f'the 171-operation curvature program, placed on three inertial observers and one inertial bit flying '
          f'apart: all 57 reads return 1, and its {legs} signal legs are light rays in flat spacetime '
          f'(largest relative interval {worst:.1e})')


def accelerated(rng):
    worst = 0.0
    for _ in range(200):
        a, t0, x0 = rng.uniform(0.2, 3), rng.uniform(-2, 2), rng.uniform(-2, 2)
        u0, v0 = t0 - x0, t0 + x0
        for _ in range(5):
            s = rng.uniform(-2, 2) / a
            t, x = t0 + math.sinh(a * s) / a, x0 + math.cosh(a * s) / a
            worst = max(worst, abs((t + x) - (v0 - 1 / (a * a * (t - x - u0)))) / (1 + abs(t + x)))
    assert worst < 1e-9
    print(f'constant acceleration on a line: t + x is a fractional linear function of t - x '
          f'(1000 points, largest error {worst:.1e})')


# ---- inertial parts on a line, exactly.  A line is (velocity, time at which it passes x = 0).

def position(line, t):
    return line[0] * (t - line[1])


def crossings(line, t, x):
    """Times at which the line meets the two light rays through the event (t, x)."""
    v, p = line
    return (t - x - v * p) / (1 - v), (t + x + v * p) / (1 + v)


def arrival_on(source, target, t):
    """When a signal sent from the source at its time t reaches the target."""
    return max(crossings(target, t, position(source, t)))


def seen_from(reader, target, t):
    """When the signal that the reader receives at its time t left the target."""
    return min(crossings(target, t, position(reader, t)))


def round_trips(lines, first, second, start, gap):
    """Thread 0 sends a message round the first part and one round the second, then closes
    the walk with links round the first and round the second.  Returns the rows, the home of
    each bit, the final reads still owed, and the time of the last step, which the program
    places before the first."""
    walk = [(0, first, 'M'), (first, 0, 'M'), (0, second, 'M'), (second, 0, 'M'),
            (0, first, 'L'), (first, 0, 'L'), (0, second, 'L'), (second, 0, 'L')]
    rows, home, late, t = [], {}, [], start
    for bit, (a, b, kind) in enumerate(walk):
        home[bit] = a
        if kind == 'M':                                 # a writes 1, b reads 1
            arrive = arrival_on(lines[a], lines[b], t) + gap
            rows += [(a, t, 'W', bit, 1), (b, arrive, 'R', bit, 1)]
        else:                                           # a writes 0, b writes 1, a reads 1 at the end
            arrive = seen_from(lines[a], lines[b], t) + gap
            rows += [(a, t, 'W', bit, 0), (b, arrive, 'W', bit, 1)]
            late.append((a, bit))
        t = arrive + gap
    return rows, home, late, arrive


def replay_moving(rows, home, lines):
    ev = [(i, kind, bit) for i, _, kind, bit, _ in rows]
    seen = [arrival_on(lines[i], lines[home[bit]], t) if kind == 'W' else seen_from(lines[i], lines[home[bit]], t)
            for i, t, kind, bit, _ in rows]
    rf, _ = simulate(ev, [r[1] for r in rows], seen)
    return all((0 if w is None else rows[w][4]) == rows[r][4] for r, w in rf.items())


def eight_operations():
    """Two rounds of message passing with the bits exchanged; both threads at rest at 0, each
    bit on a body in free motion.  Replayed after both passes, and refused where the round
    trips do not change their order."""
    def attempt(late_bit, early_bit, s, t):             # bodies carrying x and y, starts of the two rounds
        lines, gap = {0: (F(0), F(0)), 1: late_bit, 2: early_bit}, F(1, 10 ** 6)
        trip = lambda k, r: arrival_on(lines[k], lines[0], arrival_on(lines[0], lines[k], r))
        r1, r3 = trip(2, s + gap), trip(1, t + gap)
        if not r1 + gap < t:                            # the second round starts after the first has ended
            return False
        rows = [(0, s, 'W', 0, 1), (0, s + gap, 'W', 1, 1), (3, r1, 'R', 1, 1), (3, r1 + gap, 'R', 0, 0),
                (0, t, 'W', 1, 2), (0, t + gap, 'W', 0, 2), (3, r3, 'R', 0, 2), (3, r3 + gap, 'R', 1, 1)]
        return replay_moving(rows, {0: 1, 1: 2}, {**lines, 3: lines[0]})
    slow_first, fast_later = (F(1, 5), F(-10)), (F(3, 5), F(0))
    assert attempt(slow_first, fast_later, F(1), F(100))
    tried = 0
    for one, two in (((F(3, 5), F(-1)), (F(3, 5), F(0))), ((F(1, 5), F(0)), (F(3, 5), F(0)))):
        for s, k in product(range(1, 11), range(1, 21)):
            assert not attempt(one, two, F(s), F(50 * s * k)) and not attempt(two, one, F(s), F(50 * s * k))
            tried += 2
    print(f'eight operations on three inertial parts: replayed after both passes when the later body is faster; '
          f'refused from {tried} pairs of start times for equal speeds and for passes at one event')


def moving(rng, show):
    lines = {0: (F(0), F(0)), 1: (F(3, 5), F(0)), 2: (F(-3, 5), F(-1))}      # 0 met 2 at time -1 and 1 at time 0
    trip = lambda k, t: arrival_on(lines[k], lines[0], arrival_on(lines[0], lines[k], t))
    undo = lambda k, t: seen_from(lines[k], lines[0], seen_from(lines[0], lines[k], t))
    for k, met in ((1, F(0)), (2, F(-1))):
        for t in (F(-7, 2), F(-1, 3), F(2, 5), F(9)):
            factor = 4 if t > met else F(1, 4)
            assert trip(k, t) == met + factor * (t - met) and undo(k, trip(k, t)) == t
    turn = lambda t: undo(2, undo(1, trip(2, trip(1, t))))
    assert all(turn(F(t, 7)) == F(t, 7) - F(9, 16) for t in range(1, 200))
    assert turn(F(-2)) > -2                             # between the passes the sign is the other one

    rows, home, late, last = round_trips(lines, 1, 2, F(1), F(1, 1000))
    assert last < 1
    clock = max(max(r[1] for r in rows), max(arrival_on(lines[i], lines[home[bit]], t)
                                             for i, t, kind, bit, _ in rows if kind == 'W')) + 1
    for a, bit in late:
        rows.append((a, clock, 'R', bit, 1))
        clock += 1
    assert len({(r[0], r[1]) for r in rows}) == len(rows)
    assert replay_moving(rows, home, lines)
    prog = complete_check.program(rows)
    assert complete_check.size(prog) == 20
    if show:
        complete_check.show('the program of two round trips, 20 operations', prog)

    refuted = 0
    for symmetric in (True, False):
        for k in range(30):
            d = complete_check.table(rng, 3, symmetric)
            if k % 5 == 0:
                d = complete_check.clone(rng, d)
            assert not complete_check.possible(prog, d, symmetric)
            refuted += 1

    # after both passes the same walk with the two parts exchanged never closes
    for t in range(1, 800):
        for gap in (F(0), F(1, 1000)):
            assert round_trips(lines, 2, 1, F(t, 16), gap)[3] >= F(t, 16) + F(9, 16)
    # parts that all met at one event, and parts at rest: the walk returns to its start
    for other in ({0: (F(0), F(0)), 1: (F(3, 5), F(0)), 2: (F(-3, 5), F(0))},):
        assert all(round_trips(other, 1, 2, F(t, 16), F(0))[3] == F(t, 16) for t in range(-80, 80) if t)
    # the mirror case, where thread 0 met part 1 first
    mirror = {0: (F(0), F(0)), 1: (F(3, 5), F(-1)), 2: (F(-3, 5), F(0))}
    assert round_trips(mirror, 2, 1, F(1), F(1, 1000))[3] < 1 <= round_trips(mirror, 1, 2, F(1), F(0))[3]
    print(f'three inertial parts on a line, thread 0 passed by part 2 and later by part 1: after both passes the '
          f'round trips are t -> 4t and t -> 4t + 3, and going round both and back returns 9/16 early; '
          f'the 20-operation program replays with every read returning 1, is impossible on {refuted} random '
          f'tables of delays for parts at rest, and after the passes its walk with the parts exchanged never closes')


if __name__ == '__main__':
    import sys
    rng = random.Random(11)
    games(rng)
    tolerances()
    flying_apart(rng)
    accelerated(rng)
    moving(rng, '--show' in sys.argv)
    eight_operations()
    print('all checks passed')
