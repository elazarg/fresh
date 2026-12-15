"""Finite checks for ER189-191. No asymptotic inference from these examples."""

from itertools import permutations, product
from random import Random


def rank(rows):
    basis = {}
    for v in rows:
        while v:
            j = v.bit_length()
            if j not in basis:
                basis[j] = v
                break
            v ^= basis[j]
    return len(basis)


def bits(mask):
    while mask:
        unit = mask & -mask
        yield unit.bit_length() - 1
        mask ^= unit


def expander_path(d, extra=0):
    """Return the second Hamiltonian path, with 16*d*d + extra vertices."""
    pairs = []
    h = 8 * d * d
    for x, y in product(range(d), repeat=2):
        for k, (axis, b, sign) in enumerate(product(range(2), range(2), (1, -1))):
            u, v = x, y
            if axis == 0:
                u = (x + sign * (2 * y + b)) % d
            else:
                v = (y + sign * (2 * x + b)) % d
            pairs.append([h + 8 * (d * u + v) + k, 8 * (d * x + y) + k])
    assert sorted(x for pair in pairs for x in pair) == list(range(2 * h))
    # Rightmost position is already first in the last pair.
    # If necessary permute incidences within its block to avoid the left endpoint.
    first = next(i for i, (r, _) in enumerate(pairs) if r == 2 * h - 1)
    if first == 0:
        j = next(i for i, (r, _) in enumerate(pairs) if i and r >= 2 * h - 8)
        pairs[0][0], pairs[j][0] = pairs[j][0], pairs[0][0]
        first = j
    order = [first] + [i for i in range(1, h) if i != first] + [0]
    q = [x for i in order for x in pairs[i]]
    assert all((x < h) != (y < h) for x, y in zip(q, q[1:]))
    return list(reversed(range(2 * h, 2 * h + extra))) + q


def make_cut_checker(q):
    m = len(q) - 1
    assert q[0] == m and q[-1] == 0 and sorted(q) == list(range(m + 1))
    pi = dict(zip(q, q[1:]))  # positions in the second order minus one
    assert sorted(pi.values()) == list(range(m))
    # Compute M directly from the two task orders, indices here zero based.
    M = [sum(((i <= j) ^ (pi[j + 1] <= i)) << j for j in range(m))
         for i in range(m)]
    mask = (1 << m) - 1
    D = [row ^ mask for row in M]
    # Independently construct the two paths' incidence vectors.
    edges = [(1 << i) | (1 << (i + 1)) for i in range(m)]
    edges.extend((1 << j) | (1 << pi[j]) for j in range(1, m + 1))
    for j in range(m):
        path_sum = 0
        for i in range(m):
            if (D[i] >> j) & 1:
                path_sum ^= edges[i]
        assert path_sum == edges[m + j]
    h = [(row << m) | (mask ^ (1 << i)) for i, row in enumerate(M)]
    for j in range(m):
        column = sum(((row >> j) & 1) << i for i, row in enumerate(M))
        h.append(column | ((mask ^ (1 << j)) << m))

    def check(S):
        T = ((1 << (2 * m)) - 1) ^ S
        connectivity = rank(edges[i] for i in bits(S)) + rank(
            edges[i] for i in bits(T)) - m
        rD = rank(D[i] & (T >> m) for i in bits(S & mask)) + rank(
            D[i] & (S >> m) for i in bits(T & mask))
        assert rD == connectivity
        rh = rank(h[i] & T for i in bits(S))
        assert abs(rh - connectivity) <= 1
        if all((i < len(q) // 2) != (j < len(q) // 2)
               for i, j in zip(q, q[1:])):
            colors = []
            for side in (S, T):
                touched = 0
                for i in bits(side):
                    touched |= edges[i]
                colors.append(touched)
            assert (colors[0] & colors[1]).bit_count() <= 3 * connectivity + 1
        return rh
    return check


def check_cuts():
    q = [7, 2, 4, 1, 6, 3, 5, 0]
    check = make_cut_checker(q)
    for s in range(1 << 14):
        check(s)
    rng = Random(20261215)
    count = 0
    for d, extra in product(range(1, 5), (0, 1, 4)):
        q = expander_path(d, extra)
        check = make_cut_checker(q)
        for _ in range(32):
            check(rng.getrandbits(2 * (len(q) - 1)))
            count += 1
    print(f"ER189: 16384 exhaustive cuts and {count} sampled construction cuts")


def pair_task(z, marked, unmarked, lead):
    """Definition by the original one-bit parity program."""
    acc = z[lead]
    p = 0
    for x in z:
        acc ^= x * p
        p ^= x
    for u, v in zip(marked, unmarked):
        acc ^= u * p
        p ^= u
        acc ^= v * p
    return acc


def shared_program(z, a, b, order_a, order_b):
    """Three phases use B, then A and z, then B again."""
    mem = list(b)
    second = sum(x * y for j, x in enumerate(mem) for y in mem[:j]) % 2
    p = first = 0
    for i, x in enumerate(a):
        first ^= x * ((p + sum(mem[i:])) % 2)
        second ^= x * (sum(mem[j] for j in order_b[:order_a.index(i) + 1]) % 2)
        p ^= x
    for i, x in enumerate(z):
        common = x * ((p + sum(mem)) % 2)
        first ^= common ^ (x if i == 0 else 0)
        second ^= common ^ (x if i == 1 else 0)
        p ^= x
    for j, x in enumerate(b):
        mem[j] ^= x
    assert not any(mem)
    return first, second, p


def check_program():
    count = 0
    for m in range(1, 4):
        for u, v in product(permutations(range(m)), repeat=2):
            for word in product(range(2), repeat=2*m+3):
                z, a, b = word[:3], word[3:m+3], word[m+3:]
                f = pair_task(z, a, b, 0)
                g = pair_task(z, [b[j] for j in v], [a[i] for i in u], 1)
                assert shared_program(z, a, b, u, v) == (f, g, sum(a + z) % 2)
                count += 1
    print(f"ER190: {count} exact program evaluations")


def check_intervals():
    """Test the gap-to-interval estimate of ER191 for both triangular types."""
    count = 0
    for m in range(1, 8):
        mask = (1 << m) - 1
        for x, y in product(range(1 << m), repeat=2):
            for transpose in (False, True):
                for starts_x in (False, True):
                    rows = []
                    gaps = {}
                    for i in bits(x):
                        before = y & ((1 << (i + int(not starts_x))) - 1)
                        rows.append(before if transpose else y ^ before)
                        gaps.setdefault(before, []).append(i)
                    r = rank(rows)
                    assert len(gaps) <= r + 1
                    covered = sum(g[-1] - g[0] + 1 for g in gaps.values())
                    assert x.bit_count() <= covered <= m - y.bit_count() + r + 1
                    count += 1
    print(f"ER191: {count} gap and rank checks")


if __name__ == "__main__":
    check_cuts()
    check_program()
    check_intervals()
