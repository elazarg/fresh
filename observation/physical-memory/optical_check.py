"""Which families of observers can pass the curvature test of ACCELERATION.md?

For parts at rest in a static (or conformally static) spacetime -f dt^2 + h, the delays are
distances in the optical metric h / f.  Checked here:

  * the sectional curvatures of the optical metric for hovering observers outside a static
    mass, for the static patches of de Sitter and anti-de Sitter space, and for rigid
    acceleration (symbolic);
  * the fixed 171-operation program returns all ones on the optical distances of a small
    triangle in a plane through a static mass, at several radii, and on a hyperbolic plane
    (distances by numerical integration of geodesics, replay by acceleration_check);
  * the same triangle on a sphere has all three sides too short.

Run:  .venv/bin/python -B observation/physical-memory/optical_check.py
"""
import math
from fractions import Fraction

import sympy as sp

from acceleration_check import experiment, replay

RADII = (28, 49, 16)                                # distances from the register O to A, B, C
RATIOS = [(9, 4), (9, 7), (9, 4)]                   # side to next / radius, in the flat triangle
SIDES = (63, 63, 36)
S5 = math.sqrt(5)
CORNERS = [(-76 / 3, -16 * S5 / 3), (-22 / 3, 65 * S5 / 3), (32 / 3, -16 * S5 / 3)]   # from O


# ---- symbolic: sectional curvatures of coordinate planes of a diagonal metric

def sectional(diagonal, coords):
    n = len(coords)
    g = sp.diag(*diagonal)
    ginv = g.inv()
    gamma = [[[sum(ginv[a, d] * (sp.diff(g[d, b], coords[c]) + sp.diff(g[d, c], coords[b])
                                 - sp.diff(g[b, c], coords[d])) for d in range(n)) / 2
               for c in range(n)] for b in range(n)] for a in range(n)]

    def riemann(a, b, c, d):                        # R^a_{bcd}
        return (sp.diff(gamma[a][b][d], coords[c]) - sp.diff(gamma[a][b][c], coords[d])
                + sum(gamma[a][c][e] * gamma[e][b][d] - gamma[a][d][e] * gamma[e][b][c] for e in range(n)))

    return {(i, j): sp.simplify(riemann(i, j, i, j) / g[j, j]) for i in range(n) for j in range(i + 1, n)}


def symbolic():
    r, th, ph, m, ell, z, y1, y2 = sp.symbols('r theta phi m ell z y1 y2', positive=True)
    spherical = lambda f: sectional([1 / f**2, r**2 / f, r**2 * sp.sin(th)**2 / f], [r, th, ph])

    mass = spherical(1 - 2 * m / r)
    radial = -m * (2 * r - 3 * m) / r**4
    assert sp.simplify(mass[0, 1] - radial) == 0 and sp.simplify(mass[0, 2] - radial) == 0
    assert sp.simplify(mass[1, 2] - m * (4 * r - 9 * m) / r**4) == 0
    print('outside a static mass: planes through the centre have curvature -m(2r-3m)/r^4, '
          'the plane across the radius +m(4r-9m)/r^4')

    assert all(sp.simplify(k + 1 / ell**2) == 0 for k in spherical(1 - r**2 / ell**2).values())
    assert all(sp.simplify(k - 1 / ell**2) == 0 for k in spherical(1 + r**2 / ell**2).values())
    print('static patch of de Sitter space: curvature -1/l^2 in every plane; anti-de Sitter: +1/l^2')

    assert all(sp.simplify(k + 1) == 0 for k in sectional([1 / z**2] * 3, [z, y1, y2]).values())
    print('rigid acceleration: curvature -1 in every plane, in units of the acceleration at height 1')


# ---- numeric: a plane through a static mass, metric dr^2/f^2 + r^2 dphi^2/f, f = 1 - 2m/r

def shoot(m, start, direction, length, steps=600):
    """End point of the geodesic from `start` with the given unit direction (radial, angular)."""
    r, phi = start
    f = 1 - 2 * m / r
    y = [r, phi, f * direction[0], math.sqrt(f) / r * direction[1]]

    def rhs(y):
        r, _, dr, dphi = y
        f, fp = 1 - 2 * m / r, 2 * m / r**2
        return [dr, dphi,
                fp / f * dr * dr + (r * f - r * r * fp / 2) * dphi * dphi,
                -2 * (1 / r - fp / (2 * f)) * dr * dphi]

    h = length / steps
    for _ in range(steps):
        k1 = rhs(y)
        k2 = rhs([a + h / 2 * b for a, b in zip(y, k1)])
        k3 = rhs([a + h / 2 * b for a, b in zip(y, k2)])
        k4 = rhs([a + h * b for a, b in zip(y, k3)])
        y = [a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(y, k1, k2, k3, k4)]
    return y[0], y[1]


