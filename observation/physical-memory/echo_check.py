"""What three parts can show: the order in which echoes return to one of them.  (ECHOES.md)

Checked here:

  * one clock: for worlds of three and four lines in exact arithmetic, the echo maps on
    the clock of one line satisfy the stated inequalities, give the world back, and
    turn every relation between two events into an order of two echoes; maps that
    satisfy the inequalities are worlds, and for changed maps the inequalities hold
    exactly when the result is a world;
  * parts at rest: the echoes are the times round the closed routes;
  * parts on a line: the loops of the middle part are its two echoes one after the
    other, the loops of an outer part are its echo from the far part, and one pattern
    occurs only with its first chain on the middle line;
  * a pair at rest and a third part in free flight, watched after it has passed: a pattern
    of 10 events occurs exactly when the third part recedes faster than a third of the
    signal speed, and other thresholds likewise; watched for all time the pattern occurs
    at every speed;
  * three parts in free flight after their last pass: the echoes are the stated maps, the
    shifts of balanced words are the stated polynomials, the patterns of these words
    occur exactly when the polynomial is positive, also with the lines not named;
  * three parts flying apart from one event: the same answers as three points at rest
    whose distances are in the ratio of the rapidities;
  * a part whose motion spells a sequence of zeros and ones: the pattern of a word occurs
    exactly when the word occurs in the sequence.

Run:  .venv/bin/python -B observation/physical-memory/echo_check.py [--show]
"""
import random
import sys
from fractions import Fraction as F
from itertools import permutations, product

from horizon_check import Part, copied_pattern, landing, lawful, occurs
from pattern_check import Line, program_of, show, size, straight
from triple_check import IDENTITY, Map, at_least, closure, is_world, lowest


# ---- one clock.  Line 0 sends the flashes.

def highest(f, g):
    return lowest(f.inverse(), g.inverse()).inverse()


def same(f, g):
    return at_least(f, g) and at_least(g, f)


def forward(rng):
    """A random increasing map that is nowhere below the identity."""
    xs, ys = sorted(rng.sample(range(-8, 9), 4)), []
    for x in xs:
        ys.append(max([x] + ys) + F(rng.randint(1, 6), 2))
    return Map(list(zip(xs, ys)))


def nudge(rng):
    """A random increasing map close to the identity and nowhere below it."""
    return Map([(x, x + F(rng.randint(0, 2), 8)) for x in sorted(rng.sample(range(-8, 9), 3))])


def random_world(rng, n):
    if rng.random() < 0.4:                              # at rest, the delays need not be symmetric
        delay = {(p, q): F(rng.randint(2, 9), 4) for p, q in permutations(range(n), 2)}
        beta = {(p, q): Map([(0, delay[p, q])]) for p, q in delay}
    else:
        beta = {(p, q): forward(rng) for p, q in permutations(range(n), 2)}
    beta.update({(p, p): IDENTITY for p in range(n)})
    return closure(beta, n)


def echoes(alpha, n):
    """E[x]: there and back.  E[x, y]: round the loop 0 -> x -> y -> 0."""
    echo = {}
    for x in range(1, n):
        echo[x] = alpha[x, 0].after(alpha[0, x])
        for y in range(1, n):
            if y != x:
                echo[x, y] = alpha[y, 0].after(alpha[x, y]).after(alpha[0, x])
    return echo


def world_of(echo, n):
    """The world whose other clocks are set by the flashes of line 0."""
    alpha = {(p, p): IDENTITY for p in range(n)}
    for x in range(1, n):
        alpha[0, x], alpha[x, 0] = IDENTITY, echo[x]
        for y in range(1, n):
            if y != x:
                alpha[x, y] = echo[y].inverse().after(echo[x, y])
    return alpha


def conditions(echo, n):
    others = range(1, n)
    if not all(at_least(echo[x], IDENTITY) for x in others):
        return False  # With two lines there is no triangle to imply this.
    for x, y in permutations(others, 2):
        if not (at_least(echo[x, y], echo[x]) and at_least(echo[x, y], echo[y])
                and at_least(echo[y].after(echo[x]), echo[x, y])):
            return False
    return all(at_least(echo[y, z].after(echo[y].inverse()).after(echo[x, y]), echo[x, z])
               for x, y, z in permutations(others, 3))


