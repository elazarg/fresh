"""What passes show: which part is between the other two, and in what order.  (PASSES.md)

Checked here:

  * the middle: for parts in free flight, a pair at rest with a third part, and parts
    that wander and pass one another many times, both relays from an event are slower
    than the direct signals exactly when the two other lines are on opposite sides;
  * the order of the middles: in worlds of wandering parts, the pattern of a word occurs
    on named lines exactly when the word can be read, in order, from the sequence of
    parts that take the middle place;
  * free flight watched for all time: the middle part changes as stated; the pattern
    "X between, then Y between, then X between" occurs only with X on the part of
    middle velocity, before its first pass and after its last; with that pattern in
    front, the patterns of ECHOES.md occur in no world where their polynomial is not
    positive; a world and the same world run backwards are told apart;
  * a pair at rest and a third part watched for all time: one pattern of 20 events, a
    program of 58 operations, occurs exactly when the third part recedes faster than a
    third of the signal speed; other thresholds from both sides; the two wrong
    placements that the short pattern leaves open never satisfy its last condition;
  * four parts in free flight: the echoes after the last pass, the flashes that compare
    the shifts of two commutators, and a pattern with no line named that occurs only
    where some placement of its chains satisfies its conditions.

Run:  .venv/bin/python -B observation/physical-memory/pass_check.py [--show]
"""
import random
import sys
from fractions import Fraction as F
from itertools import permutations, product

from echo_check import Affine, Build, echo, free_flight, word_of, word_pattern
from horizon_check import Part, landing, occurs
from pattern_check import Line, program_of, show, size, straight


# ---- worlds watched for all time.  A line is v = f(u) in the coordinates u = t - x, v = t + x.

def flight(kb, kc):
    """A has the middle velocity.  It passes B at clock 0 and C at clock 1."""
    kb, kc = F(kb), F(kc)
    return [Part(straight(1, 0)), Part(straight(kb, 0)), Part(straight(1 / kc, 1 - 1 / kc))]


def pair(k):
    """A and B at rest, half a unit apart.  C passes B and then A, at clock 0 of A."""
    return [Part(straight(1, 0)), Part(straight(1, 1)), Part(straight(1 / F(k), 0))]


def one_event(kb, kc):
    return [Part(straight(1, 0)), Part(straight(F(kb), 0)), Part(straight(1 / F(kc), 0))]


def rest(left, right):
    return [Part(straight(1, 0)), Part(straight(1, 2 * F(right))), Part(straight(1, -2 * F(left)))]


def wandering(rng, knots=7):
    """Line 0 is straight.  Lines 1 and 2 wander across it and across one another.
    Returns the world and the points where two lines meet."""
    while True:
        offsets = [[F(0)] * knots,
                   [F(rng.choice((-3, -1, 1, 3)), 8) for _ in range(knots)],
                   [F(rng.choice((-3, -2, -1, 1, 2, 3)), 7) for _ in range(knots)]]
        world = [Part(Line([(F(m), m + d) for m, d in enumerate(row)], 1)) for row in offsets]
        meet = set()
        for i, j in ((0, 1), (0, 2), (1, 2)):
            for m in range(knots - 1):
                a, b = offsets[i][m] - offsets[j][m], offsets[i][m + 1] - offsets[j][m + 1]
                if a * b < 0:
                    meet.add(m + a / (a - b))
        if all(len({p.value(u) for p in world}) >= 2 for u in meet):     # never all three at one event
            return world, sorted(meet)


def middle(world, u):
    """The line that is between the other two on the signal with coordinate u."""
    order = sorted(range(3), key=lambda i: world[i].value(F(u)))
    values = [world[i].value(F(u)) for i in order]
    return order[1] if values[0] < values[1] < values[2] else None


def middles(world, meet):
    """The parts that take the middle place, in order."""
    cuts = [meet[0] - 1] + [(a + b) / 2 for a, b in zip(meet, meet[1:])] + [meet[-1] + 1] if meet else [F(0)]
    word = []
    for u in cuts:
        m = middle(world, u)
        if m is not None and word[-1:] != [m]:
            word.append(m)
    return word


