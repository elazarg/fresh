"""What register programs see of moving parts.  (PATTERNS.md)

The worlds used here are finite sets of world lines in flat spacetime with one space
dimension.  In the null coordinates u = t - x and v = t + x a world line is the graph
v = f(u) of an increasing piecewise linear function, the clock of every line reads u,
and one event can signal another exactly when neither coordinate decreases.  Every
question about such a world is exact linear arithmetic.

Checked here:

  * the program of a pattern is possible in a world exactly when the pattern occurs
    there, with threads and bits placed freely on the lines of the world;
  * a schedule built from an occurrence replays with every read returning 1;
  * an execution that some schedule produces is also produced with every comparison
    strict, its pattern occurs in the same world, and in every other world where that
    pattern occurs the execution is produced too;
  * two lines: lines that pass each other, that travel together for a while, and that
    stay at a fixed distance all produce the same executions; lines that never part
    produce fewer;
  * the order with six elements and dimension three: its pattern does not occur for any
    motion on a line, and its program is replayed on three bodies moving in a plane.

Run:  .venv/bin/python -B observation/physical-memory/pattern_check.py [--show]
"""
import math
import random
import sys
from fractions import Fraction as F
from itertools import permutations, product

import z3

import complete_check
from ladder_check import Rel, executions, programs, read_cases, simulate


def number(x):
    return z3.RealVal(str(F(x)))


def symbolic(x):
    return isinstance(x, z3.ExprRef)


# ---- world lines on a line

class Line:
    """v = f(u): slope `first` before the first knot, straight between knots, slope `last` after."""

    def __init__(self, knots, first, last=None):
        self.knots = [(F(u), F(v)) for u, v in knots]
        self.first, self.last = F(first), F(first if last is None else last)
        assert self.first > 0 and self.last > 0
        assert all(a[0] < b[0] and a[1] < b[1] for a, b in zip(self.knots, self.knots[1:]))

    def value(self, x, inverse=False):
        """f(x), or the inverse of f at x.  Works on fractions and on z3 terms."""
        knots = [(v, u) for u, v in self.knots] if inverse else self.knots
        first, last = (1 / self.first, 1 / self.last) if inverse else (self.first, self.last)
        pieces = [(knots[0][0], knots[0], first)]
        pieces += [(b[0], a, (b[1] - a[1]) / (b[0] - a[0])) for a, b in zip(knots, knots[1:])]
        tail = (None, knots[-1], last)
        if not symbolic(x):
            for bound, (x0, y0), slope in pieces + [tail]:
                if bound is None or x <= bound:
                    return y0 + slope * (x - x0)
        expr = number(tail[1][1]) + number(tail[2]) * (x - number(tail[1][0]))
        for bound, (x0, y0), slope in reversed(pieces):
            expr = z3.If(x <= number(bound), number(y0) + number(slope) * (x - number(x0)), expr)
        return expr


def straight(slope, shift=0):
    return Line([(0, shift)], slope)


def on(world, which, x, inverse=False):
    """The line chosen by `which`, an index or a z3 integer, applied to x."""
    if isinstance(which, int):
        return world[which].value(x, inverse)
    expr = world[-1].value(x, inverse)
    for k in range(len(world) - 2, -1, -1):
        expr = z3.If(which == k, world[k].value(x, inverse), expr)
    return expr


def effective(world, part, bit, kind, u):
    """Clock reading on the bit's line: where a write issued at u lands, or what a read at u sees."""
    w = on(world, bit, on(world, part, u), inverse=True)
    if symbolic(w) or symbolic(u):
        return z3.If(u >= w, u, w) if kind == 'W' else z3.If(u <= w, u, w)
    return max(u, w) if kind == 'W' else min(u, w)


def chooser(solver, name, world):
    var = z3.Int(name)
    solver.add(var >= 0, var < len(world))
    return var


def fraction(model, term):
    value = model.eval(term, model_completion=True)
    return F(value.numerator_as_long(), value.denominator_as_long())


# ---- executions and outcomes in a world

