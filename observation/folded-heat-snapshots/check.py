"""Exact grid experiments for folded circle observations. Distances are in turns."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations
from math import gcd


def distance(i, j, circumference):
    diff = abs(i-j) % circumference
    return min(diff, circumference-diff)


def folded_signature(sites, circumference, observer):
    return tuple(sorted(distance(x, observer, circumference) for x in sites))


def transport(a, b, circumference):
    # Direct solution of the finite equal-weight assignment problem.
    return min(sum(distance(x, y, circumference) for x, y in zip(a, order))
               for order in permutations(b))


def exhaust(q, a):
    # q particles on a 4q-site circle; alpha/pi = a/q -> observer site 2a.
    m = 4*q
    classes = defaultdict(list)
    for sites in combinations_with_replacement(range(m), q):
        key = (folded_signature(sites, m, 0), folded_signature(sites, m, 2*a))
        classes[key].append(sites)
    largest = max(transport(x, y, m) for family in classes.values()
                  for x, y in combinations(family, 2))
    assert F(largest, q*m) == F(1, 2*q)
    return sum(map(len, classes.values()))


def check_grids():
    for n in range(1, 61):
        m = 4*n
        grids = [[(4*j+offset) % m for j in range(n)] for offset in (1, -1)]
        assert folded_signature(grids[0], m, 0) == folded_signature(grids[1], m, 0)
        assert all(min(distance(x, y, m) for y in grids[1]) == 2 for x in grids[0])
        assert all(distance(x, y, m) == 2 for x, y in zip(*grids))
        for observer in range(0, m, 2):
            assert folded_signature(grids[0], m, observer) == folded_signature(grids[1], m, observer)


def check_integral():
    for n in range(1, 65):
        # x/pi in [0,2]; integrate B(x)/pi = 1-x/pi on each grid cell.
        ans = F(0)
        for j in range(2*n):
            left, right = F(j, n), F(j+1, n)
            area = (right-left)*(1-(left+right)/2)/2
            ans += (-1)**j * area
        assert ans == F(1, 2*n)


def check_denominators():
    count = 0
    for partials in ((2, 1, 1, 9, 2, 3), (3, 7, 2, 20, 1, 2), (2, 4, 50, 3, 2)):
        p0, p1, q0, q1 = 1, 0, 0, 1
        denominators = [1]
        for a in partials:
            p0, p1 = p1, a*p1+p0
            q0, q1 = q1, a*q1+q0
            denominators.append(q1)
        for prev, curr in zip(denominators, denominators[1:-1]):
            best = min(distance(k*p1, 0, q1) for k in range(1, curr))
            assert best == distance(prev*p1, 0, q1)
            assert F(best, q1) > F(1, curr+prev)
            count += 1
    return count


if __name__ == "__main__":
    grids = sum(exhaust(q, a) for q in range(1, 5)
                for a in range(1, q+1) if gcd(a, q) == 1)
    check_grids()
    check_integral()
    fractions = check_denominators()
    print(f"{grids} rational-grid laws checked across placements; 60 comb pairs, "
          f"64 sharp integrals, and {fractions} continued-fraction bounds verified.")
