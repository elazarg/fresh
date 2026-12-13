"""DT38–39. Rational arithmetic, two-place search and finite order checks."""
from fractions import Fraction as F
from functools import cache
from itertools import product, permutations
from math import comb

import z3

# A bit 1 denotes a defect. Count minority placements explaining a prefix.
def mass(s, defect):
    errors = s.count(str(1-defect))
    if errors == 0:
        return 8-len(s)
    return int(errors == 1)


@cache
def pair(s, t):
    left = mass(s, 1)*mass(t, 0)
    right = mass(s, 0)*mass(t, 1)
    if not left or not right:
        return 0, 0
    x = right+sum(pair(s+r, t)[0] for r in "01")
    y = left+sum(pair(s, t+r)[0] for r in "01")
    priority = {"1": 3, "01": 2, "10": 2, "": 1, "0": 0}
    chosen = x if priority[s] >= priority[t] else y
    assert chosen == min(x, y)
    return chosen, (x > y)-(x < y)


def pair_checks():
    prefixes = ("", "1", "0", "01")
    table = [[pair(s, t)[0] for t in prefixes] for s in prefixes]
    assert table == [[98, 16, 18, 8], [16, 9, 2, 2],
                     [18, 2, 8, 1], [8, 2, 1, 1]]
    assert F(pair("", "")[0], 128) == F(49, 64)
    print("Two-location search table", table)


def all_lengths():
    # Order: one 1, conflict, untouched, one 0. A resolved child is omitted.
    m = z3.Real("m")
    d, g = [m-1, 1, m, 1], [1, 1, m, m-1]
    children = [[1], [], [0, 3], [1]]
    v = [[m+1, 2, 2*m, 2], [2, 1, m, 1],
         [2*m, m, m*m+4*m+2, 2*m+2], [2, 1, 2*m+2, m]]

    def first(i, j):
        return g[i]*d[j]+sum(v[t][j] for t in children[i])

    solver = z3.SolverFor("QF_NRA")
    solver.add(m >= 3)
    failures = []
    for i in range(4):
        for j in range(i, 4):
            failures.extend((v[i][j] != first(i, j), first(i, j) > first(j, i)))
    solver.add(z3.Or(failures))
    assert solver.check() == z3.unsat
    n, size = 5, 48
    c, w = F(20, 9), F(119, 162)
    false = (size-1)*w+c
    a, b = n*false, F(3, 4)*n*(size+1)
    assert a > c*size+F(n-1, 2)*false
    assert b > F(3, 2)*(size+F(n-1, 4)*(size+1))
    assert b-a == F(5, 324)
    print("Pair inequalities for m >= 3. At m=9, A =", a, "B =", b)


def formula_checks():
    count = 0
    for n in range(1, 5):
        for sizes in product(range(1, 6), repeat=n):
            maximum = max(sizes)
            cost = [F(m+1, 2) for m in sizes]
            total = sum(cost)
            source = max(F(9*maximum, 4),
                         sum(F(9, 4)+F(49, 64)*(m-1) for m in sizes))
            upper = max(total, total/2+F(3*maximum-1, 4))
            assert F(3, 2)*upper < source
            for success in range(n):
                bills = []
                for order in permutations(range(n)):
                    bills.append(sizes[success]+sum(cost[j] for j in order[:order.index(success)]))
                assert F(sum(bills), len(bills)) == sizes[success]+(total-cost[success])/2
            count += 1
    print(count, "block size lists and all their orders checked.")


def barriers():
    for k in range(1, 11):
        assert 5*F(k, 28)-F(13, 7) < 0
        for j in range(1, k):
            assert F(5*(k-j), 28)-F(13, 14)-F(3*j, 4) < 0
    for k in range(1, 21):
        for s in range((k+2)//2, k+1):
            last = F(sum(i*comb(i-1, s-1) for i in range(s, k+1)), comb(k, s))
            assert last == F(s*(k+1), s+1)
            assert last + F(5*s, 4) > F(3*k, 2)
    print("Small cases and last sensitive positions passed.")


if __name__ == "__main__":
    barriers()
    pair_checks()
    all_lengths()
    formula_checks()
