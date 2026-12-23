"""Which motions of a whole apparatus show in untimed results?

An apparatus is rigid here when the delay from each of its parts to each other part does not
change with time.  The delay may depend on the direction: wind, or rotation, makes the two
directions differ.

Checked here:
  * the loop test (two threads, two locations, eight operations) needs the round A, x, B, y
    to be faster than the round A, y, B, x.  No table with equal delays in both directions
    produces it, wherever the locations are; a turning square produces it for one sense of
    rotation only, with a margin of 4 * area * rate;
  * the ring test (three threads, nine operations) does the same when every location stays
    with its only writer.  Without that assumption a still world produces it;
  * a steady wind is invisible: its delays are those of a still medium with the positions
    stretched along the wind, plus one clock offset per part, and offsets change no result;
  * no smaller test was found: see `search_loops` and `search_rings` for what was covered.

Run:  .venv/bin/python -B observation/physical-memory/rotation_check.py [--search]
      (about one minute; about 25 minutes with --search)
"""
import math
import random
import sys
from fractions import Fraction
from itertools import product

import z3

from dimension_check import SHAPES
from forward_check import broadcast, moving
from ladder_check import Rel, executions, programs, simulate, solve, test


# ---- the two tests

def loop(mirror=False):
    """A: reads y (2), y := 1, reads x (0), x := 1.   B: x := 2, y := 2, reads x (1), reads y (2).
    At each location the write of B lands first."""
    x, y = ('y', 'x') if mirror else ('x', 'y')
    return test([[f'R{y}2', f'W{y}1', f'R{x}0', f'W{x}1'],
                 [f'W{x}2', f'W{y}2', f'R{x}1', f'R{y}2']], x='21', y='21')


def ring(sense):
    """Each thread writes its own location, sees the write of one neighbour, then misses the other's."""
    names = 'abc'
    return Rel(*test([[f'W{names[i]}1', f'R{names[(i - sense) % 3]}1', f'R{names[(i + sense) % 3]}0']
                      for i in range(3)]))


# ---- every location at its only writer: one delay D[i, j] per ordered pair of threads

def owners(x):
    own = {}
    for i, kind, loc in x.ev:
        if kind == 'W' and own.setdefault(loc, i) != i:
            return None
    return own if all(loc in own for _, _, loc in x.ev) else None


def happens(x, table=None, symmetric=False, margin=0, model=False):
    """Is there a schedule (and, without a table, a table of delays) that gives this execution?"""
    own = owners(x)
    n = x.n
    threads = sorted({e[0] for e in x.ev})
    t = [z3.Real(f't{a}') for a in range(n)]
    s = z3.Solver()
    if table is None:
        D = {(i, j): z3.Real(f'D{i}_{j}') for i in threads for j in threads if i != j}
        s.add(*[d > 0 for d in D.values()])
        s.add(*[D[i, k] <= D[i, j] + D[j, k] for i in threads for j in threads for k in threads
                if len({i, j, k}) == 3])
        if symmetric:
            s.add(*[D[i, j] == D[j, i] for i, j in D if i < j])
    else:
        D = table
    for a in range(n):
        for b in range(a + 1, n):
            if x.ev[a][0] == x.ev[b][0]:
                s.add(t[a] < t[b])
                break
    for r, src in x.rf.items():
        j, _, loc = x.ev[r]
        i, order = own[loc], x.mo[loc]
        if i == j:
            mine = [w for w in order if w < r]
            if src != (mine[-1] if mine else None):
                return None if model else False
            continue
        nxt = order[order.index(src) + 1:] if src is not None else order
        if src is not None:
            s.add(t[r] >= t[src] + D[i, j] + margin)
        if nxt:
            s.add(t[r] <= t[nxt[0]] + D[i, j] - margin if margin else t[r] < t[nxt[0]] + D[i, j])
    if s.check() != z3.sat:
        return None if model else False
    if not model:
        return True
    mod = s.model()
    return [float(Fraction(str(mod.eval(v, model_completion=True)))) for v in t]


# ---- parts on a turning unit circle, signals at speed 1 in the plane

def place(angle, time, rate):
    return math.cos(angle + rate * time), math.sin(angle + rate * time)