def one_clock(rng):
    for shift in (-1, 0, 1):
        pair = {1: Map([(0, shift)])}
        assert conditions(pair, 2) == is_world(world_of(pair, 2), 2) == (shift >= 0)
    worlds = relations = made = changed = agree = 0
    for trial in range(40):
        n = 3 if trial % 4 else 4
        alpha = random_world(rng, n)
        assert is_world(alpha, n)
        echo = echoes(alpha, n)
        assert len(echo) == (n - 1) ** 2 and conditions(echo, n)
        back = world_of(echo, n)
        assert is_world(back, n)
        for x, y in permutations(range(1, n), 2):       # the same world in other clocks
            assert same(back[x, y], alpha[0, y].inverse().after(alpha[x, y]).after(alpha[0, x]))
        for _ in range(60):                             # the dictionary
            p, q = rng.sample(range(n), 2)
            s, t = F(rng.randint(-40, 40), 4), F(rng.randint(-40, 40), 4)
            direct = alpha[p, q](s) < t
            label = lambda line, clock: clock if line == 0 else alpha[0, line].inverse()(clock)
            a, b = label(p, s), label(q, t)
            if p == 0:
                told = a < b
            elif q == 0:
                told = echo[p](a) < b
            else:
                told = echo[p, q](a) < echo[q](b)
            assert told == direct
            relations += 1
        worlds += 1
        for _ in range(6):                              # change one echo
            other = dict(echo)
            key = rng.choice(sorted(other, key=str))
            bump = nudge(rng) if rng.random() < 0.7 else forward(rng)
            other[key] = bump.after(other[key]) if rng.random() < 0.5 else bump.inverse().after(other[key])
            holds = conditions(other, n)
            assert holds == is_world(world_of(other, n), n)
            changed += 1
            agree += holds
    for _ in range(40):                                 # four maps that obey the two conditions
        p, q = forward(rng), forward(rng)
        g = lowest(q.after(p), forward(rng).after(highest(p, q)))
        h = lowest(p.after(q), forward(rng).after(highest(p, q)))
        echo = {1: p, 2: q, (1, 2): g, (2, 1): h}
        assert conditions(echo, 3) and is_world(world_of(echo, 3), 3)
        late = dict(echo)
        late[1, 2] = Map([(0, 1)]).after(q.after(p))    # later than the two echoes in turn
        assert not conditions(late, 3) and not is_world(world_of(late, 3), 3)
        made += 1
    rest = 0
    for _ in range(20):                                 # at rest: the times round the closed routes
        d = {(p, q): F(rng.randint(2, 9), 4) for p, q in permutations(range(3), 2)}
        alpha = closure({**{k: Map([(0, v)]) for k, v in d.items()}, **{(p, p): IDENTITY for p in range(3)}}, 3)
        d = {k: alpha[k](F(0)) for k in d}
        echo = echoes(alpha, 3)
        assert same(echo[1], Map([(0, d[0, 1] + d[1, 0])])) and same(echo[2], Map([(0, d[0, 2] + d[2, 0])]))
        assert same(echo[1, 2], Map([(0, d[0, 1] + d[1, 2] + d[2, 0])]))
        assert same(echo[2, 1], Map([(0, d[0, 2] + d[2, 1] + d[1, 0])]))
        rest += 1
    print(f'one clock: {worlds} worlds of three and four lines give echo maps that obey the conditions and give '
          f'the world back; {relations} relations between events are the stated orders of echoes; of {changed} '
          f'changed sets of echoes, {agree} obey the conditions and exactly those are worlds; {made} sets of four '
          f'maps made to obey the two conditions are worlds; in {rest} worlds at rest the echoes are the times '
          f'round the closed routes')


# ---- worlds on a line, and patterns read off from chosen events

