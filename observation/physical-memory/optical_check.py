"""Which families of observers can pass the two curvature programs?

For parts at rest in a static (or conformally static) spacetime -f dt^2 + h, the delays are
distances in the optical metric h / f.  The program of ACCELERATION.md (171 operations) needs
a plane of negative curvature, the program of POSITIVE.md (164 operations) a plane of
positive curvature or a closed loop.  Checked here:

  * the sectional curvatures of the optical metric for hovering observers outside a static
    mass, for the static patches of de Sitter and anti-de Sitter space, and for rigid
    acceleration (symbolic);
  * outside a static mass both programs return all ones: the first on a small triangle in a
    plane through the centre, the second on a small rectangle across the radius (distances
    by numerical integration of geodesics in three dimensions, then exact replay);
  * on a hyperbolic plane the first passes and the rectangle of the second has sides too
    long; on a sphere the second passes and the triangle of the first has sides too short.

Run:  .venv/bin/python -B observation/physical-memory/optical_check.py
"""
import math
from fractions import Fraction

import numpy as np
import sympy as sp

import positive_check
from acceleration_check import experiment, replay

RADII = (28, 49, 16)                                # distances from the register O to A, B, C
RATIOS = [(9, 4), (9, 7), (9, 4)]                   # side to next / radius, in the flat triangle
SIDES = (63, 63, 36)
S5 = math.sqrt(5)
CORNERS = [(-76 / 3, -16 * S5 / 3), (-22 / 3, 65 * S5 / 3), (32 / 3, -16 * S5 / 3)]   # from O
HALF = 2 * math.asin(3 / 5)                         # angle between the half diagonals of a 3 by 4 rectangle


# ---- symbolic: connection and sectional curvatures of a diagonal metric

def connection(diagonal, coords):
    n = len(coords)
    g = sp.diag(*diagonal)
    ginv = g.inv()
    return [[[sum(ginv[a, d] * (sp.diff(g[d, b], coords[c]) + sp.diff(g[d, c], coords[b])
                                - sp.diff(g[b, c], coords[d])) for d in range(n)) / 2
              for c in range(n)] for b in range(n)] for a in range(n)]


def sectional(diagonal, coords):
    n = len(coords)
    gamma = connection(diagonal, coords)

    def riemann(a, b, c, d):                        # R^a_{bcd}
        return (sp.diff(gamma[a][b][d], coords[c]) - sp.diff(gamma[a][b][c], coords[d])
                + sum(gamma[a][c][e] * gamma[e][b][d] - gamma[a][d][e] * gamma[e][b][c] for e in range(n)))

    return {(i, j): sp.simplify(riemann(i, j, i, j) / diagonal[j]) for i in range(n) for j in range(i + 1, n)}


def symbolic():
    r, th, ph, m, ell, z, y1, y2 = sp.symbols('r theta phi m ell z y1 y2', positive=True)
    spherical = lambda f: sectional([1 / f**2, r**2 / f, r**2 * sp.sin(th)**2 / f], [r, th, ph])

    mass = spherical(1 - 2 * m / r)
    radial = -m * (2 * r - 3 * m) / r**4
    assert sp.simplify(mass[0, 1] - radial) == 0 and sp.simplify(mass[0, 2] - radial) == 0
    assert sp.simplify(mass[1, 2] - m * (4 * r - 9 * m) / r**4) == 0
    assert sp.simplify(sum(mass.values()) + 3 * m**2 / r**4) == 0
    print('outside a static mass: planes through the centre have curvature -m(2r-3m)/r^4, '
          'the plane across the radius +m(4r-9m)/r^4; the three add up to -3m^2/r^4')

    assert all(sp.simplify(k + 1 / ell**2) == 0 for k in spherical(1 - r**2 / ell**2).values())
    assert all(sp.simplify(k - 1 / ell**2) == 0 for k in spherical(1 + r**2 / ell**2).values())
    print('static patch of de Sitter space: curvature -1/l^2 in every plane; anti-de Sitter: +1/l^2')

    assert all(sp.simplify(k + 1) == 0 for k in sectional([1 / z**2] * 3, [z, y1, y2]).values())
    print('rigid acceleration: curvature -1 in every plane, in units of the acceleration at height 1')


# ---- numeric: the optical metric outside a mass, dr^2/f^2 + r^2 (dtheta^2 + sin^2 dphi^2)/f