def arrival(a, b, rate):
    """Delay from the part at angle a to the part at angle b: the first time the signal meets it."""
    lo, hi = 0.0, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if math.dist(place(a, 0, rate), place(b, mid, rate)) > mid else (lo, mid)
    return Fraction(hi).limit_denominator(10**9)


LABS = [2 * math.pi * i / 3 for i in range(3)]                 # the ring test: three labs
SQUARE = dict(threads={0: 0.0, 1: math.pi}, locations={'x': math.pi / 2, 'y': 3 * math.pi / 2})


def turning_ring(rate):
    return {(i, j): arrival(LABS[i], LABS[j], rate) for i in range(3) for j in range(3) if i != j}


def turning_square(rate):
    """Delays thread -> location and location -> thread for A, x, B, y a quarter turn apart."""
    out = {(i, l): arrival(a, b, rate) for i, a in SQUARE['threads'].items() for l, b in SQUARE['locations'].items()}
    back = {(i, l): arrival(b, a, rate) for i, a in SQUARE['threads'].items() for l, b in SQUARE['locations'].items()}
    return out, back


def round_trip_gain(out, back):
    """Time of the round A, x, B, y minus the time of the round A, y, B, x."""
    return (out[0, 'x'] + back[1, 'x'] + out[1, 'y'] + back[0, 'y']) - (out[0, 'y'] + back[1, 'y'] + out[1, 'x'] + back[0, 'x'])


def loop_margin(out, back, mirror):
    """Supremum of the minimum local gap for a feasible directed metric loop."""
    x, y = ('y', 'x') if mirror else ('x', 'y')
    axb, bya = out[0, x]+back[1, x], out[1, y]+back[0, y]
    ayb, bxa = out[0, y]+back[1, y], out[1, x]+back[0, x]
    return min(bxa-bya, ayb-axb) / 3, axb, bya


def replay_loop(out, back, mirror):
    bound, axb, bya = loop_margin(out, back, mirror)
    assert bound > 0
    ev, rf, mo = loop(mirror)
    for h in (bound/2, 999*bound/1000, bound):
        t = [bya+k*h for k in range(1, 5)] + [0, h, bya+4*h+axb, bya+5*h+axb]
        m = [t[k]+(out[i, l] if op == 'W' else -back[i, l])
             for k, (i, op, l) in enumerate(ev)]
        assert (simulate(ev, t, m) == (rf, mo)) == (h < bound)


def replay_ring(x, times, rate):
    """Run the physics on the moving labs: a read sees a write when its signal has arrived."""
    own = owners(x)
    for r, src in x.rf.items():
        j, _, loc = x.ev[r]
        if own[loc] == j:
            continue
        seen = [w for w in x.mo[loc]
                if math.dist(place(LABS[own[loc]], times[w], rate), place(LABS[j], times[r], rate)) <= times[r] - times[w]]
        assert (seen[-1] if seen else None) == src
    return True


def wind_delay(a, b, wind):
    """Signal at speed 1 relative to a medium that moves with velocity `wind`."""
    r = (b[0] - a[0], b[1] - a[1])
    rv, vv = r[0] * wind[0] + r[1] * wind[1], wind[0] ** 2 + wind[1] ** 2
    return (math.sqrt(rv * rv + (1 - vv) * (r[0] ** 2 + r[1] ** 2)) - rv) / (1 - vv)


# ---- searches for smaller tests

def search_loops(shapes):
    """Executions that some table of directed delays produces and no table with equal delays in
    the two directions does (both with the triangle inequality, locations anywhere)."""
    seen = candidates = found = 0
    for shape, locs in shapes:
        for threads in programs(shape, locs):
            for ev, rf, mo in executions(threads):
                seen += 1
                x = Rel(ev, rf, mo)
                if x.sc() or not moving(x):                 # SC: all delays zero; a fixed world is a world
                    continue
                candidates += 1
                if not solve(ev, rf, mo, 'metric', check=False) and solve(ev, rf, mo, 'quasi', check=False):
                    found += 1
        print(f'  {shape} on {locs}: {seen} executions so far, {candidates} outside SC that happen in some '
              f'world, {found} need directed delays', flush=True)
    return found


