"""Finite checks for DT16 and DT19–21. Run with Python 3.10+."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb


def certificates():
    # DT16 with m=1, p=0. Fix the output row. The final address is
    # (route, active), since a fixed row has a fixed nonblank reply.
    # Even allow either answer at the leaf. Fields 0,1 are at the
    # root, 2..9 in the four final words. 10 is ordinary, 11..15 tags.
    # Ignore entries unreachable for this row, which can only add cost.
    w, h, cap = 2, 10, 29
    paths = []
    for route, active in product(range(2), repeat=2):
        i = 2*route + active
        fields = {0, 1, 2+2*i, 3+2*i}
        bits = fields | {11, 12+i}
        if not active:
            bits.add(10)
        paths.append((route, active, bits))

    # Restrict both route fields in every possible way and enumerate
    # ALL read sets within budget. For each remaining path compute the
    # number of possible parities algebraically. An unassigned input
    # in the XOR (after fixing the path) permits both parities.
    examined = accepted = 0
    for mask in range(1 << 16):
        charge = w*(mask & 1023).bit_count() + ((mask >> 10) & 1) + h*(mask >> 11).bit_count()
        if charge > cap:
            continue
        read = {j for j in range(16) if mask >> j & 1}
        for values in product(range(2), repeat=len(read & {0, 1})):
            examined += 1
            fixed = dict(zip(sorted(read & {0, 1}), values))
            live = [bits for r, a, bits in paths
                    if fixed.get(0, r) == r and fixed.get(1, a) == a]
            if any(bits - {0, 1} - read for bits in live):
                continue
            assert len(live) == 1
            assert live[0] <= read
            assert read - live[0] <= {10}
            accepted += 1
    assert accepted == 6
    print("DT16:", examined, "certificate patterns,", accepted, "can fix the checksum")


def fees():
    # DT19. Each real row has three probes. The two policies have
    # different adaptive stopping rules and coarsen the full trace.
    rows = tuple(product(range(2), repeat=3))
    policies = (
        lambda x: (),
        lambda x: x if x[0] else x[:1],
        lambda x: (x[2], x[1-x[2]]),
        lambda x: x,
    )
    # Check both signs of every fee used to recover a trace probability.
    count = 0
    for policy in policies:
        for goal in set(map(policy, rows)):
            for sign in (1, -1):
                for x in rows:
                    fee = sign*(policy(x) == goal)
                    full_fee = -sign*(policy(tuple(x)) == goal)
                    assert fee + full_fee == 0
                    count += 1

    # Check that a subset of allowable fees spans the annihilator
    # on each pair. Its nullity must equal the rank of the vectors
    # describing fair honest runs, including sparse joint trace graphs.
    from sympy import Matrix
    for t, u in product(policies, repeat=2):
        left = sorted(set(map(t, rows)))
        right = sorted(set(map(u, rows)))
        edges = {(left.index(t(x)), len(left)+right.index(u(x))) for x in rows}
        n = len(left)+len(right)
        honest = Matrix([[int(i in edge) for i in range(n)] for edge in edges])
        # On an edge h_left = -h_right. Extend each assignment on
        # the left to the right if it is consistent.
        tests = []
        for a in product((-1, 0), repeat=len(left)):
            b = {j: -a[i] for i, j in edges}
            if all(a[i]+b[j] == 0 for i, j in edges):
                tests.append(a + tuple(b[j] for j in sorted(b)))
        charges = Matrix(tests)
        assert (honest*charges.T).is_zero_matrix
        assert charges.rank() + honest.rank() == n
    print("DT19:", count, "indicator cancellations and 16 independent fee rank checks")


def erasures():
    count = 0
    for n in range(1, 13):
        for h in range(n):
            # Uniform first-hit position. Every deterministic strategy
            # that stops on success chooses a cutoff on the all-blank path.
            mass = [F(comb(n-j, h-j+1), comb(n, h)) for j in range(1, h+2)]
            mean = F(n+1, n-h+1)
            assert sum(mass) == 1
            for cutoff in range(h+2):
                hit = sum(mass[:cutoff])
                cost = sum(p*min(j, cutoff) for j, p in enumerate(mass, 1))
                assert cost >= hit*mean
                if cutoff == h+1:
                    assert cost == mean
                count += 1
    print("DT20:", count, "stopped searches checked")


def stopping():
    # DT21. By position symmetry, any ordered sequence of distinct
    # queries sees the minority at a uniform time. Enumerate every
    # stopping rule through step three (later continuation can only
    # decrease the excess since B has already paid).
    signs = (-1, 1)
    mu = F(3, 2)
    count = 0
    for y in signs:
        words = [tuple(-y if j == i else y for j in range(8)) for i in range(8)]
        simulated = defaultdict(F)
        for i in range(2, 8):
            simulated[words[i]] += F(3, 4)*F(1, 6)
        for r in signs:
            simulated[(r, -r) + (y,)*6] += F(1, 4)*F(1, 2)
        assert simulated == {x: F(1, 8) for x in words}
        prefixes = {x[:i] for x in words for i in (1, 2)}
        for bits in product(range(2), repeat=len(prefixes)):
            more = dict(zip(sorted(prefixes), bits))
            excess = 0
            for x in words:
                depth = 1 + more[x[:1]]*(1+more[x[:2]])
                paid = x[0] == x[1] or depth == 3
                excess += (mu*paid-depth)/8
            continued = any(more[(r,)] for r in signs)
            assert excess <= F(1, 8) - F(continued, 16)
            if not continued:
                assert excess == F(1, 8)
            count += 1
    print("DT21:", count, "adaptive stopping tables through the last possible purchase")


def addresses():
    signs = (-1, 1)
    choices = (-1, 1, 0)  # zero denotes the special address
    count = 0
    for m in (1, 2, 8, 32, 1000):
        w, p = 10*m+10, 5*m+6

        def fee(r, y, s, a):
            return a-4*s*r if r else 2+m*(3*s*y-a)

        for y, s, a in product(signs, signs, (1, 2)):
            values = [fee(r, y, s, a) for r in choices]
            assert 0 <= p+min(values) <= p+max(values) <= p+5*m+6
            assert max(values)-min(values) < w
            ordinary = F(7*fee(y, y, s, a)+fee(-y, y, s, a), 8)
            assert (m*ordinary+fee(0, y, s, a))/(m+1) == F(2, m+1)

        # Minimum worst-distribution charge over deterministic choices.
        # A pre-address policy reads zero positions, one, or both until
        # a hit. Once y is known the best choice is independent of
        # the hit time, and further B probes have no value.
        def conditional(r, y):
            return sum(F(11 if s == y else 5, 16)*F(7 if a == 1 else 1, 8)*fee(r, y, s, a)
                       for s, a in product(signs, (1, 2)))

        optimum = None
        for cutoff, miss, pos, neg in product(range(3), choices, choices, choices):
            bill = F()
            for y, location in product(signs, (1, 2)):
                r = (pos if y == 1 else neg) if location <= cutoff else miss
                bill += (min(location, cutoff)+conditional(r, y))/4
            optimum = bill if optimum is None else min(optimum, bill)
            count += 1
        assert optimum == F(9, 8)
    print("DT21:", count, "first-address policies under the hard distributions")


if __name__ == "__main__":
    certificates()
    fees()
    erasures()
    stopping()
    addresses()
