"""DT200. Finite sanity checks for the first-disagreement construction."""

from itertools import chain, combinations, product
from random import Random


def winner(order, w, v):
    return next((j for j in order if w[j] != v[j]), 0)


def check_short_round():
    # All two-bit patterns for one old coordinate, two fresh coordinates,
    # and one future coordinate, in a small nontrivial test of the two cases.
    for w in product((0, 1), repeat=4):
        for v in product((0, 1), repeat=4):
            assert winner([0, 1, 2, 3], w, v) in range(4)
            if v[1:3] == w[1:3]:
                continue
            j = winner([0, 1, 2, 3], w, v)
            if v[0] == w[0]:
                assert j != 0
            assert j != 3


def check_rounds():
    # Scaled instance with 32 positions. Use the full family of 4-sets
    # instead of sparsifying it. Every round permits at most 15 vectors.
    rng = Random(200)
    n, block, rounds = 32, 4, 2
    all_sets = list(combinations(range(n), block))
    for _ in range(100):
        w = [None] * n
        order = []
        records = []
        for turn in range(rounds):
            devices = [rng.randrange(n) for _ in range(n // 4)]
            observed = []
            for j in devices:
                v = tuple(rng.randrange(2) for _ in range(n))
                row = w[j] if j in order else 0
                records.append((j, row, v))
                observed.append(v)
            free = set(range(n)) - set(order) - set(devices)
            assert len(free) >= n // 2
            chosen = next(s for s in all_sets if set(s) <= free)
            seen = {tuple(v[j] for j in chosen) for v in observed}
            hidden = next(v for v in product((0, 1), repeat=block)
                          if v not in seen)
            for j, bit in zip(chosen, hidden):
                w[j] = bit
            order.extend(chosen)
        order.extend(sorted(set(range(n)) - set(order)))
        w = tuple(0 if bit is None else bit for bit in w)
        for j, row, v in records:
            assert v[j] != row or winner(order, w, v) != j


def parameters():
    for p in range(12, 70):
        n = 2**p
        b = 16*p
        h = n // (4*b)
        L = n + 34*p*h + 20*p
        U, D = n**5, n**8
        assert 4*b <= n and h >= 1
        assert n**34 >= n*n*4**b
        assert L <= 2*n and n + 8*n + U + L < D
        assert n*h*n//4 < U < n**20 - 2
        assert n//4 * 2*D < 2**b


def perturbations(z, groups):
    for group in groups:
        for values in product((0, 1), repeat=len(group)):
            trial = list(z)
            for j, bit in zip(group, values):
                trial[j] = bit
            yield tuple(trial)


def run():
    # Hidden first two subblocks, then leftover positions in fixed chunks.
    n = 6
    groups = [(3, 5), (1, 4), (0,), (2,)]
    order = list(chain.from_iterable(groups))
    chunks = [(0, 1), (2, 3), (4, 5)]
    words = list(product((0, 1), repeat=n))
    for z in words:
        V = set(perturbations(z, groups[:2] + chunks))
        for w in words:
            prefix = 0
            while prefix < len(groups) and all(
                z[j] == w[j] for j in groups[prefix]
            ):
                prefix += 1
            forced = [set() for _ in range(n)]
            for v in V:
                j = next((i for i in order if v[i] != w[i]), 0)
                forced[j].add(v[j])
            if z == w:
                assert forced[0] == {0, 1}
            for group in groups[:prefix + 1]:
                for j in group:
                    assert 1-w[j] in forced[j]


if __name__ == "__main__":
    check_short_round()
    check_rounds()
    parameters()
    print("DT200 first disagreement, simultaneous completions and bounds passed")
    run()
    print("DT201 prefix extension through unknown subblocks and leftover chunks passed")