def read_in_order(word, sequence):
    """Can the word be read from the sequence, in order, a letter of the sequence serving
    for any number of equal letters of the word in a row?"""
    rest_of = iter(sequence)
    squeezed = [c for k, c in enumerate(word) if k == 0 or word[k - 1] != c]
    return all(any(c == d for d in rest_of) for c in squeezed)


# ---- the middle

def slower(world, line, u, via, to):
    """Is the relay from the event of `line` at u through `via` to `to` later than the direct signal?"""
    return landing(world, via, to, landing(world, line, via, u)) > landing(world, line, to, u)


def is_between(world, line, u, others=None):
    j, k = others or [x for x in range(3) if x != line]
    return slower(world, line, u, j, k) and slower(world, line, u, k, j)


def between_others(build, f, others=None):
    """Four events that show: at f the two other lines are on opposite sides.  For each
    of them, f has reached an event c of the other that the relay through it has not:
    f has not reached b, and b has not reached c."""
    j, k = others or [x for x in range(3) if x != f[0]]
    for via, to in ((j, k), (k, j)):
        arrives, direct = build.arrival(f, via), build.arrival(f, to)
        assert landing(build.world, via, to, arrives) > direct, (f, via, to)
        step = F(1)
        while True:
            step /= 2
            b = (via, arrives - step)
            c = (to, (direct + landing(build.world, via, to, arrives - step)) / 2)
            if build.refused(f, b) and build.refused(b, c) and build.reaches(f, c) and not {b, c} & set(build.events):
                break
        build.event(*b)
        build.event(*c)
        build.relate('N', f, b)
        build.relate('N', b, c)
        build.relate('S', f, c)


def named_word(word):
    """The pattern of a word with every event on a chain of its own and the lines named:
    an event f_i of line word[i] between the two others, and f_i reaches f_{i+1}."""
    chains, lines, relations = [], [], []
    for i, line in enumerate(word):
        chains.append([('f', i)])
        lines.append(line)
        j, k = [x for x in range(3) if x != line]
        for via, to in ((j, k), (k, j)):
            b, c = ('b', i, via), ('c', i, to)
            chains += [[b], [c]]
            lines += [via, to]
            relations += [('N', ('f', i), b), ('N', b, c), ('S', ('f', i), c)]
    relations += [('S', ('f', i), ('f', i + 1)) for i in range(len(word) - 1)]
    return chains, relations, lines


def the_middle(rng):
    worlds = [(flight(2, 3), [0, 1, 2, 0]), (flight(F(3, 2), F(5, 4)), [0, 1, 2, 0]), (flight(4, F(6, 5)), [0, 1, 2, 0]),
              (pair(3), [1, 2, 0]), (pair(F(3, 2)), [1, 2, 0]), (one_event(4, 3), [0]), (rest(1, 2), [0])]
    events = 0
    for world, expected in worlds:
        seen = []
        for n in range(-300, 300):
            u = F(n, 37) + F(1, 1000)
            m = middle(world, u)
            for line in range(3):
                assert is_between(world, line, u) == (m == line), (line, u)
                events += 1
            if seen[-1:] != [m]:
                seen.append(m)
        assert seen == expected, (seen, expected)
    wander, longest = [], 0
    for n in range(16):
        world, meet = wandering(rng, knots=2 + n % 5)
        sequence = middles(world, meet)
        longest = max(longest, len(sequence))
        cuts = [meet[0] - 1] + [(a + b) / 2 for a, b in zip(meet, meet[1:])] + [meet[-1] + 1] if meet else [F(0)]
        for u in cuts + [c + F(1, 97) for c in cuts]:
            m = middle(world, u)
            for line in range(3):
                assert is_between(world, line, u) == (m == line), (line, u)
                events += 1
        wander.append((world, sequence))
    cases = found = 0
    short = [list(w) for n in (1, 2, 3) for w in product(range(3), repeat=n)]
    for world, sequence in wander + worlds[:1] + worlds[3:4] + worlds[5:]:
        words = short if len(sequence) <= 4 else [[rng.randrange(3) for _ in range(rng.randint(2, 5))] for _ in range(10)]
        for word in words:
            chains, relations, lines = named_word(word)
            expect = read_in_order(word, sequence)
            assert occurs(chains, relations, world, lines=lines) == expect, (word, sequence)
            cases += 1
            found += expect
    print(f'the middle: at {events} events of {len(worlds) + len(wander)} worlds both relays are slower than the direct '
          f'signals exactly when the line is between the other two; in free flight the middle part changes as '
          f'stated; in these worlds and in {len(wander)} worlds of wandering parts, where the middle place is taken '
          f'up to {longest} times, the pattern of a word occurs exactly when the word can be read in order from the '
          f'parts that take the middle place ({cases} words, {found} occur)')


