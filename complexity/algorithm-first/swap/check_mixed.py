"""Mixed swap-rule certificates. No third-party dependencies."""

from functools import cache
from itertools import combinations, permutations, product
from math import inf
from random import Random

from amplification import productions, source_degrees
from check import gate


def all_rules(n):
    pairs = tuple(permutations(range(n), 2))
    return [frozenset(pair for i, pair in enumerate(pairs) if mask >> i & 1)
            for mask in range(1 << len(pairs))]


def height(rules, n):
    # Each orientation has a full signature; swapping the direction of
    # a child order identifies (forward, backward) and (backward, forward).
    sig = {(a, b): tuple((a, b) in rule for rule in rules) for a, b in permutations(range(n), 2)}

    @cache
    def visit(block, parent):
        if len(block) == 1:
            return 0
        best = inf
        for size in range(1, len(block)):
            for left in combinations(block, size):
                if block[0] not in left:
                    continue
                right = tuple(v for v in block if v not in left)
                pairs = {(sig[a,b], sig[b,a]) for a in left for b in right}
                if len(pairs) == 1:
                    key = tuple(sorted(pairs.pop()))
                    best = min(best, (key != parent) + max(visit(left, key), visit(right, key)))
        return best

    return visit(tuple(range(n)), None)


def check_growth():
    for n in (3, 4):
        library = all_rules(n)
        indiv_tree = [r for r in library if height((r,), n) != inf]
        if n == 3:
            families = list(combinations(library, 2))
        else:
            rng = Random(69173)
            families = [tuple(rng.sample(indiv_tree, rng.randrange(2, 5))) for _ in range(1000)]
            # Also exercise the multiway flattening case: order comparisons,
            # nested symmetric rules and their transposes on the same tree.
            for _ in range(1000):
                family = [set() for _ in range(3)]
                def build(block):
                    if len(block) < 2:
                        return
                    size = rng.randrange(1, len(block))
                    left, right = block[:size], block[size:]
                    for rule in family:
                        forward, backward = rng.randrange(2), rng.randrange(2)
                        for a, b in product(left, right):
                            if forward:
                                rule.add((a, b))
                            if backward:
                                rule.add((b, a))
                    build(left)
                    build(right)
                build(rng.sample(list(range(n)), n))
                families.append(tuple(map(frozenset, family)))
        prod = {r: productions(r, n) for r in library}
        both_individually_safe = set(indiv_tree)
        new_universal = 0
        for family in families:
            options = {q: set().union(*(prod[r][q] for r in family)) for q in prod[family[0]]}
            degree = max(source_degrees(options).values())
            assert degree == height(family, n) - 1
            new_universal += degree == inf and set(family) <= both_individually_safe
        if n == 3:
            assert new_universal == 360
        print(f"{n} letters: common-tree exponent agrees with production graph on {len(families)} families")


def run_pair_gates(initial, word):
    wires = list(initial)
    for token in word.split():
        a, b, i, j = map(int, token)
        if (wires[i], wires[j]) in ((a,b), (b,a)):
            wires[i], wires[j] = wires[j], wires[i]
    return tuple(wires)


def check_circuits():
    for target, scratch, word in (
        (1, 0, "0103 1213 1223 0112 1223 1213 0112 0103"),
        (0, 1, "0103 1213 1223 0212 1223 1213 0103"),
    ):
        for x, y, z in product(range(6), repeat=3):
            exchange = x == target and {y,z} == {0,2}
            expected = (x, z, y, scratch) if exchange else (x, y, z, scratch)
            assert run_pair_gates((x, y, z, scratch), word) == expected
    for y, z in product(range(6), repeat=2):
        expected = (z, y, 0) if {y,z} == {1,2} else (y, z, 0)
        assert run_pair_gates((y, z, 0), "0202 0212 0101 0212 0202 0101") == expected
    orders = [tuple(range(4)), (1, 3, 0, 2)]
    rules = [set(combinations(order, 2)) for order in orders]
    for x in (0, 1):
        wires = [x, 0, 1, 2, 3]
        for r, i, j in ((1,0,4), (0,0,2), (0,3,4), (1,1,4)):
            wires[i], wires[j] = gate(rules[r], wires[i], wires[j])
        assert wires[2] == wires[4] == x
        wires = run_pair_gates((x,0,1,2), "0203 0101 0123")
        assert wires[1] == wires[2] == x
    print("Two Boolean copy gadgets and all clean identities pass, including distinct inactive letters")


if __name__ == '__main__':
    check_circuits()
    check_growth()
