"""Exact equilibrium filtering and noisy transcript checks for ES1–4."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb


def simplex(k, m):
    if k == 1:
        yield (m,)
    else:
        for a in range(m+1):
            for tail in simplex(k-1, m-a):
                yield (a,)+tail


def laws(k, m):
    h = F(1, 3*m+4)
    points = [tuple(h*(a+(m+2)*(i < 2)) for i, a in enumerate(v))
              for v in simplex(k, m)]
    assert len(points) == comb(m+k-1, k-1)
    base = tuple(F(i == 2) for i in range(k))
    tau = (m+F(3, 2))*h
    fallback = tuple(tau*x+(1-tau)*y for x, y in zip((1,)+(0,)*(k-1), base))
    for p, q in combinations(points+[fallback], 2):
        assert sum(abs(x-y) for x, y in zip(p, q)) >= 2*h
    # Incrementally enumerate all equilibria via the diagonal best replies.
    table = {0: {base}}
    for index, new in enumerate(points):
        for mask in range(1 << index):
            old = table[mask]
            out = old | {new}
            for p in old:
                if p == base:
                    continue
                assert min(p[:2]) > 0
                row = new[1]/(new[1]+p[1])
                col = new[0]/(new[0]+p[0])
                u, v = row*col, (1-row)*(1-col)
                q = tuple(u*x+v*y+(1-u-v)*z for x, y, z in zip(p, new, base))
                assert sum(q) == 1
                assert q[0] == col*p[0] == (1-col)*new[0]
                assert q[1] == row*p[1] == (1-row)*new[1]
                assert max(q[:2]) <= (m+1)*h
                out.add(q)
            table[mask+(1 << index)] = out
    for mask, out in table.items():
        assert all(p[0] != tau for p in out)
        observed = {p if p[0] > tau else fallback for p in out}
        assert observed == {fallback} | {p for i, p in enumerate(points) if mask >> i & 1}
    return len(table), sum(map(len, table.values()))


def noise(d, depth, r):
    # Example adaptive monotone DNF queries of witness size at most r.
    # We grant the tests, without assuming all can be realized by games.
    yes = [s for s in range(1, 1 << d) if s.bit_count() <= r]
    trials = 0
    odds = F(3)
    for answers in product((0, 1), repeat=depth):
        weights = [F(1) for _ in range(1 << d)]
        sums = [0]*len(weights)
        history = 1
        for bit in answers:
            masks = (yes[history % len(yes)], yes[(history*5+1) % len(yes)])
            truth = [any(s & m == m for m in masks) for s in range(len(weights))]
            for s, value in enumerate(truth):
                c = sum(value-truth[s ^ (1 << i)] for i in range(d) if s >> i & 1)
                assert 0 <= c <= r
                sums[s] += c*(2*bit-1)
                weights[s] *= F(3 if value == bit else 1, 4)
            history = history*2+bit
        for s, weight in enumerate(weights):
            ratio = F(1)
            for i in range(d):
                if s >> i & 1:
                    ratio *= weight/weights[s ^ (1 << i)]
            assert ratio == odds**sums[s]
            trials += 1
    return trials


def fixed_tests():
    # Rational channels with exp(-beta) = 2k/(1+k^2).
    for k in range(2, 12):
        eta = F(1, 1+k*k)
        base = 2*k*eta
        assert base**2 == 4*eta*(1-eta)
        for g in range(1, 33):
            # Exponentiating the pool inequality removes logarithms.
            assert (1-(1-base)/2**(g-1))**g >= base
        for r in range(1, 33):
            tail = sum(comb(r, j)*eta**j*(1-eta)**(r-j) for j in range((r+1)//2, r+1))
            assert tail <= base**r


if __name__ == "__main__":
    fixed_tests()
    print("ES2: pool inequality and majority bound on 10 channels at sizes 1–32")
    cases = [laws(k, m) for k, m in ((3, 1), (3, 2), (3, 3), (4, 1), (4, 2))]
    print("ES1:", sum(x for x, _ in cases), "games with", sum(y for _, y in cases),
          "laws before filtering, exact sets afterward")
    print("ES2–4:", sum(noise(5, 6, r) for r in (1, 2, 3)), "exact adaptive likelihood products")
