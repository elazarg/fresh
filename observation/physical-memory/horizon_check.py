"""What register programs see when a signal may never arrive.  (HORIZONS.md)

A world here is a finite set of world lines in flat spacetime with one space dimension,
each watched only while its clock is between two readings.  In the null coordinates
u = t - x and v = t + x a line is the graph v = f(u) of an increasing piecewise linear
function and its clock reads u.  A signal from an event arrives on a line at the first
watched point that it can reach, and never if there is none.  Every question is exact
linear arithmetic.

Checked here:

  * every world used obeys the assumptions of the note: no signal arrives before a line
    begins, and no event sees a whole line;
  * the program of a pattern, with one helper thread for every pair that does not reach,
    is possible in a world exactly when the pattern occurs there, and the schedule built
    from an occurrence replays;
  * an execution that a world produces is produced strictly, its pattern occurs there,
    and it is produced in every other world where that pattern occurs, up to the order
    of the writes that never landed;
  * two lines: the numbers of legs of a bounced signal, the two families of patterns that
    separate consecutive numbers, and equal answers for worlds with equal numbers;
  * parts at rest watched for a finite time: a pattern occurs exactly when every cycle
    of its bounds is negative and every path of bounds is shorter than the time;
  * the conformal lifetime of a universe with the usual parameters;
  * the least time that the schedules of POSITIVE.md need.

Run:  .venv/bin/python -B observation/physical-memory/horizon_check.py [--show]
"""
import math
import random
import sys
from fractions import Fraction as F
from itertools import permutations, product

import z3

import positive_check
from ladder_check import Rel, executions, programs, read_cases, simulate
from pattern_check import Line, chooser, execution_terms, flatten, fraction, number, size, straight

FAR = F(10 ** 9)


class Part:
    """A world line watched while its clock is above `lo` and below `hi`.  None: no bound."""

    def __init__(self, line, lo=None, hi=None):
        self.line = line
        self.lo = None if lo is None else F(lo)
        self.hi = None if hi is None else F(hi)

    def value(self, x, inverse=False):
        return self.line.value(x, inverse)

    def holds(self, u):
        return (self.lo is None or u > self.lo) and (self.hi is None or u < self.hi)

    def within(self, u):
        terms = [] if self.lo is None else [u > number(self.lo)]
        terms += [] if self.hi is None else [u < number(self.hi)]
        return z3.And(terms) if terms else z3.BoolVal(True)


def pick(world, which, f):
    """f(part) for the part chosen by `which`, an index or a z3 integer."""
    if isinstance(which, int):
        return f(world[which])
    expr = f(world[-1])
    for k in range(len(world) - 2, -1, -1):
        expr = z3.If(which == k, f(world[k]), expr)
    return expr


def effective(world, part, bit, kind, u, spare):
    """Clock reading on the bit's line: where a write issued at u lands, or what a read at u
    sees.  `spare` stands for a write that never lands or a read that sees nothing."""
    v = pick(world, part, lambda p: p.value(u))

    def at(b):
        w = b.value(v, inverse=True)
        if kind == 'W':
            w = z3.If(u >= w, u, w)
            return w if b.hi is None else z3.If(w < number(b.hi), w, spare)
        w = z3.If(u <= w, u, w)
        return w if b.lo is None else z3.If(w > number(b.lo), w, spare)
    return pick(world, bit, at)


def landing(world, i, x, u):
    """Numbers.  None if the write never lands."""
    w = max(u, world[x].value(world[i].value(u), inverse=True))
    return w if world[x].hi is None or w < world[x].hi else None


def view(world, i, x, u):
    """Numbers.  None if nothing of the bit's line is in view."""
    w = min(u, world[x].value(world[i].value(u), inverse=True))
    return w if world[x].lo is None or w > world[x].lo else None


def lawful(world):
    """No signal arrives before a line begins, and no event sees a whole line."""
    for p, q in permutations(range(len(world)), 2):
        u = z3.Real('u')
        if world[q].lo is not None:
            solver = z3.Solver()
            w = world[q].value(world[p].value(u), inverse=True)
            solver.add(world[p].within(u), z3.If(u >= w, u, w) <= number(world[q].lo))
            if solver.check() != z3.unsat:
                return False
        if world[p].hi is not None:
            solver = z3.Solver()
            w = world[p].value(world[q].value(u), inverse=True)
            solver.add(world[q].within(u), z3.If(u <= w, u, w) >= number(world[p].hi))
            if solver.check() != z3.unsat:
                return False
    return True


# ---- executions and outcomes

