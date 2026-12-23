"""What three or more parts see when a signal may never arrive.  (TRIPLES.md)

Checked here:

  * worlds with horizons, given only by their clocks and partial arrival maps, are
    extended to worlds in which every signal arrives: the construction of the note is
    carried out in exact arithmetic and the result is checked to be a world, to agree
    with the given maps wherever a signal arrives, and to deliver every other signal
    after the watched interval;
  * sets of events of worlds with horizons are copied to bodies moving on a line without
    horizons, and to a static world with a metric of the largest coordinate, with room
    to spare;
  * parts at rest, each watched during its own interval: a pattern occurs exactly when
    every cycle of its bounds is negative and every path of bounds from a point X to a
    point Y is shorter than the end of Y minus the beginning of X;
  * an inertial part between two parts that accelerate away for all time: the signs of
    the difference of the two return times, an exact replay of eight operations on
    light rays of flat spacetime, the form at rest of the mirror triple, and the forms
    at rest of uneven triples with the number of steps they allow;
  * routes: closed under deleting letters, the shortest impossible ones, and the program
    of a route;
  * loops: the times round three bodies on a rotating circle, and round a closed line.

Run:  .venv/bin/python -B observation/physical-memory/triple_check.py [--show]
"""
import math
import random
import sys
from fractions import Fraction as F
from itertools import permutations, product

import horizon_check
from horizon_check import (Part, bounce, copied_pattern, lawful, legs, moment, occurs, possible, random_pattern,
                           show, tangle)
from ladder_check import simulate
from pattern_check import Line, straight


# ---- increasing piecewise linear maps of the whole line, in exact arithmetic

class Map:
    """Straight between the knots, with slopes `lo` and `hi` outside them."""

    def __init__(self, knots, lo=1, hi=1):
        self.knots = [(F(x), F(y)) for x, y in knots]
        self.lo, self.hi = F(lo), F(hi)
        assert self.lo > 0 and self.hi > 0
        assert all(a[0] < b[0] and a[1] < b[1] for a, b in zip(self.knots, self.knots[1:])), self.knots

    def __call__(self, x):
        k = self.knots
        if x <= k[0][0]:
            return k[0][1] + self.lo * (x - k[0][0])
        if x >= k[-1][0]:
            return k[-1][1] + self.hi * (x - k[-1][0])
        for a, b in zip(k, k[1:]):
            if x <= b[0]:
                return a[1] + (b[1] - a[1]) / (b[0] - a[0]) * (x - a[0])

    def inverse(self):
        return Map([(y, x) for x, y in self.knots], 1 / self.lo, 1 / self.hi)

    def after(self, f):
        """self o f"""
        back = f.inverse()
        xs = sorted({x for x, _ in f.knots} | {back(x) for x, _ in self.knots})
        return Map([(x, self(f(x))) for x in xs], self.lo * f.lo, self.hi * f.hi)


IDENTITY = Map([(0, 0)])


def lowest(f, g):
    """The pointwise minimum."""
    xs = sorted({x for x, _ in f.knots} | {x for x, _ in g.knots})
    xs = [xs[0] - 1] + xs + [xs[-1] + 1]
    points = set(xs)
    for a, b in zip(xs, xs[1:]):
        da, db = f(a) - g(a), f(b) - g(b)
        if da * db < 0:
            points.add(a + (b - a) * da / (da - db))
    if f.lo != g.lo:
        x = xs[0] - (f(xs[0]) - g(xs[0])) / (f.lo - g.lo)
        if x < xs[0]:
            points |= {x, x - 1}
    if f.hi != g.hi:
        x = xs[-1] - (f(xs[-1]) - g(xs[-1])) / (f.hi - g.hi)
        if x > xs[-1]:
            points |= {x, x + 1}
    points = sorted(points)
    lo = f.lo if f(points[0] - 1) <= g(points[0] - 1) else g.lo
    hi = f.hi if f(points[-1] + 1) <= g(points[-1] + 1) else g.hi
    return Map([(x, min(f(x), g(x))) for x in points], lo, hi)


def at_least(f, g):
    """f >= g everywhere?"""
    xs = sorted({x for x, _ in f.knots} | {x for x, _ in g.knots})
    return all(f(x) >= g(x) for x in xs) and f.lo <= g.lo and f.hi >= g.hi