class Build:
    """Events of a world, and relations between them that are checked as they are added.
    A chain is the events of one line in the order of their clocks."""

    def __init__(self, world):
        self.world, self.events, self.relations = world, [], []

    def event(self, line, u):
        e = (line, F(u))
        assert self.world[line].holds(e[1]), e
        if e not in self.events:
            self.events.append(e)
        return e

    def arrival(self, e, line):
        return landing(self.world, e[0], line, e[1])

    def reaches(self, e, f):
        a = self.arrival(e, f[0])
        return a is not None and a < f[1]

    def refused(self, e, f):
        a = self.arrival(e, f[0])
        return a is None or a > f[1]

    def relate(self, kind, e, f):
        assert self.reaches(e, f) if kind == 'S' else self.refused(e, f), (kind, e, f)
        self.relations.append((kind, e, f))

    def along(self, kind, start, route, target):
        """Events on the lines of `route`.  'S': start and they and target each reach the
        next.  'N': none of them has reached the next."""
        step = F(1)
        while True:
            step /= 2
            assert step > F(1, 10 ** 12), (kind, start, route, target)
            path, fresh, ok = [start], [], True
            for line in route:
                a = self.arrival(path[-1], line)
                u = None if a is None else a + step if kind == 'S' else a - step
                if u is None or not self.world[line].holds(u) or (line, u) in self.events + fresh:
                    ok = False
                    break
                fresh.append((line, u))
                path.append((line, u))
            path.append(target)
            test = self.reaches if kind == 'S' else self.refused
            if ok and all(test(e, f) for e, f in zip(path, path[1:])):
                break
        self.events += fresh
        for e, f in zip(path, path[1:]):
            self.relate(kind, e, f)

    def between(self, start, early, late):
        """An event of the start's line after the relay along `early` and before the relay
        along `late`, with the events that show it."""
        low, high = echo(self.world, start, early), echo(self.world, start, late)
        assert low < high, (start, early, late, low, high)
        target = self.event(start[0], (low + high) / 2)
        self.along('S', start, early, target)
        self.along('N', start, late, target)
        return target

    def pattern(self):
        lines = sorted({e[0] for e in self.events})
        chains = [sorted(e for e in self.events if e[0] == line) for line in lines]
        return chains, list(self.relations)


def echo(world, start, route):
    """The clock at which a signal from `start`, passed on at once along the lines of
    `route`, returns to the line of start."""
    line, u = start
    for nxt in list(route) + [start[0]]:
        u = landing(world, line, nxt, u)
        assert u is not None
        line = nxt
    return u


def starts(build, clock):
    """One event on every line, none of which has reached another: line 0 at `clock`, and
    the others a little before its signal arrives."""
    step = F(1)
    while True:
        step /= 2
        first = [(0, F(clock))] + [(line, build.arrival((0, F(clock)), line) - step) for line in (1, 2)]
        if all(build.world[line].holds(u) for line, u in first) and \
                all(build.refused(e, f) for e, f in permutations(first, 2)):
            break
    for line, u in first:
        build.event(line, u)
    for e, f in permutations(first, 2):
        build.relate('N', e, f)
    return first


def roles(build, flash, second):
    """Shows that the loop from line 0 through 1 and 2 returns after the echo from 2
    alone, and after the echo from 1 alone."""
    build.between(build.event(0, flash), [2], [1, 2])
    build.between(build.event(0, second), [1], [1, 2])


def first_chain_is_first(build):
    chains, _ = build.pattern()
    return all(chain[0] in build.events[:3] for chain in chains)


def pair_and_third(k):
    """A at rest, B at rest half a unit away, C receding on the other side after passing A
    at time 0.  An echo of A from C returns at k times the time of the flash."""
    k = F(k)
    return [Part(straight(1, 0), 0), Part(straight(1, 1), 0), Part(straight(1 / k, 0), 0)]


def free_flight(kb, kc):
    """A passes B at time 0 and C at time 1, and the three are watched from then on."""
    kb, kc = F(kb), F(kc)
    return [Part(straight(1, 0), 1), Part(straight(kb, 0), 1), Part(straight(1 / kc, 1 - 1 / kc), 1)]


def from_one_event(kb, kc):
    kb, kc = F(kb), F(kc)
    return [Part(straight(1, 0), 0), Part(straight(kb, 0), 0), Part(straight(1 / kc, 0), 0)]


