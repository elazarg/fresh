"""DT26–27. Finite checks with exact integers and rationals. No sampling."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil

import z3

from check_online import Device

C = F(1, 8)
MU = F(3, 2)
D = F(1, 8)


def fib(n):
    values = [0, 1]
    for _ in range(1, n):
        values.append(values[-2]+values[-1])
    return values


def patterns(n):
    # Signed column i denotes a_i for i positive and b_{-i} otherwise.
    a = set(range(1, n+1))
    all_cols = a | {-i for i in a}
    rows = {"D": a}
    for i in range(1, n+1):
        rows["U", i] = (a-{i}) | {-i}
        if i < n:
            rows["V", i] = (a-{i+1, i+2}) | {-i}
    return {key: (frozenset(row), frozenset(all_cols-row)) for key, row in rows.items()}


def sets(n):
    return [e for pair in patterns(n).values() for e in pair]


def questions(n):
    return [(g, j, k) for g in range(4) for j in range(-n, n+1) if j
            for k in (range(4) if j == n else (None,))]


def reply(y, row, q):
    group, errors, color = row
    g, j, k = q
    wrong = g == group and j in errors
    return (-y if wrong else y, not wrong and k == color)


def devices(n):
    """Explicit finite unit probe tables in the format of check_online."""
    if n < 4:
        raise ValueError("n must be at least four")
    rows = list(product((-1, 1), product(range(4), sets(n), range(4))))
    probes = tuple((1, tuple(reply(y, x, q) for y, x in rows)) for q in questions(n))
    b = Device((-1, -1, 1, 1), ((1, (-1, 0, 1, 0)), (1, (0, -1, 0, 1))))
    return Device(tuple(y for y, _ in rows), probes), b


def caller(n):
    f = fib(n)
    return {q: F(f[n+1-abs(q[1])], 8*sum(f)*(4 if q[2] is not None else 1))
            for q in questions(n)}


def check_sampling(n):
    # Solve from the inequalities alone, without feeding in the recurrence.
    p = {(g, j): z3.Real(f"x{g}_{j}") for g, j, _ in questions(n)}
    solver = z3.SolverFor("QF_LRA")
    solver.add([v >= 0 for v in p.values()])
    solver.add(sum(p.values()) == 1)
    for group, errors in product(range(4), sets(n)):
        solver.add(8*sum(p[group, i] for i in errors) <= 1)
    assert solver.check() == z3.sat
    model = solver.model()
    actual = {q: F(str(model[v])) for q, v in p.items()}
    expected = Counter()
    for (g, j, _), weight in caller(n).items():
        expected[g, j] += weight
    assert actual == expected
    solver.add(z3.Or([p[q] != model[v] for q, v in p.items()]))
    assert solver.check() == z3.unsat


def weights(n, tilt):
    # Give integer mass to each possible error set in a chosen group.
    f = fib(n)
    rows = patterns(n)
    total = 16*f[n]
    mass = Counter()
    if tilt:
        for i in range(1, n):
            mass[rows["U", i][0]] += f[i]
            mass[rows["V", i][1]] += f[i]
    rest = total-sum(mass.values())
    for errors in rows["D"]:
        mass[errors] += rest//2
    assert sum(mass.values()) == total and min(mass.values()) >= 0
    return mass


def check_overlap(n, tilt):
    freq = weights(n, tilt)
    total = sum(freq.values())*16
    f = fib(n)
    # Other group pairs follow by renaming groups. Include pairs of
    # differently colored variants of exactly the same column.
    qs = [q for q in questions(n) if q[0] < 2]
    rows = [(row, freq[row[1]]) for row in product(range(4), freq, range(4))]
    labels = {y: [[reply(y, row, q) for row, _ in rows] for q in qs] for y in (-1, 1)}
    pairs = 0
    for i, q in enumerate(qs[:len(qs)//2]):
        err = sum(w for first, (_, w) in zip(labels[1][i], rows) if first[0] == -1)
        offset = F(1, 8) if q[1] == n else -F(1, 8*f[n]) if q[1] == 1 else 0
        assert F(err, total) == C*(1+tilt*offset)
        for j, r in enumerate(qs):
            if q == r:
                continue
            joint = {}
            for y in (-1, 1):
                joint[y] = Counter()
                for a, b, (_, w) in zip(labels[y][i], labels[y][j], rows):
                    joint[y][a, b] += w
            both = joint[1] & joint[-1]
            for sign in (-1, 1):
                overlap = sum(v for (a, b), v in both.items() if a == (sign, False))
                assert 16*overlap >= 9*err
                # Removing the common part leaves a nonnegative residual
                # with precisely the mass of the paid histories.
                for y in (-1, 1):
                    first = sum(v for (a, b), v in joint[y].items() if a == (sign, False))
                    assert first >= err
                    assert first-9*F(err, 16) == (first-err)+7*F(err, 16)
                pairs += 1
    return pairs


def check_client(n):
    a, b = devices(n)
    assert len(a.answers) == 128*n and len(a.probes) == 8*n+12
    assert len(b.answers) == 4
    dist = caller(n)
    s = sum(fib(n))
    rho = F(3, 32*s)
    assert sum(dist.values()) == 1
    costs = []
    for i, y in enumerate(a.answers):
        replies = [p[i] for _, p in a.probes]
        assert sum(r[0] for r in replies[::2*n+3][:3])*y > 0
        err = sum(mass for mass, (r, _) in zip(dist.values(), replies) if r != y)
        cert = sum(mass for mass, (_, flag) in zip(dist.values(), replies) if flag)
        assert err == C and cert >= rho
        costs.append(cert)
    assert min(costs) == rho
    # Ordinary, certified, or switched address. On the hard distribution,
    # a wrong first sign needs at least 3 extra queries even with knowledge
    # of y after that read. Grant all subsequent B probes for free.
    for eps in (F(0), F(1, 1 << n), F(1, 16)):
        tau = eps/2
        minimum = tau+(1-tau)*rho
        m = ceil(3/minimum) if eps else 24*s-3
        budget_a = 3+m+1+3*C+2*tau
        for cert in set(costs):
            fee = (1-tau)*(3*(1-C-cert)-m*cert)-tau*m
            assert 3+m+1+2*tau+fee <= budget_a
        best = None
        for cutoff, guess in product(range(3), (-1, 1)):
            paid = 0
            for y, position in product((-1, 1), (1, 2)):
                paid += F(min(position, cutoff)+3*(position > cutoff and guess != y), 4)
            best = paid if best is None else min(best, paid)
        assert best == MU
        assert 3+m+best-budget_a >= D-eps
        if not eps:
            lower = 2*(1+D)/rho-2*MU
            assert lower == 24*s-3 and budget_a == 24*s+F(11, 8)
    # Check the fabricated-row restart probability by averaging over
    # every possible fake group and color at the fixed error pattern D.
    fabricated = F()
    for g, color in product(range(4), repeat=2):
        row = g, patterns(n)["D"][0], color
        fabricated += sum(w for q, w in dist.items() if reply(1, row, q)[1])/16
    assert fabricated == rho
    return len(a.answers)


def tests():
    ns = (4, 5, 8, 12)
    for n in ns:
        check_sampling(n)
    print("DT27: unique optimal column distributions for n =", ns)
    pairs = sum(check_overlap(n, t) for n, t in product(ns, (0, 1)))
    print("DT26:", pairs, "two-probe conditional overlap checks")
    rows = sum(check_client(n) for n in ns)
    print("DT26–27:", rows, "explicit rows and four-address budget bounds")


if __name__ == "__main__":
    tests()