def closure(beta, n):
    """The greatest maps below `beta` in which a relay is no faster than a direct signal:
    the minimum over the routes that visit no line twice."""
    alpha = {}
    for p in range(n):
        for q in range(n):
            if p == q:
                alpha[p, q] = IDENTITY
                continue
            best, others = None, [x for x in range(n) if x not in (p, q)]
            for size in range(len(others) + 1):
                for middle in permutations(others, size):
                    route, f = (p,) + middle + (q,), IDENTITY
                    for a, b in zip(route, route[1:]):
                        f = beta[a, b].after(f)
                    best = f if best is None else lowest(best, f)
            alpha[p, q] = best
    return alpha


def is_world(alpha, n):
    """Every signal arrives, a line reaches itself at once, relays are no faster."""
    return all(at_least(alpha[p, p], IDENTITY) and at_least(IDENTITY, alpha[p, p]) for p in range(n)) and \
        all(at_least(alpha[q, r].after(alpha[p, q]), alpha[p, r]) for p in range(n) for q in range(n) for r in range(n))


# ---- worlds with horizons, given by clocks and partial arrival maps.  The map from p to
# q is a list of knots from the beginning of p's clock to its last moment whose signal
# arrives, or None if no signal arrives.

def watch(alpha, a, b, n):
    """The world `alpha` watched while clock p is between a[p] and b[p]."""
    part = {}
    for p, q in permutations(range(n), 2):
        f = alpha[p, q]
        assert f(a[p]) >= a[q] and f(b[p]) >= b[q]
        last = min(b[p], f.inverse()(b[q]))
        if last <= a[p]:
            part[p, q] = None
            continue
        xs = sorted({a[p], last} | {x for x, _ in f.knots if a[p] < x < last})
        part[p, q] = [(x, f(x)) for x in xs]
    return part


def lawful_intervals(alpha, a, b, n):
    """Shrink the intervals so that no signal arrives before a line begins and no event sees a whole line."""
    return ([min(alpha[p, q](a[p]) for p in range(n)) for q in range(n)],
            [min(alpha[p, q](b[p]) for p in range(n)) for q in range(n)])


def carried(knots, phi, psi):
    """psi o f o phi^{-1} for the map f with these knots."""
    f = Map(knots)
    xs = sorted({phi(x) for x, _ in knots} | {phi(x) for x, _ in phi.knots if knots[0][0] < x < knots[-1][0]}
                | {phi(f.inverse()(y)) for y, _ in psi.knots if knots[0][1] < y < knots[-1][1]})
    back = phi.inverse()
    return [(x, psi(f(back(x)))) for x in xs]


def scramble(rng, part, a, b, n):
    """Send every clock to (0, 1) by its own increasing map, so that no common time is left."""
    phi = []
    for p in range(n):
        xs, ys = sorted(rng.sample(range(1, 30), 3)), sorted(rng.sample(range(1, 30), 3))
        phi.append(Map([(a[p], 0)] + [(a[p] + (b[p] - a[p]) * F(x, 30), F(y, 30)) for x, y in zip(xs, ys)] + [(b[p], 1)]))
    return {(p, q): knots and carried(knots, phi[p], phi[q]) for (p, q), knots in part.items()}


def assumptions_hold(part, n):
    """The assumptions of HORIZONS.md for clocks (0, 1)."""
    for (p, q), knots in part.items():
        if knots:
            assert knots[0][0] == 0 and knots[-1][1] == 1 and knots[-1][0] <= 1 and knots[0][1] >= 0
    for p in range(n):
        for q in range(n):
            for r in range(n):
                if p == q or q == r or part[p, q] is None or part[q, r] is None:
                    continue
                f, g = Map(part[p, q]), Map(part[q, r])
                top = min(part[p, q][-1][0], f.inverse()(part[q, r][-1][0]))
                if top <= 0:
                    continue                       # no relay through q arrives
                xs = {x for x, _ in part[p, q]} | {f.inverse()(x) for x, _ in part[q, r]} | {top}
                if r == p:
                    direct = lambda x: x
                else:
                    assert part[p, r] is not None and part[p, r][-1][0] >= top
                    direct = Map(part[p, r])
                    xs |= {x for x, _ in part[p, r]}
                assert all(g(f(x)) >= direct(x) for x in xs if 0 <= x <= top)


def extend(part, n):
    """The construction of Theorem 1.  Clocks are (0, 1).  Returns the intervals (a_p, b_p)
    of the new clocks, the given maps in the new clocks, and maps of the whole line."""
    tau = []                                       # a common time: a clock plus what it has seen of the others
    for q in range(n):
        views = [[(y, x) for x, y in part[p, q]] for p in range(n) if p != q and part[p, q]]
        value = lambda t: t + sum(Map(knots)(t) for knots in views if t > knots[0][0])
        xs = sorted({F(0), F(1)} | {y for knots in views for y, _ in knots})
        tau.append(Map([(x, value(x)) for x in xs]))
    a, b = [t(F(0)) for t in tau], [t(F(1)) for t in tau]
    moved = {(p, q): knots and carried(knots, tau[p], tau[q]) for (p, q), knots in part.items()}
    assert all(y >= x for knots in moved.values() if knots for x, y in knots)       # signals go forward
    beta = {(p, p): IDENTITY for p in range(n)}
    for (p, q), knots in moved.items():
        beta[p, q] = Map(knots) if knots else Map([(a[p], max(b[q], a[p]))])
    return a, b, moved, beta, closure(beta, n)


