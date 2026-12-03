"""Check the guarded-calendar criteria against serial search on small DAGs."""

from itertools import combinations, product


UNREACHABLE, ZERO, ONE, BOTH = 0, 1, 2, 3
TRANSPORT = ((0, 1, 2, 3), (0, 2, 1, 3))


def date_sets(vertex_count, arrows, live):
    # Each arrow is (tail, head, label, guarded); vertices are topologically sorted.
    dates = [UNREACHABLE] * vertex_count
    dates[0] = ZERO
    for index, (tail, head, label, _) in enumerate(arrows):
        if live & (1 << index):
            dates[head] |= TRANSPORT[label][dates[tail]]
    return tuple(dates)


def legal_deletions(arrows, live, dates):
    return [
        index
        for index, (_, head, _, guarded) in enumerate(arrows)
        if guarded and live & (1 << index) and dates[head] in (UNREACHABLE, BOTH)
    ]


def serial_terminals(vertex_count, arrows, full):
    pending = [full]
    seen = {full}
    terminals = set()
    while pending:
        live = pending.pop()
        dates = date_sets(vertex_count, arrows, live)
        deletions = legal_deletions(arrows, live, dates)
        if not deletions:
            terminals.add(live)
        for index in deletions:
            successor = live ^ (1 << index)
            if successor not in seen:
                seen.add(successor)
                pending.append(successor)
    return terminals


def incoming_lists(vertex_count, arrows):
    incoming = [[] for _ in range(vertex_count)]
    for index, (_, head, _, _) in enumerate(arrows):
        incoming[head].append(index)
    return incoming


def witness_schedule(arrows, incoming, initial, target):
    final = date_sets(len(incoming), arrows, target)
    if legal_deletions(arrows, target, final):
        return None

    schedule = []
    for head in reversed(range(len(incoming))):
        deletions = [index for index in incoming[head] if not target & (1 << index)]
        if any(not arrows[index][3] for index in deletions):
            return None

        if final[head] == BOTH or initial[head] == UNREACHABLE:
            schedule.extend(deletions)
            continue

        if final[head] in (ZERO, ONE):
            if not deletions:
                continue
            if initial[head] != BOTH:
                return None
            supporting_bit = BOTH ^ final[head]
        else:
            supporting_bit = BOTH

        supports = []
        for index in incoming[head]:
            tail, _, label, _ = arrows[index]
            if TRANSPORT[label][initial[tail]] & supporting_bit == supporting_bit:
                supports.append(index)
        if not supports:
            return None
        if not any(target & (1 << index) for index in supports):
            last = supports[0]
            deletions.remove(last)
            deletions.append(last)
        schedule.extend(deletions)
    return schedule


def canonical_target(arrows, final):
    target = 0
    for index, (tail, head, label, guarded) in enumerate(arrows):
        contribution = TRANSPORT[label][final[tail]]
        if not guarded or (final[head] in (ZERO, ONE) and contribution & ~final[head] == 0):
            target |= 1 << index
    return target


def verify(vertex_count, arrows):
    # Sort by head so that root dates propagate in a single pass.
    arrows = sorted(arrows, key=lambda arrow: arrow[1])
    full = (1 << len(arrows)) - 1
    initial = date_sets(vertex_count, arrows, full)
    incoming = incoming_lists(vertex_count, arrows)
    terminals = serial_terminals(vertex_count, arrows, full)
    for target in range(full + 1):
        schedule = witness_schedule(arrows, incoming, initial, target)
        assert (schedule is not None) == (target in terminals), (arrows, target)
        if schedule is not None:
            live = full
            for index in schedule:
                dates = date_sets(vertex_count, arrows, live)
                assert index in legal_deletions(arrows, live, dates)
                live ^= 1 << index
            assert live == target

    possible_dates = {date_sets(vertex_count, arrows, target) for target in terminals}
    mandatory = {head for head in range(vertex_count) if initial[head] and not any(
        initial[arrows[index][0]] == BOTH for index in incoming[head]
    )}
    for tail, head, _, guarded in arrows:
        if not guarded and tail in mandatory:
            mandatory.add(head)
    reachable_sets = [{head for head, dates in enumerate(final) if dates} for final in possible_dates]
    assert all(mandatory <= reachable for reachable in reachable_sets)
    assert mandatory in reachable_sets

    if all(guarded for _, _, _, guarded in arrows):
        initially_reachable = {head for head, dates in enumerate(initial) if dates}
        for choices in product((False, True), repeat=vertex_count):
            requested = {head for head, chosen in enumerate(choices) if chosen}
            in_induced_graph = {0} if 0 in requested else set()
            for tail, head, _, _ in arrows:
                if tail in in_induced_graph and head in requested:
                    in_induced_graph.add(head)
            passes = mandatory <= requested <= initially_reachable and in_induced_graph == requested
            assert passes == (requested in reachable_sets), (arrows, requested)

    for suffix in product(range(4), repeat=vertex_count - 1):
        final = (ZERO, *suffix)
        target = canonical_target(arrows, final)
        passes = date_sets(vertex_count, arrows, target) == final and all(
            dates or not initial[head] or any(
                initial[arrows[index][0]] == BOTH for index in incoming[head]
            )
            for head, dates in enumerate(final)
        )
        assert passes == (final in possible_dates), (arrows, final)


def main():
    vertex_count = 4
    pairs = list(combinations(range(vertex_count), 2))
    options = (None, (0, False), (0, True), (1, False), (1, True))
    for states in product(options, repeat=len(pairs)):
        arrows = [(*pair, *state) for pair, state in zip(pairs, states) if state is not None]
        verify(vertex_count, arrows)
    print(f"Verified all {len(options) ** len(pairs):,} signed guarded DAGs on four ordered vertices.")


if __name__ == "__main__":
    main()
