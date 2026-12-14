"""Check FC44–48 against actual row comparisons and labeled tables."""
from collections import Counter
from itertools import permutations, combinations


def legal(n):
    for gaps in permutations(range(n)):
        if all(g not in (i, (i+1) % n) for i, g in enumerate(gaps)):
            yield tuple(x for pair in enumerate(gaps) for x in pair)


def rows(word):
    n = len(word)//2
    result = [None]*n
    row = 0
    for x, g in zip(word[::2], word[1::2], strict=True):
        result[x] = row
        row ^= 1 << g
    assert row == (1 << n)-1
    return result


def types(data, live):
    return {x: min(v & live, ~v & live)
            for x, v in enumerate(data) if live >> x & 1}


def cascade(word, dead):
    data = rows(word)
    live = (1 << len(data))-1 ^ dead
    history = []
    while live:
        t = types(data, live)
        sizes = Counter(t.values())
        lost = tuple(x for x in t if sizes[t[x]] > 1)
        if not lost:
            break
        history.append(lost)
        live ^= sum(1 << x for x in lost)
    return history


def count(word, dead):
    # Rank from live runs, evaluated without using row comparisons.
    kept = [i % 2 for i, x in enumerate(word) if not dead >> x & 1]
    return sum(v > kept[i-1] for i, v in enumerate(kept))


def trace(word):
    return tuple(sum(1 << x for x in sorted([word[i-1], word[(i+1) % len(word)]]))
                 for _, i in sorted((word[j], j) for j in range(1, len(word), 2)))


def audit(word):
    n = len(word)//2
    data = rows(word)
    all_names = (1 << n)-1
    arrows = trace(word)
    for dead in range(all_names+1):
        live = all_names ^ dead
        rank = len(set(types(data, live).values()))
        assert rank == count(word, dead)
        if dead.bit_count() == 2:
            i, j = [x for x in range(n) if dead >> x & 1]
            assert 2-(n-2-rank) == (arrows[i] >> j & 1) + (arrows[j] >> i & 1)
    for k in range(n):
        t = types(data, all_names ^ (1 << k))
        for cap in range(1, n):
            def hit(excluded):
                remaining = [v for x, v in t.items() if x not in excluded]
                return int(len(remaining) == len(set(remaining)))

            # Locate one hit, then remove it and find the second.
            def locate(available):
                for i in range(0, len(available), cap):
                    pool = available[i:i+cap]
                    if hit(pool):
                        while len(pool) > 1:
                            h = len(pool)//2
                            pool = pool[:h] if hit(pool[:h]) else pool[h:]
                        return pool[0]
                raise AssertionError("no hit")

            a = locate(list(t))
            b = locate([x for x in t if x != a])
            assert arrows[k] == (1 << a) | (1 << b)


def census(n):
    # Evaluate each fixed cyclic order once. Relabel its count table by
    # precomputed subset permutations to cover every labeled cyclic order.
    tests = [i for i in range(1 << n) if 2 <= i.bit_count() <= n-2]
    indexed = {s: i for i, s in enumerate(tests)}
    actions = []
    for p in permutations(range(1, n)):
        if p[0] > p[-1]:
            continue
        order = (0,) + p
        actions.append(bytes(indexed[sum(1 << j for j, x in enumerate(order) if s >> x & 1)]
                             for s in tests))
    buckets = Counter()
    fixed = 0
    for word in legal(n):
        audit(word)
        table = bytes(count(word, dead) for dead in tests)
        mapping = table.ljust(256, b'\0')
        dual = word[1:] + word[:1]
        assert table == bytes(count(dual, d) for d in tests)
        fixed += (trace(word) == trace(dual))*len(actions)
        buckets.update(a.translate(mapping) for a in actions)
    assert max(buckets.values()) <= 2
    assert sum(v == 1 for v in buckets.values()) == fixed
    return sum(buckets.values()), len(buckets), fixed


def long_bridge(r):
    left = (0, 2, 1, 3, 2, 1, 3, 0)
    right = tuple(x+4 for x in left)
    middle = tuple(range(8, 8+r))
    tail = middle + right + middle[::-1]
    a, b = left + tail, left[::-1] + tail
    assert trace(a) != trace(b) and trace(a[1:] + a[:1]) != trace(b)
    assert all(len(set(w[::2])) == len(set(w[1::2])) == 8+r for w in (a, b))
    first, second = rows(a), rows(b)
    changes = [live for live in range(1 << (8+r))
               if len(set(types(first, live).values())) != len(set(types(second, live).values()))]
    assert max(live.bit_count() for live in changes) == 4
    assert changes == [0x66, 0x6a, 0xa6, 0xaa]
    assert all((live & ~0xee) == 0 for live in changes)
    # Check the two-test certificate with one terminal restored.
    choice = next(t for t in changes if t.bit_count() == 4)
    assert choice | 1 not in changes


def multiplicities(word):
    n = len(word)//2
    arcs = trace(word)
    return {(i, j): (arcs[i] >> j & 1) + (arcs[j] >> i & 1)
            for i, j in combinations(range(n), 2)}


def boundary_cases():
    # All positions for the four outside symbols and both possible directions
    # of the second string in FC48, first x occurrence fixed to role zero.
    def rank(word, omitted):
        bits = [b for x, b in word if x != omitted]
        return sum(b > bits[j-1] for j, b in enumerate(bits))

    for role in (0, 1):
        first = [(1, 1), (0, 0), (3, role)]
        second = [(2, 1), (0, 1), (4, role)]
        rest = [(1, 0), (2, 0), (3, 1-role), (4, 1-role)]
        for perm in permutations(rest):
            for i in range(5):
                for t in (second, second[::-1]):
                    w = first + list(perm[:i]) + t + list(perm[i:])
                    assert (max(rank(w, x) for x in range(1, 5)) > rank(w, 0)) == bool(role)
    # If boundary names coincide, cut both strings at any path position.
    for p in range(2, 40):
        for j in range(p):
            for a in (0, 1):
                for b in (0, 1):
                    pieces = [j+a, j+1-a, p-1-j+b, p-j-b]
                    assert sorted(pieces) == sorted([j, j+1, p-1-j, p-j])
            assert abs(sum(length % 2 for length in (p+2, p))-2*((p+1) % 2)) == 2



def repair():
    # Try every ordered pair of true graph and candidate on one
    # fixed order for n=6, with no proximity assumption for correctness.
    graphs = [multiplicities(w) for w in legal(6)]
    for true in graphs:
        for candidate in graphs:
            proposal = dict(candidate)
            suspect = set()
            for edge, weight in candidate.items():
                if weight and true[edge] != weight:
                    suspect.update(edge)
                    proposal[edge] = true[edge]
            for edge in combinations(sorted(suspect), 2):
                proposal[edge] = true[edge]
            assert proposal == true


if __name__ == "__main__":
    boundary_cases()
    repair()
    for n in range(3, 8):
        print(n, census(n))
    for r in range(8):
        long_bridge(r)
    gaps = (3, 4, 5, 0, 7, 2, 8, 6, 1)
    word = tuple(x for pair in enumerate(gaps) for x in pair)
    dual = word[1:] + word[:1]
    assert all(count(word, d) == count(dual, d) for d in range(512))
    assert cascade(word, 1) == [(3, 4), (1, 2), (5, 6), (7, 8)]
    assert cascade(dual, 1) == [(1, 3)]
    print("Equal counts, different cascades. Sharp deletion threshold for n = 8 through 15.")
