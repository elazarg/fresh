"""Binary tests of rigid Euclidean vs uniformly accelerated placements. See ACCELERATION.md."""
import sys
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import factorial

from ladder_check import simulate


def experiment(radii, ratios, excess):
    """Times are affine in each side's excess over the tested lower bound."""
    rows = []
    sides = []
    for i, (p, q) in enumerate(ratios):
        j = (i+1) % 3
        r, e = radii[i], F(excess[i], 16)
        side = F(p*r, q) + 16*e
        sides.append(side)
        offset = i * 10 * max(radii) * max(a for a, _ in ratios)
        period = 2*r + 4*e
        for k in range(p):
            v = offset + k*period
            rows.extend([(i, v, 'WO0'), (j, v+r-radii[j]+e, 'WO1'),
                         (i, v+2*r+2*e, 'RO1')])
        links = []
        for h in range(2*q):
            s, t = (i, j) if h % 2 == 0 else (j, i)
            x = 'ABC'[s] + 'ABC'[t]
            u = offset + p*period - h*(side-4*e)
            w = u - side + 2*e
            rows.extend([(s, u, 'W'+x+'0'), (t, w, 'W'+x+'1'), (s, u+3*e, 'R'+x+'1')])
            links.append((u, w))
        # Local joins in the cycle. The read markers enforce the other comparisons.
        if e:
            assert links[0][0] > offset + p*period - 2*e
            assert all(a[1] < b[0] for a, b in zip(links, links[1:]))
            assert links[-1][1] < offset
    return rows, sides


def replay(rows, radii, sides, saved=0):
    order = sorted(range(len(rows)), key=rows.__getitem__)
    ev = [(i, op[0], op[1:-1]) for i, _, op in rows]
    times = [t for _, t, _ in rows]
    assert len({(i, t) for i, t, _ in rows}) == len(rows)

    def distance(i, x):
        if x == 'O':
            return 0 if i == 3 else radii[i]
        a, b = map('ABC'.index, x)
        assert i in (a, b)
        return 0 if i == a else sides[a if b == (a+1) % 3 else b]

    m = [t + (1 if kind == 'W' else -1)*distance(i, x)
         for t, (i, kind, x) in zip(times, ev)]
    rf, mo = simulate(ev, times, m)
    assert all(w is not None and rows[w][2][-1] == '1' for w in rf.values())
    assert len(rf)*3-saved == len(rows)
    # Check the binary encoding without relying on the source tags returned by simulate.
    for x in mo.keys() - {'O'}:
        local = [rows[k][2] for k in order if rows[k][2][1:-1] == x
                 and 'ABC'[rows[k][0]] == x[0]]
        remote = [rows[k][2] for k in order if rows[k][2][1:-1] == x
                  and 'ABC'[rows[k][0]] == x[1]]
        assert remote == ['W'+x+'1']*len(remote)
        assert local == ['W'+x+'0', 'R'+x+'1']*len(remote)
    return order, rf, mo


def check(radii, ratios, weights, lower, upper):
    # Compare coefficients in the weighted variance identity after dividing by w_i.
    for i, (p, q) in enumerate(ratios):
        assert weights[(i+1) % 3] * p*p >= sum(weights) * q*q
    rows, sides = experiment(radii, ratios, upper)
    assert len(rows) == sum(3*p+6*q for p, q in ratios)
    result = replay(rows, radii, sides)
    for ds in product(*zip(lower, upper)):
        other, lengths = experiment(radii, ratios, ds)
        # At a zero endpoint the schedule has ties. Check the limiting weak order.
        assert [other[k][:2] for k in result[0]] == sorted(row[:2] for row in other)
        if min(ds) > 0:
            assert replay(other, radii, lengths) == result
    print(f'{len(rows)} operations, {len(result[1])} binary reads, ratios {ratios}')
    if '--show' in sys.argv and len(rows) in (45, 171):
        for i, name in enumerate('ABC'):
            print(name, ' '.join(op for j, _, op in sorted(rows) if j == i))


