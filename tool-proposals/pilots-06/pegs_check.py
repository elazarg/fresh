from collections import Counter
from itertools import combinations, product


def distance(n, x, y):
    residue = (x - y) % n
    return min(residue, n - residue)


def shadow(n, layout):
    return Counter(distance(n, x, y) for x, y in combinations(layout, 2))


def verify_twelve_holes():
    n = 12
    start = frozenset({0, 1, 4, 6})
    middle = frozenset({0, 1, 3, 6})
    target = frozenset({0, 1, 3, 7})
    original = Counter(range(1, 7))
    assert shadow(n, start) == shadow(n, target) == original
    assert len(start ^ middle) == len(middle ^ target) == 2
    assert original - shadow(n, middle) == Counter({4: 1})
    assert shadow(n, middle) - original == Counter({3: 1})

    cycle = [
        start,
        frozenset({0, 4, 6, 7}),
        frozenset({0, 6, 7, 10}),
        frozenset({0, 1, 6, 10}),
    ]
    assert target not in cycle
    for index, layout in enumerate(cycle):
        neighbors = set()
        for x, z in product(layout, set(range(n)) - layout):
            moved = layout - {x} | {z}
            if shadow(n, moved) == original:
                neighbors.add(moved)
        assert neighbors == {cycle[index - 1], cycle[(index + 1) % len(cycle)]}
    print("12 holes: free component has four layouts; transition price is 1")


def minimum_first_charge(n, layout):
    best = len(layout) - 1
    for x in layout:
        remaining = layout - {x}
        removed = Counter(distance(n, x, y) for y in remaining)

        # Every destination with a cancellation has the form y ± (x - y').
        # All other vacant destinations have the full charge len(layout) - 1.
        destinations = {
            (y + sign * (x - old_neighbor)) % n
            for y, old_neighbor, sign in product(remaining, remaining, (1, -1))
        }
        for z in destinations - layout:
            inserted = Counter(distance(n, z, y) for y in remaining)
            best = min(best, sum((removed - inserted).values()))
    return best


def verify_family(m):
    n = 5 ** (2 * m)
    p, q = [
        {(5**i + sign * 5 ** (m + j)) % n for i, j in product(range(m), repeat=2)}
        for sign in (1, -1)
    ]
    assert len(p) == len(q) == m * m
    assert shadow(n, p) == shadow(n, q)
    anchor = min(p)
    for sign, image in product((1, -1), q):
        assert {(image + sign * (x - anchor)) % n for x in p} != q
    expected = m * m - 1 - m
    assert minimum_first_charge(n, p) == minimum_first_charge(n, q) == expected
    print(f"m={m}, {len(p)} pegs: minimum first-move charge is {expected}")


if __name__ == "__main__":
    verify_twelve_holes()
    for size in (4, 5):
        verify_family(size)