def single_writer(shape, locations, owner):
    """Executions of every program of this shape in which thread i writes the locations it
    owns and reads the others."""
    names = 'abcd'[:locations]
    for flat in product(range(locations), repeat=sum(shape)):
        if len(set(flat)) < locations:
            continue
        threads, pos, reads = [], 0, []
        count = {l: 0 for l in range(locations)}
        for i, ln in enumerate(shape):
            row = []
            for l in flat[pos:pos + ln]:
                if owner[l] == i:
                    count[l] += 1
                    row.append(('W', l, count[l]))
                else:
                    row.append(('R', l, None))
                    reads.append((i, len(row) - 1))
            threads.append(row)
            pos += ln
        if not reads or any(count[l] == 0 for l in range(locations)):
            continue
        for choice in product(*[range(count[threads[i][k][1]] + 1) for i, k in reads]):
            for (i, k), v in zip(reads, choice):
                threads[i][k] = ('R', threads[i][k][1], v)
            yield Rel(*test([[f'{kind}{names[l]}{v}' for kind, l, v in row] for row in threads]))


def search_rings(shapes):
    """With every location at its only writer: executions that some table produces and no
    symmetric table does."""
    total = found = 0
    for shape in shapes:
        for locations in range(2, 5):
            for owner in product(range(len(shape)), repeat=locations):
                if list(owner) != sorted(owner):
                    continue
                for x in single_writer(shape, locations, owner):
                    if broadcast(x):
                        total += 1
                        found += not happens(x, symmetric=True) and happens(x)
        print(f'  {shape}: {total} release-acquire executions so far, {found} need an asymmetric table', flush=True)
    return found