def execution_terms(ev, rf, mo, t, m, strict=False):
    cases = read_cases(ev, rf, mo)
    if cases is None:
        return None
    less = lambda a, b, s: m[a] < m[b] if s or strict else m[a] <= m[b]
    terms = [t[a] < t[a + 1] for a in range(len(ev) - 1) if ev[a][0] == ev[a + 1][0]]
    terms += [m[a] < m[b] for order in mo.values() for a, b in zip(order, order[1:])]
    terms += [z3.Or([z3.And([less(*c) for c in alt]) for alt in case]) for case in cases]
    if strict:
        for x in mo:
            here = [m[e] for e in range(len(ev)) if ev[e][2] == x]
            if len(here) > 1:
                terms.append(z3.Distinct(here))
    return terms


def placed(ev, world, solver):
    """Times and effective times with every thread and every bit on a line chosen by the solver."""
    line = {p: chooser(solver, f'line_{p}', world) for p in sorted({e[0] for e in ev} | {e[2] for e in ev}, key=str)}
    t = z3.RealVector('t', len(ev))
    m = [effective(world, line[i], line[x], kind, t[e]) for e, (i, kind, x) in enumerate(ev)]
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


def flatten(prog):
    ev, val = [], []
    for i, ops in prog:
        for kind, bit, v in ops:
            ev.append((i, kind, bit))
            val.append(v)
    return ev, val


def later(world, which, u, since):
    """The event at clock reading u of the chosen line is after the time `since`."""
    return u + on(world, which, u) > 2 * since


def possible(prog, world, since=None):
    """Can every read return its value, for some lines of the world and some times?  With
    `since`, every operation is done after that time."""
    ev, val = flatten(prog)
    solver = z3.Solver()
    line, t, m = placed(ev, world, solver)
    if since is not None:
        solver.add([later(world, line[i], t[e], since) for e, (i, _, _) in enumerate(ev)])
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


# ---- patterns.  chains: lists of events in order.  relations: ('S', e, f) the signal of e
# arrives strictly before f; ('N', e, f) it arrives strictly after f.

def occurs(chains, relations, world, want_model=False, since=None):
    solver = z3.Solver()
    line = [chooser(solver, f'chain_{k}', world) for k in range(len(chains))]
    u, home = {}, {}
    for k, chain in enumerate(chains):
        for e in chain:
            u[e], home[e] = z3.Real(f'u_{e}'), line[k]
        solver.add([u[a] < u[b] for a, b in zip(chain, chain[1:])])
    v = {e: on(world, home[e], u[e]) for e in u}
    if since is not None:
        solver.add([u[e] + v[e] > 2 * since for e in u])
    for kind, e, f in relations:
        solver.add(z3.And(u[e] < u[f], v[e] < v[f]) if kind == 'S' else z3.Or(u[e] > u[f], v[e] > v[f]))
    if solver.check() != z3.sat:
        return None if want_model else False
    if not want_model:
        return True
    model = solver.model()
    return ([model.eval(x, model_completion=True).as_long() for x in line],
            {e: fraction(model, x) for e, x in u.items()})


def occurs_freely(chains, relations):
    """Events anywhere on a line of space and time, every chain on some world line."""
    solver = z3.Solver()
    u = {e: z3.Real(f'u_{e}') for chain in chains for e in chain}
    v = {e: z3.Real(f'v_{e}') for e in u}
    for chain in chains:
        solver.add([z3.And(u[a] < u[b], v[a] < v[b]) for a, b in zip(chain, chain[1:])])
    for kind, e, f in relations:
        solver.add(z3.And(u[e] < u[f], v[e] < v[f]) if kind == 'S' else z3.Or(u[e] > u[f], v[e] > v[f]))
    return solver.check() == z3.sat


def clusters(chains, relations):
    """For every event the operations that come before it and those that come after it,
    and for every chain the reads owed at its end.  A message uses a bit ('m', e, f); a
    refused signal uses a bit ('n', e, f) on which f writes 0, e writes 1 and f reads 1."""
    before = {e: [] for chain in chains for e in chain}
    after = {e: [] for e in before}
    owed = {e: [] for e in before}
    for kind, e, f in relations:
        if kind == 'S':
            after[e].append(('W', ('m', e, f), 1))
            before[f].append(('R', ('m', e, f), 1))
        else:
            before[e].append(('W', ('n', e, f), 1))
            after[f].append(('W', ('n', e, f), 0))
            owed[f].append(('R', ('n', e, f), 1))
    return before, after, owed


def program_of(chains, relations):
    before, after, owed = clusters(chains, relations)
    return tuple((k, tuple(op for e in chain for op in before[e] + after[e]) +
                  tuple(op for e in chain for op in owed[e])) for k, chain in enumerate(chains))