def spelled(sigma):
    """A and B at rest, a round trip between them takes 1.  The echo of A from C takes 5/2,
    except that in the j-th stretch of length 3 it falls to 9/5 (for 0) or rises to 16/5
    (for 1) and comes back."""
    knots = []
    for j, bit in enumerate(sigma):
        top = F(5, 2) + (F(7, 10) if bit else -F(7, 10))
        for t, rho in ((3 * j + F(9, 20), F(5, 2)), (3 * j + F(3, 2), top), (3 * j + F(51, 20), F(5, 2))):
            knots.append((t + rho, t))                  # C is met by the flash of time t and answers at t + rho
    return [Part(straight(1, 0)), Part(straight(1, 1)), Part(Line(knots, 1))]


def on_a_line(rng):
    worlds = {'a pair at rest and a third receding': pair_and_third(3), 'free flight': free_flight(2, 3),
              'from one event': from_one_event(4, 2), 'a spelled sequence': spelled((0, 1, 1))}
    loops = placements = 0
    for name, world in worlds.items():
        assert lawful(world), name
        for _ in range(20):                             # loops of the middle part and of the outer parts
            a = (0, F(rng.randint(41, 200), 20))
            assert echo(world, a, [1, 2]) == echo(world, (0, echo(world, a, [1])), [2])
            assert echo(world, a, [2, 1]) == echo(world, (0, echo(world, a, [2])), [1])
            b, c = (1, a[1]), (2, a[1] + 3)
            assert echo(world, b, [0, 2]) == echo(world, b, [2, 0]) == echo(world, b, [2])
            assert echo(world, c, [0, 1]) == echo(world, c, [1, 0]) == echo(world, c, [1])
            loops += 1
        build = Build(world)
        starts(build, F(5, 4) if world[0].lo is not None else F(-20))
        roles(build, F(10), F(14))
        assert first_chain_is_first(build)
        chains, relations = build.pattern()
        assert occurs(chains, relations, world, lines=[0, 1, 2])
        for place in product(range(3), repeat=3):
            if place not in ((0, 1, 2), (0, 2, 1)):
                assert not occurs(chains, relations, world, lines=list(place)), (name, place)
            placements += 1
    print(f'on a line: in {len(worlds)} worlds the loops of the middle part are its two echoes in turn and the '
          f'loops of an outer part are its echo from the far part ({loops} flashes); a pattern of '
          f'{len(build.events)} events occurs for none of the 25 ways to put its chains on lines that do not '
          f'put the first chain on the middle line and the others on the two outer lines ({placements} placements)')


# ---- a pair at rest and a third part in free flight

def threshold(world, a, b, faster, guarded):
    """The pattern that shows b K > a (faster) or b K < a for the echo factor K of line 2:
    one flash y of line 0, relayed b times by line 1 and then once by line 2, against
    relayed once by line 2 and then a times by line 1."""
    build = Build(world)
    if guarded:
        starts(build, F(5, 4))
        roles(build, F(10), F(14))
        build.between(build.event(0, F(18)), [2, 0, 1], [1, 0, 2])      # line 1 is the one at rest
    y = build.event(0, F(40))
    slow, fast = [1, 0] * b + [2], [2, 0] + [1, 0] * (a - 1) + [1]
    build.between(y, fast, slow) if faster else build.between(y, slow, fast)
    assert not guarded or first_chain_is_first(build)
    return build.pattern()


def third_part(show_it):
    speeds = [F(5, 4), F(3, 2), F(9, 5), 2, F(11, 5), F(5, 2), 3, 4]
    short = threshold(pair_and_third(3), 2, 1, True, False)
    events = sum(len(chain) for chain in short[0])
    assert events == 10 and len(short[1]) == 10
    for k in speeds:
        assert occurs(*short, pair_and_third(k)) == (k > 2), k
    cases = 0
    for a, b in ((2, 1), (3, 2), (5, 2), (3, 1)):
        for faster in (True, False):
            source = next(k for k in (speeds if faster else reversed(speeds)) if (b * k > a) == faster and b * k != a)
            pattern = threshold(pair_and_third(source), a, b, faster, True)
            for k in speeds:
                expect = b * k > a if faster else b * k < a
                assert occurs(*pattern, pair_and_third(k)) == expect, (a, b, faster, k)
                cases += 1
    always = [Part(straight(1, 0)), Part(straight(1, 1))]
    assert all(occurs(*short, always + [Part(straight(1 / F(k), 0))]) for k in speeds)   # watched for all time
    program = program_of(*short)
    print(f'a pair at rest and a third part: a pattern of {events} events, a program of {size(program)} operations, '
          f'occurs exactly when the echo factor of the third part is above 2, that is when it recedes faster '
          f'than a third of the signal speed ({len(speeds)} speeds, lines not named, watched after the pass; watched '
          f'for all time it occurs at every speed); with the pattern that names the lines, {cases} cases of the '
          f'thresholds 2, 3/2, 5/2 and 3 from both sides are as stated')
    if show_it:
        show('faster than a third of the signal speed: thread 0 on the part that flashes, 1 on its partner at rest, 2 on the third part', program)


