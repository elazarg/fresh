"""DT37. Exact certificates for both orders of optimizing a six-row device."""
from functools import cache
from itertools import product

import z3

# For each answer, the center then the left and right rows.
ROWS = [(y ^ (i == 0), i == 1, i == 2) for y in (0, 1) for i in range(3)]


@cache
def policies(active):
    """Record depths and the leaf partition. Only splitting probes matter."""
    out = {((0,)*6, (active,))}
    for probe in range(3):
        left, right = [tuple(i for i in active if ROWS[i][probe] == b)
                       for b in (0, 1)]
        if not left or not right:
            continue
        for (a, u), (b, v) in product(policies(left), policies(right)):
            cost = tuple(a[i]+b[i]+(i in active) for i in range(6))
            out.add((cost, tuple(sorted(u+v))))
    return out


def differences(masses, pi, bound):
    """Each expression is the excess over bound * cost for a binary marking."""
    for depths, leaves in policies(tuple(range(6))):
        cost = sum(d*w*(pi if j >= 3 else 1-pi)
                   for j, (d, w) in enumerate(zip(depths, masses)))
        delta = [sum(masses[i] if i >= 3 else -masses[i] for i in leaf)
                 for leaf in leaves]
        for chosen in product((0, 1), repeat=len(delta)):
            yield sum(v for v, b in zip(delta, chosen) if b) - bound*cost


def verify(name, conditions, masses, priors, bound):
    # All masses are scaled by the same positive denominator.
    unique = {}
    for pi in priors:
        for expr in differences(masses, pi, bound):
            poly = z3.simplify(expr, som=True)
            unique[poly.sexpr()] = poly
    solver = z3.SolverFor("QF_NRA")
    solver.add(*conditions)
    assert solver.check() == z3.sat
    solver.add(z3.Or(*(expr > 0 for expr in unique.values()),
                     *(v < 0 for v in masses),
                     sum(masses[:3]) != sum(masses[3:]),
                     sum(masses[:3]) <= 0))
    status = solver.check()
    assert status == z3.unsat, status
    print(name, len(unique), "distinct polynomial excesses, no violation.")


def main():
    assert len(policies(tuple(range(6)))) == 50
    a, p, b = z3.Reals("a p b")
    # Center masses x=1-h/D and y=a+h/D. Scale by 2D.
    d = 2-3*a-a*p
    h = 4*a*a*p
    y = a*d+h
    verify("Prior first", [a > 0, a*a+11*a == 4, p >= 0, 2*p <= 1],
           [2*(d-h), h, h, 2*y, d-y, d-y], [p], a)
    # x = sqrt(21)-4 = 10*b-3, uniform sides. Scale by two.
    x = 10*b-3
    verify("Row laws first", [b > 0, 5*b*b+b == 1],
           [2*x, 1-x, 1-x]*2, [0, 1], b)


if __name__ == "__main__":
    main()