def windows(rng):
    """Theorem 1 on worlds of two to four lines, at rest and moving, watched during intervals
    and then given in clocks without a common time."""
    done = silent = partial = relayed = 0
    while done < 60:
        n = rng.choice([2, 3, 3, 4])
        if done % 2:
            delay = [[F(rng.randint(2, 9), 4) for _ in range(n)] for _ in range(n)]
            if rng.random() < 0.5:
                delay = [[delay[min(i, j)][max(i, j)] for j in range(n)] for i in range(n)]
            alpha = closure({(p, q): Map([(0, delay[p][q] if p != q else 0)]) for p in range(n) for q in range(n)}, n)
        else:
            beta = {(p, p): IDENTITY for p in range(n)}
            for p, q in permutations(range(n), 2):
                xs, ys = sorted(rng.sample(range(-8, 9), 4)), []
                for x in xs:
                    ys.append(max([x] + ys) + F(rng.randint(1, 6), 2))
                beta[p, q] = Map(list(zip(xs, ys)))
            alpha = closure(beta, n)
        assert is_world(alpha, n)
        a = [F(rng.randint(-8, 0), 2) for _ in range(n)]
        a, b = lawful_intervals(alpha, a, [x + F(rng.randint(3, 16), 2) for x in a], n)
        if any(x >= y for x, y in zip(a, b)):
            continue
        part = scramble(rng, watch(alpha, a, b, n), a, b, n)
        assumptions_hold(part, n)
        a, b, moved, beta, hat = extend(part, n)
        assert is_world(hat, n)
        for p, q in permutations(range(n), 2):
            f, knots = hat[p, q], moved[p, q]
            assert at_least(f, IDENTITY) and f(a[p]) >= a[q] and f(b[p]) >= b[q]
            if knots is None:
                assert f(a[p]) >= b[q]              # no signal of the watched interval arrives in time
                silent += 1
                continue
            g = Map(knots)
            xs = {x for x, _ in knots} | {x for x, _ in f.knots if knots[0][0] <= x <= knots[-1][0]}
            assert all(f(x) == g(x) for x in xs) and f(knots[-1][0]) == b[q]
            partial += knots[-1][0] < b[p]
            relayed += not at_least(f, beta[p, q])
        done += 1
    print(f'windows: {done} worlds with horizons of two to four lines, given in clocks without a common time, are '
          f'extended to worlds in which every signal arrives; the new maps agree with the old wherever a signal '
          f'arrives and deliver the others after the watched interval; {silent} pairs exchange no signal in one '
          f'direction, {partial} lose contact during the interval, {relayed} new maps use a relay somewhere')


# ---- copies of events

def realizer(elements, below, chains):
    """One linear extension for every chain, with that chain as late as possible."""
    result = []
    for chain in chains:
        late = {(z, x) for x in chain for z in elements if z != x and (z, x) not in below and (x, z) not in below}
        edges, order, left = set(below) | late, [], list(elements)
        while left:
            first = next(e for e in left if not any((d, e) in edges for d in left if d != e))
            order.append(first)
            left.remove(first)
        result.append(order)
    return result


