"""ER52 and ER54. Exact layer and permutation checks with integers and rationals."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from math import ceil, prod


def rank_layers():
    # Twice the mark at each slot. Test even the orders which cannot
    # arise from sorting a particular averaged state distribution.
    cases = 0
    for w in range(2, 10):
        for marks in product(range(3), repeat=w):
            if sum(marks) % 2:
                continue
            k, r = sum(marks)//2, marks.count(1)//2
            loss = 2*k*(w-k)-sum((w-1-2*j)*m for j, m in enumerate(marks))
            deficits = [2*min(j, k)-sum(marks[:j]) for j in range(1, w)]
            assert min(deficits) >= 0 and loss == 2*sum(deficits)
            assert loss >= 2*r*r
            if loss < 4*r:
                assert r == 1 and loss == 2
                assert deficits == [int(j == k) for j in range(1, w)]
                assert marks == tuple(sorted(marks, reverse=True))
            cases += 1
    return cases


def three_states():
    # Exhaust every pair of conditional permutations up to renaming, and
    # keep the best cumulative bias reaching each sorted law.
    states = {(0, 0, 1): F(0)}
    for n in range(1, 41):
        nxt = {}
        for a, total in states.items():
            for b in set(permutations(a)):
                law = tuple(sorted(F(x+y, 2) for x, y in zip(a, b)))
                gain = sum(F(abs(x-y), 2) for x, y in zip(a, b))
                assert total+2*gain <= 2
                nxt[law] = max(nxt.get(law, 0), total+gain)
        states = nxt
        assert len(states) == n+1
        starts = [F(2, n+1)]+[F(1, n+1)]*(n-1)
        for t in range(n):
            assert sum(starts[j]/2**(t-j) for j in range(t+1)) == F(2, n+1)


def potential(weights, scale, k):
    # weights / scale is the probability vector. Return scale * k * F(p).
    return sum((4*k-1-2*i)*max(0, k*x-scale)
               for i, x in enumerate(sorted(weights, reverse=True)))


def layers():
    count = 0
    for w in range(2, 6):
        for a in combinations_with_replacement(range(4), w):
            s = sum(a)
            if not s:
                continue
            for k in range(1, w+1):
                before = potential(a, s, k)
                high = [max(0, x*k-s) for x in a]
                for b in set(permutations(a)):
                    after = potential([x+y for x, y in zip(a, b)], 2*s, k)
                    gain = sum(abs(x-max(0, y*k-s)) for x, y in zip(high, b))
                    assert 2*before-after >= gain
                    count += 1
    return count


def entropy():
    # Check the aggregated inequality after clipping by exponentiating.
    # Clipping commutes with permutations. Use the clipped mass as normalizer.
    count = 0
    for a in combinations_with_replacement(range(5), 4):
        for b in set(permutations(a)):
            mass = sum(a)
            if mass == 0:
                continue
            diff = sum(abs(x-y) for x, y in zip(a, b))//2
            # exp(2 * mass * gap) for normalized clipped distributions.
            lhs = F(prod((2*x)**x*(2*y)**y for x, y in zip(a, b)),
                    prod((x+y)**(x+y) for x, y in zip(a, b)))
            rhs = F((mass+diff)**(mass+diff)*(mass-diff)**(mass-diff),
                    mass**(2*mass))
            assert lhs >= rhs
            count += 1
    return count


def walk(edges, weights):
    jmax = len(edges)
    levels = [[] for _ in range(jmax+1)]
    cross = {}
    for i, c in enumerate(edges):
        for r in range(c):
            a, b = (i, r, 0), (i, r, 1)
            levels[i].append(a)
            levels[i+1].append(b)
            cross[a], cross[b] = b, a
    swap = {s: s for s in cross}
    read = {s: F(0) for s in cross}
    for j in range(1, jmax):
        m = min(edges[j-1], edges[j])
        assert 0 <= weights[j] <= m
        for r in range(m):
            a, b = (j-1, r, 1), (j, r, 0)
            swap[a], swap[b] = b, a
            read[a], read[b] = weights[j]/m, -weights[j]/m
    padded = [0]+weights+[0]
    checks = 0
    # A uniformly chosen cyclic shift already makes departure slots uniform.
    for bit in (0, 1):
        dest = {s: swap[cross[s]] if bit else cross[s] for s in cross}
        assert set(dest.values()) == set(cross)
        for i, states in enumerate(levels):
            total = sum((-1)**bit * read[dest[s]] for s in states)
            assert total == padded[i+2]-padded[i]
            above = levels[i+1] if i < jmax else ()
            assert sum(dest[s] in above for s in states) == (edges+[0])[i]
            checks += 1
    return checks


def geometry():
    count = 0
    for ratio, r, jmax in product((F(11, 10), F(5, 4), F(3, 2)), (1, 3, 17), (17, 60)):
        # Use a rational taper slope <= ln(ratio).
        slope = (ratio-1)/ratio
        drift = (ratio-1)/(ratio+1)
        c = [ceil(r*ratio**i) for i in range(jmax)]
        degree = [x+y for x, y in zip([0]+c, c+[0])]
        v = [F(0)]
        for i, x in enumerate(c):
            inc = drift*sum(degree[:i+1])/x
            ideal = 1-2/((ratio+1)*ratio**i)
            fac = 1+F(1, r)
            assert ideal/fac <= inc <= ideal*fac
            v.append(v[-1]+inc)
            assert x*inc-(c[i-1]*(v[i]-v[i-1]) if i else 0) == drift*degree[i]
        w = [F(0)]+[r*ratio**(j-1)*min(1, slope*(jmax-j)) for j in range(1, jmax+1)]
        for i, size in enumerate(degree):
            gain = ((w+[0])[i+1]-w[i-1])/size
            assert gain >= -2*slope
            if i <= jmax-ceil(1/slope)-1:
                assert gain >= (1-1/ratio)/fac
            count += 1
        if jmax == 17 and r == 1:
            walk(c, w)
    return count


if __name__ == "__main__":
    print("ER54:", rank_layers(), "threshold patterns through width nine")
    three_states()
    print("ER52: all three-state bias schedules through 40 ticks")
    print("ER52:", layers(), "dispersion layers,", entropy(), "clipped entropy tests")
    tests = 0
    for c in product(range(1, 4), repeat=4):
        weights = [F(0)]+[F(min(a, b), 2) for a, b in zip(c, c[1:])]+[F(0)]
        tests += walk(list(c), weights)
    print("ER52:", tests, "input/level tests,", geometry(), "rounded walk levels")
