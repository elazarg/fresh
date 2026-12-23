"""Exact checks for the threshold experiment and the interval comparison lemma."""

from itertools import pairwise, permutations, product


def feasible(n, edges):
    """Each edge (i, j, d, strict) requires t[j] >= t[i] + d, or > if strict.

    Weights are integers. On simple cycles the number of strict edges is at
    most n, so adding 1/(n+1) to each strict bound preserves feasibility.
    """
    bounds = [(i, j, (n + 1) * d + strict) for i, j, d, strict in edges]
    t = [0] * n
    for _ in range(n):
        for i, j, d in bounds:
            if t[j] < t[i] + d:
                t[j] = t[i] + d
        if all(t[j] >= t[i] + d for i, j, d in bounds):
            return True
    return False


def threshold_test(sites, reads, order, front):
    # Writes come first in the numbering only. Each read names a write,
    # the detector lag at unit separation (1 or 2), and the desired bit.
    timed = [(i, 0 if sites[i] == sites[j] else front + lag, bit)
             for j, (i, lag, bit) in enumerate(reads, len(sites) - len(reads))]
    return fixed_delays(len(sites), order, timed)


def fixed_delays(n, order, reads):
    edges = [(i, j, 0, True) for i, j in order]
    for j, (i, delay, bit) in enumerate(reads, n - len(reads)):
        edges.append((i, j, delay, False) if bit else (j, i, -delay, True))
    return feasible(n, edges)


def small_tests():
    # All labelled tests on three sites with at least one write and one read.
    count = 0
    for n in range(2, 5):
        for sites in product(range(3), repeat=n):
            orders = [permutations(i for i in range(n) if sites[i] == s)
                      for s in range(3)]
            for lists in product(*orders):
                order = [(i, j) for actions in lists for i, j in pairwise(actions)]
                for w in range(1, n):
                    choices = product(range(w), (1, 2), (0, 1))
                    for reads in product(choices, repeat=n - w):
                        args = sites, reads, order
                        assert threshold_test(*args, 0) == threshold_test(*args, 1), args
                        count += 1
    print(f"{count} labelled tests of size 2–4 agree for front delays 0 and 1")


def examples():
    # A writes x. B writes y then reads x low. C reads x high then y low.
    sites = (0, 1, 1, 2, 2)
    order = [(1, 2), (3, 4)]
    outcomes = []
    for front in (0, 1):
        allowed = set()
        for bits in product((0, 1), repeat=3):
            reads = tuple(zip((0, 0, 1), (1, 2, 1), bits))
            if threshold_test(sites, reads, order, front):
                allowed.add(bits)
        outcomes.append(allowed)
    assert outcomes[0] == outcomes[1] - {(0, 1, 0)}
    assert (0, 1, 0) in outcomes[1]
    print("The five-operation test gains exactly (0, 1, 0) with front delay 1")

    # The two writes precede their local reads of the other bit.
    sb = (0, 1, 0, 1), [(1, 1, 0), (0, 1, 0)], [(0, 2), (1, 3)]
    assert threshold_test(*sb, 0)
    # A relay through the midpoint. Change the lag on the long link only.
    for lag in (2, 4):
        reads = [(0, 1, 1), (1, 1, 1), (0, lag, 0)]
        assert threshold_test(sites, reads, [(2, 1), (3, 4)], 0) == (lag == 4)
    print("Store buffering and the linear versus quadratic relay checks pass")

    # A, C, D, B in that spatial order. The two sources can have
    # different rise times but each response is common to both readers.
    reads = [(0, 1, 1), (1, 2, 0), (1, 1, 1), (0, 2, 0)]
    for a, b, front in product(range(1, 6), range(1, 6), range(5)):
        timed = [(i, (a, b)[i] + front * r, bit) for i, r, bit in reads]
        assert fixed_delays(6, [(2, 3), (4, 5)], timed) == (front > 0)
    print("The four-lab test passes for 125 combinations of travel and rise times")


def signed_walks():
    # Use separate arrival events with both interval constraints. Each
    # step has a fresh write, so there are no shared delivery choices.
    intervals = {(0, 1): (1, 2), (1, 0): (2, 2), (1, 2): (0, 1),
                 (2, 1): (1, 3), (2, 0): (3, 4), (0, 2): (2, 5)}
    counts = [0, 0, 0]
    for n in range(2, 7):
        for middle in product(range(3), repeat=n - 1):
            hops = list(pairwise((0, *middle, 0)))
            if any(i == j for i, j in hops):
                continue
            for bits in product((0, 1), repeat=n):
                edges = []
                weight = 0
                for k, ((i, j), bit) in enumerate(zip(hops, bits)):
                    start, end, arrival = 3*k, 3*k + 1, 3*k + 2
                    w, r = (start, end) if bit else (end, start)
                    lo, hi = intervals[i, j] if bit else intervals[j, i]
                    weight += lo if bit else -hi
                    edges.extend([(w, arrival, lo, False), (arrival, w, -hi, False),
                                  (arrival, r, 0, False) if bit else (r, arrival, 0, True),
                                  (end, (start + 3) % (3*n), 0, True)])
                assert feasible(3*n, edges) == (weight < 0)
                counts[(weight > 0) - (weight < 0) + 1] += 1
    print(f"Signed walks of length 2–6 by negative, zero, positive weight {counts}")


if __name__ == "__main__":
    examples()
    small_tests()
    signed_walks()