# ---- free flight

class Affine:
    def __init__(self, slope, shift):
        self.slope, self.shift = F(slope), F(shift)

    def __call__(self, x):
        return self.slope * x + self.shift

    def after(self, f):
        return Affine(self.slope * f.slope, self.slope * f.shift + self.shift)

    def inverse(self):
        return Affine(1 / self.slope, -self.shift / self.slope)


def word_map(word, kb, kc):
    """The word as a map: letters P, Q and p, q for the inverses, the last letter first."""
    letter = {'P': Affine(kb, 0), 'Q': Affine(kc, 1 - F(kc))}
    letter.update({'p': letter['P'].inverse(), 'q': letter['Q'].inverse()})
    f = Affine(1, 0)
    for c in word:                                      # so the last letter is applied first
        f = f.after(letter[c])
    return f


def invert(word):
    return word[::-1].swapcase()


COMMUTATOR = 'PQpq'


def word_of(coefficients):
    """A word that shifts by the commutator's shift times the sum of c * kb^i * kc^j."""
    word = ''
    for (i, j), c in coefficients.items():
        piece = 'P' * i + 'Q' * j + (COMMUTATOR if c > 0 else invert(COMMUTATOR)) + 'q' * j + 'p' * i
        word += piece * abs(c)
    return word


def word_system(word):
    """Flashes z_0 ... z_r of line 0, each on a chain of its own, with z_{i-1} after the
    i-th letter applied to z_i, and z_0 before z_r.  Returns chains, relations, lines."""
    r = len(word)
    chains, lines, relations = [[('z', i)] for i in range(r + 1)], [0] * (r + 1), []
    for i, c in enumerate(word, start=1):
        aux = ('f', i)
        chains.append([aux])
        lines.append(1 if c in 'Pp' else 2)
        if c in 'PQ':
            relations += [('S', ('z', i), aux), ('S', aux, ('z', i - 1))]
        else:
            relations += [('N', ('z', i - 1), aux), ('N', aux, ('z', i))]
    relations.append(('S', ('z', 0), ('z', r)))
    return chains, relations, lines


def word_pattern(world, word, kb, kc, x):
    """The same with the lines not named: events of `world` that show the word applied to
    x falls below x, with the events that fix which line is which."""
    build = Build(world)
    starts(build, F(5, 4))
    roles(build, F(4), F(6))
    build.between(build.event(0, F(8)), [2, 0, 1], [1, 0, 2])           # line 1 was passed first
    letter = {'P': Affine(kb, 0), 'Q': Affine(kc, 1 - F(kc))}
    letter.update({'p': letter['P'].inverse(), 'q': letter['Q'].inverse()})
    room = F(1)
    while True:
        room /= 2
        z = [F(x)]
        for c in reversed(word):
            z.append(letter[c](z[-1]) + room)
        if z[-1] < z[0] and len(set(z)) == len(z):
            break
    z.reverse()                                         # z[i-1] is above the i-th letter applied to z[i]
    flashes = [build.event(0, u) for u in z]
    for i, c in enumerate(word, start=1):
        line = 1 if c in 'Pp' else 2
        if c in 'PQ':
            build.along('S', flashes[i], [line], flashes[i - 1])
        else:
            build.along('N', flashes[i - 1], [line], flashes[i])
    build.relate('S', flashes[0], flashes[-1])
    assert first_chain_is_first(build)
    return build.pattern()


