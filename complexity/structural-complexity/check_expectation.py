"""Finite checks for DT151–154. Standard library only."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, log2


def kl(p, q):
    return sum(float(x) * log2(x/y) for x, y in zip(p, q) if x)


def info():
    # A diagonal game plus a redundant (always losing) row and an
    # intermediate row. Check the tilt, including off-equilibrium mixtures.
    for n in range(2, 8):
        hard = [F(1, n)]*n
        sets = [{i} for i in range(n)] + [set(range(n)), {0, 1}]
        v = F(1, n)
        for q in (v, (1+v)/2, F(1)):
            rows = []
            bound = kl([q, 1-q], [v, 1-v])
            for bad in sets:
                t = F(len(bad), n)
                row = hard if t >= q else [
                    q/len(bad) if j in bad else (1-q)/(n-len(bad)) for j in range(n)]
                assert sum(row) == 1 and sum(row[j] for j in bad) >= q
                assert kl(row, hard) <= bound + 1e-12
                rows.append(row)
            for weights in (hard+[0, 0], [F(1, n+2)]*(n+2)):
                marginal = [sum(p*x for p, x in zip(weights, col)) for col in zip(*rows)]
                mutual = sum(p*kl(row, marginal) for p, row in zip(weights, rows))
                cost = sum(p*kl(row, hard) for p, row in zip(weights, rows))
                assert abs(cost - mutual - kl(marginal, hard)) < 1e-12
                if not weights[-1]:
                    assert abs(mutual-bound) < 1e-12


def parity():
    for n in range(1, 6):
        size = 2**n
        cube = range(size)
        masks = range(1, size)
        failures = [{x for x in cube if (x & s).bit_count() % 2 != c}
                    for s in masks for c in range(2)]
        assert all(len(row) == size//2 for row in failures)
        for x, y in combinations(cube, 2):
            hit = sum(x in row or y in row for row in failures)
            assert F(hit, len(failures)) == F(3*size-2, 4*(size-1))
        star = (0, *(1 << i for i in range(n)))
        assert all(row.intersection(star) for row in failures)
        # Even this restricted mixture needs n+1 points to hit every row.
        if n <= 4:
            for points in combinations(cube, n):
                assert any(row.isdisjoint(points) for row in failures)


def lists():
    # Exact optimal probabilities for the binary matching game on m bits.
    for m in range(1, 5):
        size = 2**m
        for h in range(1, m+1):
            sets = [{a for a in range(size) if m-(a ^ x).bit_count() >= h}
                    for x in range(size)]
            t = F(sum(comb(m, j) for j in range(h, m+1)), size)
            assert all(len(s) == t*size for s in sets)
            for k in range(1, min(3, size)+1):
                # XOR translations make uniform rows optimal.
                best = max(len(set.union(*ss)) for ss in combinations(sets, k))
                assert 1-(1-t)**k <= F(best, size) <= min(1, k*t)


def direction_cost():
    # Every ordered probe sequence with a free final point in the 3-cube.
    n = 3
    for k in range(9):
        for path in permutations(range(2**n), k):
            seen = set()
            costs = {}
            for j, x in enumerate(path, 1):
                for i in range(n):
                    if x ^ (1 << i) in seen:
                        costs.setdefault(i, j)
                seen.add(x)
            total = sum(costs.get(i, k) for i in range(n))
            for choice in range(2**n):
                d = sum(i in costs or choice ^ (1 << i) in seen for i in range(n))
                assert d <= k and 2*total >= (n+1)*d


def transcript():
    # Enumerate P and Q exactly. Two trees, first query in the second
    # depends on an observed answer in the first. Stop on a failure.
    def trees():
        for j, a, b in product(range(2), repeat=3):
            yield j, tuple((a, b)[(x >> (1-j)) & 1] ^ ((x >> j) & 1)
                           for x in range(4))

    def run(pair):
        first = pair[0][1][0]
        paths = [[0] if first else [0, 1], [first]]
        if not pair[1][1][first]:
            paths[1].append(first ^ 2)
        return paths, tuple(path[-1] for path in paths)

    pairs = list(product(trees(), repeat=2))
    codes = [run(pair)[1] for pair in pairs]
    u = F(3, 4)
    actual = tilted = drift = unseen = score = 0
    divergence = entropy = 0.
    for z in set(codes):
        prob = F(codes.count(z), len(codes))
        entropy -= prob*log2(prob)
        for pair in pairs:
            paths, output = run(pair)
            s = sum(bits[x] for (_, bits), x in zip(pair, z))
            p = F(output == z, len(pairs))
            q = prob * (2*u)**s * (2*(1-u))**(2-s) / len(pairs)
            tilted += q
            score += p*s
            if p:
                divergence += float(p)*log2(p/q)
            for path, (j, bits), x in zip(paths, pair, z):
                seen, h = set(), 0
                for y in path:
                    if y ^ (1 << j) in seen:
                        continue
                    seen.add(y)
                    if y == x:
                        h = 1
                    elif y ^ (1 << j) == x:
                        h = -1
                t = sum(bits[y]-F(1, 2) for y in seen)
                actual += p*t
                drift += q*(t-(u-F(1, 2))*h)
                if not h:
                    unseen += q*(bits[x]-u)
    assert tilted == 1 and actual == drift == unseen == 0
    predicted = entropy-2*kl([u, 1-u], [F(1, 2)]*2)-float(score-2*u)*log2(u/(1-u))
    assert abs(divergence-predicted) < 1e-12


if __name__ == "__main__":
    for check in (info, parity, lists, direction_cost, transcript):
        check()
        print(check.__name__, "passed")