# ---- free flight through the passes

def anchor(build, moments):
    """Events at the given moments, each between the other two lines and each reaching the next."""
    events = [build.event(line, u) for line, u in moments]
    for e in events:
        between_others(build, e)
    for e, f in zip(events, events[1:]):
        build.relate('S', e, f)
    return events


def flight_anchor(build, kb, kc):
    """A is between before its first pass, B is between after it, A is between after its last pass."""
    return anchor(build, [(0, F(-2)), (1, (F(kc) - 1) / (F(kb) * F(kc) - 1) / 2), (0, F(3))])


def anchored_word(kb, kc, word, x):
    """The pattern of ECHOES.md for a word, in the world watched for all time, behind the anchor."""
    kb, kc = F(kb), F(kc)
    build = Build(flight(kb, kc))
    flight_anchor(build, kb, kc)
    build.between(build.event(0, F(8)), [2, 0, 1], [1, 0, 2])           # line 1 was passed first
    letter = {'P': Affine(kb, 0), 'Q': Affine(kc, 1 - kc)}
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
    return build.pattern()


def cut(world, lo=None, hi=None):
    return [Part(world[0].line, lo, hi)] + world[1:]


def free_flight_for_all_time():
    grid = [(F(3, 2), F(3, 2)), (F(3, 2), 3), (2, F(3, 2)), (2, 2), (F(5, 2), 2), (F(5, 2), 4), (3, F(7, 4)),
            (F(7, 4), F(5, 2)), (F(3, 2), 2)]
    others = [pair(3), pair(F(3, 2)), one_event(4, 3), rest(1, 2)]
    for kb, kc in grid[:4]:
        world = flight(kb, kc)
        build = Build(world)
        flight_anchor(build, kb, kc)
        chains, relations = build.pattern()
        assert sum(map(len, chains)) == 15 and len(relations) == 20
        for target in grid:
            where = occurs(chains, relations, flight(*target), want_model=True)
            assert where is not None and where[0][0] == 0, target         # only with its first chain on A
            assert not occurs(chains, relations, cut(flight(*target), hi=1))      # not before the last pass of A
            assert not occurs(chains, relations, cut(flight(*target), lo=0))      # not after the first pass of A
        assert not any(occurs(chains, relations, world) for world in others)
    build = Build(pair(3))
    anchor(build, [(1, F(-7)), (2, F(-3, 4)), (0, F(5))])               # B between, then C, then A
    three = build.pattern()
    assert all(occurs(*three, flight(*k)) for k in grid) and occurs(*three, pair(F(3, 2)))
    assert not occurs(*three, one_event(4, 3)) and not occurs(*three, rest(1, 2))
    polynomials = {'2 - x': {(0, 0): 2, (1, 0): -1}, '2 - y': {(0, 0): 2, (0, 1): -1}, 'x - y': {(1, 0): 1, (0, 1): -1}}
    value = lambda q, kb, kc: sum(c * F(kb) ** i * F(kc) ** j for (i, j), c in q.items())
    refused = loose = 0
    for name, q in polynomials.items():
        word = word_of(q)
        kb, kc = next(k for k in grid if value(q, *k) > 0)
        pattern = anchored_word(kb, kc, word, 60)
        assert occurs(*pattern, flight(kb, kc))
        plain = word_pattern(free_flight(kb, kc), word, kb, kc, 60)     # the pattern of ECHOES.md, no anchor
        for other in grid:
            if value(q, *other) <= 0:
                assert not occurs(*pattern, flight(*other)), (name, other)
                refused += 1
                loose += occurs(*plain, flight(*other))
    backwards = anchored_word(2, F(3, 2), word_of(polynomials['x - y']), 60)
    assert occurs(*backwards, flight(2, F(3, 2))) and not occurs(*backwards, flight(F(3, 2), 2))
    print(f'free flight for all time: the pattern "A between, B between, A between" has 15 events and occurs in '
          f'{len(grid)} worlds only with its first chain on the part of middle velocity, not if that part is '
          f'watched only before its last pass or only after its first, and not for a pair at rest with a third '
          f'part, for parts at rest or for parts from one event; behind it, patterns of 3 polynomials occur in no '
          f'world where the polynomial is not positive ({refused} cases; without it {loose} of them occur); a world '
          f'with echo factors 2 and 3/2 and the same world run backwards are told apart')