def size(prog):
    return sum(len(ops) for _, ops in prog)


def show(title, prog):
    print(title)
    names = {}
    for i, ops in prog:
        text = []
        for kind, bit, v in ops:
            name = names.setdefault(bit, len(names))
            text.append(f'x{name} := {v}' if kind == 'W' else f'read x{name}')
        print(f'  thread {i}: ' + '; '.join(text))


def schedule(chains, relations, when, room):
    """Rows (thread, time, kind, bit, value) around the given event times, without the reads owed."""
    before, after, owed = clusters(chains, relations)
    rows, late = [], []
    for k, chain in enumerate(chains):
        for e in chain:
            a, b = before[e], after[e]
            rows += [(k, when[e] - room * F(len(a) - j, len(a) + 1), *op) for j, op in enumerate(a)]
            rows += [(k, when[e] + room * F(j + 1, len(b) + 1), *op) for j, op in enumerate(b)]
            late += [(k, op) for op in owed[e]]
    return rows, late


def replay_on_lines(chains, relations, world, lines, when):
    """Build the schedule of the pattern's program from an occurrence and run the model on it."""
    place = {e: lines[k] for k, chain in enumerate(chains) for e in chain}
    home = lambda bit: place[bit[1]] if bit[0] == 'm' else place[bit[2]]
    gap = min([F(1)] + [when[b] - when[a] for chain in chains for a, b in zip(chain, chain[1:])])
    for attempt in range(1, 12):
        rows, late = schedule(chains, relations, when, gap / 4 ** attempt)
        landings = [effective(world, lines[k], home(bit), 'W', t) for k, t, kind, bit, _ in rows if kind == 'W']
        clock = max([r[1] for r in rows] + landings) + 1
        for k, op in late:
            rows.append((k, clock, *op))
            clock += 1
        ev = [(k, kind, bit) for k, _, kind, bit, _ in rows]
        seen = [effective(world, lines[k], home(bit), kind, t) for k, t, kind, bit, _ in rows]
        result = simulate(ev, [r[1] for r in rows], seen)
        if result and all((0 if w is None else rows[w][4]) == rows[r][4] for r, w in result[0].items()):
            return True
    return False


def random_pattern(rng):
    chains, label = [], 0
    for _ in range(rng.randint(2, 3)):
        chains.append(list(range(label, label + rng.randint(1, 2))))
        label += len(chains[-1])
    where = {e: k for k, chain in enumerate(chains) for e in chain}
    pairs = [(e, f) for e in where for f in where if where[e] != where[f]]
    relations = [(rng.choice('SN'), *pair) for pair in rng.sample(pairs, min(len(pairs), rng.randint(2, 4)))]
    return chains, relations


def copied_pattern(rng, world):
    """A pattern read off random events of a world, so that it occurs there."""
    chains, when, place, label = [], {}, {}, 0
    for line in rng.sample(range(len(world)), 3):
        times = sorted(rng.sample(range(-12, 13), rng.randint(2, 3)))
        chains.append(list(range(label, label + len(times))))
        for e, t in zip(chains[-1], times):
            when[e], place[e] = F(t, 4), line
        label += len(times)
    pairs = [(e, f) for e in when for f in when if place[e] != place[f]]
    relations = []
    for e, f in rng.sample(pairs, rng.randint(5, 8)):
        ve, vf = world[place[e]].value(when[e]), world[place[f]].value(when[f])
        if when[e] < when[f] and ve < vf:
            relations.append(('S', e, f))
        elif when[e] > when[f] or ve > vf:
            relations.append(('N', e, f))
    return chains, relations


def round_trips():
    """The walk of NETWORKS.md as a pattern: thread 0 goes round thread 1 and round thread 2
    by messages, then round each by refused signals, and ends before it began."""
    chains = [['end', 'start', 'p', 'r', 'q'], ['b', 'B'], ['C', 'c']]
    relations = [('S', 'start', 'b'), ('S', 'b', 'p'), ('S', 'p', 'c'), ('S', 'c', 'q'),
                 ('N', 'B', 'q'), ('N', 'r', 'B'), ('N', 'C', 'r'), ('N', 'end', 'C')]
    return chains, relations


# ---- the worlds