if __name__ == '__main__':
    rng = random.Random(2)

    # the loop test
    for mirror in (False, True):
        ev, rf, mo = loop(mirror)
        x = Rel(ev, rf, mo)
        assert not solve(ev, rf, mo, 'sym') and not solve(ev, rf, mo, 'metric')
        assert solve(ev, rf, mo, 'quasi')
        assert moving(x) and x.pso() and not x.tso() and not x.ra() and not x.sra()
    print('loop test: no table with equal delays in both directions; some table of directed delays; '
          'PSO allows it, TSO and release-acquire do not')
    for rate in (0.2, -0.2, 0.01, -0.01):
        out, back = turning_square(rate)
        gain = round_trip_gain(out, back)
        assert abs(float(gain) - 8 * rate) < 0.02 * abs(8 * rate)      # 4 * area * rate, area 2
        fast = [bool(solve(*loop(mirror), 'aniso', given=back, given_omega=out)) for mirror in (False, True)]
        assert fast == [gain < 0, gain > 0]
        replay_loop(out, back, gain > 0)
    out, back = turning_square(0.0)
    assert not solve(*loop(), 'aniso', given=back, given_omega=out)
    assert not solve(*loop(True), 'aniso', given=back, given_omega=out)
    print('turning square: one of the two loop tests happens, by the sense of rotation; neither at rest')
    count = 0
    for _ in range(300):
        out = {(i, l): Fraction(rng.randint(60, 100), 10) for i in (0, 1) for l in 'xy'}
        back = {(i, l): Fraction(rng.randint(60, 100), 10) for i in (0, 1) for l in 'xy'}
        for mirror in (False, True):
            real = solve(*loop(mirror), 'aniso', given=back, given_omega=out, check=False)
            gain = round_trip_gain(out, back) * (-1 if mirror else 1)
            assert not real or gain < 0
            # All cross entries lie in [6,10], so every directed triangle holds.
            assert real == (loop_margin(out, back, mirror)[0] > 0)
            if real:
                replay_loop(out, back, mirror)
            count += real
    assert 50 < count < 550
    print(f'random tables: the loop test happens only when its round is the faster one ({count} of 600 cases happen)')

    # the ring test
    for sense in (1, -1):
        x = ring(sense)
        assert broadcast(x) and happens(x) and not happens(x, symmetric=True)
        assert solve(x.ev, x.rf, x.mo, 'metric')            # a still world, locations away from their writers
    print('ring test: with locations at their writers, some table produces it and no symmetric table does; '
          'with locations elsewhere a still world produces it')
    for rate in (0.3, -0.3, 0.05):
        table = turning_ring(rate)
        fast = 1 if rate < 0 else -1                        # a signal against the rotation meets its target sooner
        times = happens(ring(fast), table, margin=Fraction(1, 1000), model=True)
        assert times and replay_ring(ring(fast), times, rate)
        assert not happens(ring(-fast), table)
    still = turning_ring(0.0)
    assert not happens(ring(1), still) and not happens(ring(-1), still)
    table = turning_ring(0.01)
    gain = float(sum(table[i, (i + 1) % 3] - table[(i + 1) % 3, i] for i in range(3)))
    assert abs(gain - 4 * (3 * math.sqrt(3) / 4) * 0.01) < 0.02 * gain
    print('turning ring: one of the two ring tests happens, by the sense of rotation; neither at rest')
    happened = 0
    for _ in range(400):
        table = {(i, j): Fraction(rng.randint(60, 100), 10) for i in range(3) for j in range(3) if i != j}
        with_sense = lambda s: sum(table[(i - s) % 3, i] for i in range(3))
        for s in (1, -1):
            gain = with_sense(-s) - with_sense(s)           # time saved by going round in sense s
            spare = min(table[(i + s) % 3, i] + table[i, (i - s) % 3] - table[(i + s) % 3, (i - s) % 3]
                        for i in range(3))
            real = happens(ring(s), table)
            assert not real or gain > 0
            assert real or not (0 < gain < 3 * spare)
            happened += real
    assert 50 < happened < 750
    print(f'random tables: the ring test needs the faster sense, and a small enough gain suffices '
          f'({happened} of 800 cases happen)')

    # steady motion
    worst = 0.0
    for _ in range(200):
        pts = [(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(5)]
        speed, angle = rng.uniform(0, 0.9), rng.uniform(0, 2 * math.pi)
        wind = (speed * math.cos(angle), speed * math.sin(angle))
        g = 1 / math.sqrt(1 - speed ** 2)
        unit = (math.cos(angle), math.sin(angle))
        stretch = lambda q: (lambda along: (q[0] + (g - 1) * along * unit[0], q[1] + (g - 1) * along * unit[1]))(
            q[0] * unit[0] + q[1] * unit[1])
        offset = lambda q: -g * g * (q[0] * wind[0] + q[1] * wind[1])
        for a in pts:
            for b in pts:
                still_medium = g * math.dist(stretch(a), stretch(b)) + offset(b) - offset(a)
                worst = max(worst, abs(wind_delay(a, b, wind) - still_medium))
    assert worst < 1e-9
    print(f'steady wind: delays equal those of a still medium with stretched positions plus clock offsets '
          f'(largest difference {worst:.1e})')
    pool = [ring(1), ring(-1)] + [x for x in single_writer((2, 2, 2), 3, (0, 1, 2)) if broadcast(x)][::7]
    for trial in range(40):
        pts = [(rng.randint(-9, 9), rng.randint(-9, 9)) for _ in range(3)]
        sym = {(i, j): Fraction(round(1000 * math.dist(pts[i], pts[j])) + 1000, 1000)
               for i in range(3) for j in range(3) if i != j}
        off = [Fraction(rng.randint(-400, 400), 1000) for _ in range(3)]
        shifted = {(i, j): d + off[j] - off[i] for (i, j), d in sym.items()}
        for x in rng.sample(pool, 12):
            assert happens(x, sym) == happens(x, shifted)
    print(f'clock offsets: same results for a table and its shifted copy ({len(pool)} executions, 40 tables)')

    # nothing smaller
    print('search for a smaller loop test:')
    assert search_loops(SHAPES) == 0
    print('search for a smaller ring test:')
    assert search_rings([(2, 2, 2)]) == 0
    if '--search' in sys.argv:
        seven = [(4, 3), (5, 2), (6, 1), (3, 2, 2), (4, 2, 1), (3, 3, 1), (5, 1, 1), (2, 2, 2, 1), (3, 2, 1, 1),
                 (4, 1, 1, 1), (2, 2, 1, 1, 1), (3, 1, 1, 1, 1), (2, 1, 1, 1, 1, 1)]
        assert search_loops([(shape, 'xy') for shape in seven]) == 0
        assert search_rings([(3, 2, 2), (2, 2, 2, 1), (2, 2, 1, 1)]) == 0
    print('all checks passed')