def placed(ev, world, solver, lines=None):
    names = sorted({e[0] for e in ev} | {e[2] for e in ev}, key=str)
    line = {p: (lines[p] if lines else chooser(solver, f'line_{n}', world)) for n, p in enumerate(names)}
    top = max([p.hi for p in world if p.hi is not None] + [F(0)])
    bottom = min([p.lo for p in world if p.lo is not None] + [F(0)])
    t = z3.RealVector('t', len(ev))
    m = []
    for e, (i, kind, x) in enumerate(ev):
        spare = z3.Real(f'spare_{e}')
        solver.add(pick(world, line[i], lambda p: p.within(t[e])))
        solver.add(spare > number(top) if kind == 'W' else spare < number(bottom))
        m.append(effective(world, line[i], line[x], kind, t[e], spare))
    return line, t, m


def produced(ev, rf, mo, world, strict=False, want_model=False):
    solver = z3.Solver()
    line, t, m = placed(ev, world, solver)
    terms = execution_terms(ev, rf, mo, t, m, strict)
    if terms is None:
        return None if want_model else False
    solver.add(terms)
    if solver.check() != z3.sat:
        return None if want_model else False
    if not want_model:
        return True
    model = solver.model()
    return ({p: model.eval(v, model_completion=True).as_long() for p, v in line.items()},
            [fraction(model, x) for x in t])


def produced_like(ev, rf, mo, world, lost):
    """Produced, with the writes in `lost` landing after the others in any order.  These
    are writes that never landed in another world, where they had no order."""
    bits = [x for x in mo if sum(w in lost for w in mo[x]) > 1]
    tails = [[tuple(w for w in mo[x] if w not in lost) + tail
              for tail in permutations([w for w in mo[x] if w in lost])] for x in bits]
    return any(produced(ev, rf, {**mo, **dict(zip(bits, choice))}, world) for choice in product(*tails))


def allowed(ev, rf, world):
    """Can every read return the write that rf names, with the landings in some order?"""
    solver = z3.Solver()
    line, t, m = placed(ev, world, solver)
    solver.add([t[a] < t[a + 1] for a in range(len(ev) - 1) if ev[a][0] == ev[a + 1][0]])
    for x in sorted({e[2] for e in ev}, key=str):
        writes = [e for e in range(len(ev)) if ev[e][1:] == ('W', x)]
        options = []
        for order in permutations(writes):
            cases = read_cases(ev, {r: w for r, w in rf.items() if ev[r][2] == x}, {x: order})
            if cases is None:
                continue
            parts = [m[a] < m[b] for a, b in zip(order, order[1:])]
            parts += [z3.Or([z3.And([m[a] < m[b] if s else m[a] <= m[b] for a, b, s in alt])
                             for alt in case]) for case in cases]
            options.append(z3.And(parts))
        solver.add(z3.Or(options))
    return solver.check() == z3.sat


def possible(prog, world):
    """Can every read return its value, for some lines of the world and some times?"""
    ev, val = flatten(prog)
    solver = z3.Solver()
    line, t, m = placed(ev, world, solver)
    solver.add([t[a] < t[a + 1] for a in range(len(ev) - 1) if ev[a][0] == ev[a + 1][0]])
    for x in sorted({e[2] for e in ev}, key=str):
        writes = [e for e in range(len(ev)) if ev[e][1:] == ('W', x)]
        reads = [e for e in range(len(ev)) if ev[e][1:] == ('R', x)]
        sources = [[w for w in writes if val[w] == val[r]] + ([None] if val[r] == 0 else []) for r in reads]
        options = []
        for order in permutations(writes):
            for choice in product(*sources):
                cases = read_cases(ev, dict(zip(reads, choice)), {x: order})
                if cases is None:
                    continue
                parts = [m[a] < m[b] for a, b in zip(order, order[1:])]
                parts += [z3.Or([z3.And([m[a] < m[b] if s else m[a] <= m[b] for a, b, s in alt])
                                 for alt in case]) for case in cases]
                options.append(z3.And(parts))
        solver.add(z3.Or(options))
    return solver.check() == z3.sat


# ---- patterns.  ('S', e, f): the signal of e arrives before f.  ('N', e, f): it has not
# arrived by f, and perhaps never will.

