#!/usr/bin/env python3
"""Check invisible flips by comparing complete, directly computed readouts."""

from collections import Counter
from itertools import combinations, product
from math import gcd, prod


def right_translations(sites, multiply):
    index = {site: i for i, site in enumerate(sites)}
    return [tuple(index[multiply(x, g)] for x in sites) for g in sites]


def pair_readout(state, translations):
    return tuple(
        sum(((state >> x) ^ (state >> y)) & 1 for x, y in enumerate(shift))
        for shift in translations
    )


def groups_to_check():
    for order in range(2, 16):
        yield f"C{order}", (order,)
    yield "F3xF3", (3, 3)


def check_abelian(label, moduli):
    def add(x, y):
        return tuple((a + b) % m for a, b, m in zip(x, y, moduli))

    def subtract(x, y):
        return tuple((a - b) % m for a, b, m in zip(x, y, moduli))

    def line(start, step):
        points = [start]
        point = add(start, step)
        while point != start:
            points.append(point)
            point = add(point, step)
        return points

    sites = list(product(*(range(m) for m in moduli)))
    index = {site: i for i, site in enumerate(sites)}
    nsites = prod(moduli)
    zero = sites[0]
    translations = right_translations(sites, add)
    # Compare the full observed arrays. The legality rule in the note is
    # not used to build this graph.
    reads = [pair_readout(state, translations) for state in range(1 << nsites)]
    moves = [
        tuple(site for site in range(nsites) if reads[state] == reads[state ^ (1 << site)])
        for state in range(1 << nsites)
    ]
    if nsites % 2 == 0:
        assert all(not row for row in moves), label
        print(f"{label}: {len(reads):,} isolated states")
        return

    eligible_pairs = set()
    for state, row in enumerate(moves):
        assert len(row) <= 2, (label, state, row)
        if len(row) != 2:
            continue
        eligible_pairs.add(row)
        a, b = (sites[i] for i in row)
        step = subtract(b, a)
        active_line = line(a, step)
        sign = (state >> row[0]) & 1
        for j, x in enumerate(active_line):
            expected = sign if j == 0 or j % 2 else 1 - sign
            assert (state >> index[x]) & 1 == expected, (label, state, x)
        for x in set(sites).difference(active_line):
            y = add(x, step)
            assert ((state >> index[x]) ^ (state >> index[y])) & 1 == 0, (
                label, state, x, y
            )

    assert eligible_pairs == set(combinations(range(nsites), 2)), label
    seen = set()
    cycles = Counter()
    points = edges = 0
    for state, row in enumerate(moves):
        if state in seen:
            continue
        seen.add(state)
        if len(row) == 0:
            points += 1
        elif len(row) == 1:
            neighbor = state ^ (1 << row[0])
            assert moves[neighbor] == row, (label, state, neighbor)
            seen.add(neighbor)
            edges += 1
        else:
            first = row[0]
            current = state ^ (1 << first)
            second, = set(moves[current]) - {first}
            step = subtract(sites[second], sites[first])
            progression = line(sites[first], step)
            for tick, x in enumerate(progression * 2):
                site = index[x]
                if tick:
                    assert current not in seen, (label, tick, current)
                    seen.add(current)
                    previous = index[progression[(tick - 1) % len(progression)]]
                    assert set(moves[current]) == {previous, site}, (
                        label, tick, moves[current], previous, site
                    )
                    current ^= 1 << site
            assert current == state, (label, state, current)
            cycles[2 * len(progression)] += 1

    expected_cycles = Counter()
    subgroups = {frozenset(line(zero, d)) for d in sites[1:]}
    for subgroup in subgroups:
        m = len(subgroup)
        q = nsites // m
        generators = sum(gcd(j, m) == 1 for j in range(m))
        expected_cycles[2 * m] += q * (generators // 2) * 2 ** ((q - 1) // 2)
    assert cycles == expected_cycles, (label, cycles, expected_cycles)
    expected_edges = nsites * 2 ** ((nsites - 1) // 2)
    cycle_edges = sum(length * count for length, count in cycles.items())
    assert edges + cycle_edges == expected_edges, (label, edges)
    assert points + 2 * edges + cycle_edges == len(reads), (label, points)
    assert len(seen) == len(reads), label
    print(f"{label}: {points:,} isolated states, {edges:,} single edges, "
          f"cycles by length {dict(sorted(cycles.items()))}")


def check_21_site_witness():
    def multiply(x, y):
        i, j = x
        k, ell = y
        return ((i + 2 ** j * k) % 7, (j + ell) % 3)

    def sign(state, site):
        return 1 if state & (1 << index[site]) else -1

    sites = list(product(range(7), range(3)))
    index = {site: i for i, site in enumerate(sites)}
    translations = right_translations(sites, multiply)
    lit_rows = ({0, 4, 5, 6}, {0, 2, 3, 6}, {1, 3, 5})
    initial = sum(1 << index[(i, j)] for j, row in enumerate(lit_rows) for i in row)
    state = initial
    pair_reads = pair_readout(state, translations)
    trace = []
    states = set()
    for site in [(0, 0), (0, 2), (0, 1)] * 2:
        assert state not in states
        states.add(state)
        assert pair_readout(state, translations) == pair_reads
        trace.append(sum(
            sign(state, x) * sign(state, multiply(x, (1, 0)))
            * sign(state, multiply(x, (2, 0)))
            for x in sites
        ))
        state ^= 1 << index[site]

    assert state == initial
    assert trace == [1, -1, -7, -1, 1, 7], trace
    pairs = list(zip(trace, trace[1:] + trace[:1]))
    assert len(set(pairs)) == 6, pairs
    print(f"21-site witness: all 21 pair readings fixed, triple trace {trace}")


if __name__ == "__main__":
    for label, moduli in groups_to_check():
        check_abelian(label, moduli)
    check_21_site_witness()
