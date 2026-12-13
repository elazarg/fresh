"""Exact flow adjustments (TM8) and finite NOR tree checks (TM7)."""
from decimal import Decimal as D, localcontext, ROUND_CEILING
from fractions import Fraction as F
from itertools import product


def apply(mu, matrix):
    return tuple(sum(p*a for p, a in zip(mu, col)) for col in zip(*matrix))


def normalize(row):
    return tuple(F(x, sum(row)) for x in row)


def code(mu, matrix, eta):
    w = len(mu)
    homes = tuple(max(range(w), key=row.__getitem__) for row in matrix)
    edges = sorted(((mu[i]*matrix[i][j], i, j)
                    for i, j in product(range(w), repeat=2) if homes[i] != j),
                   reverse=True)
    reached = {0}
    tree = []
    while len(reached) < w:
        weight, i, j = next((a, i, j) for a, i, j in edges
                            if (homes[i] in reached) != (j in reached))
        assert weight > 0
        parent, child = (homes[i], j) if homes[i] in reached else (j, homes[i])
        reached.add(child)
        tree.append((parent, child, i, j, weight))
    out = apply(mu, matrix)
    children = [{k} for k in range(w)]
    result = []
    for parent, child, i, j, weight in reversed(tree):
        cut = children[child]
        children[parent].update(cut)
        assert all(a <= weight for a, r, c in edges if (homes[r] in cut) != (c in cut))
        scale = F(1)
        while weight < scale:
            scale /= 2
        assert scale <= weight < 2*scale
        net = sum(out[v] for v in cut)-sum(mu[r] for r, h in enumerate(homes) if h in cut)
        result.append((i, j, tuple(sorted(cut)), scale, net//(eta*scale/w)))
    return homes, tuple(result)


def replace(mu, x, target, eta):
    homes, tree = code(mu, x, eta)
    assert (homes, tree) == code(mu, target, eta)
    out, goal = apply(mu, x), apply(mu, target)
    z = [list(row) for row in x]
    for i, j, cut, scale, _ in tree:
        signed = sum(goal[k]-out[k] for k in cut)
        assert abs(signed) <= eta*scale/len(mu)
        change = signed*(1 if j in cut else -1)/mu[i]
        z[i][j] += change
        z[i][homes[i]] -= change
    assert apply(mu, z) == goal
    for a, b in zip(x, z):
        assert sum(b) == 1
        for u, v in zip(a, b):
            assert abs(u-v) <= eta*u
            center, swing = (u+v)/2, (v-u)/(2*eta)
            assert center >= abs(swing)
            assert center-eta*swing == u and center+eta*swing == v
    return out != goal


def trees():
    matches = moved = 0
    eta = F(1, 5)
    for w in range(2, 8):
        for offset in range(10):
            mu = normalize([(i+offset) % 4 for i in range(w)])
            # Distinct macroscopically different rows are allowed. Look for
            # matches among their small perturbations, in both directions.
            seen = {}
            for tick in range(15):
                rows = []
                for i in range(w):
                    row = [1000*(1+(i*7+j*3+offset) % 13) for j in range(w)]
                    row[(i+offset) % w] += tick
                    rows.append(normalize(row))
                key = code(mu, rows, eta)
                if key in seen:
                    for x, y in ((seen[key], rows), (rows, seen[key])):
                        moved += replace(mu, x, y, eta)
                        matches += 1
                else:
                    seen[key] = rows
    assert moved > 1000
    print(f"TM8: {matches} exact tree replacements through width seven, {moved} changed laws")


def gates():
    cases = 0
    with localcontext() as ctx:
        ctx.prec = 180
        for depth, L in product(range(1, 11), (32, 48, 64)):
            q = D(1)/2
            delta = (D(8)/L)**depth/2
            lo, hi = q-delta, q+delta
            for _ in range(depth):
                m = int((L/q).to_integral_value(rounding=ROUND_CEILING))
                lo, hi = (1-hi)**m, (1-lo)**m
                q = (1-q)**m
                assert lo < q < hi
            assert lo <= q*D(-2).exp() and hi >= q*D(2).exp()
            m = int((1/q).to_integral_value(rounding=ROUND_CEILING))
            assert 1-(1-lo)**m < D(1)/3 and (1-hi)**m < D(1)/3
            cases += 1
    print(f"TM7: {cases} numerical amplification trees, depths one through ten")


if __name__ == "__main__":
    trees()
    gates()