def flight(rng):
    grid = [(F(3, 2), F(3, 2)), (F(3, 2), 3), (2, F(3, 2)), (2, 2), (F(5, 2), 2), (F(5, 2), 4), (3, F(7, 4)), (F(7, 4), F(5, 2))]
    for kb, kc in grid:
        world = free_flight(kb, kc)
        assert lawful(world)
        for _ in range(10):                             # the echoes of the middle part
            s = F(rng.randint(21, 200), 20)
            assert echo(world, (0, s), [1]) == kb * s and echo(world, (0, s), [2]) == 1 + kc * (s - 1)
        shift = word_map(COMMUTATOR, kb, kc)
        assert shift.slope == 1 and shift.shift == (kb - 1) * (1 - kc) < 0
    for kb, kc in grid + [(F(11, 10), F(6, 5)), (F(5, 4), F(11, 10)), (F(6, 5), F(3, 2))]:
        world = free_flight(kb, kc)                     # one flash, two relays with three visits to B and two to C
        for s in (F(3), F(17, 2), F(40)):
            first = echo(world, (0, s), [2, 0, 1, 0, 1, 0, 1, 0, 2])
            second = echo(world, (0, s), [1, 0, 2, 0, 2, 0, 1, 0, 1])
            assert (first > second) == (kb + 1 > kc * kb ** 2) and (first < second) == (kb + 1 < kc * kb ** 2)
    polynomials = {
        '2 - x': {(0, 0): 2, (1, 0): -1}, '2 - y': {(0, 0): 2, (0, 1): -1}, 'x - y': {(1, 0): 1, (0, 1): -1},
        '3 - 2x': {(0, 0): 3, (1, 0): -2}, 'xy - 4': {(1, 1): 1, (0, 0): -4}, '2y - x - 2': {(0, 1): 2, (1, 0): -1, (0, 0): -2},
    }
    value = lambda q, kb, kc: sum(c * F(kb) ** i * F(kc) ** j for (i, j), c in q.items())
    named = free = positive = 0
    for name, q in polynomials.items():
        word = word_of(q)
        for kb, kc in grid:
            f = word_map(word, kb, kc)
            assert f.slope == 1 and f.shift == (kb - 1) * (1 - kc) * value(q, kb, kc)
            chains, relations, lines = word_system(word)
            assert (occurs(chains, relations, free_flight(kb, kc), lines=lines)) == (value(q, kb, kc) > 0), (name, kb, kc)
            named += 1
            positive += value(q, kb, kc) > 0
    for name in ('2 - x', 'x - y'):                     # lines not named
        q = polynomials[name]
        word = word_of(q)
        kb, kc = next(k for k in grid if value(q, *k) > 0)
        pattern = word_pattern(free_flight(kb, kc), word, kb, kc, 60)
        assert occurs(*pattern, free_flight(kb, kc))
        for other in grid:
            if value(q, *other) <= 0:
                assert not occurs(*pattern, free_flight(*other)), (name, other)
                free += 1
    print(f'free flight: the echoes of the middle part are x -> kb x and x -> 1 + kc (x - 1) in {len(grid)} worlds; '
          f'for {len(polynomials)} polynomials the word shifts by (kb - 1)(1 - kc) times the polynomial, and its '
          f'system of flashes has a solution exactly when the polynomial is positive ({named} cases, {positive} '
          f'positive); with the lines not named, a pattern from one world occurs in no world where the '
          f'polynomial is not positive ({free} cases)')


