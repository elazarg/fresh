"""DT155–157. Small cubes, interleaved posterior accounting and code rates."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, log2


def boundary():
    for n in range(1, 5):
        size = 2**n
        adj = [sum(1 << (x ^ (1 << j)) for j in range(n)) for x in range(size)]
        for mask in range(1 << size):
            nbr = 0
            left = mask
            while left:
                nbr |= adj[(left & -left).bit_length()-1]
                left &= left-1
            d = (nbr & ~mask).bit_count()
            k = mask.bit_count()
            assert n*(size*d)**2 >= (k*(size-k))**2
    # Check the algebra of the induction over all sizes up to n=9.
    for n in range(2, 10):
        size = 2**n
        for a in range(size//2+1):
            for b in range(a+1):
                t = (a+b)*(size-a-b)
                d = (a-b)*size
                assert n*d*d >= t*t or n*(t-(a-b)**2)**2 >= (n-1)*t*t


def edges():
    for n in range(2, 4):
        size = 2**n
        parity = [x.bit_count() % 2 for x in range(size)]
        for mask in range(1 << size):
            for x in range(size):
                for j in range(n):
                    y = x ^ (1 << j)
                    if mask >> x & 1 or mask >> y & 1:
                        continue
                    modified = [p ^ (z in (x, y)) for z, p in enumerate(parity)]
                    assert sum(modified) == size//2
                    assert all(parity[z] == modified[z] for z in range(size) if mask >> z & 1)
                    for q in (F(3, 4), F(1)):
                        diffs = [(2*q-1)*(a-b) for a, b in zip(modified, parity)]
                        assert diffs[x] == -diffs[y] != 0
                        assert sum(bool(d) for d in diffs) == 2


def kl(p, q):
    return sum(a*log2(a/b) for a, b in zip(p, q) if a)


def posterior():
    # Three rows. Interleave using past answers, then reveal all rows.
    # Conditional on Z, compare real and tilted posteriors at every prefix.
    rows = [(a, b, 1-a, 1-b) for a, b in product(range(2), repeat=2)]
    tuples = list(product(range(4), repeat=3))

    def probe(table):
        path = []
        for i, x in [(0, 0), (1, table[0][0]), (2, table[1][table[0][0]])]:
            path.append((i, table[i][x]))
        i = path[-1][1]
        path.append((i, table[i][1]))
        path.append((2, table[2][1-path[1][1]]))
        return tuple(path)

    histories = {}
    for a in tuples:
        h = probe([rows[r] for r in a])
        z = (h[-1][1], h[1][1] ^ h[3][1], h[0][1])
        histories[a] = (z, h+tuple(enumerate(a)))
    for z in {v[0] for v in histories.values()}:
        count = sum(v[0] == z for v in histories.values())
        p = {a: F(int(histories[a][0] == z), count) for a in tuples}
        q = {a: F(3**sum(rows[r][x] for r, x in zip(a, z)), 8**3) for a in tuples}
        assert sum(q.values()) == 1
        charged = [0.]*3
        stops = defaultdict(float)
        for t in range(8):
            groups = defaultdict(list)
            for a in tuples:
                groups[histories[a][1][:t]].append(a)
            for h, subset in groups.items():
                mass = sum(p[a] for a in subset)
                if not mass:
                    continue
                i, = {histories[a][1][t][0] for a in subset}

                def divergence(label):
                    def distribution(law):
                        total = sum(law[a] for a in subset)
                        return [sum(law[a] for a in subset if label(a) == v)/total
                                for v in range(4)]
                    return float(mass)*kl(distribution(p), distribution(q))

                charged[i] += divergence(lambda a: histories[a][1][t][1])
                if t < 5:
                    stops[i, sum(j == i for j, _ in h)] += divergence(lambda a: a[i])
        assert abs(sum(charged)-kl(p.values(), q.values())) < 1e-10
        for (i, _), cost in stops.items():
            assert cost <= charged[i]+1e-10


def rates():
    for k in (2, 4, 8, 16, 32, 64, 128, 256, 512):
        r = 2.**-k
        h = -r*log2(r)-(1-r)*log2(1-r)
        price = h/(1-r) + sum(comb(k, t)/(2**k-1)*log2(k/t) for t in range(1, k+1))
        assert 1 < price < 1+3/k
        assert k/(1-r) <= 2*k
        print(f"k={k}, excess={price-1:.6g}, k times excess={k*(price-1):.6g}")


if __name__ == "__main__":
    boundary()
    edges()
    posterior()
    rates()
    print("Cube boundaries, edge constraints, adaptive posterior charges and block rates passed.")