def copies(rng):
    line_copies = static_copies = 0
    for name, world in sorted(triples().items()) + sorted(horizon_check.worlds().items()):
        for _ in range(12):
            events = [(line, t) for line in range(len(world))
                      for t in sorted({moment(rng, world[line], 3) for _ in range(rng.randint(1, 4))})]
            place = {e: (e[1], world[e[0]].value(e[1])) for e in events}
            reaches = lambda e, f: place[e][0] < place[f][0] and place[e][1] < place[f][1]
            refused = lambda e, f: place[e][0] > place[f][0] or place[e][1] > place[f][1]
            if not all(reaches(e, f) or refused(e, f) for e in events for f in events if e != f):
                continue
            chains = [[e for e in events if e[0] == line] for line in range(len(world))]
            below = {(e, f) for e in events for f in events if e != f and reaches(e, f)}
            # bodies on a line through the events, at a fixed speed outside them
            bodies = [Part(Line([place[e] for e in chain], 1)) for chain in chains]
            relations = [('S' if (e, f) in below else 'N', e, f) for e in events for f in events if e[0] != f[0]]
            assert lawful(bodies) and occurs(chains, relations, bodies, lines=list(range(len(bodies))))
            line_copies += 1
            # a static world: time, and a place in a space whose distance is the largest coordinate
            ranks = [{e: k + 1 for k, e in enumerate(order)} for order in realizer(events, below, chains)]
            height = {e: sum(rank[e] for rank in ranks) for e in events}
            time = {e: F((len(events) + 1) * height[e]) for e in events}
            spot = {e: [rank[e] - time[e] for rank in ranks] for e in events}
            for e in events:
                for f in events:
                    if e != f:
                        room = time[f] - time[e] - max(abs(x - y) for x, y in zip(spot[e], spot[f]))
                        assert room >= 1 if (e, f) in below else room <= -1, (name, e, f)
            static_copies += 1
    print(f'copies: {line_copies} sets of events of worlds with horizons lie on bodies that move on a line and '
          f'never lose contact, with the same signals arrived at every event; {static_copies} are copied to a '
          f'static world with at most one space dimension per line, every condition with room 1 to spare')


# ---- parts at rest, each watched during its own interval

def bounds(chains, relations, place, delay, interval):
    """Is every cycle of bounds negative and every path of bounds from a point X to a point
    Y shorter than the end of Y minus the beginning of X?"""
    events = [e for chain in chains for e in chain]
    where = {e: place[k] for k, chain in enumerate(chains) for e in chain}
    nodes = events + ['origin']
    best = {(x, y): None for x in nodes for y in nodes}

    def edge(x, y, w):
        if best[x, y] is None or w > best[x, y]:
            best[x, y] = w
    for chain in chains:
        for x, y in zip(chain, chain[1:]):
            edge(x, y, F(0))
    for kind, e, f in relations:
        d = F(delay[where[e]][where[f]])
        edge(e, f, d) if kind == 'S' else edge(f, e, -d)
    for e in events:
        edge('origin', e, F(interval[where[e]][0]))
        edge(e, 'origin', -F(interval[where[e]][1]))
    for _ in range(2):
        for k in nodes:
            for x in nodes:
                for y in nodes:
                    if best[x, k] is not None and best[k, y] is not None:
                        edge(x, y, best[x, k] + best[k, y])
    return all(best[x, x] is None or best[x, x] < 0 for x in nodes)


def rest_line(spots, intervals):
    """Points at rest on a line, with unit signal speed, each watched during an interval of time."""
    return [Part(straight(1, 2 * F(x)), F(lo) - F(x), F(hi) - F(x)) for x, (lo, hi) in zip(spots, intervals)]


def separate_intervals(rng):
    agreed = yes = tried = 0
    while tried < 8:
        spots = sorted(rng.sample(range(6), 3))
        delay = [[abs(x - y) for y in spots] for x in spots]
        lo = [F(rng.randint(0, 6), 2) for _ in spots]
        hi = [x + F(rng.randint(2, 14), 2) for x in lo]
        lo = [min(lo[p] + delay[p][q] for p in range(3)) for q in range(3)]
        hi = [min(hi[p] + delay[p][q] for p in range(3)) for q in range(3)]
        if any(x >= y for x, y in zip(lo, hi)):
            continue
        tried += 1
        world, forever = rest_line(spots, list(zip(lo, hi))), [Part(straight(1, 2 * x)) for x in spots]
        assert lawful(world)
        for _ in range(12):
            chains, relations = copied_pattern(rng, forever) if rng.random() < 0.7 else random_pattern(rng)
            for place in product(range(3), repeat=len(chains)):
                answer = occurs(chains, relations, world, lines=list(place))
                assert answer == bounds(chains, relations, place, delay, list(zip(lo, hi))), (spots, lo, hi, chains, relations)
                agreed += 1
                yes += answer
    print(f'separate intervals: {agreed} placements of patterns on three points at rest, each watched during its '
          f'own interval, agree with the rule of cycles and paths; {yes} of them occur')


# ---- an inertial part between two parts that accelerate away for all time

EIGHT = ((0, (('W', 'x', 1), ('W', 'y', 1), ('W', 'y', 2), ('W', 'x', 2))),
         (1, (('R', 'y', 1), ('R', 'x', 0), ('R', 'x', 2), ('R', 'y', 1))))


