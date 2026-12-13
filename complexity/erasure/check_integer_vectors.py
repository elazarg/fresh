"""ER77–80. Integer grids, continuation comparisons and mass accounting."""
from collections import Counter
from itertools import product
from random import Random


def dot(a, b):
    return sum(x*b.get(i, 0) for i, x in a.items())


def check_grid(w):
    size = 1 << w
    count = 0
    for mask in range(1 << size):
        # Walsh transform of a sign, without dividing by the cube size.
        f = [1-2*((mask >> x) & 1) for x in range(size)]
        for bit in range(w):
            for i in range(size):
                j = i ^ (1 << bit)
                if i < j:
                    f[i], f[j] = f[i]+f[j], f[i]-f[j]
        degree = max(i.bit_count() for i, c in enumerate(f) if c)
        h = max(2, degree+1)
        if h <= w:
            scale = 1 << (h-2)
            assert all(c*scale % size == 0 for c in f)
            assert sum((c*scale//size)**2 for c in f) == scale**2
            count += 1
    return count


def rounded_mean(vectors):
    totals = Counter()
    for v in vectors:
        totals.update(v)
    h = len(vectors)
    return {i: (2*x+h)//(2*h) for i, x in totals.items() if 2*abs(x) > h}


def rotate(v, mode):
    # A change of chart may mix coordinates. Use a normalized Hadamard
    # transform on every block of four entries and check integrality.
    out = {}
    for j in {i//4 for i in v}:
        for i in range(4):
            y = sum((-1)**((i & k).bit_count())*v.get(4*j+k, 0) for k in range(4))
            assert y % 2 == 0
            if y:
                out[4*j+i] = y//2
    return out if mode else v


def family():
    # A common part and a private part, of squared norm two each.
    h = 16*4**2
    v = [{0: 1, 1: 1, 4+4*i: 1, 6+4*i: -1} for i in range(h)]
    # The next input changes which private parts coincide. The last input
    # changes coordinates, but must preserve all crossed inner products.
    charts = {}
    for first, last in product(range(2), repeat=2):
        rows = [rotate(v[(i+first) % h], last) for i in range(h)]
        core = rounded_mean(rows)
        assert core == rotate({0: 1, 1: 1}, last)
        pieces = []
        for row in rows:
            tail = {i: x-core.get(i, 0) for i, x in row.items() if x != core.get(i, 0)}
            assert dot(core, tail) == 0 and dot(tail, tail) == 2
            assert all(row.get(i, 0) == core.get(i, 0)+tail.get(i, 0)
                       for i in set(core) | set(tail) | set(row))
            pieces.append(tail)
        charts[first, last] = rows+[core]+pieces
    for a in (0, 1):
        for b in (0, 1):
            for i, (u, v) in enumerate(zip(charts[a, 0], charts[a, 1])):
                for j, (x, y) in enumerate(zip(charts[b, 0], charts[b, 1])):
                    value = dot(u, x)
                    assert value == dot(v, y)
                    if i < h and j < h:
                        assert value == 2+2*((i+a) % h == (j+b) % h)
    return h


def rank(row, limit):
    return sum((limit-i)*v for i, v in enumerate(sorted(row, reverse=True)[:limit]))


def potential_checks():
    rng = Random(79)
    for _ in range(4000):
        n = rng.randrange(2, 30)
        a = [rng.randrange(50) for _ in range(n)]
        b = rng.sample(a, n)
        limit = rng.randrange(1, n+1)
        cutoff = max(1, (sum(a)+limit-1)//limit)

        def excess(row, scale=1):
            return [max(x-scale*cutoff, 0) for x in row]

        def energy(row, scale=1):
            return sum(x*x-y*y for x, y in zip(row, excess(row, scale)))

        q2 = [x+y for x, y in zip(a, b)]
        high = sum(abs(x-y) for x, y in zip(excess(a), excess(b)))
        low2 = sum((min(x, cutoff)-min(y, cutoff))**2 for x, y in zip(a, b))
        assert high <= 2*(2*rank(excess(a), limit)-rank(excess(q2, 2), limit))
        assert low2 <= 4*energy(a)-energy(q2, 2)

        # Split a whole entry, possibly adding to two already occupied ones.
        row = q2+[0, 0]
        s = row[rng.randrange(n)]
        row.remove(s)
        for _ in range(2):
            row[rng.randrange(len(row))] += s
        assert sum(row) == sum(q2)+s
        assert rank(excess(row, 2), limit) <= rank(excess(q2, 2), limit)+2*limit*s
        assert energy(row, 2) <= energy(q2, 2)+8*cutoff*s


def parity_block():
    cases = 0
    for h in range(2, 5):
        for w in range(h, 9):
            size = 1 << w
            # Vary the decoded parity with the label.
            labels = 1 << (h-1)
            for rule in range(min(1 << labels, 16)):
                support = [x for x in range(size)
                           if (x//labels).bit_count() % 2 == rule >> (x % labels) & 1]
                for view in range(size):
                    if view.bit_count() == w-h:
                        assert set(Counter(x & view for x in support).values()) == {labels}
                        cases += 1
    return cases


if __name__ == "__main__":
    print("ER77: grid and norm for", sum(check_grid(w) for w in range(2, 5)), "legal signs")
    print("ER78: all crossed products through two ticks on", family(), "correlated vectors")
    potential_checks()
    print("ER79: 4000 mass updates with splits and coalescences")
    print("ER80:", parity_block(), "uniform snapshot tests")
