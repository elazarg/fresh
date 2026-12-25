#!/usr/bin/env python3
"""Checks for AXIOMS.md: light contact, null hyperplanes and lines from 'before' alone, and maps that bend lines unseen."""
import math, random
from fractions import Fraction as F
rnd = random.Random(7)
q = lambda n=9: F(rnd.randint(-60, 60), rnd.randint(1, n))
sub = lambda X, Y: tuple(a - b for a, b in zip(X, Y)); add = lambda X, Y, k=1: tuple(a + k * b for a, b in zip(X, Y))
dot = lambda X, Y: X[0] * Y[0] - sum(a * b for a, b in zip(X[1:], Y[1:]))
before = lambda X, Y: Y[0] > X[0] and dot(sub(Y, X), sub(Y, X)) > 0
contact = lambda X, Y: X != Y and dot(sub(Y, X), sub(Y, X)) == 0
def light(D):                                                               # a rational null vector to the future
    p = [q() for _ in range(D - 2)]; n = sum(a * a for a in p); return (1 + n, 1 - n, *(2 * a for a in p))
point = lambda D: tuple(q() for _ in range(D))

def contacts():
    n = 0
    for D in (2, 3, 4):
        for _ in range(1500):
            X, k = point(D), light(D); Y = add(X, k, abs(q()) + 1); Z = add(Y, (sum(map(abs, Y)) + 1 + abs(q()), *(q() / 60 for _ in range(D - 1))))
            if before(Y, Z): assert before(X, Z) and not before(X, Y); n += 1
            Y = point(D); v = sub(Y, X); s = dot(v, v)
            if s >= 0: continue
            # unrelated and not in contact: some event straight after Y misses X
            e = F(1, 2)
            while before(X, add(Y, (e, *[0] * (D - 1)))): e /= 2
            assert before(Y, add(Y, (e, *[0] * (D - 1)))); n += 1
    print(f'  {n} pairs in 2, 3, 4 dimensions of spacetime: light contact is seen from the later events')

def hyperplanes():
    one = none = 0
    for D in (2, 3, 4):
        for i in range(1500):
            P, k, X = point(D), light(D), point(D)
            if i % 2 and D > 2:                                             # put X into the hyperplane of the ray
                w = sub(X, P); X = add(P, (w[0], w[1] + dot(k, w) / k[1], *w[2:])) if k[1] else X
            w = sub(X, P); a, b = dot(k, w), dot(w, w)                      # (w - s k)^2 = b - 2 s a
            if a: assert contact(X, add(P, k, b / (2 * a))) or X == add(P, k, b / (2 * a)); one += 1
            elif b: assert not any(contact(X, add(P, k, q())) for _ in range(5)); none += 1
    print(f'  events beside a light ray: {one} have one contact with it, {none} have none and lie in its hyperplane')

def lines():
    """A spacelike line is cut out by the null hyperplanes through two of its events. Needs at least two dimensions of space."""
    n = 0
    for D in (3, 4):
        for _ in range(1000):
            v = [rnd.gauss(0, 1) for _ in range(D)]; v[0] = rnd.uniform(-.95, .95) * math.hypot(*v[1:]); w = [rnd.gauss(0, 1) for _ in range(D)]
            best = 0
            for _ in range(40):                                             # null directions (1, n) with n.v' = v0
                m = math.hypot(*v[1:]); u = [a / m for a in v[1:]]; c = v[0] / m; r = [rnd.gauss(0, 1) for _ in u]; t = sum(a * b for a, b in zip(r, u)); r = [a - t * b for a, b in zip(r, u)]; h = math.hypot(*r)
                k = (1, *(c * a + math.sqrt(1 - c * c) * b / h for a, b in zip(u, r))); assert abs(dot(k, k)) < 1e-9 and abs(dot(k, v)) < 1e-9; best = max(best, abs(dot(k, w)))
            assert best > 1e-6; n += 1
    print(f'  {n} events off a spacelike line: a null hyperplane contains the line and misses the event')

def bending():
    """A conformal map without a pole nearby keeps every 'before' and every light contact and bends lines."""
    n = 0
    for D in (2, 3, 4):
        b = tuple(F(rnd.randint(-9, 9), 200) for _ in range(D)); s = lambda X: 1 + 2 * dot(b, X) + dot(b, b) * dot(X, X)
        f = lambda X: tuple((x + c * dot(X, X)) / s(X) for x, c in zip(X, b))
        P = [tuple(x / 60 for x in point(D)) for _ in range(20)]; P += [add(p, light(D), F(1, 9000)) for p in P]; assert all(s(p) > 0 for p in P)
        for X in P:
            for Y in P: assert before(X, Y) == before(f(X), f(Y)) and contact(X, Y) == contact(f(X), f(Y)); n += 1
        X, Y = P[0], P[1]; M = tuple((a + c) / 2 for a, c in zip(X, Y)); x, y, m = f(X), f(Y), f(M); d, e = sub(y, x), sub(m, x)
        assert any(d[i] * e[j] != d[j] * e[i] for i in range(D) for j in range(i))
    print(f'  {n} pairs keep their relation under a map that bends lines')

if __name__ == '__main__':
    contacts(); hyperplanes(); lines(); bending(); print('ok')
