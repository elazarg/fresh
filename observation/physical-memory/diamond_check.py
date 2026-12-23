"""Rational finite checks for the countable construction in DIAMOND.md."""
from fractions import Fraction as F
from itertools import permutations, product


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def unit(i):
    u = F(1, i+1)
    return (1-u*u)/(1+u*u), 2*u/(1+u*u)


def check_rays():
    directions = [unit(i) for i in range(1, 10)]
    for v, w in permutations(directions, 2):
        assert dot(v, v) == 1 and v[0] > 0
        b = (-w[1], w[0])
        b = tuple(-x/dot(v, b) for x in b)
        assert dot(w, b) == 0 and dot(v, b) == -1
    points = list(product([F(-3), F(-1, 2), F(0), F(2, 3), F(2)], repeat=2))
    offsets = [F(-3), F(-3, 2), F(0), F(1, 2), F(3)]
    hits = misses = skips = 0

    def time(k, s):
        return k+s-F(1, k+1)

    for s, k in product(offsets, [*range(2, 9), 50, 10**7]):
        if k < 2+abs(s):
            continue
        gap = F(1, 10*(k+1)**2)
        t = time(k, s)
        assert 0 < t-gap and t+k < 4*k-gap and time(5*k, s) > 4*k
        assert 4*(k-1) < 4*k-gap
        for prev in offsets:
            if prev <= s and k-1 >= 2+abs(prev):
                assert time(k-1, prev)+1 < t-gap
        for v, z in product(directions, points):
            dist2 = sum((k*x-y)**2 for x, y in zip(v, z))
            if dist2 < (t-gap)**2:
                hits += 1
            elif dist2 > t*t:
                misses += 1
            else:
                skips += 1
            if k == 10**7:
                offset = -dot(v, z)
                assert offset >= s or dist2 < (t-gap)**2
                assert offset <= s or dist2 > t*t
    print(f'{hits} probe hits, {misses} misses, {skips} omitted, all handoffs checked')


def check_inversion():
    def square(p):
        return p[0]**2 - dot(p[1:], p[1:])

    def image(p):
        return tuple(F(-x, square(p)) for x in p)

    def diff(p, q):
        return tuple(x-y for x, y in zip(p, q))

    points = [p for p in product(range(1, 6), range(-2, 3), range(-2, 3))
              if (p[0]-1)**2 >= dot(p[1:], p[1:])]
    for p in points:
        assert -1 <= image(p)[0] < 0
        for v in [unit(1), unit(3)]:
            h = (p[0]-dot(p[1:], v))/square(p)
            for length in [F(1, 3), F(3, 2), F(7), 1/(2*h)]:
                ray = (length, length*v[0], length*v[1])
                timelike = p[0] > length and square(diff(p, ray)) > 0
                assert timelike == (h < 1/(2*length))
    for p, q in product(points, repeat=2):
        change = diff(image(p), image(q))
        assert square(change)*square(p)*square(q) == square(diff(p, q))
        if p != q and square(change) >= 0:
            assert (p[0]-q[0])*change[0] > 0
    print(f'Inversion and time orientation checked on {len(points)**2} pairs')


if __name__ == '__main__':
    check_rays()
    check_inversion()