class Accelerated:
    """A part with constant acceleration 1/rho on one side of the inertial part A at x = 0.
    It turns at A's time `turn`, at the distance `nearest` >= rho from A."""

    def __init__(self, turn, nearest, rho, side):
        self.turn, self.nearest, self.rho, self.side = F(turn), F(nearest), F(rho), side
        assert self.nearest >= self.rho > 0
        self.lost = self.turn - (self.nearest - self.rho)       # A's signals arrive if sent before this
        self.heard = self.turn + (self.nearest - self.rho)      # A receives after this

    def back(self, t):
        """A's time at which the answer to a signal sent at t < lost returns."""
        return self.heard + self.rho ** 2 / (self.lost - t)

    def asked(self, r):
        """The inverse: the sending time whose answer returns at r > heard."""
        return self.lost - self.rho ** 2 / (r - self.heard)

    def on_its_line(self, t):
        """The event halfway between sending at t and the return lies on the hyperbola."""
        time, place = (t + self.back(t)) / 2, self.side * (self.back(t) - t) / 2
        centre = self.side * (self.nearest - self.rho)
        return (place - centre) ** 2 - (time - self.turn) ** 2 == self.rho ** 2 and self.side * (place - centre) > 0


def signs(b, c, samples=600):
    """Signs of (return through b) - (return through c), from early to late sending times."""
    top, result = min(b.lost, c.lost), []
    for k in range(1, samples):
        t = top - (F(samples, k) - 1) * 4
        d = b.back(t) - c.back(t)
        if d and (not result or result[-1] != (d > 0) - (d < 0)):
            result.append((d > 0) - (d < 0))
    return result


def steps(far, near):
    """How often a question to `far` can be replaced by the question to `near` whose answer
    returns at the same moment and still reach `far`, counted from the earliest questions."""
    count, t = 1, near.asked(far.heard) if far.heard > near.heard else None
    while t is not None and t < far.lost and count < 50:
        count, t = count + 1, near.asked(far.back(t))
    return count


def replay_eight(first, second, s, later):
    """Both threads on A, x on `first`, y on `second`.  The clock of a bit is A's sending
    time, so a write lands at its own time and a read at r sees the bit as it was at asked(r)."""
    gap = min(F(1, 1000), (later - s) / 4)
    writes = [s - gap, s, later - gap, later]                                   # x := 1, y := 1, y := 2, x := 2
    low, high = second.back(s), first.back(s - gap)
    low2, high2 = first.back(later), second.back(later - gap)
    assert low < high <= low2 < high2
    reads = [low + (high - low) / 3, low + 2 * (high - low) / 3, low2 + (high2 - low2) / 3, low2 + 2 * (high2 - low2) / 3]
    ev = [(0, 'W', 'x'), (0, 'W', 'y'), (0, 'W', 'y'), (0, 'W', 'x'), (1, 'R', 'y'), (1, 'R', 'x'), (1, 'R', 'x'), (1, 'R', 'y')]
    home = {'x': first, 'y': second}
    seen = [home[x].asked(r) if r > home[x].heard else F(-10 ** 9) for r, (_, _, x) in zip(reads, ev[4:])]
    result = simulate(ev, writes + reads, writes + seen)
    value = {None: 0, 0: 1, 1: 1, 2: 2, 3: 2}
    return [value[result[0][r]] for r in (4, 5, 6, 7)]


def uneven(step, reach, near):
    """Three points at rest on a line: A at 0, C at distance `near`, B on the other side at
    near + step / 2.  A's signals reach C while sent during the first `reach`, and B during
    the first reach - step."""
    step, reach, near = F(step), F(reach), F(near)
    far = near + step / 2
    return rest_line([0, far, -near], [(0, reach + 2 * near), (far, far + reach - step), (near, near + reach)])


def triples():
    half, fifth = F(1, 2), F(1, 5)
    crossing = Line([(-1, 0), (F(-3, 4), half), (F(-1, 4), F(5, 8)), (0, 1)], 1)
    bent = Line([(-1, F(3, 5)), (F(-4, 5), F(7, 10)), (-half, 1)], 1)
    return {
        'mirror images': [Part(straight(1, 0), -1, 1), Part(straight(1, 1), -1, 0), Part(straight(1, -1), 0, 1)],
        'at rest: middle 4, outer the middle 2': rest_line([0, 1, -1], [(0, 4), (1, 3), (1, 3)]),
        'at rest: 3, 2 and 2 from a common moment': rest_line([0, 1, -1], [(0, 3), (0, 2), (0, 2)]),
        'at rest: middle 3.2, outer the middle 1.2': rest_line([0, 1, -1], [(0, F(16, 5)), (1, F(11, 5)), (1, F(11, 5))]),
        'answers that change their order': [Part(straight(1, 0), -1, 1), Part(crossing, -1, 0), Part(straight(1, -1), 0, 1)],
        'uneven, bent': [Part(straight(1, 0), -1, 1), Part(bent, -1, -half), Part(straight(1, -F(6, 5)), fifth, 1)],
        'uneven at rest, reach 2.5': uneven(1, F(5, 2), F(3, 2)),
        'uneven at rest, reach 2.2': uneven(1, F(11, 5), 2),
        'uneven at rest, reach 2.9': uneven(1, F(29, 10), F(8, 5)),
        'uneven at rest, reach 1.5': uneven(1, F(3, 2), 1),
        'uneven at rest, reach 1.9': uneven(1, F(19, 10), 2),
        'uneven at rest, reach 3.5': uneven(1, F(7, 2), 2),
    }


