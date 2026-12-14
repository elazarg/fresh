"""DT138–143. Finite timetables, price resets, sparse messages and survivors."""
from fractions import Fraction as F
from itertools import product, permutations
from math import ceil, log2, log
from random import Random


def timetable():
    checked = 0
    for d in range(3, 18):
        for mask in range(1 << (d-1)):
            k = 1+mask.bit_count()
            if d < 8*k:
                continue
            starts = [0]+[i+1 for i in range(d-1) if mask >> i & 1]+[d]
            t = d//(4*k)
            blocks = sum((j-i)//t for i, j in zip(starts, starts[1:]))
            n = 1
            while 2*n*(t+1) <= d:
                n *= t+1
            assert t >= 2 and (n-1)//t <= blocks
            checked += 1
    return checked


def ceil_log2(x):
    i = x.numerator.bit_length()-x.denominator.bit_length()
    return i + int(x > F(2)**i)


def target_checks():
    tested = 0
    points = [F(i, 8) for i in range(9)]
    for r, p in product((2, 3, 7, 16, 71), (F(1, 3), F(4), F(17, 5))):
        exponents = set()
        for a, b in product(points, repeat=2):
            x = (r-1)*p/(1+4*r*a)
            j = ceil_log2(x)
            exponents.add(j)
            price = F(3, 2)*F(2)**j
            assert F(3, 2)*x <= price <= 3*x
            updated = p*(1+(r-1)*b)/(1+4*r*a)
            for w in (x, price, 4*x):
                assert updated-p <= w*(b-a)
                tested += 1
        bits = ceil(log2(2+ceil(log2(1+4*r))))
        assert 1+len(exponents) <= 2**bits
    return tested


def simulate():
    # Reduced thresholds deliberately trigger every stage on a short play.
    # Run the DT142 accounting inequality on every prefix, using exact fractions.
    rng = Random(138)
    n = 2048
    w, t, u, q, r = 2, 4, 8, 12, 3
    price = [F(1)]*n
    stage = [0]*n
    spent = [F(0)]*n
    p = [F(0)]*n
    low_end = [F(0)]*n
    new_stage = set()
    nbuf = nlow = nhigh = changes = 0
    high = set()
    low = set()
    for i in range(n):
        a = {i: F(1)}
        for j in low:
            if j in new_stage or not p[j]/8 <= price[j] <= p[j]/2:
                price[j] = p[j]/4
        for j in high:
            x = (r-1)*p[j]/(1+4*r*a.get(j, 0))
            if j in new_stage or not x <= price[j] <= 4*x:
                price[j] = F(3, 2)*F(2)**ceil_log2(x)
                changes += 1
        new_stage.clear()
        # Concentrate charges on several banks including donors late in the run.
        j = rng.choice([0, 1, 2, n-1, n-2, n-3])
        b = min(1, price[i]/price[j])
        assert price[j]*b <= price[i]
        for h in high:
            p[h] *= F(1+(r-1)*(b if h == j else 0), 1+4*r*a.get(h, 0))
        if stage[j] <= 1:
            spent[j] += b
            if not stage[j] and spent[j] >= t:
                stage[j], price[j], spent[j] = 1, F(w), F(0)
                nbuf += 1
            elif stage[j] == 1 and spent[j] >= w*w:
                stage[j], p[j] = 2, F(u, 2)
                low.add(j)
                new_stage.add(j)
                nlow += 1
        elif stage[j] == 2:
            p[j] *= 1+F(b, 8)
            if p[j] >= q:
                stage[j], low_end[j], p[j] = 3, p[j], p[j]/4
                low.remove(j)
                high.add(j)
                new_stage.add(j)
                nhigh += 1
        e = sum(p[h] for h in low)+sum(low_end[h] for h in high)
        hsum = sum(p[h] for h in high)
        assert F(e, 4)+hsum <= n-nbuf*(t-w)-F(nlow*u, 2)
    assert nhigh and changes > nhigh
    return nbuf, nlow, nhigh, changes


def survivors():
    # For every pair of small price orders, find one marking that works under
    # either order. The first order can be fixed by symmetry.
    n = 7
    count = 0
    orders = list(permutations(range(n)))
    masks = [x for x in range(1 << n) if x.bit_count() == 4]

    def keep(mask, order):
        donors = 0
        charged = 0
        for j in order:
            if mask >> j & 1:
                donors += 1
            elif donors:
                charged += 1
                donors -= 1
        return charged

    base = {x: keep(x, orders[0]) for x in masks}
    for order in orders:
        assert any(base[x] >= 2 and keep(x, order) >= 2 for x in masks)
        count += 1
    # Dropping the largest prefix excess suffices for every marked subset.
    for n in range(1, 14):
        for bits in product((0, 1), repeat=n):
            excess = max(i-2*sum(bits[:i]) for i in range(n+1))
            before = 0
            for i, bit in enumerate(bits):
                before += bit
                assert i+1-before-excess <= before
    return count


if __name__ == "__main__":
    print("Fixed timetables in the block regime", timetable())
    print("Exact price comparisons", target_checks())
    print("Buffer, low, high entries and high resets", simulate())
    print("Two-order common markings", survivors())
