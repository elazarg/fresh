"""Finite checks for CLOSURE.md and the two-flash example in ECHOES.md.

The oscillator samples use floating point. The schedule and solver checks are exact.
"""
import math
import random
import sys
from fractions import Fraction as F
from itertools import product

import z3

import complete_check as stationary
from echo_check import Build, echo
from horizon_check import Part, bounce, landing, lawful, occurs
from ladder_check import simulate, solve, test
from pattern_check import Line, program_of, replay_on_lines, show, size, straight
from rotation_check import loop_margin
from triple_check import Map

BUMP = Map([(0, 0), (F(1, 2), F(3, 4)), (1, 1)])


def periodic(t):
    return int(t // 1) + BUMP(t % 1)


def clocks():
    """Conjugate the small static extra delay 1/(2m) to an approximation of F.

    Choose h commuting with translation by 1. The mesh points of h are
    consecutive iterates of the bump, except for the two endpoints.
    On the interior cells the conjugacy is exact. Check the maximum
    error on all breakpoints, including the wrap to the next cell.
    """
    prev = F(1)
    for m in (2, 4, 8, 16, 32):
        values = [F(1, 2)]
        for _ in range(m-1):
            values = [BUMP.inverse()(values[0]), *values, BUMP(values[-1])]
        values = [F(0), *values, F(1)]
        # Compare h(x+epsilon) to F(h(x)) on [0,1]. Both are affine on
        # each mesh cell since the kink at 1/2 is a mesh image.
        shifted = values[1:] + [values[1]+1]
        errors = [abs(y-periodic(x)) for x, y in zip(values, shifted)]
        assert not any(errors[1:-2])
        assert max(errors) < prev
        prev = max(errors)
    assert prev < F(1, 100000)
    print('Periodic example, five exact conjugacy bounds, last error', prev)


def lex_schedule(n, edges):
    """Strict potentials for x[v] > x[u] + (a,b) in lexicographic order.

    Add a third, smaller unit of slack to every edge. Positive cycles
    in the triple order are exactly nonnegative cycles of the pair order.
    """
    values = [(0, 0, 0)] * n
    for _ in range(n):
        old = values.copy()
        for u, v, a, b in edges:
            k, l, gap = old[u]
            values[v] = max(values[v], (k+a, l+b, gap+1))
        if old == values:
            return values
    return None


def moving_time(value, n):
    """Put the pair (k,l) at k+f^l(1/2), with gaps within one iterate."""
    k, l, gap = value
    r = F(1, 2) + F(gap, 4*(n+1))
    for _ in range(abs(l)):
        r = (BUMP if l >= 0 else BUMP.inverse())(r)
    return k+r


def test_patterns():
    rng = random.Random(927)
    yes = no = 0
    for _ in range(240):
        n = rng.randint(4, 14)
        place = [rng.randrange(3) for _ in range(n)]
        edges = []
        for i in range(3):
            chain = [u for u in range(n) if place[u] == i]
            edges.extend((u, v, 0, 0) for u, v in zip(chain, chain[1:]))
        for _ in range(n):
            u, v = rng.sample(range(n), 2)
            if place[u] == place[v]:
                continue
            a, b = int(place[u] != 0), int(place[u] == 2)
            edges.append((u, v, a, b) if rng.randrange(2) else (v, u, -a, -b))
        times = lex_schedule(n, edges)
        # One stationary arrangement. Multiply by 2n+1 to clear denominators.
        solver = z3.Solver()
        t = [z3.Real(f't{i}') for i in range(n)]
        solver.add([t[v] > t[u]+a*(2*n+1)+b for u, v, a, b in edges])
        assert solver.check() == (z3.sat if times else z3.unsat)
        if times is None:
            no += 1
            continue
        yes += 1
        # Replay the strict schedule in the moving apparatus itself.
        actual = [moving_time(v, n) for v in times]
        for u, v, a, b in edges:
            if a < 0:
                u, v = v, u
                source = periodic(actual[u]) if b else actual[u]
                assert source+1 > actual[v]
            else:
                source = periodic(actual[u]) if b else actual[u]
                assert source+a < actual[v]
    assert min(yes, no) > 0
    print('Lexicographic cycles vs stationary feasibility, replays', yes, 'refutations', no)


def check_limit():
    """The round trips AB, AC, BC are 1, 1+eps, 2+eps."""
    def table(eps):
        return stationary.triangle(F(1, 2), 1+eps/2, (1+eps)/2)

    blocks = [stationary.comparison(0, 1, 0, 2, 1, 1),
              stationary.comparison(0, 2, 0, 1, 1, 2)]
    programs = {stationary.run(blocks, table(eps)) for eps in (F(1, 2), F(1, 53), F(1, 10**6))}
    assert len(programs) == 1
    prog = programs.pop()
    assert stationary.size(prog) == 26
    d = table(F(0))
    for p in product(range(3), repeat=3):
        assert not stationary.possible(prog, [[d[i][j] for j in p] for i in p])
    print('26 operations, three positive delays replayed, all 27 limit placements refuted')


def nested(word, t):
    """Action of a lexicographically ordered integer vector on a rational clock."""
    a, *rest = word
    if not rest or t.denominator == 1:
        return t+a
    cell = t // 1
    y = 2*(t-cell)-1
    inside = nested(rest, y/(1-abs(y)))
    return cell+a+(1+inside/(1+abs(inside)))/2


def check_scales():
    rng = random.Random(179)
    for rank in range(1, 7):
        zero = (0,)*rank
        add = lambda a, b: tuple(x+y for x, y in zip(a, b))
        neg = lambda a: tuple(-x for x in a)
        basis = [tuple(int(i == j) for i in range(rank)) for j in range(rank)]
        echoes = [zero, basis[0]] + [add((i,)+zero[1:], basis[i-1]) for i in range(2, rank+1)]
        # An input strictly inside the nested cell at every tested depth.
        t = F(1, 2)
        for _ in range(rank):
            t = (1+t/(1+abs(t)))/2
        for i in range(1, rank):
            small = tuple(10**6*x for x in basis[i])
            assert t < nested(small, t) < nested(basis[i-1], t)
        for _ in range(100):
            u = F(rng.randrange(-200, 201), 31)
            a, b = [tuple(rng.randint(-4, 4) for _ in zero) for _ in range(2)]
            assert nested(a, nested(b, u)) == nested(add(a, b), u)
            assert nested(a, u) <= nested(b, u) if a < b else nested(a, u) >= nested(b, u)
            i, j = rng.sample(range(rank+1), 2)
            v = nested(echoes[i], u)
            arrival = max(u, nested(neg(echoes[j]), v))
            assert v <= nested(echoes[j], arrival)
            assert arrival == nested(max(zero, add(echoes[i], neg(echoes[j]))), u)
    print('One spatial line, ranks 1 to 6, 600 exact compositions and arrivals')


def check_meeting():
    world = [Part(straight(1), -1, 1), Part(straight(2), -1, 1)]
    assert lawful(world) and landing(world, 1, 0, F(3, 4)) is None
    assert all(occurs(*bounce(n, True), world, lines=[0, 1]) for n in (1, 4, 12, 32))
    assert not occurs(*bounce(1, False), [world[0]] * 2)
    print('Meeting with a horizon, up to 32 legs in both directions, coincident control refuted')


def check_asymmetry():
    # Directed unit circle on three sites. The 15-operation loop succeeds
    # while the 8-operation test fails for every assignment of the four parts.
    d = [[F((j-i) % 3) for j in range(3)] for i in range(3)]
    walk = [(i, (i+1) % 3, kind) for kind in ('M', 'L') for i in range(3)]
    assert stationary.size(stationary.run([stationary.even(walk)], d)) == 15
    for a, b, x, y in product(range(3), repeat=4):
        parts = [(i, site, bit, loc) for i, site in enumerate([a, b]) for bit, loc in [('x', x), ('y', y)]]
        out = {(i, bit): d[site][loc] for i, site, bit, loc in parts}
        back = {(i, bit): d[loc][site] for i, site, bit, loc in parts}
        assert loop_margin(out, back, False)[0] <= 0
    print('Directed triangle, 15 operations replayed, all 81 placements of the 8-operation test refuted')


def check_oscillator():
    def q(t, period=1):
        return t+1+0.1*math.sin(math.tau*t/period)

    # In period two, a single launch separates the two compositions.
    assert math.isclose(q(0.5+1, 2), 2.4) and math.isclose(q(0.5, 2)+1, 2.6)
    # In period one, compare every P,Q word through nine letters with
    # the stationary delays 1 and 1 + sign/10. Include the empty route.
    for s, sign in [(0, 0), (0.25, 1), (0.5, 0), (0.75, -1), (1, 0)]:
        by_delay = {}
        for n in range(10):
            for route in product('PQ', repeat=n):
                t = s
                for step in route:
                    t = t+1 if step == 'P' else q(t)
                by_delay.setdefault(10*n + sign*route.count('Q'), []).append(t)
        groups = [by_delay[key] for key in sorted(by_delay)]
        assert sum(map(len, groups)) == 1023
        assert all(max(g)-min(g) < 1e-10 for g in groups)
        assert all(max(a)+1e-10 < min(b) for a, b in zip(groups, groups[1:]))

    # Use the arrival back at A as each cell's clock. Both y writes
    # occur at exact sine extrema, so all effective times are rational.
    ev, rf, mo = test([['Wy1', 'Wx1', 'Wx2', 'Wy2'], ['Rx1', 'Ry0', 'Ry2', 'Rx1']], x='12', y='12')
    t = [F(x, 100) for x in (25, 27, 73, 75, 130, 132, 168, 170)]
    effective = [t[0]+F(11, 10), t[1]+1, t[2]+1, t[3]+F(9, 10), *t[4:]]
    assert simulate(ev, t, effective) == (rf, mo)
    assert not solve(ev, rf, mo, 'aniso')
    print('Oscillator, 1023 words at each of five phases, 8 operations replayed and fixed delays refuted')


def triple(k):
    """Order on the spatial line is C,A,B. Clocks in this object are u=t-x."""
    g = BUMP
    for _ in range(k-1):
        g = BUMP.after(g)
    knots = [(r+2, s) for s, r in g.knots] + [(r+3, s+1) for s, r in BUMP.knots[1:]]
    return [Part(straight(1)), Part(straight(1, 1)), Part(Line(knots, 1))]


def two_flashes(world):
    build = Build(world)
    x = build.event(0, F(1, 4))
    y = build.event(0, (BUMP(x[1])+BUMP(BUMP(x[1])))/2)
    p3, qp, pq = [1, 0, 1, 0, 1], [1, 0, 2], [2, 0, 1]
    for start, early, other, late in [(x, p3, x, qp), (x, qp, y, p3), (y, qp, x, pq)]:
        lo, hi = echo(world, start, early), echo(world, other, late)
        assert lo < hi
        target = build.event(0, (lo+hi)/2)
        build.along('S', start, early, target)
        build.along('N', other, late, target)
    build.along('N', x, [1], y)
    return build.pattern()


def one_flash(world, start):
    """Order with ties for words of up to six letters in P and Q."""
    times = [start]
    for i in range(2**6-1):
        times.extend(echo(world, (0, times[i]), [j]) for j in (1, 2))
    rank = {s: i for i, s in enumerate(sorted(set(times)))}
    return [rank[t] for t in times]


def check_flashes():
    a, b = triple(2), triple(3)
    assert lawful(a) and lawful(b)
    for i in range(-24, 25):
        assert one_flash(a, F(i, 8)) == one_flash(b, F(i, 8))
    chains, rel = two_flashes(b)
    prog = program_of(chains, rel)
    assert (sum(map(len, chains)), sum(k == 'S' for k, _, _ in rel), len(rel), size(prog)) == (28, 14, 30, 76)
    for world, expected in [(a, []), (b, [(0, 1, 2)])]:
        got = [p for p in product(range(3), repeat=3) if occurs(chains, rel, world, lines=p)]
        assert got == expected
    times = {e: e[1] for chain in chains for e in chain}
    assert replay_on_lines(chains, rel, [p.line for p in b], [0, 1, 2], times)
    print('Single flash: 49 samples, 127 words each. Two flashes: 54 placements, 76 operations replayed')
    if '--show' in sys.argv:
        show('Two flashes, all reads return 1', prog)


if __name__ == '__main__':
    clocks()
    test_patterns()
    check_limit()
    check_scales()
    check_meeting()
    check_asymmetry()
    check_oscillator()
    check_flashes()