def ladder(n):
    """Three chains whose first events do not reach one another.  The first chain asks the
    second and the third; one question shows that the third answers first; then n - 1
    times a question to the third is asked after the one whose answer would arrive with the
    answer of the second, and the last question still reaches the second."""
    first = ['start 0', 'q0'] + [f'q{i}' for i in range(1, n)] + ['r'] + [f'r{i}' for i in range(n - 1)]
    second = ['start 1', 'b'] + [f'b{i}' for i in range(n)]
    third = ['start 2', 'c'] + [f'c{i}' for i in range(1, n)]
    starts = ('start 0', 'start 1', 'start 2')
    relations = [('N', x, y) for x in starts for y in starts if x != y]
    relations += [('S', 'q0', 'c'), ('S', 'c', 'r'), ('N', 'q0', 'b'), ('N', 'b', 'r')]
    for i in range(n - 1):
        relations += [('S', f'q{i}', f'b{i}'), ('S', f'b{i}', f'r{i}'),
                      ('N', f'q{i + 1}', f'c{i + 1}'), ('N', f'c{i + 1}', f'r{i}')]
    return [first, second, third], relations + [('S', f'q{n - 1}', f'b{n - 1}')]


def accelerated(rng, show_it):
    b = Accelerated(0, 1, 1, +1)
    family = {
        'the mirror image': (Accelerated(0, 1, 1, -1), []),
        'the same motion, turning one unit later': (Accelerated(1, 1, 1, -1), [-1, 1]),
        'heard later and lost earlier': (Accelerated(F(-1, 4), F(7, 4), 1, -1), [-1]),
        'heard earlier and lost earlier': (Accelerated(F(-3, 2), F(3, 2), 1, -1), [1, -1]),
        'half the acceleration, same turning time': (Accelerated(0, 2, 2, -1), [-1]),
    }
    for name, (c, want) in family.items():
        assert all(part.on_its_line(F(t)) for part in (b, c) for t in (-9, -3, F(-21, 10)) if t < part.lost)
        assert signs(b, c) == want, (name, signs(b, c))
        assert (c.heard < b.heard and c.lost < b.lost) <= (want == [1, -1])
    far, near = Accelerated(0, 2, 1, +1), Accelerated(0, F(3, 2), 1, -1)
    assert signs(far, near) == [1] and near.heard < far.heard and far.lost < near.lost
    wide = Accelerated(0, F(5, 2), 2, -1)
    assert signs(far, wide) == [1, -1, 1] and wide.heard < far.heard and far.lost < wide.lost
    # the inertial part has lost both before it hears either, as for mirror images, and still:
    assert max(far.lost, wide.lost) <= min(far.heard, wide.heard)
    assert far.back(F(-3)) < wide.back(F(-3)) and wide.back(F(-11, 10)) < far.back(F(-11, 10))
    assert replay_eight(wide, far, F(-3), F(-11, 10)) == [1, 0, 2, 1]
    counts = {rho: steps(Accelerated(0, 2, 1, +1), Accelerated(0, F(3, 2) + rho - 1, rho, -1)) for rho in (1, F(1, 2), F(1, 4))}
    assert all(signs(Accelerated(0, 2, 1, +1), Accelerated(0, F(3, 2) + rho - 1, rho, -1)) == [1] for rho in counts)
    c = family['the same motion, turning one unit later'][0]
    s, later = F(-2), F(-1, 4)
    assert b.back(s) < c.back(s) and c.back(later) < b.back(later)
    assert replay_eight(c, b, s, later) == [1, 0, 2, 1]

    worlds = triples()
    assert all(lawful(world) for world in worlds.values())
    names = list(worlds)
    for name in names:                                  # every pair alone: a message and its answer, or nothing
        world = worlds[name]
        assert (legs([world[0], world[1]], 0), legs([world[0], world[1]], 1)) == (2, 1), name
        assert (legs([world[0], world[2]], 0), legs([world[0], world[2]], 1)) == (2, 1), name
        assert legs([world[1], world[2]], 0) == legs([world[1], world[2]], 1) == 0, name
    eight = {name: possible(EIGHT, worlds[name]) for name in names}
    assert [name for name in names if eight[name]] == ['answers that change their order']
    reach = {name: max([0] + [n for n in (1, 2, 3, 4) if occurs(*ladder(n), worlds[name])]) for name in names}
    # where the answers change their order, the steps crowd towards the moment of equal answers
    assert [reach[name] for name in names] == [0, 0, 0, 0, 4, 2, 2, 2, 2, 1, 1, 3], reach
    patterns = [random_pattern(rng) for _ in range(20)] + [tangle(rng) for _ in range(20)]
    patterns += [copied_pattern(rng, world, count=rng.randint(2, 4)) for world in worlds.values() for _ in range(8)]
    patterns += [bounce(n, both) for n in (1, 2, 3) for both in (False, True)] + [ladder(n) for n in (1, 2, 3)]
    groups = [names[:4], [n for n in names if reach[n] == 2], [n for n in names if reach[n] == 1]]
    yes = split = 0
    for chains, relations in patterns:
        answer = {name: occurs(chains, relations, worlds[name]) for name in names}
        assert all(len({answer[name] for name in group}) == 1 for group in groups), (chains, relations, answer)
        yes += answer[names[0]]
        split += len(set(answer.values())) == 2
    print(f'an inertial part between two accelerating ones: the difference of the return times has the stated '
          f'signs in {len(family) + 2} exact cases, zero throughout for the mirror image; eight '
          f'operations replay on light rays of flat spacetime in two exact cases, and of '
          f'{len(names)} piecewise straight worlds only the one whose answers change their order allows them; '
          f'every pair alone allows a message and its answer or nothing; the mirror triple and three forms at '
          f'rest agree on {len(patterns)} patterns ({yes} occur); uneven worlds allow 1, 2 or 3 steps as the '
          f'form at rest says, and worlds with the same number agree on all patterns ({split} patterns tell '
          f'some worlds apart); exact uneven cases allow ' + ', '.join(str(n) for n in counts.values()) + ' steps')
    if show_it:
        show('eight operations: both threads on the inertial part, one bit on each accelerating part', EIGHT)
    return worlds