def occurs(chains, relations, world, lines=None, want_model=False):
    solver = z3.Solver()
    line = list(lines) if lines else [chooser(solver, f'chain_{k}', world) for k in range(len(chains))]
    u, home = {}, {}
    for k, chain in enumerate(chains):
        for e in chain:
            u[e], home[e] = z3.Real(f'u_{len(u)}'), line[k]
            solver.add(pick(world, line[k], lambda p, x=u[e]: p.within(x)))
        solver.add([u[a] < u[b] for a, b in zip(chain, chain[1:])])
    v = {e: pick(world, home[e], lambda p, x=u[e]: p.value(x)) for e in u}
    for kind, e, f in relations:
        solver.add(z3.And(u[e] < u[f], v[e] < v[f]) if kind == 'S' else z3.Or(u[e] > u[f], v[e] > v[f]))
    if solver.check() != z3.sat:
        return None if want_model else False
    if not want_model:
        return True
    model = solver.model()
    return ([x if isinstance(x, int) else model.eval(x, model_completion=True).as_long() for x in line],
            {e: fraction(model, x) for e, x in u.items()})


def clusters(chains, relations):
    """The operations before and after every event, and the helper threads.  A message
    uses a bit ('m', e, f).  A signal that has not arrived uses a bit ('n', e, f): a helper
    writes 1, e reads 1 and f reads 0."""
    before = {e: [] for chain in chains for e in chain}
    after = {e: [] for e in before}
    helpers = []
    for kind, e, f in relations:
        if kind == 'S':
            after[e].append(('W', ('m', e, f), 1))
            before[f].append(('R', ('m', e, f), 1))
        else:
            helpers.append((('h', e, f), (('W', ('n', e, f), 1),)))
            before[e].append(('R', ('n', e, f), 1))
            after[f].append(('R', ('n', e, f), 0))
    return before, after, helpers


def program_of(chains, relations):
    before, after, helpers = clusters(chains, relations)
    threads = [(k, tuple(op for e in chain for op in before[e] + after[e])) for k, chain in enumerate(chains)]
    return tuple(threads + helpers)


def show(title, prog):
    print(title)
    names, k = {}, 0
    for i, ops in prog:
        text = []
        for kind, bit, v in ops:
            name = names.setdefault(bit, 'abcdefghijklmnopqrstuvwxyz'[len(names) % 26])
            text.append(f'{name} := {v}' if kind == 'W' else f'{name} -> {v}')
        label = f'thread {i}' if isinstance(i, int) else f'helper {(k := k + 1)}'
        print(f'  {label}:  ' + ';  '.join(text))


def run(world, rows, home):
    """Rows (thread, time, kind, bit, value) and a line for every thread and bit: what does
    each read return?  None if two landings on a bit coincide or a time is not watched."""
    if not all(world[home[k]].holds(t) for k, t, _, _, _ in rows):
        return None
    ev = [(k, kind, bit) for k, _, kind, bit, _ in rows]
    m = []
    for n, (k, t, kind, bit, _) in enumerate(rows):
        x = landing(world, home[k], home[bit], t) if kind == 'W' else view(world, home[k], home[bit], t)
        m.append(x if x is not None else (FAR + n if kind == 'W' else -FAR - n))
    result = simulate(ev, [r[1] for r in rows], m)
    return result and {r: (0 if w is None else rows[w][4]) for r, w in result[0].items()}


def replay(chains, relations, world, lines, when):
    """Build the schedule of the pattern's program from an occurrence and run the model on it."""
    before, after, helpers = clusters(chains, relations)
    home = {k: lines[k] for k in range(len(chains))}
    place = {e: lines[k] for k, chain in enumerate(chains) for e in chain}
    gap = min([F(1)] + [when[b] - when[a] for chain in chains for a, b in zip(chain, chain[1:])])
    for attempt in range(1, 14):
        room, rows = gap / 4 ** attempt, []
        for k, chain in enumerate(chains):
            for e in chain:
                a, b = before[e], after[e]
                rows += [(k, when[e] - room * F(len(a) - j, 2 * len(a) + 2), *op) for j, op in enumerate(a)]
                rows += [(k, when[e] + room * F(j + 1, 2 * len(b) + 2), *op) for j, op in enumerate(b)]
        for name, ops in helpers:
            home[name] = place[name[1]]
            rows.append((name, when[name[1]] - room * F(3, 4), *ops[0]))
        for row in rows:
            home[row[3]] = place[row[3][1]]
        result = run(world, rows, home)
        if result and all(result[r] == rows[r][4] for r in result):
            return True
    return False


def moment(rng, part, spread):
    """A watched clock reading.  On a side without bound, within `spread` of the other end or of 0."""
    lo = part.lo if part.lo is not None else (part.hi - 2 * spread if part.hi is not None else F(-spread))
    hi = part.hi if part.hi is not None else lo + 2 * spread
    return lo + (hi - lo) * F(rng.randint(1, 47), 48)


