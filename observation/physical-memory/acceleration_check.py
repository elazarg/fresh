"""Binary tests of rigid Euclidean vs uniformly accelerated placements. See ACCELERATION.md."""
import sys
from fractions import Fraction as F
from itertools import product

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


def replay(rows, radii, sides):
    order = sorted(range(len(rows)), key=rows.__getitem__)
    ev = [(i, op[0], op[1:-1]) for i, _, op in rows]
    times = [t for _, t, _ in rows]
    assert len({(i, t) for i, t, _ in rows}) == len(rows)

    def distance(i, x):
        if x == 'O':
            return radii[i]
        a, b = map('ABC'.index, x)
        assert i in (a, b)
        return 0 if i == a else sides[a if b == (a+1) % 3 else b]

    m = [t + (1 if kind == 'W' else -1)*distance(i, x)
         for t, (i, kind, x) in zip(times, ev)]
    rf, mo = simulate(ev, times, m)
    assert all(w is not None and rows[w][2][-1] == '1' for w in rf.values())
    assert len(rf)*3 == len(rows)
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


def main():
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
