"""Exact census of two-state binary letter transducers and one-bit query languages."""

from collections import Counter, deque
from functools import cache
from itertools import product


def fixed_counts(table, length):
    counts = [1, 0]
    totals = [1]
    for _ in range(length):
        following = [0, 0]
        for q in (0, 1):
            for bit in (0, 1):
                r, y = next_step(table, q, bit)
                if y == bit:
                    following[r] += counts[q]
        counts = following
        totals.append(sum(counts))
    return tuple(totals)


def next_step(table, state, bit):
    return divmod(table[2 * state + bit], 2)


def laws(table):
    # The state in the second pass follows the output of the first pass.
    pending = [(0, 0)]
    seen = set(pending)
    idem = invol = True
    for q, r in pending:
        for x in (0, 1):
            s, y = next_step(table, q, x)
            t, z = next_step(table, r, y)
            idem &= z == y
            invol &= z == x
            if (s, t) not in seen:
                pending.append((s, t))
                seen.add((s, t))
    return idem, invol


def behavior_key(table):
    # Root state is fixed; an accessible, distinguishable second state has a unique name.
    if (table[0] < 2 and table[1] < 2) or all((table[x] ^ table[2+x]) % 2 == 0 for x in (0, 1)):
        return (table[0] % 2, table[1] % 2)
    return table


def signatures(tables, fixed):
    # Explore the joint transition graph. For a fixed-word test, -1 records a mismatch.
    initial = tuple(0 for _ in tables)
    seen = {initial}
    queue = deque([initial])
    queries = set()
    while queue:
        states = queue.popleft()
        for bit in (0, 1):
            mask = 0
            after = []
            for i, (q, table) in enumerate(zip(states, tables)):
                if q == -1:
                    after.append(-1)
                    continue
                nxt, y = next_step(table, q, bit)
                answer = (y == bit) if fixed else y
                mask |= int(answer) << i
                after.append(-1 if fixed and not answer else nxt)
            key = tuple(after)
            queries.add(mask)
            if key not in seen:
                seen.add(key)
                queue.append(key)
    return sorted(queries)


def decision(tables, fixed):
    masks = signatures(tables, fixed)
    profiles = {tuple((m >> i) & 1 for m in masks): i for i in range(len(tables))}
    # Keep one representative per identifiable class, then compute least worst-case depth.
    full = sum(1 << i for i in profiles.values())

    @cache
    def possible(group, depth):
        size = group.bit_count()
        if size <= 1:
            return True
        if size > 2**depth:
            return False
        splits = set()
        for m in masks:
            part = group & m
            if part and part != group:
                splits.add(min(part, group ^ part))
        for left in sorted(splits, key=lambda s: abs(2*s.bit_count()-size)):
            right = group ^ left
            if possible(left, depth-1) and possible(right, depth-1):
                return True
        return False

    depth = (len(profiles)-1).bit_length()
    while not possible(full, depth):
        depth += 1
    return len(profiles), depth


def word_value(table, value, length):
    q = out = 0
    for i in reversed(range(length)):
        q, bit = next_step(table, q, (value >> i) & 1)
        out = 2 * out + bit
    return out


def adjoint_pairs(tables):
    # Length three suffices to distinguish the root behaviors in this census.
    lefts = Counter()
    rights = Counter()
    for t in tables:
        outputs = [word_value(t, x, 3) for x in range(8)]
        lefts[tuple(v & y == v for v in outputs for y in range(8))] += 1
        rights[tuple(x & v == x for x in range(8) for v in outputs)] += 1
    return sum(n * rights[signature] for signature, n in lefts.items())


def main():
    raw = list(product(range(4), repeat=4))
    reps = list({behavior_key(t): t for t in raw}.values())
    assert len(reps) == 148
    # Distinct short-word output profiles provide a lower bound on the quotient size,
    # and directly verify that behavior_key never merged distinguishable behaviors.
    def short_profile(table):
        outputs = []
        for w in product(range(2), repeat=3):
            state = 0
            for b in w:
                state, y = next_step(table, state, b)
                outputs.append(y)
        return tuple(outputs)

    named = {behavior_key(t): short_profile(t) for t in raw}
    assert all(named[behavior_key(t)] == short_profile(t) for t in raw)
    assert len(set(named.values())) == len(reps)
    print("Labeled law counts and distinct behaviors", Counter(map(laws, raw)), Counter(map(laws, reps)))
    assert adjoint_pairs(reps) == 6
    print("Left-to-right adjoint pairs", 6)
    expected = [((33, 6), (27, 5)), ((12, 4), (5, 3))]
    for test, kind in enumerate(("idempotent", "involution")):
        family = [t for t in reps if laws(t)[test]]
        print(kind, "fixed-count profiles through length 5", Counter(fixed_counts(t, 5) for t in family))
        for fixed in (False, True):
            result = decision(family, fixed)
            assert result == expected[test][int(fixed)]
            print(kind, len(family), "fixed-word" if fixed else "last-bit", result)


if __name__ == "__main__":
    main()