def copied_pattern(rng, world, count=3, spread=3):
    """A pattern read off random events of a world, so that it occurs there."""
    chains, when, place, label = [], {}, {}, 0
    for _ in range(count):
        line = rng.randrange(len(world))
        times = sorted({moment(rng, world[line], spread) for _ in range(rng.randint(1, 3))})
        chains.append(list(range(label, label + len(times))))
        for e, t in zip(chains[-1], times):
            when[e], place[e] = t, line
        label += len(times)
    where = {e: k for k, chain in enumerate(chains) for e in chain}
    pairs = [(e, f) for e in when for f in when if where[e] != where[f]]
    relations = []
    for e, f in rng.sample(pairs, min(len(pairs), rng.randint(4, 8))):
        ve, vf = world[place[e]].value(when[e]), world[place[f]].value(when[f])
        if when[e] < when[f] and ve < vf:
            relations.append(('S', e, f))
        elif when[e] > when[f] or ve > vf:
            relations.append(('N', e, f))
    return chains, relations


def random_pattern(rng):
    chains, label = [], 0
    for _ in range(rng.randint(2, 3)):
        chains.append(list(range(label, label + rng.randint(1, 2))))
        label += len(chains[-1])
    where = {e: k for k, chain in enumerate(chains) for e in chain}
    pairs = [(e, f) for e in where for f in where if where[e] != where[f]]
    return chains, [(rng.choice('SN'), *pair) for pair in rng.sample(pairs, min(len(pairs), rng.randint(2, 4)))]


def tangle(rng):
    """Three chains whose first events do not reach one another, with messages passed on
    from each event to the next event of another chain."""
    length = rng.randint(2, 4)
    chains = [[(c, k) for k in range(length)] for c in 'abc']
    relations = [('N', (c, 0), (d, 0)) for c in 'abc' for d in 'abc' if c != d and rng.random() < 0.8]
    for k in range(length - 1):
        for c in 'abc':
            if rng.random() < 0.6:
                relations.append(('S', (c, k), (rng.choice([d for d in 'abc' if d != c]), k + 1)))
    return chains, relations


# ---- two lines

def rest_pair(a, b, start=(0, 0)):
    """Two points at rest one delay apart.  The first is watched for a time `a` from
    start[0], the second for a time `b` from start[1].  None: for ever, in both directions."""
    first = Part(straight(1, 0)) if a is None else Part(straight(1, 0), start[0], start[0] + a)
    second = Part(straight(1, 2)) if b is None else Part(straight(1, 2), start[1] - 1, start[1] + b - 1)
    return [first, second]


def pairs():
    """Worlds of two lines, with the greatest numbers of legs of a signal bounced between
    them that starts on the first line and on the second.  9 stands for no limit."""
    half, bent = F(1, 2), Line([(-1, 0), (F(-1, 2), F(3, 4)), (0, 1)], F(3, 2), F(1, 2))
    return {
        'opposite accelerations': ([Part(straight(1, 1), -1, 0), Part(straight(1, -1), 0, 1)], (0, 0)),
        'watched 1 and 1': (rest_pair(1, 1), (0, 0)),
        'watched 1 and 2': (rest_pair(1, 2), (1, 0)),
        'watched 2 and 2': (rest_pair(2, 2), (1, 1)),
        'watched 3 and 2': (rest_pair(3, 2), (2, 1)),
        'inertial and accelerated': ([Part(straight(1, 0), -1, 1), Part(straight(1, 1), -1, 0)], (2, 1)),
        'inertial and unevenly accelerated': ([Part(straight(1, 0), -1, 1), Part(bent, -1, 0)], (2, 1)),
        'watched 3 and 3': (rest_pair(3, 3), (2, 2)),
        'watched 2.95 and 2.05, staggered': (rest_pair(F(295, 100), F(205, 100), (0, F(9, 10))), (2, 2)),
        'watched 3 and 4': (rest_pair(3, 4), (3, 2)),
        'watched 4 and 4': (rest_pair(4, 4), (3, 3)),
        'from a beginning': ([Part(straight(1, 0), 0), Part(straight(1, 2), -1)], (9, 9)),
        'hovering and falling in': ([Part(straight(1, 1), -1, 0), Part(straight(half, half), -1, half)], (9, 9)),
        'at rest': (rest_pair(None, None), (9, 9)),
    }