def shared(x, e):
    """A helper at O supplies seven ones for the nine centre steps."""
    radii = [F(1), 4-F(2, 3)*x, 2-F(1, 6)*x]
    rows = [(3, 4*e, 'WO1')]
    bases = []
    for i, q in enumerate((1, 2, 2)):
        j = (i+1) % 3
        r = radii[i]
        base = 3*r/q
        bases.append(base)
        for k in range(3):
            t = k*(2*r+10*e)
            rows.append((i, t-r+(i+1)*e, 'WO0'))
            if k:
                rows.append((3, t+4*e, 'WO1'))
            rows.append((i, t+r+5*e, 'RO1'))
        for h in range(2*q):
            s, other = (i, j) if h % 2 == 0 else (j, i)
            cell = 'ABC'[s]+'ABC'[other]
            u = 5*r+30*e-h*(base+90*e)
            w = u-base-100*e
            rows.extend([(s, u, 'W'+cell+'0'), (other, w, 'W'+cell+'1'),
                         (s, u+F(1, 10), 'R'+cell+'1')])
            # Joins, including the remote write before the next local zero.
            if e:
                assert w < (u-base-90*e if h < 2*q-1 else -r+(i+1)*e)
                if not h:
                    assert u > 4*(r+5*e)+r+5*e
    return rows, radii, bases


def shared_check():
    x, e = F(1, 100), F(1, 10**6)
    rows, r, base = shared(x, e)
    assert len(rows) == 55
    sides = [s+200*e for s in base]
    order, rf, _ = replay(rows, r, sides, saved=2)
    assert len(rf) == 19 and list(rf.values()).count(0) == 3
    # Check both issue order and centre landings/views throughout the
    # triangular parameter domain by affinity and a strict interior replay.
    def centre(entries, radii):
        return {k: t+(1 if op[0]=='W' else -1)*(radii[i] if i < 3 else 0)
                for k, (i, t, op) in enumerate(entries) if op[1:] in ('O0', 'O1')}
    times = centre(rows, r)
    sequence = sorted(times, key=times.get)
    for u, v in [(F(0), F(0)), (x, F(0)), (x, e)]:
        other, radii, _ = shared(u, v)
        assert [other[k][:2] for k in order] == sorted(w[:2] for w in other)
        times = centre(other, radii)
        assert [times[k] for k in sequence] == sorted(times.values())
    for u, v in [(x, e), (x/2, e/4)]:
        other, radii, lengths = shared(u, v)
        for delta in product((101*v, F(1, 10)), repeat=3):
            result = replay(other, radii, [d+a for d, a in zip(lengths, delta)], saved=2)
            assert result[:2] == (order, rf)
    if '--show' in sys.argv:
        for i, name in enumerate('ABCH'):
            print(name, ' '.join(op for j, _, op in sorted(rows) if j == i))
    print('55 operations on 7 bits, 19 reads, seven helper writes for nine centre steps')


def hyperbolic_check():
    """Independent rational enclosures using the hyperbolic cosine rule."""
    def bounds(z, circular=False):
        # Cosine or hyperbolic cosine. With z <= 1 the omitted absolute
        # terms decrease by at least a factor of two at every step.
        assert 0 <= z <= 1
        sq = -z*z if circular else z*z
        v = sum(sq**i/F(factorial(2*i)) for i in range(12))
        err = 2*z**24/factorial(24)
        return v-err, v+err

    for t in (F(1, 10), F(1, 100), F(1, 1000)):
        rows, r, base = shared(t**4, t**6/10000)
        low, high = t**6/50, t**6
        for i in range(3):
            a, b = t*r[i], t*r[(i+1) % 3]
            c = bounds(t*t if i == 0 else t*t/2, True)
            if i:
                c = -c[1], -c[0]
            plus, minus = bounds(a+b), bounds(abs(a-b))
            # cosh(D) = ((1-cos(angle))*cosh(a+b)+(1+cos(angle))*cosh(a-b))/2
            values = [((1-z)*p+(1+z)*m)/2 for z, p, m in product(c, plus, minus)]
            assert bounds(t*(base[i]+low))[1] < min(values)
            assert max(values) < bounds(t*(base[i]+high))[0]
        for ds in product((low, high), repeat=3):
            replay(rows, r, [d+e for d, e in zip(base, ds)], saved=2)
    print('55 operations, hyperbolic placements at scales 1/10, 1/100 and 1/1000')


