"""Enumerate binary column and point codes, and evolve the order-15 walks exactly."""

from collections import Counter
from fractions import Fraction
from itertools import combinations


def projective(m):
    return {tuple(sorted((a, b, a ^ b)))
            for a, b in combinations(range(1, 2**m), 2)}


def check_design(blocks, v):
    pairs = Counter(pair for block in blocks for pair in combinations(sorted(block), 2))
    assert len(pairs) == v * (v - 1) // 2 and set(pairs.values()) == {1}


def double(base):
    lifted = {(1, 2 * a, 2 * a + 1) for block in base for a in block}
    for a, b, c in base:
        for i in range(2):
            for j in range(2):
                lifted.add((2 * a + i, 2 * b + j, 2 * c + (i ^ j)))
    return lifted


def trade(blocks, base_block):
    a, b, c = base_block
    old = [(2 * a + i, 2 * b + j, 2 * c + (i ^ j))
           for i in range(2) for j in range(2)]
    new = [(x, y, z ^ 1) for x, y, z in old]
    assert set(old) <= blocks and not set(new) & blocks
    common = sorted(blocks - set(old))
    return common + old, common + new


def mask(block):
    return sum(1 << (x - 1) for x in block)


def point_code(ordered_blocks, v):
    rows = [sum(1 << i for i, block in enumerate(ordered_blocks) if x in block)
            for x in range(1, v + 1)]
    return span(rows)


def span(vectors):
    words = {0}
    for vector in vectors:
        if vector not in words:
            words |= {word ^ vector for word in words}
    return words


def exact_evolution(old, new, steps):
    """Exact probabilities on the larger component from 0, using integer numerators."""
    old_moves = list(map(mask, old))
    moves = list(map(mask, new))
    small = span(old_moves)
    large = sorted(span(moves))
    index = {x: i for i, x in enumerate(large)}
    assert set(large) >= small and len(large) == 2 * len(small)
    transitions = [[index[x ^ move] for move in moves] for x in large]
    b = len(moves)
    counts = [int(x == 0) for x in large]
    for t in range(1, steps + 1):
        counts = [b * counts[i] + sum(counts[j] for j in row)
                  for i, row in enumerate(transitions)]
        total = (2 * b) ** t
        old_component_mass = Fraction(sum(c for c, x in zip(counts, large) if x in small),
                                      total)
        assert old_component_mass == (1 + Fraction(b - 4, b)**t) / 2
    print(f"v=15: exact two-coset occupation through t={steps} on {len(large)} states")


def check_projective():
    for m in (4, 5, 6, 7):
        v = 2**m - 1
        blocks = projective(m)
        base = projective(m - 1)
        assert blocks == double(base)
        old, new = trade(blocks, (1, 2, 3))
        check_design(old, v)
        check_design(new, v)
        bad = [block for block in new if sum(x % 2 for x in block) % 2]
        assert len(bad) == 4
        if m == 4:
            original = point_code(old, v)
            changed = point_code(new, v)
            switch = sum(1 << i for i in range(len(old) - 4, len(old)))
            assert changed == original | {word ^ switch for word in original}
            assert len(changed) == 2 * len(original)
            original_weights = Counter(word.bit_count() for word in original)
            changed_weights = Counter(word.bit_count() for word in changed)
            assert min(original_weights.keys() - {0}) == 7 and original_weights[7] == v
            assert min(changed_weights.keys() - {0}) == 4 and changed_weights[4] == 1
            exact_evolution(old, new, 12)
            print("v=15: exhaustive point-code gaps 7/35 and 4/35")
        print(f"v={v}: four-triple switch preserves every pair and breaks exactly four checks")


def check_nonprojective_order():
    # The nine points of the affine plane over F_3 have a Steiner triple system.
    points = list(range(1, 10))
    base = set()
    for a, b in combinations(points, 2):
        ax, ay = divmod(a - 1, 3)
        bx, by = divmod(b - 1, 3)
        c = 1 + 3 * ((-ax - bx) % 3) + ((-ay - by) % 3)
        base.add(tuple(sorted((a, b, c))))
    check_design(base, 9)
    old, changed = trade(double(base), min(base))
    check_design(old, 19)
    check_design(changed, 19)
    weights = {word.bit_count() for word in point_code(changed, 19)}
    assert min(weights - {0}) == 4
    print("v=19: exhaustive minimum weight 4 on a switched lift of the affine plane")


def binary_rank(vectors):
    pivots = {}
    for row in vectors:
        while row:
            pivot = row.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = row
                break
            row ^= pivots[pivot]
    return len(pivots)


def check_multiple_trades():
    v = 31
    original = projective(5)
    changed = original.copy()
    used = set()
    # One trade in direction 1, two in the independent direction 2.
    for h, a, b in [(1, 2, 4), (2, 8, 16), (2, 9, 20)]:
        c = a ^ b
        points = {a, a ^ h, b, b ^ h, c, c ^ h}
        assert len(points) == 6 and used.isdisjoint(points)
        used.update(points)
        for i in range(2):
            for j in range(2):
                x, y = a ^ (i * h), b ^ (j * h)
                z = x ^ y
                changed.remove(tuple(sorted((x, y, z))))
                changed.add(tuple(sorted((x, y, z ^ h))))
    check_design(changed, v)
    unchanged = original & changed
    assert len(original - unchanged) == 12
    assert binary_rank(map(mask, unchanged)) == binary_rank(map(mask, original)) == 26
    assert binary_rank(map(mask, changed)) == 28
    blocks = len(changed)
    step = Counter(x ^ y ^ z for x, y, z in changed)
    step[0] += blocks  # Lazy steps, with common denominator 2*blocks.
    assert step == {0: 2 * blocks - 12, 1: 4, 2: 8}
    counts = [1, 0, 0, 0]
    for time in range(1, 21):
        counts = [sum(counts[x ^ g] * mass for g, mass in step.items()) for x in range(4)]
        for x, paths in enumerate(counts):
            expected = 0
            for char in range(4):
                trades = bool(char & 1) + 2 * bool(char & 2)
                sign = (-1) ** ((char & x).bit_count())
                expected += sign * Fraction(blocks - 4 * trades, blocks)**time
            assert Fraction(paths, (2 * blocks)**time) == expected / 4
    print("v=31: three disjoint trades produce four cosets with two rates; exact laws through t=20")


if __name__ == "__main__":
    check_projective()
    check_nonprojective_order()
    check_multiple_trades()