# ---- routes

def routes(world, upto):
    """The words of at most `upto` legs along which a signal can be passed on at once."""
    found = set()

    def grow(word, u):
        found.add(word)
        for q in range(len(world)):
            if q != word[-1] and len(word) <= upto:
                w = max(u, world[q].value(world[word[-1]].value(u), inverse=True))
                if world[q].hi is None or w < world[q].hi:
                    grow(word + (q,), w if world[q].lo is None else max(w, world[q].lo))
    for p in range(len(world)):
        grow((p,), world[p].lo)                         # signals sent just after the beginning
    return found


def shorter(word):
    for k in range(len(word)):
        rest = word[:k] + word[k + 1:]
        yield tuple(x for i, x in enumerate(rest) if i == 0 or rest[i - 1] != x)


def shortest_impossible(found, n, upto):
    words = [w for size in range(2, upto + 2) for w in product(range(n), repeat=size)
             if all(x != y for x, y in zip(w, w[1:])) and w not in found]
    return sorted(''.join('ABC'[k] for k in w) for w in words if all(v in found for v in shorter(w)))


def route_pattern(word):
    """One chain for every line of the word.  Their first events do not reach one another,
    and after them a message is passed along the word."""
    letters = sorted(set(word))
    chains = [[('start', x)] + [('visit', i) for i, y in enumerate(word) if y == x] for x in letters]
    relations = [('N', ('start', x), ('start', y)) for x in letters for y in letters if x != y]
    return chains, relations + [('S', ('visit', i), ('visit', i + 1)) for i in range(len(word) - 1)]


def words_up_to_names(legs):
    """Words on three letters without repeated neighbours, one for every renaming of the letters."""
    return [w for size in range(2, legs + 2) for w in product(range(3), repeat=size)
            if all(x != y for x, y in zip(w, w[1:])) and w[0] == 0 and (2 not in w or (1 in w and w.index(1) < w.index(2)))]


def route_programs(worlds):
    """The pattern of a route occurs exactly when the word, on some choice of different lines, is a route."""
    cases = yes = 0
    for name, world in worlds.items():
        found = routes(world, 5)
        for word in words_up_to_names(4):
            letters = sorted(set(word))
            want = any(tuple(dict(zip(letters, lines))[x] for x in word) in found
                       for lines in permutations(range(len(world)), len(letters)))
            assert occurs(*route_pattern(word), world) == want, (name, word)
            cases += 1
            yes += want
    return cases, yes