def bounce(n, both, apart=True):
    """A signal bounced n times between two chains, starting on chain 0.  With `both`, a
    second one starting on chain 1.  With `apart`, the two first events do not reach
    each other, so the chains are on different lines."""
    first, second = [('x', k) for k in range(n + 1)], [('y', k) for k in range(n + 1)]
    chains = [[e for e in first if both or e[1] % 2 == 0],
              [e for e in second if both or e[1] % 2 == 1 or (apart and e[1] == 0)]]
    relations = [('S', (('x', 'y')[k % 2], k), (('y', 'x')[k % 2], k + 1)) for k in range(n)]
    if both:
        relations += [('S', (('y', 'x')[k % 2], k), (('x', 'y')[k % 2], k + 1)) for k in range(n)]
    if apart:
        relations += [('N', ('x', 0), ('y', 0)), ('N', ('y', 0), ('x', 0))]
    return chains, relations


def legs(world, first, limit=9):
    """The greatest number of legs of a bounced signal that starts on line `first`."""
    count = 0
    while count < limit:
        chains, relations = bounce(count + 1, both=False, apart=False)
        if not occurs(chains, relations, world, lines=[first, 1 - first]):
            break
        count += 1
    return count


def expected_legs(a, b):
    """Common start, unit delay: legs from the first point, watched for a, the second for b."""
    even = lambda t: 2 * math.ceil(F(t) / 2) - 2          # the largest even integer below t
    odd = lambda t: 2 * math.ceil((F(t) - 1) / 2) - 1     # the largest odd integer below t
    return min(even(a), odd(b)) + 1, min(even(b), odd(a)) + 1


# ---- checks

def worlds():
    half = F(1, 2)
    return {
        'three at rest, for a while': [Part(straight(1, 0), 0, 3), Part(straight(1, 2), -1, 2), Part(straight(1, 6), -3, 1)],
        'inertial, accelerated and a third': [Part(straight(1, 0), -1, 1), Part(straight(1, 1), -1, 0),
                                              Part(straight(1, half), -1, half)],
        'hovering, falling in and a third': [Part(straight(1, 1), -1, 0), Part(straight(half, half), -1, half),
                                             Part(straight(1, F(3, 2)), -1, -half)],
        'two that never meet a third': [Part(straight(1, 1), -1, 0), Part(straight(1, -1), 0, 1),
                                        Part(straight(1, 0), -1, 1)],
        'three at rest': [Part(straight(1, 0)), Part(straight(1, 2)), Part(straight(1, 6))],
    }


def assumptions():
    everything = list(worlds().values()) + [world for world, _ in pairs().values()]
    assert all(lawful(world) for world in everything)
    assert not lawful([Part(straight(1, 0), 0, 3), Part(straight(1, 2), 1, 2)])      # the second begins too late
    assert not lawful([Part(straight(1, 0), 0, 3), Part(straight(1, 2), -1, F(1, 2))])   # and here ends too early
    print(f'assumptions: {len(everything)} worlds checked; in each, no signal arrives before a line begins '
          f'and no event sees a whole line')


def programs_of_patterns(rng):
    all_worlds = worlds()
    patterns = [random_pattern(rng) for _ in range(14)]
    patterns += [copied_pattern(rng, world) for world in all_worlds.values() for _ in range(5)]
    patterns += [tangle(rng) for _ in range(20)]
    patterns += [bounce(n, both) for n in (2, 3) for both in (False, True)]
    yes = no = split = 0
    for chains, relations in patterns:
        answers = []
        for name, world in all_worlds.items():
            found = occurs(chains, relations, world, want_model=True)
            assert possible(program_of(chains, relations), world) == (found is not None), (name, chains, relations)
            if found:
                assert replay(chains, relations, world, *found), (name, chains, relations, found)
            answers.append(found is not None)
        yes += sum(answers)
        no += len(answers) - sum(answers)
        split += len(set(answers)) == 2
    print(f'programs of patterns: {len(patterns)} patterns in {len(all_worlds)} worlds; the program is possible in '
          f'the {yes} cases where the pattern occurs and in none of the {no} where it does not; {split} patterns '
          f'tell two of the worlds apart; {yes} schedules replayed')


def execution_of(prog):
    """The execution in which every read of a pattern's program returns its value."""
    ev, val = flatten(prog)
    writes = lambda x: [e for e in range(len(ev)) if ev[e][1:] == ('W', x)]
    rf = {r: (writes(ev[r][2])[0] if val[r] else None) for r in range(len(ev)) if ev[r][1] == 'R'}
    return ev, rf, {x: tuple(writes(x)) for x in sorted({e[2] for e in ev}, key=str)}


