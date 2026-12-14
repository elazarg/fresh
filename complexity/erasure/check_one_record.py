"""ER171–174. Finite checks for a borrowed strip and a distant record."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

rng = Random(171)


def bits(x, n):
    return [(x >> i) & 1 for i in range(n)]


def rotate(data):
    return data[-1:] + data[:-1]


def triples(m, reflected):
    for i in range(2*m):
        j = i + m-1-2*(i % m) if reflected else i
        yield i, 2*m+j, 4*m+i


def notes(a, groups):
    out = [0, 0]
    for i, j, k in groups:
        out[i % 2] ^= (a[i]+a[j]+a[k] >= 2)
    return tuple(out)


def route(data, a, blocks):
    """Boundary swaps, then parallel block rotations by adjacent swaps."""
    data, a = data.copy(), a.copy()
    for block in blocks:
        i = block[0]
        data[i-1], a[i] = a[i], data[i-1]
    for block in blocks:
        for i, j in reversed(list(zip(block, block[1:]))):
            data[i], data[j] = data[j], data[i]
        i = block[0]
        data[i], a[i] = a[i], data[i]
    return data, a


def partition(n, starts):
    return [[(i+k) % n for k in range((j-i) % n or n)]
            for i, j in zip(starts, starts[1:]+starts[:1])]


def records():
    for m, reflected in product((1, 2, 3, 4, 5), (False, True)):
        n = 6*m
        groups = list(triples(m, reflected))
        blocks = [partition(n, sorted(j for t in groups[b::2] for j in t))
                  for b in (0, 1)]
        assert max(len(bl) for bb in blocks for bl in bb) <= 4
        data = list(range(n))  # distinct wire labels check all data at once
        words = range(1 << n) if m <= 2 else [rng.getrandbits(n) for _ in range(200)]
        signed = []
        for w in words:
            a = bits(w, n)
            pair = notes(a, groups)
            signed.append((-1)**sum(pair))
            for b in (0, 1):
                d, new = route(data, a, blocks[1-b])
                assert d == rotate(data) and notes(new, groups)[b] == pair[b]
            if not reflected:
                assert notes(a[1:]+a[:1], groups) == pair[::-1]
                d, new = route(data, a, partition(n, list(range(0, n, 2))))
                assert d == rotate(data) and notes(new, groups) == pair
        if m > 2:
            continue
        # All local inputs induce distinct functions of the exterior.
        for start in range(n):
            residuals = defaultdict(list)
            mask = sum(1 << ((start+i) % n) for i in range(m))
            for w, sign in enumerate(signed):
                residuals[w & mask].append(sign)
            assert len(set(map(tuple, residuals.values()))) == 2**m
            tables = Counter(zip(*(residuals[x] for x in sorted(residuals))))
            assert len(tables) == 2**(m+1) and len(set(tables.values())) == 1
            for table in tables:
                for x, sign in enumerate(table):
                    for i in range(m):
                        assert sign*table[x ^ (1 << i)] == table[0]*table[1 << i]
        # Reconstruct all triples from pairs, for every base configuration.
        for i in range(n):
            for j in range(i):
                target = -1 if any(i in t and j in t for t in groups) else 1
                p, q = 1 << i, 1 << j
                assert all(signed[w]*signed[w ^ p]*signed[w ^ q]*signed[w ^ p ^ q]
                           == target for w in words)
        # Every Fourier coefficient on fewer than 2m positions vanishes.
        for j in range(n):
            for i in words:
                if not (i >> j & 1):
                    h = i | (1 << j)
                    x, y = signed[i], signed[h]
                    signed[i], signed[h] = x+y, x-y
        assert all(v == 0 for i, v in enumerate(signed) if i.bit_count() < 2*m)


def window(d, counter):
    """Enumerate every middle input for one fixed exterior and circuit."""
    n = 6*d
    base = [rng.randrange(4) for _ in range(n)]  # low bit D, high bit A
    layers = []
    for t in range(d):
        layer = []
        for i in range(t % 2, n-1, 2):
            table = list(range(16))
            rng.shuffle(table)
            layer.append((i, table))
        layers.append(layer)
    assert not counter or d == 2
    labels = set()
    good = defaultdict(list)
    for w in range(1 << (4*d)):
        a = base.copy()
        a[2*d:4*d] = [(w >> (2*i)) & 3 for i in range(2*d)]
        b = a.copy()
        if counter:  # fuse onsite swaps into the first edge matching
            b = [(x >> 1) + 2*(x & 1) for x in b]
        for layer in layers:
            for i, gate in layer:
                x, y = b[i:i+2]
                if counter:
                    b[i:i+2] = [(x & 1)+2*(y & 1), (y & 2)+(x >> 1)]
                else:
                    z = gate[4*x+y]
                    b[i:i+2] = divmod(z, 4)
        label = tuple(b[3*d:]), tuple(x & 1 for x in a[2*d:3*d-1])
        labels.add(label)
        if all((b[i] ^ a[i-1]) & 1 == 0 for i in range(d, 5*d)):
            good[label].append(tuple(sum((x >> 1) << i for i, x in enumerate(s))
                                     for s in (a, b)))
    assert len(labels) <= 1 << (3*d-1)
    for group in good.values():
        assert len({x for x, y in group}) == len(group)
        assert len({y >> (3*d) for x, y in group}) == 1
        assert len({y & ((1 << d)-1) for x, y in group}) == 1
        # A fully copied window, as in the independent interval argument.
        assert sum(x == y for x, y in group) <= 2**d
    if counter:
        assert sum(map(len, good.values())) == 1 << (4*d)
    return list(good.values())


def paired_windows():
    for d, counter in [(1, False)]*25 + [(2, False)]*5 + [(2, True)]*3:
        x = window(d, counter)
        y = [[tuple(int(format(w, f"0{6*d}b")[::-1], 2) for w in pair)
              for pair in group] for group in window(d, counter)]
        z, zz = rng.getrandbits(6*d), rng.getrandbits(6*d)
        total = 0
        for u, v in product(x, y):
            bias = 0
            for (a, aa), (b, bb) in product(u, v):
                before = (a & b) ^ ((a ^ b) & z)
                after = (aa & bb) ^ ((aa ^ bb) & zz)
                bias += (-1)**(before ^ after).bit_count()
            assert bias*bias <= (1 << (2*d))*len(u)*len(v)
            total += abs(bias)
        assert 2*total <= 1 << (8*d)  # one reflected pair


def apply(columns, a):
    out = 0
    for x, col in zip(a, columns):
        if x:
            out ^= col
    return out


def kernel(columns):
    seen = {}
    for i, x in enumerate(columns):
        v = 1 << i
        while x:
            k = x.bit_length()
            if k not in seen:
                seen[k] = x, v
                break
            y, w = seen[k]
            x, v = x ^ y, v ^ w
        else:
            return v
    return 0


def linear():
    for n in range(2, 34):
        for rows in range(0, 9):
            h = [rng.getrandbits(rows) for _ in range(n)]
            ell = max(k for i in range(n) for k in range(n+1)
                      if not kernel((h+h)[i:i+k]))
            assert ell <= rows
            b = ell+1
            if n < 2*b:
                continue
            blocks = partition(n, list(range(0, n-b+1, b)))
            gates = []
            for block in blocks:
                v = kernel([h[i] for i in block])
                assert v
                gates.extend((block[i], (v >> i) & 1)
                             for i in range(v.bit_length()-1))
            data = list(range(n))
            for j in range(n):  # linearity reduces the check to basis vectors
                a = bits(1 << j, n)
                for i, copy in reversed(gates):
                    x, y = a[i:i+2]
                    a[i:i+2] = y, x ^ (copy*y)
                out, a = route(data, a, blocks)
                for i, copy in gates:
                    x, y = a[i:i+2]
                    a[i:i+2] = y ^ (copy*x), x
                assert out == rotate(data) and apply(h, a) == h[j]


if __name__ == "__main__":
    records()
    paired_windows()
    linear()
    print("ER171–174 OK: local tests, split returns, window labels, bias, linear routing")