class Mass:
    def __init__(self, m):
        r, th, ph = coords = sp.symbols('r theta phi', positive=True)
        v = sp.symbols('v0:3')
        f = 1 - 2 * sp.Float(m) / r
        diagonal = [1 / f**2, r**2 / f, r**2 * sp.sin(th)**2 / f]
        gamma = connection(diagonal, coords)
        pull = [-sum(gamma[a][b][c] * v[b] * v[c] for b in range(3) for c in range(3)) for a in range(3)]
        self.pull = sp.lambdify([*coords, *v], pull, 'math')
        self.scale = sp.lambdify(coords, [sp.sqrt(k) for k in diagonal], 'math')

    def shoot(self, p, vector, steps=400):
        """End of the geodesic from p whose initial velocity has these components in the
        orthonormal frame (radial, theta, phi) at p; its length is the length of the vector."""
        y = np.array([*p, *(c / s for c, s in zip(vector, self.scale(*p)))], dtype=float)
        rhs = lambda y: np.array([y[3], y[4], y[5], *self.pull(*y)])
        h = 1.0 / steps
        for _ in range(steps):
            k1 = rhs(y)
            k2 = rhs(y + h / 2 * k1)
            k3 = rhs(y + h / 2 * k2)
            k4 = rhs(y + h * k3)
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        return y[:3]

    def distance(self, p, q):
        """Length of the geodesic from p to q, by Newton iteration on its initial velocity."""
        scale = np.array(self.scale(*p))
        target = np.array(q, dtype=float)
        miss = lambda vector: (self.shoot(p, vector) - target) * scale
        vector = (target - np.array(p)) * scale
        for _ in range(40):
            e0 = miss(vector)
            if np.linalg.norm(e0) < 1e-11 * np.linalg.norm(vector):
                return float(np.linalg.norm(vector))
            step = 1e-6 * np.linalg.norm(vector)
            jac = np.array([(miss(vector + step * np.eye(3)[k]) - e0) / step for k in range(3)]).T
            vector = vector - np.linalg.solve(jac, e0)
        raise AssertionError('no convergence')

    def triangle(self, r0, scale, turn):
        """The triangle of ACCELERATION.md in a plane through the centre: side excesses."""
        o = (r0, math.pi / 2, 0.0)
        points = []
        for (x, y), radius in zip(CORNERS, RADII):
            a = math.atan2(y, x) + turn
            points.append(self.shoot(o, (scale * radius * math.cos(a), 0.0, scale * radius * math.sin(a))))
        return [self.distance(points[i], points[(i + 1) % 3]) / scale - SIDES[i] for i in range(3)]

    def rectangle(self, r0, scale, turn):
        """The 3 by 4 rectangle of POSITIVE.md across the radius: all distances, in units of the scale."""
        o = (r0, math.pi / 2, 0.0)
        points = [self.shoot(o, (0.0, 2.5 * scale * math.cos(a + turn), 2.5 * scale * math.sin(a + turn)))
                  for a in (0, HALF, math.pi, math.pi + HALF)]
        return [[0.0 if i == j else self.distance(points[min(i, j)], points[max(i, j)]) / scale
                 for j in range(4)] for i in range(4)]


def triangle_constant_curvature(k, scale):
    """Side excesses of the triangle on a surface of constant curvature k (law of cosines)."""
    out = []
    for i in range(3):
        j = (i + 1) % 3
        cos = (CORNERS[i][0] * CORNERS[j][0] + CORNERS[i][1] * CORNERS[j][1]) / (RADII[i] * RADII[j])
        out.append(side(k, scale * RADII[i], scale * RADII[j], cos) / scale - SIDES[i])
    return out


def rectangle_constant_curvature(k, scale):
    angle = [0, HALF, math.pi, math.pi + HALF]
    return [[0.0 if i == j else side(k, 2.5 * scale, 2.5 * scale, math.cos(angle[i] - angle[j])) / scale
             for j in range(4)] for i in range(4)]


def side(k, a, b, cos):
    w = math.sqrt(abs(k))
    if k < 0:
        return math.acosh(max(1.0, math.cosh(w * a) * math.cosh(w * b) - math.sinh(w * a) * math.sinh(w * b) * cos)) / w
    return math.acos(max(-1.0, min(1.0, math.cos(w * a) * math.cos(w * b) + math.sin(w * a) * math.sin(w * b) * cos))) / w