def pattern_of(ev, lines, times, world):
    """The pattern of a strict schedule: the operations in thread order, and on every bit's
    line one witness below all landings and views, one between consecutive ones, and one
    above all.  A write that never lands has not reached the last witness; a read that
    sees nothing of the line is not reached by the first."""
    chains = {}
    for e, (i, _, _) in enumerate(ev):
        chains.setdefault(('thread', i), []).append(('op', e))
    relations = []
    for x in sorted({e[2] for e in ev}, key=str):
        here = [e for e in range(len(ev)) if ev[e][2] == x]
        at = {e: (landing if ev[e][1] == 'W' else view)(world, lines[ev[e][0]], lines[x], times[e]) for e in here}
        points = sorted((at[e], e) for e in here if at[e] is not None)
        assert all(a[0] < b[0] for a, b in zip(points, points[1:]))
        marks = [('mark', x, k) for k in range(len(points) + 1)]
        chains['bit', x] = marks
        for k, (_, e) in enumerate(points):
            write = ev[e][1] == 'W'
            relations.append(('S', ('op', e), marks[k + 1]) if write else ('N', marks[k + 1], ('op', e)))
            relations.append(('N', ('op', e), marks[k]) if write else ('S', marks[k], ('op', e)))
        for e in here:
            if at[e] is None:
                relations.append(('N', ('op', e), marks[-1]) if ev[e][1] == 'W' else ('N', marks[0], ('op', e)))
    keys = list(chains)
    return [chains[key] for key in keys], relations, [lines[key[1]] for key in keys]


def executions_and_patterns(rng):
    all_worlds = worlds()
    shapes = [(2, 2), (2, 1, 1), (3, 2)]
    count = dict(kept=0, moved=0, stayed=0, absent=0, unseen=0)

    def study(name, threads, ev, rf, mo):
        world = all_worlds[name]
        weak = produced(ev, rf, mo, world)
        found = produced(ev, rf, mo, world, strict=True, want_model=True)
        assert weak == (found is not None), (threads, rf, mo, name)
        if not found:
            return
        count['kept'] += 1
        chains, relations, lines = pattern_of(ev, *found, world)
        lost = {e for e in range(len(ev)) if ev[e][1] == 'W'
                and landing(world, found[0][ev[e][0]], found[0][ev[e][2]], found[1][e]) is None}
        count['unseen'] += bool(lost)
        assert occurs(chains, relations, world, lines=lines)
        for other, target in all_worlds.items():
            if other != name:
                there = produced_like(ev, rf, mo, target, lost)
                if occurs(chains, relations, target):
                    assert there, (threads, rf, mo, name, other)
                    count['moved'] += 1
                else:
                    count['stayed'] += 1
                    count['absent'] += not there

    for name in all_worlds:                              # executions on which the worlds can differ
        seeds = [bounce(2, False), bounce(3, False), bounce(2, True)]
        seeds += [tangle(rng) for _ in range(3)] + [copied_pattern(rng, all_worlds[name]) for _ in range(2)]
        for threads in seeds:
            study(name, threads, *execution_of(program_of(*threads)))
    for _ in range(24):
        threads = rng.choice(list(programs(rng.choice(shapes), 'xy')))
        study(rng.choice(list(all_worlds)), threads, *rng.choice(list(executions(threads))))
    print('executions: {kept} executions that a world produces are produced strictly, and their patterns occur '
          'there; in {unseen} of them some write never lands; a pattern occurs in another world {moved} times, '
          'each time with the execution up to the order of the writes that never landed, and fails to occur '
          '{stayed} times, {absent} of them in a world that does not produce the execution'.format(**count))


