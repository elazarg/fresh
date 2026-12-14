"""Check the predictive state, random interventions and window bound."""
from collections import Counter
from itertools import permutations, product
from random import Random


def value(x, triples):
    return sum((t & x).bit_count() >= 2 for t in triples) % 2


def table(pi):
    l = len(pi)
    triples = [(1 << i) | (1 << (l+j)) | (1 << (2*l+i)) for i, j in enumerate(pi)]
    return triples, [value(x, triples) for x in range(1 << (3*l))]


def predictive():
    for l in (2, 4):
        n = 3*l
        for pi in permutations(range(l)):
            triples, f = table(pi)
            # All equalities of present and single-press signatures.
            ref = {}
            for x, bit in enumerate(f):
                v = bit, tuple(f[x ^ (1 << i)] for i in range(n))
                delta = x ^ ref.setdefault(v, x)
                assert all((delta & t) in (0, t) for t in triples)
                assert delta.bit_count() % 6 == 0
            assert len(ref) == 2**(n-l+1)
            # Every translation by an even set of triples is invisible.
            for mask in range(1 << l):
                if not mask.bit_count() % 2:
                    z = sum(t for i, t in enumerate(triples) if mask >> i & 1)
                    assert all(f[x ^ z] == b for x, b in enumerate(f))


def masks():
    # Compute the intervention distribution by summing actual histories.
    n = 6
    _, f = table([0, 1])
    masks = Counter({0: 1})
    for k in range(1, 6):
        nxt = Counter()
        for z, count in masks.items():
            for i in range(n):
                nxt[z] += count
                nxt[z ^ (1 << i)] += count
        masks = nxt
        for x, y in product(range(1 << n), repeat=2):
            w = sum(f[x ^ (1 << i)] ^ f[x] ^ f[y ^ (1 << i)] ^ f[y] for i in range(n))
            bias = sum(v*(-1)**(f[x ^ z] ^ f[y ^ z]) for z, v in masks.items())
            assert bias == (-1)**(f[x] ^ f[y]) * (2*(n-w))**k


def rotations():
    for l in (2, 4, 6):
        n = 3*l
        triples, f = table(list(range(l)))
        rng = Random(l)
        for r in range(1, l+1):
            marked = [j*l+i for j in range(3) for i in range(0, l, r)]
            selected = sum(1 << i for i in marked)
            for x in (range(1 << n) if l < 5 else (rng.getrandbits(n) for _ in range(100))):
                y = (x & ~selected) | sum((x >> j & 1) << i
                                         for i, j in zip(marked, marked[1:]+marked[:1]))
                assert f[x] == f[y]
                slopes = sum((t & (x ^ y)).bit_count() in (1, 2) for t in triples)*2
                assert slopes <= len(marked)


def windows():
    # For each sampled window enumerate central inputs, group shifted
    # data successes by the prescribed changes on the central right.
    rng = Random(2026)
    for d in (1, 2, 3):
        for trial in range(8):
            base = [rng.randrange(4) for _ in range(6*d)]
            gates = []
            for layer in range(d):
                for i in range(layer % 2, 6*d-1, 2):
                    gates.append((i, rng.sample(range(16), 16)))
            counts = Counter()
            for mid in product(range(4), repeat=2*d):
                a = base.copy()
                a[2*d:4*d] = mid
                if trial == 0 and d >= 2:
                    # The two-layer opposite shifts on the tested interior.
                    b = [(a[i-1] & 1) | (a[(i+1) % len(a)] & 2) for i in range(len(a))]
                else:
                    b = a.copy()
                    for i, gate in gates:
                        b[i], b[i+1] = divmod(gate[b[i]*4+b[i+1]], 4)
                if all((b[i] ^ a[i-1]) & 1 == 0 for i in range(d, 5*d)):
                    counts[tuple((b[i] ^ a[i]) >> 1 for i in range(3*d, 4*d))] += 1
            assert max(counts.values(), default=0) <= 2**(4*d-1)
            if trial == 0 and d >= 2:
                assert sum(counts.values()) == 2**(4*d)


if __name__ == "__main__":
    predictive()
    masks()
    rotations()
    windows()
    print("Future checks passed: predictive states, exact mask counts, rotations, window tests")
