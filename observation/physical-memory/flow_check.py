#!/usr/bin/env python3
"""Exact checks of the three planes, light contacts and the span argument in FLOW.md."""
from itertools import product

from sympy import Matrix, Rational, diag, eye, zeros


# Two negative directions and three positive ones, giving 2+1 spacetime.
metric = diag(-1, -1, 1, 1, 1)
identity = eye(5)
e, u, x, y, v = identity.columnspace()
f, g = u+v, (u-v)/2


def dot(a, b):
    return (a.T*metric*b)[0]


def reflect(n):
    return identity-2*n*n.T*metric/dot(n, n)


def generator(w):
    return (e*w.T-w*e.T)*metric


def motions():
    """Steps of pi/2, one unit and log(2), respectively."""
    k = generator(u)
    rotation = identity+k+k**2
    k = generator(f)
    shift = identity+k+k**2/2
    k = generator(v)
    boost = identity+3*k/4+k**2/4
    for w, step in ((u, rotation), (f, shift), (v, boost)):
        k = generator(w)
        assert k.T*metric+metric*k == zeros(5)
        assert k.rank() == (step-identity).rank() == 2
        assert step.T*metric*step == metric
        for power in range(-3, 4):
            a = step**power
            b = reflect(a*e)
            assert (b-identity).rank() == 1
            assert b*b == identity and b*reflect(e) == a*a
    assert rotation**4 == identity
    turn = identity.copy()
    turn[2:4, 2:4] = Matrix([[0, -1], [1, 0]])
    # A time translation plus spatial rotation cannot be two reflections.
    assert (turn*shift-identity).rank() == 4
    print('Three reflection products, periodic return and a rank-four turn checked')
    return shift, boost


def lift(t, a, b):
    return g+t*e+a*x+b*y+(-t*t+a*a+b*b)*f/2


def hyperbolic(n):
    z = Rational(2)**n
    return (z+1/z)/2, (z-1/z)/2


def contacts(shift, boost):
    """Both signs of the delay, plus the bounded physical diamond chart."""
    total = 0
    for a, b, distance in [(0, 0, 0), (3, 4, 5), (-4, 3, 5), (0, -2, 2)]:
        start = lift(0, a, b)
        for s in range(-6, 7):
            point = shift**s*start
            assert point == lift(-s, a, b)
            assert 2*dot(point, g) == s*s-distance**2
            assert (dot(point, g) == 0) == (abs(s) == distance)
            total += 1
    # I = u-v is a null direction at infinity for this physical chart.
    # In it the entire boost family lives in |time| + radius < 1.
    for m, direction in product(range(5), (x, y, (3*x-4*y)/5)):
        c, r = hyperbolic(m)
        w = c*u+r*direction
        assert dot(w, w) == -1
        for n in range(-6, 7):
            ch, sh = hyperbolic(n)
            point = boost**n*(v+w)
            assert point == ch*v+sh*e+w and dot(point, point) == 0
            assert dot(point, v+u) == ch-c
            assert (dot(point, v+u) == 0) == (abs(n) == m)
            scale = -dot(point, u-v)
            t, radius = sh/scale, r/scale
            assert scale > 0 and abs(t)+radius < 1
            # In this chart v+u is the origin.
            assert (radius**2-t**2)*scale == -dot(point, v+u)
            total += 1
    print(f'{total} exact interval comparisons on parallel and hyperbolic paths')


def cone(shift, boost):
    """An open piece of a cone determines the event that emitted it."""
    origin = lift(-7, 3, 2)
    directions = [x, (3*x+4*y)/5, (4*x+3*y)/5]
    contacts = [lift(-7+r, 3+r*w[2], 2+r*w[3])
                for r, w in product((2, 3), directions)]
    for transform in (identity, shift, boost, reflect(e), shift*boost*reflect(e)):
        constraints = Matrix.vstack(*[(transform*p).T*metric for p in contacts])
        assert constraints.rank() == 4
        assert constraints*transform*origin == zeros(len(contacts), 1)
    print('Six contacts on part of a cone determine the lifted source in five frames')


if __name__ == '__main__':
    translation, hyperbolic_step = motions()
    contacts(translation, hyperbolic_step)
    cone(translation, hyperbolic_step)
