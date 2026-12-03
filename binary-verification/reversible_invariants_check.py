"""Check the optimum CNF width and size for every four-bit orbit pair."""

from itertools import product


def subspaces(states):
    spaces = {frozenset([0])}
    for generator in states:
        spaces |= {
            space | frozenset(value ^ generator for value in space)
            for space in spaces
        }
    return spaces


def parity(value):
    return value.bit_count() % 2


def optimum_cnf(states, initial_orbit, forbidden_orbit):
    """Enumerate useful clauses and solve the resulting set cover exactly."""
    clauses = {}
    for support, assignment in product(states, repeat=2):
        if assignment & support != assignment:
            continue
        if any(value & support == assignment for value in initial_orbit):
            continue
        rejected = sum(
            1 << index
            for index, value in enumerate(forbidden_orbit)
            if value & support == assignment
        )
        if rejected:
            width = support.bit_count()
            clauses[rejected] = min(clauses.get(rejected, width), width)

    target = (1 << len(forbidden_orbit)) - 1
    for width in sorted(set(clauses.values())):
        coverage = 0
        for rejected, clause_width in clauses.items():
            if clause_width <= width:
                coverage |= rejected
        if coverage == target:
            minimum_width = width
            break

    best = {0: 0}
    for rejected in clauses:
        for coverage, count in list(best.items()):
            combined = coverage | rejected
            best[combined] = min(best.get(combined, count + 1), count + 1)
    return minimum_width, best[target]


def main():
    states = range(16)
    spaces = subspaces(states)
    pairs = 0
    for space in spaces:
        dual = [check for check in states if all(not parity(check & v) for v in space)]
        for forbidden in set(states) - space:
            distance = min(check.bit_count() for check in dual if parity(check & forbidden))
            forbidden_orbit = sorted(value ^ forbidden for value in space)
            assert optimum_cnf(states, space, forbidden_orbit) == (
                distance,
                1 << (distance - 1),
            )
            pairs += 1
    print(f"Checked {len(spaces)} subspaces and {pairs} forbidden-state pairs.")


if __name__ == "__main__":
    main()
