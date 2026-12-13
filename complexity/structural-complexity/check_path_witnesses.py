"""DT100–102. Common policies checked against unrestricted enumeration."""
from itertools import combinations, combinations_with_replacement, product
from random import Random

from check_path_budgets import solve


def common(rows, paths, histories):
    def legal(v):
        return all(len(set(v[i] for i in path).union(h)) >= len(path)+len(h)-1
                   for path in paths for h in histories)
    return any(legal(v) for v in product(*rows))


def compatible(rows, paths, histories):
    """DT102 reduction for arbitrary distinct past uses."""
    missing = set().union(*histories)
    slots, base = {}, []
    for i, row in enumerate(rows):
        for b in row:
            slots[i, b] = len(slots)+1
        ids = tuple(slots[i, b] for b in row)
        base.append((ids, tuple(t for t, path in enumerate(paths) if i in path)))
        if len(ids) == 2:
            base.append((tuple(-x for x in ids), ()))
    for i, j in sorted({pair for path in paths for pair in combinations(path, 2)}):
        for b in set(rows[i]) & set(rows[j]):
            base.append(((-slots[i, b], -slots[j, b]), ()))

    for budgets in product((0, 1), repeat=len(paths)):
        avoid = {i for p, flag in zip(paths, budgets) if flag for i in p}
        if any(set(rows[i]) <= missing for i in avoid):
            continue
        pins = [((-x,), ()) for (i, b), x in slots.items() if i in avoid and b in missing]
        for path, flag in zip(paths, budgets):
            if flag:
                continue
            for i, j in combinations(path, 2):
                for x, y in product(rows[i], rows[j]):
                    if x != y and any(x in h and y in h for h in histories):
                        pins.append(((-slots[i, x], -slots[j, y]), ()))
        if solve(len(slots), base+pins, budgets) is not None:
            return True
    return False


def cycle(n):
    pairs = [(2*i, 2*i+1) for i in range(n)]
    histories = [(pairs[i][x], pairs[(i+1) % n][x ^ (i < n-1)])
                 for i in range(n) for x in range(2)]
    paths = [tuple(range(n))]
    assert not common(pairs, paths, histories)
    for j in range(len(histories)):
        assert common(pairs, paths, histories[:j]+histories[j+1:])


def chain(n):
    # Bank i denotes A_i. Each guessed wire pair is ordered false, true.
    wires = [(n+2*i, n+2*i+1) for i in range(n-1)]
    rows, paths = wires.copy(), []
    for i in range(n):
        start = len(rows)
        if i in (0, n-1):
            bank = wires[0][1] if i == 0 else wires[-1][0]
            rows.extend([(3*n+i,), (3*n+i,), (i, bank)])
        else:
            rows.extend([(wires[i-1][0], i), (i, wires[i][1])])
        paths.append(tuple(range(n-1))+tuple(range(start, len(rows))))
    missing = set(range(n))
    for s in [missing] + [missing-{i} for i in missing]:
        expected = s != missing
        assert common(rows, paths, [(x,) for x in s]) == expected
        if n <= 4:
            assert compatible(rows, paths, [(x,) for x in s]) == expected


def check_fixed():
    count = 0
    # Test every multiset. Reordering a fixed list preserves feasibility.
    menus = [(x,) for x in range(4)] + list(combinations(range(4), 2))
    for n in range(1, 6):
        for rows in combinations_with_replacement(menus, n):
            paths = [tuple(range(n))]
            # Both three- and four-history sets. Others follow by symmetry.
            for size in (3, 4):
                if not common(rows, paths, [(i,) for i in range(size)]):
                    assert any(not common(rows, paths, [(a,), (b,)])
                               for a, b in combinations(range(size), 2))
                count += 1
    print("DT100: two-history witnesses on", count, "fixed multiset/family pairs")


if __name__ == "__main__":
    check_fixed()
    for n in range(3, 10):
        cycle(n)
    print("DT100: all single removals in cycles with 6–18 histories")
    random = Random(102)
    paths = [(0, 1, 2), (0, 1, 3), (0, 4, 5)]
    for _ in range(150):
        rows = [tuple(random.sample(range(5), random.randint(1, 2))) for _ in range(6)]
        s = set(random.sample(range(5), random.randint(1, 5)))
        pasts = [[(i,) for i in s],
                 [random.sample(range(5), random.randint(1, 3)) for _ in range(3)]]
        for histories in pasts:
            assert compatible(rows, paths, histories) == common(rows, paths, histories)
    print("DT102: 300 path budget comparisons with singleton and mixed pasts")
    for n in range(2, 6):
        chain(n)
    print("DT102: minimal singleton families for 2–5 leaves")