def worlds():
    rest = [straight(1, 0), straight(1, 1), straight(1, 3)]                  # three points of a line at rest
    apart = [straight(1, 0), straight(4, 0), straight(F(1, 4), F(-3, 4))]    # bodies of NETWORKS.md: passes at -1 and 0
    one_event = [straight(1, 0), straight(4, 0), straight(F(1, 4), 0)]       # all three pass at one event
    turning = [straight(1, 0), Line([(0, 1), (2, 9)], 1, F(1, 2)), straight(2, -3)]
    return {'at rest': rest, 'three passes': apart, 'one pass': one_event, 'one turns': turning}


def pairs():
    return {'fixed distance': [straight(1, 0), straight(1, 1)],
            'pass each other': [straight(1, 0), straight(4, 0)],
            'together for a while': [straight(1, 0), Line([(-1, -1), (0, 0)], F(1, 4), 4)],
            'together until they part': [straight(1, 0), Line([(0, 0)], 1, 4)],
            'part and rejoin': [straight(1, 0), Line([(0, 0), (1, 3), (2, 4), (3, 5)], 1, 1)],
            'never part': [straight(1, 0), straight(1, 0)]}


# ---- checks

def programs_of_patterns(rng):
    all_worlds = worlds()
    yes = no = replayed = split = 0
    patterns = [random_pattern(rng) for _ in range(60)]
    patterns += [copied_pattern(rng, world) for world in all_worlds.values() for _ in range(9)]
    patterns.append(round_trips())
    for chains, relations in patterns:
        answers = []
        for name, world in all_worlds.items():
            found = occurs(chains, relations, world, want_model=True)
            assert possible(program_of(chains, relations), world) == (found is not None), (name, chains, relations)
            answers.append(found is not None)
            if found:
                assert replay_on_lines(chains, relations, world, *found)
                replayed += 1
        yes += sum(answers)
        no += len(answers) - sum(answers)
        split += len(set(answers)) == 2
    walk = [occurs(*round_trips(), world) for world in all_worlds.values()]
    assert dict(zip(all_worlds, walk)) == {'at rest': False, 'three passes': True, 'one pass': False, 'one turns': True}
    assert size(program_of(*round_trips())) == 20
    print(f'programs of patterns: {len(patterns)} patterns in {len(all_worlds)} worlds; the program is possible in '
          f'the {yes} cases where the pattern occurs and in none of the {no} where it does not; {split} patterns '
          f'tell two of the worlds apart; {replayed} schedules replayed')


def pattern_of(ev, lines, times, world):
    """The pattern of a strict schedule: the operations in thread order, and on every bit's
    line one witness between consecutive landings and views."""
    chains = {}
    for e, (i, _, _) in enumerate(ev):
        chains.setdefault(('thread', i), []).append(('op', e))
    relations, when = [], {('op', e): times[e] for e in range(len(ev))}
    for x in sorted({e[2] for e in ev}, key=str):
        points = sorted((effective(world, lines[ev[e][0]], lines[x], ev[e][1], times[e]), e)
                        for e in range(len(ev)) if ev[e][2] == x)
        assert all(a[0] < b[0] for a, b in zip(points, points[1:]))
        marks = [('mark', x, k) for k in range(len(points) - 1)]
        chains['bit', x] = marks
        for k, mark in enumerate(marks):
            when[mark] = (points[k][0] + points[k + 1][0]) / 2
        for k, (_, e) in enumerate(points):
            write = ev[e][1] == 'W'
            if k < len(marks):
                relations.append(('S', ('op', e), marks[k]) if write else ('N', marks[k], ('op', e)))
            if k > 0:
                relations.append(('N', ('op', e), marks[k - 1]) if write else ('S', marks[k - 1], ('op', e)))
    keys = list(chains)
    return [chains[key] for key in keys], relations, [lines[key[1]] for key in keys], when


def execution_of(prog):
    """The execution in which every read of a pattern's program returns 1."""
    ev, val = flatten(prog)
    writes = lambda x: [e for e in range(len(ev)) if ev[e][1:] == ('W', x)]
    rf = {r: next(w for w in writes(ev[r][2]) if val[w] == 1) for r in range(len(ev)) if ev[r][1] == 'R'}
    mo = {x: tuple(sorted(writes(x), key=lambda w: val[w])) for x in {e[2] for e in ev}}
    return ev, rf, mo