def bent():
    """Tangent-plane calculation, fixed local orders and minimum for three ratio blocks."""
    ratios = [(3, 1), (3, 2), (3, 2)]
    weights = [4, 1, 4]
    for i, (p, q) in enumerate(ratios):
        assert weights[(i+1) % 3]*p*p == sum(weights)*q*q

    # Coefficients of 1 and x = angle^2 in the three squared flat lengths.
    radii = [(1, 0), (4, -F(2, 3)), (2, -F(1, 6))]
    for i, (p, q) in enumerate(ratios):
        a, da = radii[i]
        b, db = radii[(i+1) % 3]
        sign, rate = [(1, 1), (-1, F(1, 2)), (-1, F(1, 2))][i]
        c, dc = a-sign*b, da-sign*db
        assert c*c == F(p, q)**2*a*a
        assert 2*c*dc+sign*a*b*rate*rate == F(p, q)**2*2*a*da
        assert (a*b*rate)**2 == (16, 16, 1)[i]

    def sample(x, deltas):
        r = [a+da*x for a, da in radii]
        rows, sides = experiment(r, ratios, deltas)
        return rows, r, sides

    # Affine in x and all three excesses. The apex and eight base
    # vertices span the entire region used in the proof.
    x = F(1, 100)
    top = x/100
    rows, r, sides = sample(x, [top]*3)
    order, rf, _ = replay(rows, r, sides)
    assert (len(rows), len(rf)) == (57, 19)
    for y in (F(0), x):
        for ds in product((0, y/100), repeat=3):
            other, _, _ = sample(y, ds)
            assert [other[k][:2] for k in order] == sorted(row[:2] for row in other)
    assert replay(*sample(x/2, [top/4, top/8, top/16]))[0] == order
    if '--show' in sys.argv:
        for i, name in enumerate('ABC'):
            print(name, ' '.join(op for j, _, op in sorted(rows) if j == i))

    # Allow unreduced ratios and give sharing its most optimistic cost.
    options = [(p, q) for p in range(1, 20) for q in range(1, 10) if 3*p+6*q <= 57]
    def contenders(shared):
        for triple in combinations_with_replacement(options, 3):
            replies = max(p for p, _ in triple) if shared else sum(p for p, _ in triple)
            cost = replies+sum(2*p+6*q for p, q in triple)
            if cost <= (55 if shared else 57) and sum(F(q, p)**2 for p, q in triple) == 1:
                yield triple
    assert list(contenders(False)) == list(contenders(True)) == [tuple(ratios)]
    for a, b, c in product(range(-2, 3), repeat=3):
        assert (a+4*b+2*c, 4*b+c) != (0, 0) or (a, b, c) == (0, 0, 0)
    print('57 operations on 7 bits, 19 reads, unique minimum ratios for three independent blocks')


def main():
    bent()
    shared_check()
    hyperbolic_check()
    radii = (16, 18, 20)
    ratios = [(2, 1), (2, 1), (3, 2)]
    excess = tuple(r + radii[(i+1) % 3] - F(p*r, q)
                   for i, (r, (p, q)) in enumerate(zip(radii, ratios)))
    check(radii, ratios, (2, 1, 1), tuple(d-F(1, 2) for d in excess), excess)

    # Flat reference triangle with centroid weighted 16,16,49.
    # A=(-18,0), B=(0,27 sqrt(5)), C=(18,0). Subtract the weighted centre.
    weights = (16, 16, 49)
    corners = [(-18, 0), (0, 27), (18, 0)]
    centre = [F(sum(w*v[k] for w, v in zip(weights, corners)), sum(weights)) for k in (0, 1)]
    def sq(a, b):
        return (a[0]-b[0])**2 + 5*(a[1]-b[1])**2
    radii = (28, 49, 16)
    ratios = [(9, 4), (9, 7), (9, 4)]
    for i, a in enumerate(corners):
        assert sq(a, centre) == radii[i]**2
        p, q = ratios[i]
        assert sq(a, corners[(i+1) % 3]) == F(p*radii[i], q)**2
    check(radii, ratios, weights, (0,)*3, (F(1, 100),)*3)

    p, q = 7, 4
    for _ in range(3):
        assert p*p-3*q*q == 1
        r, l = q*q, p*q+1
        assert 3*r*r < l*l < 4*r*r
        check((r,)*3, [(p, q)]*3, (1, 1, 1), (0,)*3, (1,)*3)
        p, q = 2*p+3*q, p+2*q


if __name__ == '__main__':
    main()
