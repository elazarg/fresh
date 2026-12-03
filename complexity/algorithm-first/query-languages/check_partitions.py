"""Literal collision queries, restricted-growth partitions, and parity fingerprints."""
from collections import Counter
from itertools import combinations


def partitions(n):
    def extend(prefix, groups):
        if len(prefix) == n:
            yield tuple(prefix)
            return
        for new in range(groups + 1):
            yield from extend(prefix + [new], max(groups, new + 1))
    yield from extend([], 0)


def index_in_positive_pool(options, test_prefix):
    """One or more choices can be positive; find one by halving."""
    while len(options) > 1:
        cut = len(options) // 2
        left = options[:cut]
        options = left if test_prefix(left) else options[cut:]
    return options[0]


def recover(n, budget, ask):
    block_size = budget // 2
    global_reps = []
    answer = {}
    for start in range(0, n, block_size):
        local = {}
        for x in range(start, min(n, start + block_size)):
            reps = list(local)
            if reps and ask(reps + [x]):
                y = index_in_positive_pool(reps, lambda part: ask(part + [x]))
                local[y].append(x)
            else:
                local[x] = [x]
        unresolved = list(local)
        for offset in range(0, len(global_reps), block_size):
            old = global_reps[offset:offset + block_size]
            while unresolved and ask(old + unresolved):
                y = index_in_positive_pool(unresolved, lambda part: ask(old + part))
                rep = index_in_positive_pool(old, lambda part: ask(part + [y]))
                for x in local[y]:
                    answer[x] = rep
                unresolved.remove(y)
        for y in unresolved:
            global_reps.append(y)
            for x in local[y]:
                answer[x] = y
    return [answer[x] for x in range(n)]


def check():
    partitions_tested = reconstructions = signatures = 0
    for n in range(2, 8):
        for labels in partitions(n):
            partitions_tested += 1
            blocks = [sum(1 << i for i, a in enumerate(labels) if a == g)
                      for g in range(1 + max(labels))]
            by_item = [blocks[g] for g in labels]
            # Compute the literal oracle independently from same-class pairs.
            edges = [(1 << i) | (1 << j) for i, j in combinations(range(n), 2)
                     if labels[i] == labels[j]]
            oracle = [sum((s & edge) == edge for edge in edges) % 2 for s in range(1 << n)]
            frequencies = Counter()
            for s, base in enumerate(oracle):
                block_bits = tuple((s & block).bit_count() % 2 for block in blocks)
                frequencies[block_bits] += 1
                for i, group in enumerate(labels):
                    reported = oracle[s ^ (1 << i)] ^ ((s >> i) & 1)
                    assert reported == base ^ block_bits[group]
                    signatures += 1
            assert len(frequencies) == 2 ** len(blocks) and len(set(frequencies.values())) == 1
            for budget in range(2, n + 1):
                def ask(items):
                    assert len(set(items)) == len(items) <= budget
                    return len({labels[i] for i in items}) < len(items)
                result = recover(n, budget, ask)
                assert result == [(block & -block).bit_length() - 1 for block in by_item]
                reconstructions += 1
    print(f'{partitions_tested:,} partitions; {signatures:,} toggled parity answers and uniform class masks verified.')
    print(f'{reconstructions:,} adaptive reconstructions verified at every pool cap through n=7.')


if __name__ == '__main__':
    check()
