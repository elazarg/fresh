"""Exact certificates for recovering Newtonian point sources from orbital arcs."""

from itertools import product
from math import prod

from sympy import I, Matrix, Poly, Rational as Q, symbols


def circle_point(t):
    return (1 - t*t) / (1 + t*t), 2*t / (1 + t*t)


def check_quartics():
    w = symbols("w")
    a, b = 5, 3
    leading = Q(a*a - b*b, 4)
    mean = Q(a*a + b*b, 2)
    sites = set(product(range(-2, 3), range(-2, 3), [0, Q(1, 2), 2]))
    focal_sites = {(4, 0, 0), (-4, 0, 0), (5, 0, Q(9, 4)), (-5, 0, Q(9, 4))}
    sites.update(focal_sites)
    square_roots = []
    squarefree = set()
    for x, y, h in sorted(sites):
        p = Poly.from_list([leading, -a*x + I*b*y, mean + x*x + y*y + h*h,
                            -a*x - I*b*y, leading], w, extension=I)
        for t in map(Q, [0, 1, 2]):
            cos, sin = circle_point(t)
            v = cos + I*sin
            d = (a*cos - x)**2 + (b*sin - y)**2 + h*h
            assert (p.eval(v) - v*v*d).expand() == 0
        common = p.gcd(p.diff())
        if (x, y, h) in focal_sites:
            assert common.degree() == 2 and p.monic() == common**2
            assert all(common.gcd(previous).degree() == 0 for previous in square_roots)
            square_roots.append(common)
        else:
            assert common.degree() == 0 and p not in squarefree
            squarefree.add(p)
    print(f"Checked {len(sites)} orbital quartics, including four distinct square exceptions.")


def check_four_readings():
    a, b = 5, 3
    x, y, h, mass = -2, 3, 4, 7
    rows, values = [], []
    for t in map(Q, [0, 1, 2, 4]):
        cos, sin = circle_point(t)
        rows.append([1, cos, sin, cos*cos - sin*sin])
        values.append(((a*cos-x)**2 + (b*sin-y)**2 + h*h) / mass**2)
    constant, linear_x, linear_y, second = Matrix(rows).inv() * Matrix(values)
    found_mass_squared = Q(a*a-b*b, 2) / second
    found_x = -linear_x * found_mass_squared / (2*a)
    found_y = -linear_y * found_mass_squared / (2*b)
    found_height_squared = constant * found_mass_squared - Q(a*a+b*b, 2) - found_x**2 - found_y**2
    assert (found_x, found_y, found_height_squared, found_mass_squared) == (x, y, h*h, mass*mass)
    angles = [circle_point(Q(t)) for t in [0, 1, 2, 3]]
    failed = Matrix([[1, c, s, c*c-s*s] for c, s in angles])
    assert failed.rank() == 3 and prod(c+I*s for c,s in angles).expand() == 1
    print("Recovered one mass from four readings and certified a singular four-reading schedule.")


def check_six_mass_clouds():
    def reflection(normal):
        n = Matrix(normal)
        return Matrix.eye(3) - 2*n*n.T / n.dot(n)

    first = reflection([1, -1, 0])
    second = reflection([2, -1, -1])
    rotation = second * first
    point = Matrix([1, 3, 8])
    plus, minus = set(), set()
    for _ in range(6):
        plus.add(tuple(point))
        minus.add(tuple(first * point))
        point = rotation * point
    assert point == Matrix([1, 3, 8]) and len(plus) == len(minus) == 6
    assert not (plus & minus)
    for mirror in [first, second]:
        assert {tuple(mirror * Matrix(p)) for p in plus} == minus
        sample = (Matrix.eye(3) + mirror) * Matrix([-4, 9, 15])
        assert mirror * sample == sample
        def distances(cloud):
            return sorted((Matrix(p) - sample).dot(Matrix(p) - sample) for p in cloud)
        assert distances(plus) == distances(minus)
    print("Two different six-site clouds have identical folds in both rational scan planes.")


def check_axial_cancellations():
    for r in range(1, 7):
        n = 2*r
        parameters = [Q(j, n+1) for j in range(1, n+1)]
        roots = [2*v / (1+v*v) for v in parameters]  # sqrt(y)
        nodes = [x*x for x in roots]
        effective = [1/prod(x-other for other in nodes if x != other) for x in nodes]
        assert sum(1 for w in effective if w > 0) == r
        for k in range(n):
            assert sum(w*x**k for w, x in zip(effective, nodes)) == int(k == n-1)

        # Same total mass adds the constant row; the following odd powers give
        # the successive coefficients of the near-circle Taylor expansion.
        orders = [0] + [2*k+1 for k in range(n-2)]
        matrix = Matrix([[x**j for x in roots] for j in orders])
        weights, = matrix.nullspace()
        assert all(weights[j] * weights[j+1] < 0 for j in range(n-1))
        assert matrix * weights == Matrix.zeros(n-1, 1)
        assert sum(w*x**(2*n-3) for w, x in zip(weights, roots)) != 0
    print("Checked both sharp near-circle orders through six masses per cloud.")
    example = [-4522, 20672, -43282, 56202, -51015, 34048,
               -17003, 6328, -1713, 320, -37, 2]
    assert sum(x for x in example if x > 0) == 117572 and sum(example) == 0
    for degree in range(1, 22, 2):
        moment = sum(w * j**degree for j, w in enumerate(example, 1))
        assert (moment == 0) == (degree < 21)
    print("Certified the order-e^20 example with total mass 117572 in each cloud.")


if __name__ == "__main__":
    check_quartics()
    check_four_readings()
    check_six_mass_clouds()
    check_axial_cancellations()