# ---- a pair at rest and a third part, watched for all time

def speed_test(k, a, b, faster, full):
    """Behind an anchor, one flash y of line 0: relayed b times by line 1 and then by line
    2, against relayed by line 2 and then a times by line 1.  Returns the pattern and,
    for every event, the number of the block that it belongs to."""
    k = F(k)
    build = Build(pair(k))
    crossing = -k / (k - 1)                             # where C passes B
    moments = [(1, crossing - 5), (2, crossing / 2), (0, F(5))] if full else [(1, crossing - 5), (0, F(5))]
    block, done = {}, 0
    for n, moment in enumerate(moments):
        e = build.event(*moment)
        between_others(build, e)
        block.update({x: n for x in build.events[done:]})
        done = len(build.events)
    for (l1, u1), (l2, u2) in zip(moments, moments[1:]):
        build.relate('S', (l1, F(u1)), (l2, F(u2)))
    y = build.event(0, F(40))
    slow, fast = [1, 0] * b + [2], [2, 0] + [1, 0] * (a - 1) + [1]
    build.between(y, fast, slow) if faster else build.between(y, slow, fast)
    block.update({x: len(moments) for x in build.events[done:]})
    return build.pattern(), block


def pair_for_all_time(show_it):
    speeds = [F(5, 4), F(3, 2), F(9, 5), 2, F(11, 5), F(5, 2), 3, 4]
    (chains, relations), block = speed_test(3, 2, 1, True, False)
    events = sum(map(len, chains))
    program = program_of(chains, relations)
    assert events == 20 and size(program) == 58
    for chain in chains:                                # the blocks follow one another on every chain
        assert [block[e] for e in chain] == sorted(block[e] for e in chain)
    for k in speeds:
        assert occurs(chains, relations, pair(k)) == (k > 2), k
    cases = 0
    for a, b in ((2, 1), (3, 2), (5, 2), (3, 1)):
        for faster in (True, False):
            source = next(k for k in (speeds if faster else reversed(speeds)) if (b * k > a) == faster and b * k != a)
            pattern, _ = speed_test(source, a, b, faster, True)
            for k in speeds:
                assert occurs(*pattern, pair(k)) == (b * k > a if faster else b * k < a), (a, b, faster, k)
                cases += 1
    wrong = 0
    for k in speeds:                                    # the two other placements of the short pattern
        world, crossing = pair(k), -k / (k - 1)
        for n in range(1, 60):
            u = F(n, 7)                                 # first chain on A after its pass, second on C, third on B
            assert echo(world, (0, u), [2, 0, 1]) <= echo(world, (0, u), [1, 0, 2, 0, 2])
            w = crossing + F(n, 9)                      # first chain on C after it passed B, second on B, third on A
            assert echo(world, (2, w), [1, 2, 0]) <= echo(world, (2, w), [0, 2, 1, 2, 1])
            assert (echo(world, (0, u), [1, 0, 2]) > echo(world, (0, u), [2, 0, 1, 0, 1])) == (k > 2)
            wrong += 2
    print(f'a pair at rest and a third part for all time: a pattern of {events} events, a program of {size(program)} '
          f'operations, occurs exactly when the third part recedes faster than a third of the signal speed '
          f'({len(speeds)} speeds, lines not named); its blocks follow one another on every chain; with the longer '
          f'anchor the thresholds 2, 3/2, 5/2 and 3 from both sides are as stated ({cases} cases); in the two other '
          f'placements the last condition fails at {wrong} flashes')
    if show_it:
        show('faster than a third of the signal speed, for all time: thread 0 on the part that flashes, 1 on its partner at rest, 2 on the third part', program)