def predicted(k, scale):
    """First term of the expansion: -k t^2 |a_i ^ a_j|^2 / (6 |a_i - a_j|)."""
    wedge = lambda u, v: u[0] * v[1] - u[1] * v[0]
    return [-k * scale**2 * wedge(CORNERS[i], CORNERS[(i + 1) % 3])**2 / (6 * SIDES[i]) for i in range(3)]


REFERENCE = experiment(RADII, RATIOS, (Fraction(1, 100),) * 3)[0]
PROGRAM = [[op for j, _, op in sorted(REFERENCE) if j == i] for i in range(3)]


def negative_program(excess):
    """Run the fixed 171-operation program on a triangle with these side excesses."""
    assert all(0 < e <= 0.01 for e in excess), excess
    exact = tuple(Fraction(e).limit_denominator(10**12) for e in excess)
    rows, sides = experiment(RADII, RATIOS, exact)
    assert [[op for j, _, op in sorted(rows) if j == i] for i in range(3)] == PROGRAM
    _, reads, _ = replay(rows, RADII, sides)        # asserts that every read returns 1
    return len(rows), len(reads)


def positive_program(distances):
    """Run the fixed 164-operation program on four points with these distances."""
    exact = [[Fraction(d).limit_denominator(10**12) for d in row] for row in distances]
    return positive_check.runs(exact)


def defects(distances):
    """How much the sides fall short of 3, 4, 3, 4 after scaling the diagonals to 5."""
    return [round(want - distances[i][(i + 1) % 4] * 5 / distances[i][(i + 2) % 4], 5)
            for i, want in enumerate((3, 4, 3, 4))]


if __name__ == '__main__':
    symbolic()

    empty = Mass(0.0)
    flat = max(abs(e) for e in empty.triangle(6.0, 0.01, 0.7))
    square = empty.rectangle(6.0, 0.3, 0.4)
    flat = max(flat, max(abs(square[i][j] - want) for (i, j), want in
                         {(0, 1): 3, (1, 2): 4, (2, 3): 3, (3, 0): 4, (0, 2): 5, (1, 3): 5}.items()))
    assert flat < 1e-8
    print(f'no mass: the integrator gives the flat triangle and rectangle (largest error {flat:.1e})')

    mass = Mass(1.0)
    for r0, small, large in ((6.0, 0.012, 0.3), (10.0, 0.025, 0.6), (30.0, 0.13, 3.0), (3.2, 0.0045, 0.15)):
        through = -(2 * r0 - 3) / r0**4
        across = (4 * r0 - 9) / r0**4
        for turn in (0.0, 1.1, 2.5):
            got = mass.triangle(r0, small, turn)
            assert all(abs(g - w) < 0.2 * w for g, w in zip(got, predicted(through, small))), (r0, got)
            first = negative_program(got)
            distances = mass.rectangle(r0, large, turn)
            short = defects(distances)
            want = [2 * across * large**2, 1.5 * across * large**2] * 2      # first term of the expansion
            assert all(abs(s - w) < 0.25 * w for s, w in zip(short, want)), (r0, short, want)
            second = positive_program(distances)
        print(f'r = {r0} GM/c^2: triangle through the centre, {first[1]} of {first[1]} reads return 1; '
              f'rectangle across the radius (sides short by {short}), {second[1]} of {second[1]} reads return 1')

    got = triangle_constant_curvature(-1.0, 0.0008)
    assert all(abs(g - w) < 0.05 * w for g, w in zip(got, predicted(-1.0, 0.0008)))
    assert negative_program(got) == (171, 57)
    assert all(s < 0 for s in defects(rectangle_constant_curvature(-1.0, 0.05)))
    print('hyperbolic space (rigid acceleration, static de Sitter, open universe): '
          'the first program passes; the rectangle of the second has every side too long')

    assert all(g < 0 for g in triangle_constant_curvature(1.0, 0.0008))
    assert positive_program(rectangle_constant_curvature(1.0, 0.05)) == (164, 68)
    print('sphere (anti-de Sitter, closed universe): the second program passes; '
          'the triangle of the first has every side too short')

    factor = min(predicted(-1.0, 1.0)) / max(SIDES)**3      # curvature -2GM/(c^2 r^3)
    print(f'timing: smallest excess = {factor:.2e} * (2GM/c^3) * (size/distance)^3')
    assert abs(factor - 487.6 / 63**3) < 1e-4
    print('all checks passed')
