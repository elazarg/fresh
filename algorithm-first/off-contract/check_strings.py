"""Exhaust the ordinary (unoptimized) prefix-table matcher on small predicates."""
from itertools import product


def transitions(pattern, compare, supports, alphabet):
    """State q is the matched prefix length immediately after the preceding reset."""
    m = len(pattern)
    links = [0] * m
    for i in range(1, m):
        q = links[i - 1]
        while q and not compare[pattern[q]][pattern[i]]:
            q = links[q - 1]
        links[i] = q + int(compare[pattern[q]][pattern[i]])
    table = []
    for q, a in enumerate(pattern):
        row = []
        for x in alphabet:
            if x in supports[a]:
                hit = q + 1 == m
                row.append((links[-1] if hit else q + 1, hit))
            elif q:
                row.append(table[links[q - 1]][x])
            else:
                row.append((0, False))
        table.append(row)
    return table


def shortest_errors(pattern, table, supports, alphabet):
    """Shortest spurious/missed final windows, using independent direct-window flags."""
    if any(not supports[a] for a in pattern):
        return None, None
    # Every q<m has a shortest access word of length q.
    access = tuple(min(supports[a]) for a in pattern)
    layer = {(q, True): access[:q] for q in range(len(pattern))}
    result = {True: None, False: None}
    for i, a in enumerate(pattern):
        after = {}
        for (q, matches), prefix in layer.items():
            for x in alphabet:
                state, hit = table[q][x]
                good = matches and x in supports[a]
                word = prefix + (x,)
                if i == len(pattern) - 1:
                    if hit != good and (result[hit] is None or len(word) < len(result[hit])):
                        result[hit] = word
                else:
                    key = (state, good)
                    if key not in after or len(word) < len(after[key]):
                        after[key] = word
        layer = after
    return result[True], result[False]


def literal_windows(pattern, table, supports, alphabet):
    """Independent traversal of every text through length 2m-1."""
    errors = {True: None, False: None}
    observed = [set() for _ in pattern]
    m = len(pattern)
    stack = [(0, ())]
    while stack:
        q, word = stack.pop()
        if len(word) == 2 * m - 1:
            continue
        for x in alphabet:
            state, hit = table[q][x]
            extended = word + (x,)
            if len(extended) >= m:
                window = extended[-m:]
                good = all(y in supports[a] for a, y in zip(pattern, window))
                if hit != good:
                    size = len(extended)
                    errors[hit] = size if errors[hit] is None else min(size, errors[hit])
                if hit:
                    for position, y in enumerate(window):
                        observed[position].add(y)
            stack.append((state, extended))
    return (errors[True], errors[False]), observed


def envelope(compare, supports):
    live = [a for a, letters in enumerate(supports) if letters]
    result = [set() for _ in supports]
    for a in live:
        visited = {a}
        pending = [a]
        for b in pending:
            result[a].update(supports[b])
            for c in live:
                if compare[b][c] and c not in visited:
                    pending.append(c)
                    visited.add(c)
    return result


def check_grammar(compare, supports, alphabet, max_length):
    n = len(supports)
    predicted = envelope(compare, supports)
    seen = [set() for _ in range(n)]
    live = [a for a in range(n) if supports[a]]
    exact = all((compare[a][b] and supports[a] == supports[b]) or
                (not compare[a][b] and not (supports[a] & supports[b]))
                for a in live for b in live)
    shortest = None
    for m in range(1, max_length + 1):
        for p in product(range(n), repeat=m):
            table = transitions(p, compare, supports, alphabet)
            found, observed = literal_windows(p, table, supports, alphabet)
            witnesses = shortest_errors(p, table, supports, alphabet)
            assert found == tuple(None if w is None else len(w) for w in witnesses)
            for a, values in zip(p, observed):
                seen[a].update(values)
            for size in found:
                if size is not None:
                    shortest = size if shortest is None else min(shortest, size)
    assert seen == predicted
    assert shortest == (None if exact else 3)
    return exact


def relations(n):
    for mask in range(1 << (n * n)):
        yield [[bool(mask & (1 << (n * a + b))) for b in range(n)] for a in range(n)]


def supports_of(rel):
    return [{x for x, bit in enumerate(row) if bit} for row in rel]


def extremal(m, spurious):
    # Pattern 0,3,4,...,m,2. All inner letters are isolated.
    n = m + 1
    p = (0, *range(3, n), 2)
    relation = [[i == j for j in range(n)] for i in range(n)]
    edges = ((0, 2), (2, 1)) if spurious else ((0, 1), (1, 2))
    for i, j in edges:
        relation[i][j] = relation[j][i] = True
    supports = supports_of(relation)
    alphabet = range(n)
    found = shortest_errors(p, transitions(p, relation, supports, alphabet), supports, alphabet)
    return tuple(None if w is None else len(w) for w in found)


if __name__ == '__main__':
    exact = sum(check_grammar(c, supports_of(c), range(3), 3) for c in relations(3))
    print(f'All 512 shared three-letter predicates: {exact} globally exact; sharp envelopes and witness lengths verified.')
    exact = sum(check_grammar(c, supports_of(s), range(2), 3)
                for c in relations(2) for s in relations(2))
    print(f'All 256 independent two-by-two predicate pairs: {exact} globally exact.')
    for m in range(2, 15):
        assert extremal(m, False) == (None, 2 * m - 1)
        assert extremal(m, True)[0] == 2 * m - 1
    print('Both sharp fixed-pattern witness bounds checked at all lengths 2 through 14.')