def two_lines(rng, show_it):
    all_pairs = pairs()
    for a in range(1, 6):
        for b in (a - 1, a, a + 1):
            if b >= 1:
                world = rest_pair(a, b)
                assert lawful(world) and (legs(world, 0), legs(world, 1)) == expected_legs(a, b), (a, b)
    numbers = {}
    for name, (world, want) in all_pairs.items():
        got = (legs(world, 0), legs(world, 1))
        assert got == want and abs(got[0] - got[1]) <= 1, (name, got)
        numbers[name] = sum(got)
    separated = 0
    for name, (world, (first, second)) in all_pairs.items():
        for n in range(1, 5):
            one, two = bounce(n, both=False), bounce(n, both=True)
            assert occurs(*one, world) == (max(first, second) >= n), (name, n)
            assert occurs(*two, world) == (min(first, second) >= n), (name, n)
            if n <= 3:
                assert possible(program_of(*one), world) == (max(first, second) >= n), (name, n)
                assert possible(program_of(*two), world) == (min(first, second) >= n), (name, n)
                separated += 2
    copied = kept = 0
    for name, (world, _) in all_pairs.items():
        for _ in range(8):
            pattern = copied_pattern(rng, world, count=rng.randint(2, 3))
            for other, (target, _) in all_pairs.items():
                if numbers[other] >= numbers[name]:
                    assert occurs(*pattern, target), (name, other, pattern)
                    copied += 1
                else:
                    kept += not occurs(*pattern, target)
    counted, groups = 0, {}
    for name, total in numbers.items():
        groups.setdefault(total, []).append(name)
    totals = sorted(groups)
    yes = {total: 0 for total in totals}
    for shape, sample in (((2, 2), 6), ((3, 2), 6), ((2, 1, 1), 6), ((3, 3), 36)):
        pool = [execution for threads in programs(shape, 'xy') for execution in executions(threads)]
        rng.shuffle(pool)
        plain = [e for e in pool if Rel(*e).sc()][:sample // 6]
        other = [e for e in pool if not Rel(*e).sc() and Rel(*e).geo()][:sample // 2]
        for ev, rf, mo in plain + other + pool[:sample // 3]:
            answers = {name: allowed(ev, rf, world) for name, (world, _) in all_pairs.items()}
            for names in groups.values():
                assert len({answers[name] for name in names}) == 1, (ev, rf, mo, answers)
            assert all(answers[groups[b][0]] or not answers[groups[a][0]] for a, b in zip(totals, totals[1:]))
            for total in totals:
                yes[total] += answers[groups[total][0]]
            counted += 1
    spread = ', '.join(f'{yes[total]} with {"no limit" if total == 18 else total}' for total in totals)
    print(f'two lines: {len(all_pairs)} worlds have the stated numbers of legs, and points at rest watched for '
          f'1 to 5 delays have those of the formula; the two families of bounce patterns occur exactly as the '
          f'numbers say, {separated} of their programs agree; {copied} patterns copied from a world occur in '
          f'every world with at least as many legs, and {kept} do not occur in some world with fewer; '
          f'{counted} choices of what every read returns get equal answers in worlds with equal numbers and '
          f'never fewer with more legs: allowed are {spread} legs in all')
    if show_it:
        show('three messages in turn between threads that are apart (12 operations)', program_of(*bounce(3, False)))


def bounds(chains, relations, place, delay, watched):
    """Longest-path form of an occurrence at rest: is every cycle of bounds negative and
    every path of bounds shorter than the time for which the points are watched?"""
    events = [e for chain in chains for e in chain]
    where = {e: place[k] for k, chain in enumerate(chains) for e in chain}
    best = {(a, b): None for a in events + ['origin'] for b in events + ['origin']}

    def edge(a, b, w):
        if best[a, b] is None or w > best[a, b]:
            best[a, b] = w
    for chain in chains:
        for a, b in zip(chain, chain[1:]):
            edge(a, b, F(0))
    for kind, e, f in relations:
        d = F(delay[where[e]][where[f]])
        edge(e, f, d) if kind == 'S' else edge(f, e, -d)
    for e in events:
        edge('origin', e, F(0))
        edge(e, 'origin', -F(watched))
    nodes = events + ['origin']
    for _ in range(2):
        for k in nodes:
            for a in nodes:
                for b in nodes:
                    if best[a, k] is not None and best[k, b] is not None:
                        edge(a, b, best[a, k] + best[k, b])
    return all(best[a, a] is None or best[a, a] < 0 for a in nodes)


def finite_time(rng):
    spots = [0, 1, 3]
    delay = [[abs(a - b) for b in spots] for a in spots]
    agreed = yes = 0
    for watched in (F(3, 2), F(5, 2), 4, F(13, 2)):
        world = [Part(straight(1, 2 * x), -x, watched - x) for x in spots]
        assert lawful(world)
        forever = [Part(straight(1, 2 * x)) for x in spots]
        for _ in range(20):
            chains, relations = copied_pattern(rng, forever) if rng.random() < 0.7 else random_pattern(rng)
            for place in product(range(3), repeat=len(chains)):
                answer = occurs(chains, relations, world, lines=list(place))
                assert answer == bounds(chains, relations, place, delay, watched), (watched, chains, relations, place)
                agreed += 1
                yes += answer
    counts = []
    for watched in (F(1, 2), 1, F(3, 2), 2, F(5, 2), 3, F(7, 2)):
        world = [Part(straight(1, 0), 0, watched), Part(straight(1, 2), -1, watched - 1)]
        counts.append(legs(world, 0))
        assert counts[-1] == legs(world, 1) == math.ceil(watched) - 1
    print(f'parts at rest watched for a finite time: {agreed} placements of patterns on three points, {yes} of '
          f'them occurring, agree with the rule of cycles and paths; two points one delay apart watched for '
          f'1/2 to 7/2 delays allow {counts} legs')


def simpson(f, a, b, steps=20000):
    h = (b - a) / steps
    return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, steps)))