def distance(m, p, q):
    """Length of the geodesic from p to q, by Newton iteration on direction and length."""
    f = 1 - 2 * m / p[0]
    frame = lambda x: ((x[0] - p[0]) / f, (x[1] - p[1]) * p[0] / math.sqrt(f))
    want = frame(q)
    angle, length = math.atan2(want[1], want[0]), math.hypot(*want)
    for _ in range(30):
        miss = lambda a, l: [u - v for u, v in zip(frame(shoot(m, p, (math.cos(a), math.sin(a)), l)), want)]
        e0 = miss(angle, length)
        if math.hypot(*e0) < 1e-11 * length:
            break
        da, dl = 1e-6, 1e-6 * length
        ja = [(u - v) / da for u, v in zip(miss(angle + da, length), e0)]
        jl = [(u - v) / dl for u, v in zip(miss(angle, length + dl), e0)]
        det = ja[0] * jl[1] - ja[1] * jl[0]
        angle -= (e0[0] * jl[1] - e0[1] * jl[0]) / det
        length -= (ja[0] * e0[1] - ja[1] * e0[0]) / det
    else:
        raise AssertionError('no convergence')
    return length


def excess_near_mass(m, r0, scale, turn):
    """Sides of the triangle built from O at radius r0, divided by the scale, minus 63, 63, 36."""
    points = []
    for (x, y), radius in zip(CORNERS, RADII):
        a = math.atan2(y, x) + turn
        points.append(shoot(m, (r0, 0.0), (math.cos(a), math.sin(a)), scale * radius))
    return [distance(m, points[i], points[(i + 1) % 3]) / scale - SIDES[i] for i in range(3)]


def excess_constant_curvature(k, scale):
    """The same triangle on a surface of constant curvature k (law of cosines)."""
    out = []
    for i in range(3):
        j = (i + 1) % 3
        cos = (CORNERS[i][0] * CORNERS[j][0] + CORNERS[i][1] * CORNERS[j][1]) / (RADII[i] * RADII[j])
        a, b = scale * RADII[i], scale * RADII[j]
        if k < 0:
            w = math.sqrt(-k)
            d = math.acosh(math.cosh(w * a) * math.cosh(w * b) - math.sinh(w * a) * math.sinh(w * b) * cos) / w
        else:
            w = math.sqrt(k)
            d = math.acos(math.cos(w * a) * math.cos(w * b) + math.sin(w * a) * math.sin(w * b) * cos) / w
        out.append(d / scale - SIDES[i])
    return out


def predicted(k, scale):
    """First term of the expansion: -k t^2 |a_i ^ a_j|^2 / (6 |a_i - a_j|)."""
    wedge = lambda u, v: u[0] * v[1] - u[1] * v[0]
    return [-k * scale**2 * wedge(CORNERS[i], CORNERS[(i + 1) % 3])**2 / (6 * SIDES[i]) for i in range(3)]


REFERENCE = experiment(RADII, RATIOS, (Fraction(1, 100),) * 3)[0]
PROGRAM = [[op for j, _, op in sorted(REFERENCE) if j == i] for i in range(3)]


def all_ones(excess):
    """Run the fixed 171-operation program on a triangle with these side excesses."""
    assert all(0 < e <= 0.01 for e in excess), excess
    exact = tuple(Fraction(e).limit_denominator(10**12) for e in excess)
    rows, sides = experiment(RADII, RATIOS, exact)
    assert [[op for j, _, op in sorted(rows) if j == i] for i in range(3)] == PROGRAM
    _, reads, _ = replay(rows, RADII, sides)        # asserts that every read returns 1
    return len(rows), len(reads)


if __name__ == '__main__':
    symbolic()

    flat = max(abs(e) for e in excess_near_mass(0.0, 6.0, 0.01, 0.7))
    assert flat < 1e-9
    print(f'no mass: the integrator gives the flat triangle (largest error {flat:.1e})')

    for r0, scale in ((6.0, 0.012), (10.0, 0.025), (30.0, 0.13), (3.2, 0.0045)):
        k = -(2 * r0 - 3) / r0**4                   # m = 1
        for turn in (0.0, 1.1, 2.5):
            got = excess_near_mass(1.0, r0, scale, turn)
            want = predicted(k, scale)
            assert all(abs(g - w) < 0.2 * w for g, w in zip(got, want)), (r0, got, want)
            size = all_ones(got)
        print(f'r = {r0} GM/c^2, triangle sides up to {63 * scale:.2f} GM/c^2: excess '
              f'{[round(g, 5) for g in got]}, the program of {size[0]} operations returns {size[1]} ones')

    got = excess_constant_curvature(-1.0, 0.0008)
    assert all(abs(g - w) < 0.05 * w for g, w in zip(got, predicted(-1.0, 0.0008)))
    print('hyperbolic plane (rigid acceleration, static de Sitter, open universe):', all_ones(got)[1], 'ones')

    got = excess_constant_curvature(1.0, 0.0008)
    assert all(g < 0 for g in got)
    print('sphere (anti-de Sitter, closed universe): every side too short', [round(g, 6) for g in got])

    factor = min(predicted(-1.0, 1.0)) / max(SIDES)**3      # curvature -2GM/(c^2 r^3)
    print(f'timing: smallest excess = {factor:.2e} * (2GM/c^3) * (size/distance)^3')
    assert abs(factor - 487.6 / 63**3) < 1e-4
    print('all checks passed')