def one_event(rng):
    same_ratio = [from_one_event(4, 2), from_one_event(9, 3), [Part(straight(1, 0)), Part(straight(1, 4)), Part(straight(1, -2))]]
    other = from_one_event(4, 3)
    patterns = [copied_pattern(rng, world, count=rng.randint(2, 4)) for world in same_ratio + [other] for _ in range(10)]
    for m, n in ((1, 3), (2, 3), (2, 5), (3, 5), (3, 7)):      # m echoes from B against n echoes from C
        for world in same_ratio + [other]:
            build = Build(world)
            y = build.event(0, F(5))
            via_b, via_c = [1, 0] * (m - 1) + [1], [2, 0] * (n - 1) + [2]
            if echo(world, y, via_b) < echo(world, y, via_c):
                build.between(y, via_b, via_c)
            else:
                build.between(y, via_c, via_b)
            patterns.append(build.pattern())
    for world in same_ratio:                            # from C: five echoes from A return before two from B
        build = Build(world)
        starts(build, F(5, 4))                          # three different lines
        build.between(build.event(2, F(5)), [0, 2] * 4 + [0], [1, 2, 1])
        assert first_chain_is_first(build)
        patterns.append(build.pattern())
        assert not occurs(*patterns[-1], other)          # in no placement: there the ratio is at most 2.27
    build = Build(other)                                # two echoes from C return after one from B
    build.between(build.event(0, F(5)), [1], [2, 0, 2])
    patterns.append(build.pattern())
    yes = split = 0
    for chains, relations in patterns:
        answers = [occurs(chains, relations, world) for world in same_ratio]
        assert len(set(answers)) == 1, (chains, relations, answers)
        yes += answers[0]
        split += answers[0] != occurs(chains, relations, other)
    assert split > 0 and occurs(*patterns[-1], other, lines=[0, 1, 2])
    assert not any(occurs(*patterns[-1], world, lines=[0, 1, 2]) for world in same_ratio)
    print(f'from one event: parts with echo factors 4 and 2, parts with 9 and 3, and points at rest at distances '
          f'2 and 1 give the same answers on {len(patterns)} patterns ({yes} occur); parts with factors 4 and 3 '
          f'differ on {split} of them')


# ---- a sequence of zeros and ones

def word_events(word):
    """The pattern of a word, read off in the world that spells exactly this word."""
    world = spelled(word)
    build = Build(world)
    starts(build, F(-20))
    roles(build, F(-16), F(-12))
    build.between(build.event(0, F(-8)), [1], [2])       # line 1 answers first: it is the partner at rest
    flashes = [build.event(0, 3 * j + F(3, 2)) for j in range(len(word))]
    for bit, x in zip(word, flashes):
        if bit:
            build.between(x, [1, 0, 1, 0, 1], [2])       # the echo from C takes more than three round trips
        else:
            build.between(x, [2], [1, 0, 1])             # ... less than two
    for x, nxt in zip(flashes, flashes[1:]):             # the next flash is two to four round trips later
        build.along('S', x, [1, 0, 1], nxt)
        build.along('N', x, [1, 0, 1, 0, 1, 0, 1], nxt)
    assert first_chain_is_first(build)
    return build.pattern()


def occurs_in(word, sigma):
    return any(tuple(sigma[i:i + len(word)]) == tuple(word) for i in range(len(sigma) - len(word) + 1))


def sequences(show_it):
    words = [w for size_ in (1, 2) for w in product((0, 1), repeat=size_)] + [(0, 1, 0), (1, 1, 0)]
    sigmas = [s for size_ in (1, 2, 3) for s in product((0, 1), repeat=size_)] + [(0, 1, 1, 0), (1, 0, 1, 0, 0)]
    cases = yes = 0
    for sigma in sigmas:
        world = spelled(sigma)
        assert lawful(world)
        for t in range(-40, 3 * len(sigma) * 20 + 40):   # the echo from C and the speed of C
            s = F(t, 20)
            back, later = echo(world, (0, s), [2]), echo(world, (0, s + F(1, 20)), [2])
            assert F(9, 5) <= back - s <= F(16, 5) and F(1, 3) <= (later - back) * 20 <= F(5, 3)
    for word in words:
        pattern = word_events(word)
        for sigma in sigmas:
            assert occurs(*pattern, spelled(sigma)) == occurs_in(word, sigma), (word, sigma)
            cases += 1
            yes += occurs_in(word, sigma)
    sizes = sorted({sum(len(c) for c in word_events(w)[0]) for w in words})
    print(f'sequences: the pattern of a word occurs in the world of a sequence exactly when the word occurs in '
          f'the sequence, with the lines not named ({len(words)} words, {len(sigmas)} sequences, {cases} cases, '
          f'{yes} occur); the patterns have {sizes[0]} to {sizes[-1]} events; C moves at no more than half '
          f'the signal speed')


def main():
    show_it = '--show' in sys.argv
    rng = random.Random(29)
    one_clock(rng)
    on_a_line(rng)
    third_part(show_it)
    flight(rng)
    one_event(rng)
    sequences(show_it)
    print('all checks passed')


if __name__ == '__main__':
    main()