def lifetime(hubble=67.4, matter=0.315, radiation=9.1e-5):
    """Distance, measured today in billions of light years, that light covers from the
    beginning until now, and from now on, in a flat universe with a cosmological constant."""
    dark = 1 - matter - radiation
    past = simpson(lambda y: 2 * y / math.sqrt(radiation + matter * y ** 2 + dark * y ** 8), 0.0, 1.0)
    future = simpson(lambda s: 1 / math.sqrt(radiation * s ** 4 + matter * s ** 3 + dark), 0.0, 1.0)
    unit = 299792.458 / hubble * 3.26156e-3
    return past * unit, future * unit


def universe():
    past, future = lifetime()
    assert 45.5 < past < 47 and 16 < future < 17
    total = past + future
    rows = [(d, math.ceil(total / d) - 1) for d in (70, 46, 30, 10, 1)]
    assert [n for _, n in rows] == [0, 1, 2, 6, 62]
    print(f'a flat universe with Hubble constant 67.4, matter 0.315 and radiation 0.000091: light covers '
          f'{past:.1f} billion light years of present distance until now and {future:.1f} more in all time to '
          f'come, {total:.1f} in all; parts at present distances ' + ', '.join(str(d) for d, _ in rows) +
          ' allow ' + ', '.join(str(n) for _, n in rows) + ' legs')


def least_time(blocks, distance):
    """The least time between the first and the last operation of a schedule of POSITIVE.md,
    with every bit at its first writer and the reads and landings as in that schedule.
    Comparisons are taken weakly, so the value is a bound that is not attained."""
    rows, home = positive_check.build(blocks, distance)
    done, rf, mo = positive_check.replay(rows, home, distance)
    assert done
    order = sorted(range(len(rows)), key=lambda k: (rows[k][1], k))
    new = {old: n for n, old in enumerate(order)}
    ev = [(rows[k][0], rows[k][2], rows[k][3]) for k in order]
    cases = read_cases(ev, {new[r]: new[w] for r, w in rf.items()}, {x: tuple(new[w] for w in ws) for x, ws in mo.items()})
    solver = z3.Optimize()
    t = z3.RealVector('t', len(ev))
    m = [t[e] + number((1 if kind == 'W' else -1) * distance[i][home[x]]) for e, (i, kind, x) in enumerate(ev)]
    for i in range(4):
        mine = [e for e in range(len(ev)) if ev[e][0] == i]
        solver.add([t[a] <= t[b] for a, b in zip(mine, mine[1:])])
    for ws in mo.values():
        solver.add([m[new[a]] <= m[new[b]] for a, b in zip(ws, ws[1:])])
    for case in cases:
        solver.add(z3.Or([z3.And([m[a] <= m[b] for a, b, _ in alt]) for alt in case]))
    first, last = z3.Real('first'), z3.Real('last')
    solver.add([first <= x for x in t] + [x <= last for x in t])
    solver.minimize(last - first)
    assert solver.check() == z3.sat
    return fraction(solver.model(), last - first), len(ev)


def schedules():
    q, h = F(1, 4), F(1, 2)
    loop = [[F(0), q, h, q], [q, F(0), q, h], [h, q, F(0), q], [q, h, q, F(0)]]
    around, size_loop = least_time(positive_check.CIRC, loop)
    near = positive_check.rectangle((F(3) - F(1, 100), F(4) - F(1, 100)) * 2)
    across, size_flat = least_time(positive_check.RECT, near)
    assert (around, size_loop, size_flat) == (F(21, 4), 96, 164) and 26 < across / 5 < 27
    print(f'schedules of POSITIVE.md: the {size_loop} operations around a loop need more than {around} times the '
          f'time light takes around it; the {size_flat} operations on a rectangle with diagonal 5 need more '
          f'than {float(across):.1f}')


def main():
    show_it = '--show' in sys.argv
    rng = random.Random(11)
    assumptions()
    programs_of_patterns(rng)
    executions_and_patterns(rng)
    two_lines(rng, show_it)
    finite_time(rng)
    universe()
    schedules()
    print('all checks passed')


if __name__ == '__main__':
    main()