# ---- four parts in free flight

def fleet(others, lo=None):
    """Line 0 is at rest and its clock is the coordinate.  Every other part passes it at
    the clock c with echo factor k, to the right or to the left."""
    return [Part(straight(1, 0), lo)] + [Part(Line([(F(c), F(c))], F(k) if right else 1 / F(k)), lo)
                                         for k, c, right in others]


def seen_from(world, base):
    """For every other line, its echo factor for the base and the clock of the base at their pass."""
    def straight_line(part):
        (u, v), = part.line.knots
        return part.line.first, u, v
    mb, ub, vb = straight_line(world[base])
    seen = {}
    for j, part in enumerate(world):
        if j != base:
            m, u, v = straight_line(part)
            seen[j] = (max(m / mb, mb / m), (v - vb + mb * ub - m * u) / (mb - m))
    return seen


def commutator_shift(seen, j, l):
    """The echo from j after the echo from l, less the two in the other order."""
    return (seen[j][0] - 1) * (1 - seen[l][0]) * (seen[l][1] - seen[j][1])


def ratio_word(a, b):
    """Shifts by a times the commutator of the echoes from 1 and 2, less b times that of 1 and 3.
    The first letter is applied last.  A letter is a line and whether its echo is taken forwards."""
    return [(1, True), (2, True), (1, False), (2, False)] * a + [(3, True), (1, True), (3, False), (1, False)] * b


def named_system(word):
    """Flashes z_0 ... z_r of line 0, each on a chain of its own, with z_{i-1} after the
    i-th letter applied to z_i, and z_0 before z_r."""
    r = len(word)
    chains, lines, relations = [[('z', i)] for i in range(r + 1)], [0] * (r + 1), []
    for i, (line, forward) in enumerate(word, start=1):
        aux = ('f', i)
        chains.append([aux])
        lines.append(line)
        if forward:
            relations += [('S', ('z', i), aux), ('S', aux, ('z', i - 1))]
        else:
            relations += [('N', ('z', i - 1), aux), ('N', aux, ('z', i))]
    relations.append(('S', ('z', 0), ('z', r)))
    return chains, relations, lines


