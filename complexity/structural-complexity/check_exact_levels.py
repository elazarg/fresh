"""DT181. Finite consistency tests, standard library only."""
from itertools import combinations, product


def profiles():
    cols = frozenset(range(4))
    supports = [frozenset(), *(frozenset([c]) for c in cols), cols]
    # A known visible witness makes every other nonwitness column
    # equivalent to the omitted one.
    for actual in supports:
        for omission, witness, spare in product(cols, repeat=3):
            if len({omission, witness, spare}) == 3 and witness in actual:
                assert (omission in actual) == (spare in actual)

    def canonical(mandatory, hits):
        union = mandatory | hits
        return union if len(union) < 2 else cols

    # If a two-height product previously returned zero it stays
    # zero after both supports shrink. Earlier direct hits and misses
    # are simultaneously respected.
    options = []
    for actual, mandatory in product(supports, repeat=2):
        if not mandatory <= actual:
            continue
        for size in range(min(len(actual), 2) + 1):
            for observed in combinations(actual, size):
                hits = frozenset(observed)
                small = canonical(mandatory, hits)
                assert hits | mandatory <= small <= actual
                options.append((actual, small))
    for (a, x), (b, y) in product(options, repeat=2):
        for i, j in product(cols, repeat=2):
            if i not in a or j not in b:
                assert i not in x or j not in y


def traces():
    # A branching flag tree whose next address depends on earlier bits.
    cols = frozenset(range(5))
    supports = [frozenset(), *(frozenset([c]) for c in cols), cols]
    depth = 9
    for actual in product(supports, repeat=3):
        first = {}
        replies = []
        node = 1
        for step in range(depth):
            j, c = node % 3, (node // 3) % 5
            bit = c in actual[j]
            if bit and j not in first:
                first[j] = step, actual[j] == cols
            replies.append(bit)
            node = 2 * node + bit
        node = 1
        found = {}
        for step, expected in enumerate(replies):
            j, c = node % 3, (node // 3) % 5
            if j in first and first[j][0] == step:
                found[j] = cols if first[j][1] else {c}
            bit = c in found.get(j, ())
            assert bit == expected
            node = 2 * node + bit


def tournament():
    # Two pairs of leaves. At an active pair the matching projections
    # force a hit whichever child supplies the representative.
    for named in range(4):
        for bits in product(range(2), repeat=8):
            def trial(j, height):
                forced = j // (2**height) == named // (2**height)
                return forced or bits[2*j + height]

            winners = []
            for start in (0, 2):
                children = [j for j in (start, start + 1) if trial(j, 0)]
                if children and trial(children[0], 1):
                    winners.append(children[0])
            assert winners
    for j in range(4):
        for height in range(2):
            count = sum(a // (2**height) == j // (2**height) for a in range(4))
            assert count == 2**height


def prices():
    for q in range(1, 7):
        p = 2 ** q
        k, n = 2 ** p, 2 ** (q * p)
        m = [p * k ** (j + 1) for j in range(q)]
        P = [8 * p * k ** j for j in range(q + 1)]
        # All possible sets of occupied deadline intervals, including
        # the extra class beyond the last threshold.
        for mask in range(1 << (q + 1)):
            if mask.bit_count() <= q and mask & (1 << q):
                assert any(not mask & (1 << i) for i in range(q))
        for i in range(q):
            assert 2 * (P[i] + sum(m[:i+1])) <= P[i+1]
            assert 2 * 2 ** (q - 1 - i) <= min(P[:i+1])
        D = n ** 22
        assert (n**10)**q * (2*D + 1)**q * D < n ** (64*q)
        assert 2 * n**2 * k * p < n**10


if __name__ == "__main__":
    profiles()
    traces()
    prices()
    tournament()
    print("DT181 support, tournament, adaptive trace, deadline-gap and cost checks passed")