def routes_check(worlds):
    count = 0
    for name, world in worlds.items():
        found = routes(world, 5)
        assert all(v in found for w in found for v in shorter(w) if v), name
        assert shortest_impossible(found, 3, 5) == ['BAB', 'BC', 'CAC', 'CB'], name
        count += 1
    for name, (world, (first, second)) in horizon_check.pairs().items():
        if world[0].lo is not None and world[1].lo is not None:
            found = routes(world, 9)
            assert all(v in found for w in found for v in shorter(w) if v), name
            assert max(len(w) - 1 for w in found if w[0] == 0) == first, name
            assert max(len(w) - 1 for w in found if w[0] == 1) == second, name
            count += 1
    spots, lengths = [0, 1, 3], 0
    for watched in (F(3, 2), F(5, 2), 4, F(13, 2)):
        found = routes(rest_line(spots, [(0, watched)] * 3), 7)
        for size in range(2, 9):
            for w in product(range(3), repeat=size):
                if all(x != y for x, y in zip(w, w[1:])):
                    assert (w in found) == (sum(abs(spots[x] - spots[y]) for x, y in zip(w, w[1:])) < watched)
                    lengths += 1
        count += 1
    tested = dict(worlds)
    tested.update({f'at rest for {watched}': rest_line(spots, [(0, watched)] * 3) for watched in (F(3, 2), F(5, 2), 4, F(13, 2))})
    tested.update({name: world for name, world in horizon_check.worlds().items() if all(p.lo is not None for p in world)})
    cases, yes = route_programs(tested)
    print(f'routes: in {count} worlds a route stays a route when a letter is deleted; the {len(worlds)} worlds of an '
          f'inertial part between two accelerating ones have the same shortest impossible routes BC, CB, BAB and '
          f'CAC; for two lines the longest routes are the numbers of legs; for three points at rest watched from a '
          f'common moment, {lengths} words are routes exactly when their length is below the time; in '
          f'{len(tested)} worlds the pattern of a word of up to four legs occurs exactly when the word is a route '
          f'on some lines ({cases} cases, {yes} occur)')


# ---- loops

def chase(ahead, speed):
    """Time for a signal to reach a body that is `ahead` (an angle) on a circle of radius 1
    turning at rim speed `speed`: the first root of 2 sin((ahead + speed t) / 2) = t."""
    f = lambda t: 2 * abs(math.sin((ahead + speed * t) / 2)) - t
    t = 1e-9
    while f(t + 1e-4) > 0:
        t += 1e-4
    lo, hi = t, t + 1e-4
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo


def loops():
    third = 2 * math.pi / 3
    ratio = {v: chase(third, v) / chase(2 * third, v) for v in (0.5, 0.9, 0.99, 0.999999)}
    assert all(x < y for x, y in zip(list(ratio.values()), list(ratio.values())[1:])) and 1.8040 < ratio[0.999999] < 1.8042
    best = 0
    for i in range(1, 36):
        for j in range(1, 36 - i):
            gaps = [2 * math.pi * i / 36, 2 * math.pi * j / 36, 2 * math.pi * (36 - i - j) / 36]
            best = max(best, sum(chase(g, 0.999999) for g in gaps) / sum(chase(2 * math.pi - g, 0.999999) for g in gaps))
    assert abs(best - ratio[0.999999]) < 1e-9          # the largest ratio is at equal spacing
    closed = {}
    for v in (F(1, 4), F(1, 3), F(1, 2), F(9, 10)):    # a closed line of length 1, three bodies a third apart
        ahead = min(F(1, 3) / (1 - v), F(2, 3) / (1 + v))
        behind = F(1, 3) / (1 + v)
        closed[v] = ahead / behind
        assert (ahead == 2 * behind) == (v >= F(1, 3))
    print('loops: for three bodies evenly spaced on a rotating circle the loop with the rotation takes '
          + ', '.join(f'{r:.3f}' for r in ratio.values()) + ' times the loop against it at rim speeds '
          + ', '.join(str(v) for v in ratio) + ', and no spacing in steps of 10 degrees gives more; on a closed line the ratio is '
          + ', '.join(f'{r} at speed {v}' for v, r in closed.items()))


def main():
    show_it = '--show' in sys.argv
    rng = random.Random(23)
    windows(rng)
    copies(rng)
    separate_intervals(rng)
    worlds = accelerated(rng, show_it)
    routes_check(worlds)
    loops()
    print('all checks passed')


if __name__ == '__main__':
    main()
