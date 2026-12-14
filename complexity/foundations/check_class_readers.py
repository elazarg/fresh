"""Exact comparisons of conditional distributions on a cubic gauge group."""
from collections import Counter, deque
from itertools import product
from random import Random


def add(x, y, p):
    return tuple((u+v) % p for u, v in zip(x, y, strict=True))


def neg(x, p):
    return tuple(-u % p for u in x)


def dot(x, y, p):
    return sum(u*v for u, v in zip(x, y, strict=True)) % p


def shortest(q, p):
    # Breadth-first search on quotient position and number of changed
    # labels mod p. A zero-sum word with nonzero last count distinguishes.
    basis = [tuple(int(i == j) for i in range(q)) for j in range(q)]
    labels = basis + [tuple((-1)**(q+1+i) % p for i in range(q))]
    assert len(set(labels)) == q+1
    zero = (0,)*q
    queue = deque([(zero, 0, 0)])
    seen = {(zero, 0)}
    while queue:
        x, count, dist = queue.popleft()
        if x == zero and count:
            return dist
        for j, a in enumerate(labels):
            pos = add(x, a, p)
            state = pos, (count + (j == q)) % p
            if state not in seen:
                seen.add(state)
                queue.append((*state, dist+1))
    raise AssertionError("No distinguishing return")


p = 3
center = list(product(range(p), repeat=2))
vectors = list(product(range(p), repeat=6))
lines = [(1, i) for i in range(p)]+[(0, 1)]
zero = (0, 0)


def cocycle(a, b):
    x, y = a[:3], b[3:]
    # Multiply y by t modulo t^3 - t + 1.
    cy = -y[2], y[0]+y[2], y[1]
    return dot(x, y, p), dot(x, cy, p)


def commutators():
    basis = [tuple(int(i == j) for i in range(6)) for j in range(6)]
    for a in vectors[1:]:
        values = [add(cocycle(a, b), neg(cocycle(b, a), p), p) for b in basis]
        assert all(any(dot(c, v, p) for v in values) for c in lines)


def weights(phases):
    # epsilon = 1/5. Denominator 45.
    w = {z: 5+sum(p*(dot(c, z, p) == phase)-1
                  for c, phase in zip(lines, phases, strict=True)) for z in center}
    assert min(w.values()) > 0 and sum(w.values()) == 45
    return w


def convolve(left, right, offset=zero):
    out = Counter()
    for a, u in left.items():
        for b, v in right.items():
            out[add(add(a, b, p), offset, p)] += u*v
    return dict(out)


def profiles():
    # Verify all projected histograms directly, avoiding floating roots of unity.
    base = weights([0]*4)
    for phases in product(range(p), repeat=4):
        w = weights(phases)
        for c, s in zip(lines, phases, strict=True):
            for k in range(p):
                assert sum(w[z] for z in center if dot(c, z, p) == k) == sum(
                    base[z] for z in center if (dot(c, z, p)+s) % p == k)
    def changed(a):
        return weights([a[0], 0, 0, 0])

    old, new = Counter(), Counter()
    differences = 0
    for a in vectors:
        b = neg(a, p)
        old.update(base.values())
        new.update(changed(a).values())
        offset = cocycle(b, a)
        aa = convolve(base, base, offset)
        bb = convolve(changed(b), changed(a), offset)
        ab = convolve(base, changed(a), offset)
        assert aa == bb and (aa != ab) == (a[0] != 0)
        differences += (aa != ab)
    assert old != new and differences == 486

    # Close longer walks using known horizontal offsets with first coordinate
    # zero. Compute the distribution by summing masses, without Fourier analysis.
    rng = Random(17)
    for k in range(1, 9):
        for _ in range(12):
            x = (0,)*6
            u = v = {zero: 1}
            for j in range(k):
                a = rng.choice(vectors)
                if j == k-1:
                    a = ((-x[0]) % p,) + a[1:]
                u, v = (convolve(u, base, cocycle(x, a)),
                        convolve(v, changed(a), cocycle(x, a)))
                x = add(x, a, p)
            assert x[0] == 0 and u == v  # final known translation acts equally


if __name__ == "__main__":
    commutators()
    profiles()
    for prime, limit in [(3, 6), (5, 4), (7, 3)]:
        for q in range(2, limit+1):
            assert shortest(q, prime) == (q+1)//2*prime + (q % 2 == 0)
    print("Class readers OK: cubic group, 81 profiles, 729 return pairs, "
          "mixed witness, shortest words over three primes")
