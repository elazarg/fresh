"""Check deterministic and stochastic coequalizer examples."""

from collections import Counter
from itertools import combinations, product
from math import gcd


IDENTITY = tuple(range(4))
ACTION_A = (IDENTITY, (0, 0, 2, 2), (0, 0, 3, 3))
ACTION_B = (IDENTITY, (0, 0, 2, 2), (1, 1, 3, 3))


def subsets(items):
    for size in range(len(items) + 1):
        yield from combinations(items, size)


def quotient(maps, size):
    labels = list(range(size))
    for update in maps:
        for x, y in enumerate(update):
            source, target = sorted((labels[x], labels[y]), reverse=True)
            labels = [target if value == source else value for value in labels]
    return labels


def reached(maps, start):
    visited = {start}
    pending = [start]
    while pending:
        x = pending.pop()
        for update in maps:
            y = update[x]
            if y not in visited:
                visited.add(y)
                pending.append(y)
    return visited


def absorption_partition(maps, size):
    """Return absorption labels when each state reaches one closed class."""
    reachable = [reached(maps, x) for x in range(size)]
    labels = []
    for successors in reachable:
        closed_classes = {
            min(reachable[y])
            for y in successors
            if all(reachable[z] == reachable[y] for z in reachable[y])
        }
        assert len(closed_classes) == 1
        labels.append(closed_classes.pop())
    return labels


def fixed_points(maps, size):
    return {x for x in range(size) if all(update[x] == x for update in maps)}


def compose(a, b):
    return tuple(a[x] for x in b)


def check_actions():
    for identity, f, g in (ACTION_A, ACTION_B):
        assert len({identity, f, g}) == 3
        for u, v in product((f, g), repeat=2):
            assert compose(u, v) == u
    assert fixed_points(ACTION_A, 4) == {0}
    assert fixed_points(ACTION_B, 4) == set()

    for dimensions in range(1, 3):
        states = tuple(product(range(4), repeat=dimensions))
        index = {state: i for i, state in enumerate(states)}
        lifted = []
        for action in (ACTION_A, ACTION_B):
            lifted.append({
                control: tuple(
                    index[tuple(action[op][x] for op, x in zip(control, state))]
                    for state in states
                )
                for control in product(range(3), repeat=dimensions)
            })
        for support in subsets(tuple(lifted[0])):
            quotients = []
            for maps in lifted:
                selected = [maps[control] for control in support]
                labels = quotient(selected, len(states))
                absorption = absorption_partition(selected, len(states))
                assert quotient((absorption,), len(states)) == labels
                quotients.append(labels)
            assert quotients[0] == quotients[1]


def check_feedback():
    # Both maps have positive weight at every state under this support.
    labels_a = absorption_partition(ACTION_A[1:], 4)
    labels_b = absorption_partition(ACTION_B[1:], 4)
    assert labels_a == labels_b == [0, 0, 2, 2]
    assert reached(ACTION_A[1:], 0) == {0}
    assert reached(ACTION_B[1:], 0) == {0, 1}

    # Feedback uses g at 1 and f elsewhere.
    policy = (1, 2, 1, 1)
    update_a = tuple(ACTION_A[control][x] for x, control in enumerate(policy))
    update_b = tuple(ACTION_B[control][x] for x, control in enumerate(policy))
    assert absorption_partition((update_a,), 4) == [0, 0, 2, 2]
    assert absorption_partition((update_b,), 4) == [0, 1, 2, 2]


def check_minimality():
    for n in range(1, 5):
        maps = tuple(product(range(n), repeat=n))
        identity = tuple(range(n))
        idempotents = [update for update in maps if update != identity and compose(update, update) == update]
        observed = {}
        for f, g in combinations(idempotents, 2):
            if compose(f, g) != f or compose(g, f) != g:
                continue
            labels = tuple(quotient((f, g), n))
            observed.setdefault(labels, set()).add(bool(fixed_points((f, g), n)))
        assert ({False, True} in observed.values()) == (n == 4)


def iterates(update):
    power = tuple(range(len(update)))
    for _ in update:
        power = compose(update, power)
        yield power


def periodic_counts(update):
    n = len(update)
    counts = Counter()
    for period, power in enumerate(iterates(update), start=1):
        fixed = len(fixed_points((power,), n))
        shorter = sum(length * count for length, count in counts.items() if period % length == 0)
        count, remainder = divmod(fixed - shorter, period)
        assert remainder == 0
        counts[period] = count
    return counts


def check_power_quotients():
    for n in range(1, 5):
        seen = {}
        for update in product(range(n), repeat=n):
            counts = periodic_counts(update)
            observed = tuple(len(set(quotient((power,), n))) for power in iterates(update))
            predicted = tuple(
                sum(count * gcd(k, length) for length, count in counts.items())
                for k in range(1, n + 1)
            )
            assert observed == predicted
            assert seen.setdefault(observed, counts) == counts


def check_group():
    group = tuple(range(4))
    # One action on three pairs. Kernel of pair i is the subgroup {0,i}.
    pairs = (
        tuple(2 * (x // 2) + ((x % 2) ^ (g not in (0, x // 2 + 1))) for x in range(6))
        for g in group
    )
    regular_and_fixed = [tuple(x ^ g if x < 4 else x for x in range(6)) for g in group]
    a = list(pairs)
    b = regular_and_fixed
    for action in (a, b):
        for g, h in product(group, repeat=2):
            assert compose(action[g], action[h]) == action[g ^ h]
    for subgroup in ((0,), (0, 1), (0, 2), (0, 3), group):
        maps_a = [a[g] for g in subgroup]
        maps_b = [b[g] for g in subgroup]
        assert len(set(quotient(maps_a, 6))) == len(set(quotient(maps_b, 6)))
    assert fixed_points(a, 6) == set()
    assert fixed_points(b, 6) == {4, 5}


if __name__ == "__main__":
    check_actions()
    check_feedback()
    check_minimality()
    check_power_quotients()
    check_group()
    print("Verified feedback and masked-copy quotients, power quotients, and subgroup orbit counts.")