def fleet_pattern(world, a, b):
    """With no line named: line 0 has passed the three others, the passes of 1, 2 and 3
    came in that order, and the word of a and b applied to a flash falls below it."""
    seen = seen_from(world, 0)
    build = Build(world)
    early, late = min(c for _, c in seen.values()) - 2, max(c for _, c in seen.values()) + 2
    f1, f3 = build.event(0, early), build.event(0, late)
    for other in (2, 3):                                # 0 between 1 and other, then 1 between, then 0 again
        g = next((1, F(n, 16)) for n in range(-400, 400)
                 if is_between(world, 1, F(n, 16), [0, other]) and build.reaches(f1, (1, F(n, 16))) and build.reaches((1, F(n, 16)), f3))
        build.event(*g)
        between_others(build, f1, [1, other])
        between_others(build, g, [0, other])
        between_others(build, f3, [1, other])
        build.relate('S', f1, g)
        build.relate('S', g, f3)
    for n, (j, l) in enumerate(((1, 2), (1, 3), (2, 3))):
        build.between(build.event(0, late + 2 + 3 * n), [l, 0, j], [j, 0, l])    # j was passed before l
    maps = {j: Affine(k, c * (1 - k)) for j, (k, c) in seen.items()}
    word = ratio_word(a, b)
    room = F(1)
    while True:
        room /= 2
        z = [F(80)]
        for line, forward in reversed(word):
            z.append((maps[line] if forward else maps[line].inverse())(z[-1]) + room)
        if z[-1] < z[0] and len(set(z)) == len(z):
            break
    z.reverse()
    flashes = [build.event(0, u) for u in z]
    for i, (line, forward) in enumerate(word, start=1):
        if forward:
            build.along('S', flashes[i], [line], flashes[i - 1])
        else:
            build.along('N', flashes[i - 1], [line], flashes[i])
    build.relate('S', flashes[0], flashes[-1])
    return build.pattern()


def some_placement(world, a, b):
    """Is there a placement of the four chains for which the conditions of the pattern hold?"""
    slope = [part.line.first for part in world]
    for x, y1, y2, y3 in permutations(range(4)):
        if all(min(slope[y1], slope[y]) < slope[x] < max(slope[y1], slope[y]) for y in (y2, y3)):
            seen = seen_from(world, x)
            if all(commutator_shift(seen, j, l) < 0 for j, l in ((y1, y2), (y1, y3), (y2, y3))) and \
                    a * commutator_shift(seen, y1, y2) - b * commutator_shift(seen, y1, y3) < 0:
                return True
    return False


def four_parts():
    def world_of(c3, lo=None):
        return fleet([(2, 0, False), (3, 1, True), (F(3, 2), c3, True)], lo)
    moments = [F(3, 2), 2, 3, F(7, 2), F(9, 2), 5, 6]
    echoes = named = 0
    for c3 in moments:
        world = world_of(c3)
        for base in range(4):
            seen = seen_from(world, base)
            last = max(c for _, c in seen.values())
            for j, (k, c) in seen.items():
                for n in (1, 5, 30):
                    assert echo(world, (base, last + n), [j]) == c + k * (last + n - c)
                    echoes += 1
        seen = seen_from(world, 0)
        for a, b in ((1, 1), (1, 2), (2, 1)):
            shift = a * commutator_shift(seen, 1, 2) - b * commutator_shift(seen, 1, 3)
            assert shift == -2 * F(a) + F(b) * c3 / 2
            chains, relations, lines = named_system(ratio_word(a, b))
            assert occurs(chains, relations, world_of(c3, lo=c3), lines=lines) == (shift < 0), (c3, a, b)
            named += 1
    free = found = none = 0
    for a, b, source in ((1, 1, F(3, 2)), (1, 2, F(3, 2))):
        pattern = fleet_pattern(world_of(source), a, b)
        assert occurs(*pattern, world_of(source))
        for c3 in moments:
            got, may = occurs(*pattern, world_of(c3)), some_placement(world_of(c3), a, b)
            assert may or not got, (a, b, c3)
            free += 1
            found += got
            none += not may
    events = sum(map(len, pattern[0]))
    print(f'four parts in free flight: the echoes of every part after its last pass are as stated ({echoes} '
          f'flashes); the flashes for a times one commutator less b times another have a solution exactly '
          f'when that shift is negative ({named} cases, lines named, watched after the last pass); with no line '
          f'named and for all time, a pattern of up to {events} events occurs only where some placement of its '
          f'chains satisfies its conditions ({free} cases, {found} occur, in {none} no placement does)')


def main():
    show_it = '--show' in sys.argv
    rng = random.Random(31)
    the_middle(rng)
    free_flight_for_all_time()
    pair_for_all_time(show_it)
    four_parts()
    print('all checks passed')


if __name__ == '__main__':
    main()
