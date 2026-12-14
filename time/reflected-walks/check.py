"""Exact walk counts and midpoint addresses for reflected shift digraphs."""
from itertools import product


def shifted_clock(d, h, lower, t):
    """Switch t disjoint pairs on words of length 2h."""
    words = list(product(range(d), repeat=2 * h))
    index = {word: i for i, word in enumerate(words)}
    marker = d - 1
    tau = list(range(d))
    pairs = list(zip(range(0, marker - 1, 2), range(1, marker, 2)))
    if lower:
        assert d % 2 == 1
        for a, b in pairs:
            tau[a], tau[b] = b, a

    def reflect(word):
        return tuple(tau[a] for a in reversed(word))

    reversal = [index[reflect(word)] for word in words]
    exits = [{index[word[1:] + (a,)] for a in range(d)} for word in words]
    switches = list(product(product(range(marker), repeat=h - 1), pairs))
    assert 0 <= t <= len(switches)
    for wing, pair in switches[:t]:
        x, y = (index[(marker,) + wing + (a,) + reflect(wing)] for a in pair)
        rx, ry = reversal[x], reversal[y]
        before, after = ((ry, rx), (rx, ry)) if lower else ((rx, ry), (ry, rx))
        for start, old, new in zip((x, y), before, after):
            assert new not in exits[start]
            exits[start].remove(old)
            exits[start].add(new)
    return exits, reversal


def line_graph(exits, reversal):
    edges = [(x, y) for x, row in enumerate(exits) for y in sorted(row)]
    index = {edge: i for i, edge in enumerate(edges)}
    rows = [[index[y, z] for z in exits[y]] for x, y in edges]
    reverse = [index[reversal[y], reversal[x]] for x, y in edges]
    return rows, reverse


def check_graph(exits, reversal, d, k, expected_fixed):
    n = len(exits)
    assert n == d**k
    fixed = {x for x in range(n) if reversal[x] == x}
    assert len(fixed) == expected_fixed
    centers = []
    for start, row in enumerate(exits):
        assert reversal[reversal[start]] == start and len(set(row)) == d
        assert all(reversal[start] in exits[reversal[x]] for x in row)
        # Two walks merging at any one step would give two full-length walks
        # by continuing from the merge. Track all endpoints without merging.
        reached = {start}
        for step in range(1, k + 1):
            extended = [y for x in reached for y in exits[x]]
            reached = set(extended)
            assert len(reached) == len(extended)
            if 2 * step == k:
                center, = fixed.intersection(reached)
                centers.append(center)
        assert len(reached) == n
    if k % 2 == 0:
        addresses = {(centers[reversal[x]], centers[x]) for x in range(n)}
        assert addresses == set(product(fixed, repeat=2))
    else:
        assert sum(reversal[x] in exits[x] for x in range(n)) == d ** ((k + 1) // 2)


def ternary_extra_switch(lower):
    base = shifted_clock(3, 1, lower, 1)
    edges = [(x, y) for x, row in enumerate(base[0]) for y in sorted(row)]
    first = line_graph(*base)
    triples = [(*edges[e], edges[f][1]) for e, row in enumerate(first[0]) for f in sorted(row)]
    rows, reversal = line_graph(*first)
    rows = [set(row) for row in rows]
    sources = ((1, 3, 0), (1, 4, 3)) if lower else ((0, 1, 3), (0, 2, 6))
    x, y = map(triples.index, sources)
    rx, ry = reversal[x], reversal[y]
    before, after = ((ry, rx), (rx, ry)) if lower else ((rx, ry), (ry, rx))
    for start, old, new in zip((x, y), before, after):
        assert new not in rows[start]
        rows[start].remove(old)
        rows[start].add(new)
    check_graph(rows, reversal, 3, 4, 9)
    fixed = 17 if lower else 19
    check_graph(*line_graph(rows, reversal), 3, 5, fixed)
    return fixed


def main():
    five_tick = set()
    for d, h in [(3, 1), (4, 1), (5, 1), (3, 2)]:
        observed = set()
        for lower in ([False, True] if d % 2 else [False]):
            tmax = (d - 1) ** (h - 1) * ((d - 1) // 2)
            for t in range(tmax + 1):
                exits, reversal = shifted_clock(d, h, lower, t)
                check_graph(exits, reversal, d, 2 * h, d**h)
                odd = line_graph(exits, reversal)
                expected = d**h + 2*t if lower else d ** (h + 1) - 2*t
                check_graph(*odd, d, 2*h + 1, expected)
                observed.add(expected)
                if (d, h) == (3, 1):
                    # Independent checks of the second-line-graph extension.
                    lifted = line_graph(*line_graph(*odd))
                    check_graph(*lifted, d, 5, d * expected)
                    five_tick.add(d * expected)
        if (d, h) == (3, 2):
            five_tick.update(observed)
        print(f"d={d}, k={2*h+1}, switched fixed counts: {sorted(observed)}")
    five_tick.update(ternary_extra_switch(lower) for lower in (False, True))
    assert five_tick == set(range(9, 28, 2))
    print(f"complete ternary five-tick spectrum: {sorted(five_tick)}")
    exits, reversal = shifted_clock(3, 3, True, 4)
    check_graph(exits, reversal, 3, 6, 27)
    assert sum(reversal[x] in exits[x] for x in range(len(exits))) == 35
    print("d=3, k=6, four simultaneous switches: all 729 starts verified")


if __name__ == "__main__":
    main()