def executions_and_patterns(rng):
    all_worlds = worlds()
    shapes = [(2, 2), (2, 1, 1), (3, 2)]
    kept = moved = stayed = sized = absent = tried = 0
    while kept < 60:
        name = rng.choice(list(all_worlds))
        world = all_worlds[name]
        if kept % 2:
            threads = rng.choice(list(programs(rng.choice(shapes), 'xy')))
            ev, rf, mo = rng.choice(list(executions(threads)))
        else:                                            # an execution on which the worlds can differ
            threads = round_trips() if tried % 9 == 0 else copied_pattern(rng, world)
            ev, rf, mo = execution_of(program_of(*threads))
        tried += 1
        weak = produced(ev, rf, mo, world)
        found = produced(ev, rf, mo, world, strict=True, want_model=True)
        assert weak == (found is not None), (threads, rf, mo, name)
        if not found:
            continue
        kept += 1
        chains, relations, lines, when = pattern_of(ev, *found, world)
        assert occurs(chains, relations, world)
        if kept % 6 == 0:
            assert replay_on_lines(chains, relations, world, lines, when)
            sized = max(sized, size(program_of(chains, relations)))
        for other, target in all_worlds.items():
            if other != name:
                there = produced(ev, rf, mo, target)
                if occurs(chains, relations, target):
                    assert there, (threads, rf, mo, name, other)
                    moved += 1
                else:
                    stayed += 1
                    absent += not there
    print(f'executions: {kept} random executions that a world produces are produced strictly, and their patterns '
          f'occur there; a pattern occurs in another world {moved} times, each time with the execution, and fails '
          f'to occur {stayed} times, {absent} of them in a world that does not produce the execution; programs of up to {sized} operations replayed from the patterns')


