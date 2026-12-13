"""DT72. Enumerate observable and hidden structures, witnesses and joins."""
from itertools import permutations, product, combinations


def structures(kind, n):
    if kind == "order":
        yield from permutations(range(n))
    else:
        for labels in product(range(n), repeat=n):
            if all(label <= max(labels[:i], default=-1)+1 for i, label in enumerate(labels)):
                yield labels


def table(kind, n):
    edges = list(combinations(range(n), 2))

    def encode(labels):
        return sum(1 << k for k, (i, j) in enumerate(edges)
                   if (labels[i] < labels[j] if kind == "order" else labels[i] == labels[j]))

    words = {encode(label) for label in structures(kind, n)}
    assert len(words) == (24 if kind == "order" else 15)
    sets = [frozenset(i for i in range(n) if mask >> i & 1) for mask in range(1 << n)]
    induced = {s: sum(1 << k for k, (i, j) in enumerate(edges) if i in s and j in s)
               for s in sets}
    full = (1 << len(edges))-1
    vertices = sets[-1]

    def join(s, inside, outside):
        cross = 0
        if kind == "order":
            cross = sum(1 << k for k, (i, j) in enumerate(edges) if i in s and j not in s)
        result = (inside & induced[s]) | (outside & induced[vertices-s]) | cross
        assert result in words
        return result

    joins = 0
    for a, b in product(sets, repeat=2):
        both = {(w & induced[a], w & induced[b]) for w in words}
        for x, y in product({w & induced[a] for w in words}, {w & induced[b] for w in words}):
            assert ((x, y) in both) == (not ((x ^ y) & induced[a & b]))
            joins += 1
    changes = hidden = 0
    # Test every pair of witnesses at once for all menus compatible
    # with the marked observations, by taking their maximal such menu.
    for H in sets:
        for S in sets:
            safe = induced[vertices-(S-H)]
            outside = next(iter(words))
            for base in words:
                z = join(H, base, outside)
                for witness in words:
                    candidate = join(H | S, witness, outside)
                    assert not ((candidate ^ witness) & induced[S])
                    missing = (base ^ witness) & induced[H]
                    menu = full ^ missing
                    assert not ((candidate ^ z) & safe & menu)
                    changes += 1
                    hidden += bool(missing)
    return joins, changes, hidden


def hereditary():
    n = 4
    full = (1 << n)-1
    families = 0
    for code in range(1, 1 << (1 << n), 2):
        legal = [x for x in range(1 << n) if code >> x & 1]
        if any(not (code >> (x ^ (1 << j)) & 1)
               for x in legal for j in range(n) if x >> j & 1):
            continue
        families += 1
        for h, actual, witness in product(range(1 << n), legal, legal):
            if (actual ^ witness) & h:
                continue
            base = actual & h
            for s in range(1 << n):
                alt = witness & (s | h)
                assert base in legal and alt in legal and not ((alt ^ base) & (full ^ s))
    return families


if __name__ == "__main__":
    for kind in ("order", "partition"):
        print("DT72:", kind, "amalgamations, joins, hidden disagreements", table(kind, 4))
    print("DT72:", hereditary(), "nonempty hereditary families on four positions")
