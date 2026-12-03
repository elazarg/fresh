#!/usr/bin/env python3
"""Exact arithmetic checks for the C7 Ptolemy bound and pentagon-cap barrier.

Uses only the Python standard library.  This verifies the finite algebraic
certificate, not the external theorems about tensor spectra or CAT(0) geometry.
Run: python verify_graph_results.py
"""

from fractions import Fraction as F
from itertools import combinations, permutations
import json
from pathlib import Path


def inverse_and_det(a):
    n = len(a)
    b = [[F(x) for x in row] + [F(i == j) for j in range(n)]
         for i, row in enumerate(a)]
    det = F(1)
    for j in range(n):
        pivot = next(i for i in range(j, n) if b[i][j])
        if pivot != j:
            b[pivot], b[j] = b[j], b[pivot]
            det = -det
        p = b[j][j]
        det *= p
        b[j] = [x / p for x in b[j]]
        for i in range(n):
            if i == j:
                continue
            p = b[i][j]
            b[i] = [x - p*y for x, y in zip(b[i], b[j])]
    assert all(b[i][j] == (i == j) for i in range(n) for j in range(n))
    return [row[n:] for row in b], det


def mv(a, x):
    return [sum(v*y for v, y in zip(row, x)) for row in a]


def c7_certificate():
    m = 7
    edges = list(combinations(range(m), 2))
    index = {edge: i for i, edge in enumerate(edges)}

    def coordinate(i, j):
        row = [F(0)] * len(edges)
        i, j = i % m, j % m
        if i != j:
            row[index[tuple(sorted((i, j)))]] = F(1)
        return row

    def add(*rows):
        return [sum(col) for col in zip(*rows)]

    def minus(row):
        return [-x for x in row]

    row_equations = [add(*(coordinate(v, j) for j in range(m)))
                     for v in range(m)]
    slack_equations = [add(coordinate(v, v+2*r),
                           coordinate(v, v+2*r+1),
                           minus(coordinate(v+2*r, v+2*r+1)))
                       for v in range(m) for r in (1, 2)]
    # Use all seven row equations, and all path slacks except (v,r)=(6,2).
    # Fix b=p_{0,2} as the final independent coordinate.
    B = row_equations + slack_equations[:-1] + [coordinate(0, 2)]
    inv, det = inverse_and_det(B)
    assert det == -4
    for j in range(21):
        assert mv(inv, [row[j] for row in B]) == [F(i == j) for i in range(21)]

    template_base = mv(inv, [F(7, 2)]*7 + [F(0)]*13 + [F(0)])
    template_slope = [row[-1] for row in inv]
    coefficients = []
    for edge, intercept, slope, row in zip(edges, template_base, template_slope, inv):
        d = min((edge[1]-edge[0]) % 7, (edge[0]-edge[1]) % 7)
        target = {1: (F(7, 8), F(0)), 2: (F(0), F(1)),
                  3: (F(7, 8), F(-1))}[d]
        assert (intercept, slope) == target
        R = sum(abs(x) for x in row[:7])
        D = sum(abs(x) for x in row[7:20])
        coefficients.append((edge, R, D))
    Rmax = max(R for _, R, _ in coefficients)
    Dmax = max(D for _, _, D in coefficients)
    assert Rmax == F(39, 4)
    assert Dmax == 32

    # At delta=2^-17, sqrt(2 delta) is exactly 1/256.
    delta = F(1, 2**17)
    sqrt_2delta = F(1, 256)
    assert sqrt_2delta**2 == 2*delta
    epsilon = Rmax*sqrt_2delta + 4*Dmax*delta
    assert epsilon == F(5, 128)
    a = F(7, 8)
    bmin = a/3 - 2*epsilon/3
    bmax = a/2 + 3*epsilon/2
    assert bmin == F(17, 64)
    assert bmax == F(127, 256)
    assert 0 <= bmin <= bmax <= a <= 1
    ptolemy_margin = a*bmin - 5*epsilon
    assert ptolemy_margin == F(19, 512) > 0
    upper_bound = F(49, 8) - delta
    assert upper_bound == F(802815, 131072)

    # Check the template Ptolemy deficit a^2 - b*c - c^2 = a*b
    # by its polynomial coefficients: (constant, b, b^2).
    assert (a*a-a*a, -a+2*a, F(1)-F(1)) == (0, a, 0)
    for b in [F(0), F(1), F(2), bmin, bmax]:
        c = a-b
        assert a*a-b*c-c*c == a*b

    result = {
        "determinant": str(det),
        "Rmax": str(Rmax), "Dmax": str(Dmax),
        "delta": str(delta), "epsilon": str(epsilon),
        "ptolemy_margin": str(ptolemy_margin),
        "c7_upper": str(upper_bound),
        "coefficient_norms": [
            {"edge": list(e), "row_l1": str(r), "slack_l1": str(d)}
            for e, r, d in coefficients],
        "B": [[str(x) for x in row] for row in B],
        "inverse": [[str(x) for x in row] for row in inv],
    }
    return result


def pentagon_barrier(m):
    assert m >= 7 and m % 2
    c = F(m*m, m*m-1)
    shifts = [[1 if ((i-h) % m) % 2 == 0 else -1 for i in range(m)]
              for h in range(m)]
    P = [[c * sum(F(s[i] != s[j]) for s in shifts) / m
          for j in range(m)] for i in range(m)]
    assert all(0 <= x <= 1 for row in P for x in row)
    assert all(P[i][j] <= P[i][k]+P[k][j]
               for i in range(m) for j in range(m) for k in range(m))
    # Exact Gram factor identity for Q=J-2P proves PSD, hence copositivity.
    assert all(F(1)-2*P[i][j] == c/m*sum(
        (F(s[i])-F(1,m))*(F(s[j])-F(1,m)) for s in shifts)
        for i in range(m) for j in range(m))
    objective = sum(P[i][(i+1) % m] for i in range(m))
    assert objective == F(m*m, m+1)
    # Uniform analytical bound on every pentagon, from at most four cut edges.
    assert 4*c <= F(49, 12)
    maximum = F(0)
    count = 0
    for vertices in combinations(range(m), 5):
        for tail in permutations(vertices[1:]):
            v = (vertices[0],) + tail
            if v[1] > v[-1]:
                continue
            total = sum(P[v[i]][v[(i+1) % 5]] for i in range(5))
            assert total <= 4*c <= F(49, 12)
            maximum = max(maximum, total)
            count += 1
    return {"m": m, "cycle_objective": str(objective),
            "largest_pentagon": str(maximum), "checked_pentagons": count}


if __name__ == "__main__":
    certificate = c7_certificate()
    barriers = [pentagon_barrier(m) for m in (7, 9, 11)]
    out = Path(__file__).with_name("graph_certificates.json")
    out.write_text(json.dumps({"c7": certificate, "pentagon_barriers": barriers}, indent=2) + "\n")
    print("C7 exact certificate: PASS")
    print("det(B) =", certificate["determinant"])
    print("max row/slack coefficient norms =", certificate["Rmax"], certificate["Dmax"])
    print("C7 upper =", certificate["c7_upper"], "=", float(F(certificate["c7_upper"])))
    print("Contradictory Ptolemy margin >=", certificate["ptolemy_margin"])
    for result in barriers:
        print("Pentagon barrier:", result)
    print("Saved", out)
