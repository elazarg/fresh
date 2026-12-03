from fractions import Fraction
from itertools import product
from random import Random


def run(n, arrows, weights, schedule):
    outgoing = [[] for _ in range(n)]
    for edge in arrows:
        outgoing[edge[0]].append(edge)
    rows = [tuple(Fraction(a == b) for b in range(n)) for a in range(n)]
    paths = [{(a,)} for a in range(n)]
    for a in schedule:
        rows[a] = tuple(sum(weights[edge] * rows[edge[1]][z] for edge in outgoing[a])
                        for z in range(n))
        paths[a] = {(a,) + path for _, b in outgoing[a] for path in paths[b]}
    return rows, paths


def binary_powers(value):
    value = Fraction(value)
    numerator, denominator = value.numerator, value.denominator
    assert denominator.bit_count() == 1
    shift = denominator.bit_length() - 1
    while numerator:
        bit = numerator & -numerator
        yield bit.bit_length() - 1 - shift
        numerator ^= bit


def encoded_graph(components, cross_arrows, negative):
    """Fixture cycles listed in their forward orientation."""
    owner = {v: comp for comp in components for v in comp}
    successor = {v: comp[(i + 1) % len(comp)]
                 for comp in components if len(comp) > 1 for i, v in enumerate(comp)}
    tags = {edge: 1 << i for i, edge in enumerate(cross_arrows)}
    period = 1 << len(tags)
    weights = {edge: Fraction(2) ** tag for edge, tag in tags.items()}
    weights.update({(a, b): Fraction(2) ** (-period if owner[a] in negative else period)
                    for a, b in successor.items()})
    return owner, successor, tags, period, weights


def reconstruct(rows, owner, successor, tags, period, negative):
    """Decode only from the numeric entries and the graph."""
    decoded = []
    for root, row in enumerate(rows):
        by_itinerary = {}
        for endpoint, value in enumerate(row):
            for exponent in binary_powers(value):
                quotient, tag = divmod(exponent, period)
                by_itinerary.setdefault((tag, owner[endpoint]), []).append((quotient, endpoint))
        walks = set()
        for (tag, finish), entries in by_itinerary.items():
            exits = {owner[a]: (a, b) for (a, b), bit in tags.items() if tag & bit}
            route = []
            vertex = root
            while owner[vertex] in exits:
                a, b = exits.pop(owner[vertex])
                route.append((vertex, a, b))
                vertex = b
            assert not exits and owner[vertex] == finish
            cyclic = [part for part in route if part[0] in successor]
            if vertex in successor:
                cyclic.append((vertex, None, None))
            assert len(cyclic) <= 2
            for read, (quotient, endpoint) in enumerate(sorted(entries, reverse=True)):
                lengths = {}
                if len(cyclic) == 1:
                    start = cyclic[0][0]
                    lengths[start] = -quotient if owner[start] in negative else quotient
                elif len(cyclic) == 2:
                    start, exit_vertex, _ = cyclic[0]
                    loop = owner[start]
                    offset = (loop.index(exit_vertex) - loop.index(start)) % len(loop)
                    lengths[start] = offset + read * len(loop)
                    lengths[vertex] = quotient + lengths[start]

                walk = [root]
                for enter, exit_vertex, following in route + [(vertex, endpoint, None)]:
                    assert walk[-1] == enter
                    length = lengths.get(enter, 0)
                    assert length >= 0
                    for _ in range(length):
                        walk.append(successor[walk[-1]])
                    assert walk[-1] == exit_vertex
                    if following is not None:
                        walk.append(following)
                walks.add(tuple(walk))
        decoded.append(walks)
    return decoded


def decoding_examples():
    components = ((0, 1, 2), (3, 4, 5), (6,), (7,))
    fixtures = [
        # One cyclic component per itinerary, all integer weights.
        (((7, 0), (7, 3), (2, 6), (5, 6), (7, 6)), ()),
        # Two cycles with multiple exits and acyclic routes into the sink cycle.
        (((7, 2), (0, 6), (6, 3), (6, 4), (1, 4)), ((0, 1, 2),)),
    ]
    rng = Random(1823)
    checked = 0
    for cross_arrows, negative in fixtures:
        owner, successor, tags, period, weights = encoded_graph(components, cross_arrows, negative)
        short = [word for n in range(5) for word in product(range(8), repeat=n)]
        long = [tuple(rng.randrange(8) for _ in range(rng.randrange(12, 70))) for _ in range(120)]
        long.append((5, 4, 3, 6, 2, 1, 0) * 8 + (7,))
        for word in short + long:
            matrix, walks = run(8, weights, weights, word)
            assert reconstruct(matrix, owner, successor, tags, period, negative) == walks, word
            checked += 1
    return checked


def bridge_sweeps(counts):
    plan = []
    finished = 0
    for k in counts:
        plan.extend((5, 4, 3) * (k - finished))
        plan.extend((2, 1, 0))
        finished = k
    return plan


def commensurable_example():
    arrows = ((0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3))
    delta, d = 8, 1
    left = bridge_sweeps([0] + [d] * (delta - 1) + [2 * d, 2 * d])
    right = bridge_sweeps([d] * (delta + 1) + [2 * d])
    weights = {edge: Fraction(2) ** (1 << i) for i, edge in enumerate(arrows)}
    left_matrix, left_paths = run(6, arrows, weights, left)
    right_matrix, right_paths = run(6, arrows, weights, right)
    assert len(left) == len(right) == 36
    assert left_matrix == right_matrix and left_paths != right_paths

    units = {edge: Fraction(1, 4) if edge[0] < 3 else Fraction(4) for edge in arrows}
    units[0, 3] = 2
    assert run(6, arrows, units, left)[0] != run(6, arrows, units, right)[0]
    additional_cases = [
        (Fraction(2), Fraction(1), [0, 1], [1, 1]),
        (Fraction(1), Fraction(3, 2), [0, 0, 0, 2, 2, 2], [1, 1, 1, 1, 1, 2]),
        (Fraction(2), Fraction(3), [0, 0, 1, 3, 3], [1, 1, 1, 1, 3]),
    ]
    for upstream, downstream, first, second in additional_cases:
        unit_weights = dict.fromkeys(arrows, Fraction(1))
        unit_weights[0, 1] = upstream
        unit_weights[3, 4] = downstream
        a, b = run(6, arrows, unit_weights, bridge_sweeps(first))
        c, d = run(6, arrows, unit_weights, bridge_sweeps(second))
        assert a == c and b != d
    return len(left)


def carry_example():
    components = ((0, 1, 2), (3, 4, 5), (6,))
    _, _, _, _, weights = encoded_graph(components, ((0, 3), (3, 6)), ((0, 1, 2),))
    _, paths = run(7, weights, weights, (5, 4, 3) * 2 + (2, 1, 0) * 2)
    short = (0, 3, 6)
    long = (0, 1, 2, 0, 3, 4, 5, 3, 6)
    assert {short, long} <= paths[0]
    totals = []
    for walk in (short, long):
        total = Fraction(1)
        for edge in zip(walk, walk[1:]):
            total *= weights[edge]
        totals.append(total)
    assert totals[0] == totals[1]


if __name__ == "__main__":
    tests = decoding_examples()
    collision_length = commensurable_example()
    carry_example()
    print(f"Decoded every exact matrix on {tests} schedules; verified the downstream-tail carry.")
    print(f"Verified distinct walk records with equal large-integer matrices at length {collision_length}.")