def two_lines(rng):
    all_pairs = pairs()
    names = [name for name in all_pairs if name != 'never part']
    counted = yes = more = 0
    for shape, sample in (((2, 2), 90), ((3, 2), 60), ((2, 1, 1), 60), ((3, 3), 40), ((2, 2, 1), 30)):
        pool = [(threads, execution) for threads in programs(shape, 'xy') for execution in executions(threads)]
        rng.shuffle(pool)
        plain, other = [], []                            # sequentially consistent, and not but still coherent
        for threads, (ev, rf, mo) in pool:
            rel = Rel(ev, rf, mo)
            if rel.sc():
                plain.append((ev, rf, mo))
            elif rel.geo():
                other.append((ev, rf, mo))
            if len(plain) >= sample // 3 and len(other) >= sample:
                break
        for ev, rf, mo in plain[:sample // 3] + other[:sample]:
            answers = [produced(ev, rf, mo, all_pairs[name]) for name in names]
            assert len(set(answers)) == 1, (ev, rf, mo, dict(zip(names, answers)))
            together = produced(ev, rf, mo, all_pairs['never part'])
            assert answers[0] or not together
            yes += answers[0]
            more += answers[0] and not together
            counted += 1
    print(f'two lines: {counted} executions get the same answer in the {len(names)} worlds '
          f'({", ".join(names)}); {yes} are produced, {more} of them not by lines that never part')


# ---- an order of dimension three, in a plane

def standard_example():
    chains = [['a1', 'b2'], ['a2', 'b3'], ['a3', 'b1']]
    below = {(f'a{i}', f'b{j}') for i in '123' for j in '123' if i != j}
    events = [e for chain in chains for e in chain]
    relations = [('S', e, f) for e, f in sorted(below) if [e, f] not in chains]
    relations += [('N', e, f) for e in events for f in events
                  if e != f and (e, f) not in below and (f, e) not in below]
    return chains, relations


def position(path, t):
    (t0, p0), (t1, p1) = path
    s = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
    return tuple(a + s * (b - a) for a, b in zip(p0, p1))


def arrival(path, t, p):
    """When a signal from the event (t, p) reaches the body, by bisection."""
    low, high = t, t + 100.0
    for _ in range(200):
        mid = (low + high) / 2
        low, high = (mid, high) if mid - t < math.dist(position(path, mid), p) else (low, mid)
    return high


def view(path, t, p):
    """The latest moment of the body that the event (t, p) can have heard from."""
    low, high = t - 100.0, t
    for _ in range(200):
        mid = (low + high) / 2
        low, high = (mid, high) if t - mid >= math.dist(position(path, mid), p) else (low, mid)
    return low


def replay_in_a_plane(chains, relations, paths, when, room):
    rows, late = schedule(chains, relations, when, room)
    rows += [(k, 50.0 + j, *op) for j, (k, op) in enumerate(late)]
    place = {e: k for k, chain in enumerate(chains) for e in chain}
    home = lambda bit: place[bit[1]] if bit[0] == 'm' else place[bit[2]]
    ev = [(k, kind, bit) for k, _, kind, bit, _ in rows]
    seen = []
    for k, t, kind, bit, _ in rows:
        here = position(paths[k], t)
        seen.append(float(t) if home(bit) == k else
                    (arrival if kind == 'W' else view)(paths[home(bit)], float(t), here))
    rf, _ = simulate(ev, [float(r[1]) for r in rows], seen)
    return all((0 if w is None else rows[w][4]) == rows[r][4] for r, w in rf.items())


def dimension_three(show_it):
    chains, relations = standard_example()
    assert not occurs_freely(chains, relations)
    kept = list(relations)
    for item in relations:                               # drop what the refusal does not need
        trial = [r for r in kept if r != item]
        if not occurs_freely(chains, trial):
            kept = trial
    assert not occurs_freely(chains, kept)
    assert all(occurs_freely(chains, [r for r in kept if r != item]) for item in kept)

    corner = {k: (math.cos(a), math.sin(a)) for k, a in zip('123', (math.pi / 2, 7 * math.pi / 6, 11 * math.pi / 6))}
    where = {f'a{k}': (0.0, corner[k]) for k in '123'}
    where.update({f'b{k}': (1.5, (-corner[k][0], -corner[k][1])) for k in '123'})
    for kind, e, f in relations + [('S', *chain) for chain in chains]:
        lag = where[f][0] - where[e][0] - math.dist(where[e][1], where[f][1])
        assert lag > 0.2 if kind == 'S' else lag < -0.2
    # the same relations where the signal speed is 1 + x: travel times are distances in a hyperbolic half-plane
    def travel(p, q):
        return math.acosh(1 + math.dist(p, q) ** 2 / (2 * (1 + p[0]) * (1 + q[0])))
    for scale in (0.1, 0.01, 0.001):
        for kind, e, f in relations + [('S', *chain) for chain in chains]:
            p, q = ([scale * c for c in where[k][1]] for k in (e, f))
            lag = scale * (where[f][0] - where[e][0]) - travel(p, q)
            assert lag > 0.1 * scale if kind == 'S' else lag < -0.1 * scale
    print(f'speed growing in one direction: small copies of the {len(relations)} relations and 3 chains hold')

    paths = [(where[a], where[b]) for a, b in chains]
    when = {e: where[e][0] for e in where}
    full, small = program_of(chains, relations), program_of(chains, kept)
    assert replay_in_a_plane(chains, relations, paths, when, 0.01)
    assert replay_in_a_plane(chains, kept, paths, when, 0.01)
    if show_it:
        show(f'a program of {size(small)} operations that no motion on a line allows', small)

    # at rest the small program is the loop test: possible exactly when 0 -> 1 -> 2 -> 0 is the faster sense
    rng, refused, ran = random.Random(3), 0, 0
    while refused < 30 or ran < 12:
        symmetric = refused < 30
        d = complete_check.table(rng, 3, symmetric)
        faster = d[0][1] + d[1][2] + d[2][0] - d[0][2] - d[2][1] - d[1][0]
        if faster == 0 and not symmetric:
            continue
        answer = complete_check.possible(small, d, symmetric)
        assert answer == (faster < 0), d
        refused += not answer
        ran += answer
    print(f'the program of {size(small)} operations at rest: impossible on {refused} tables of delays, among them '
          f'30 symmetric ones, and possible on {ran} tables, exactly those on which the loop is faster one way')
    print(f'the order with six elements and dimension three: its pattern does not occur for any motion on a line, '
          f'and {len(kept)} of its {len(relations)} relations are enough for that; the programs of {size(full)} '
          f'and {size(small)} operations replay on three bodies moving in a plane')


if __name__ == '__main__':
    rng = random.Random(7)
    programs_of_patterns(rng)
    executions_and_patterns(rng)
    two_lines(rng)
    dimension_three('--show' in sys.argv)
    print('all checks passed')
