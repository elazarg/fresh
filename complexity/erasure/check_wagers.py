"""Exact LP certificates for reversible prediction and checks of the wager equivalence."""
from fractions import Fraction as F
from itertools import permutations, product
from sys import argv

import z3


def stakes(w, k):
    return range(min(k, w-k)+1)


def backward(weights, w):
    """Sorted coefficients and all prefix maxima, checked against fair stakes."""
    slopes = [F(0)]*w
    values = [F(0)]*(w+1)
    for weight in reversed(weights):
        entries = sorted((v+d for v in slopes for d in (-weight, weight)), reverse=True)
        slopes = [(x+y)/2 for x, y in zip(entries[::2], entries[1::2])]
        values = [max(weight*r+(values[k-r]+values[k+r])/2 for r in stakes(w, k))
                  for k in range(w+1)]
        assert [values[i+1]-values[i] for i in range(w)] == slopes
    return values[1], slopes


def direct(w, weights):
    # Maximize the future signed scores state by state. The first input
    # permutation can be fixed to identity when maximizing against a sorted law.
    slopes = [F(0)]*w
    for weight in reversed(weights):
        candidates = []
        for perm in permutations(range(w)):
            for signs in product((-1, 1), repeat=w):
                score = [(slopes[j]+signs[j]*weight +
                          slopes[k]-signs[k]*weight)/2 for j, k in enumerate(perm)]
                candidates.append(sorted(score, reverse=True))
        # Simultaneous maximizer for all decreasing laws iff every prefix
        # is maximal in the same row.
        prefix = [max(sum(c[:j]) for c in candidates) for j in range(w+1)]
        slopes = [b-a for a, b in zip(prefix, prefix[1:])]
        assert slopes in candidates
    return slopes


def upper(n, w):
    opt = z3.Optimize()
    weights = [z3.Real(f"weight_{j}") for j in range(n)]
    opt.add(sum(weights) == 1, *[x >= 0 for x in weights])
    nxt = [0]*(w+1)
    for j in reversed(range(n)):
        now = [0]+[z3.Real(f"v_{j}_{k}") for k in range(1, w)]+[0]
        for k in range(1, w):
            for r in stakes(w, k):
                opt.add(2*now[k] >= 2*r*weights[j]+nxt[k-r]+nxt[k+r])
        nxt = now
    opt.minimize(nxt[1])
    assert opt.check() == z3.sat
    model = opt.model()
    cert = [model[x].as_fraction() for x in weights]
    assert sum(cert) == 1 and min(cert) >= 0
    return backward(cert, w)[0], cert


def flow(n, w, target):
    solver = z3.Solver()
    rows = []
    supply = [int(k == 1) for k in range(w+1)]
    for j in range(n):
        row = {(k, r): z3.Real(f"f_{j}_{k}_{r}")
               for k in range(w+1) for r in stakes(w, k)}
        rows.append(row)
        solver.add(*[x >= 0 for x in row.values()])
        solver.add(sum(x*r for (k, r), x in row.items()) >= z3.Q(target.numerator, target.denominator))
        nxt = [0]*(w+1)
        for k in range(w+1):
            solver.add(sum(row[k, r] for r in stakes(w, k)) == supply[k])
            for r in stakes(w, k):
                for end in (k-r, k+r):
                    nxt[end] += row[k, r]/2
        supply = nxt
    assert solver.check() == z3.sat
    model = solver.model()
    # Recheck the complete witness with Python rational arithmetic.
    supply = [int(k == 1) for k in range(w+1)]
    for row in rows:
        used, nxt = [F(0)]*(w+1), [F(0)]*(w+1)
        total = 0
        for (k, r), x in row.items():
            mass = model[x].as_fraction()
            assert mass >= 0
            total += r*mass
            used[k] += mass
            nxt[k-r] += mass/2
            nxt[k+r] += mass/2
        assert total >= target and used == supply
        supply = nxt


def solve(n, w):
    if w < 2 or n < 1:
        raise ValueError("Use a positive horizon and at least two states.")
    value, weights = upper(n, w)
    flow(n, w, value)
    return value, weights


def clock():
    for m in range(1, 26):
        def mean(i):
            return m*m-i*i

        def second(i):
            return F((m*m-i*i)*(5*m*m-i*i-2), 3)

        for i in range(1-m, m):
            assert 2*mean(i) == 2+mean(i-1)+mean(i+1)
            assert 2*second(i) == 4*mean(i)-2+second(i-1)+second(i+1)
        assert second(0)-mean(0)**2 == F(2*m*m*(m*m-1), 3)
        assert second(m) == mean(m) == 0
        # Count paths to each exit with equal duration, keeping only live paths.
        live = {0: 1}
        for _ in range(4*m):
            assert live.get(1-m, 0) == live.get(m-1, 0)
            live = {i: live.get(i-1, 0)+live.get(i+1, 0) for i in range(1-m, m)}


if __name__ == "__main__":
    if len(argv) != 1:
        n, w = map(int, argv[1:])
        value, weights = solve(n, w)
        print("Bias", value, "with dual tick weights", *weights)
    else:
        for w in range(2, 5):
            for weights in product((0, 1, 3), repeat=3):
                assert direct(w, weights) == backward(weights, w)[1]
        print("ER55: 81 weighted horizon/width comparisons against permutation enumeration")
        for n, answers in [(4, ("1/4", "2/5", "4/7", "8/13", "2/3", "22/31", "3/4")),
                           (8, ("1/8", "2/9", "1/3", "8/21", "10/23", "128/271", "56/111"))]:
            for w, ans in enumerate(answers, start=2):
                assert solve(n, w)[0] == F(ans)
            print("ER55: exact primal and dual values for", n, "ticks", *answers)
        clock()
        print("ER53: exit symmetry and exact moment equations for scales 1–25")
