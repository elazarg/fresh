"""Exact depth recurrence for Hamming spread and independent checks on small rules."""

from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from math import comb, inf

from check import directed_cograph, gate


def productions(arcs, n):
    rules = {}
    for a, b in combinations(range(n), 2):
        parent = (a, b)
        choices = {(parent,)}
        for c in range(n):
            for reverse in (False, True):
                outputs = zip(*(gate(arcs, c, x) if reverse else gate(arcs, x, c) for x in parent))
                live = [tuple(sorted(pair)) for pair in outputs if pair[0] != pair[1]]
                choices.add(tuple(sorted(live)))
        rules[parent] = choices
    return rules


def evolve(rules, depth):
    sizes = dict.fromkeys(rules, 1)
    for _ in range(depth):
        sizes = {q: max(sum(sizes[ch] for ch in rule) for rule in options)
                 for q, options in rules.items()}
    return sizes


def source_degrees(rules):
    reachable = {}
    for source in rules:
        seen = {source}
        todo = [source]
        for q in todo:
            for children in rules[q]:
                for child in children:
                    if child not in seen:
                        seen.add(child)
                        todo.append(child)
        reachable[source] = seen
    block_of = {q: frozenset(c for c in seen if q in reachable[c])
                for q, seen in reachable.items()}

    @cache
    def degree(block):
        answer = 0
        for q in block:
            for children in rules[q]:
                inside = sum(c in block for c in children)
                if inside == 2:
                    return inf
                for c in children:
                    if c not in block:
                        answer = max(answer, degree(block_of[c]) + inside)
        return answer

    return {q: degree(block_of[q]) for q in rules}


def reduced_height(arcs, n):
    @cache
    def height(block, parent_kind):
        if len(block) == 1:
            return 0
        best = inf
        for length in range(1, len(block)):
            for left in combinations(block, length):
                if block[0] not in left:
                    continue
                right = tuple(i for i in block if i not in left)
                signatures = {((a, b) in arcs, (b, a) in arcs) for a in left for b in right}
                if len(signatures) == 1:
                    kind = sum(signatures.pop())  # neither, ordered, both
                    best = min(best, (kind != parent_kind)
                               + max(height(left, kind), height(right, kind)))
        return best

    return height(tuple(range(n)), None)


def matchings(wires):
    if not wires:
        yield ()
        return
    first, *rest = wires
    yield from matchings(rest)
    for j in rest:
        remaining = [w for w in rest if w != j]
        for tail in matchings(remaining):
            yield ((first, j),) + tail
            yield ((j, first),) + tail


def check_two_layers(arcs, n):
    # Four suffice: the second layer can bring two new constants into contact
    # with the at most two live outputs of the first layer.
    layers = list(matchings(range(4)))
    for (a, b), bound in evolve(productions(arcs, n), 2).items():
        attained = 1
        for c, d, e in product(range(n), repeat=3):
            for first in ((), ((0, 1),), ((1, 0),)):
                state = [(a, b), (c, c), (d, d), (e, e)]
                for i, j in first:
                    state[i], state[j] = zip(*(gate(arcs, x, y) for x, y in zip(state[i], state[j])))
                for second in layers:
                    trial = state.copy()
                    for i, j in second:
                        trial[i], trial[j] = zip(*(gate(arcs, x, y) for x, y in zip(trial[i], trial[j])))
                    attained = max(attained, sum(x != y for x, y in trial))
        assert attained == bound


def main():
    for n in range(2, 10):
        # Odd j is a new maximum, even j is isolated from all old letters.
        arcs = {(i, j) for j in range(1, n, 2) for i in range(j)}
        rules = productions(arcs, n)
        for t in range(13):
            expected = sum(comb(t, i) for i in range(min(t, n-2) + 1))
            assert evolve(rules, t)[0, n-1] == expected
    print("Alternating posets of sizes 2 through 9 attain the exact bound at depths 0 through 12")
    for n in (3, 4):
        pairs = tuple(permutations(range(n), 2))
        histogram = Counter()
        for mask in range(1 << len(pairs)):
            arcs = frozenset(p for i, p in enumerate(pairs) if mask >> i & 1)
            if n == 3 and mask in (0, 1, 3, 7, 14, 28, 29, 39, 63):
                check_two_layers(arcs, n)
            rules = productions(arcs, n)
            sizes = evolve(rules, 8)
            assert max(source_degrees(rules).values()) == reduced_height(arcs, n) - 1
            largest = max(sizes.values())
            cograph = directed_cograph(arcs, range(n))
            assert (largest < 256) == cograph
            if cograph:
                assert largest <= sum(comb(8, i) for i in range(n-1))
            histogram[largest] += 1
        print(f"{n}-letter depth-8 maxima and multiplicities: {sorted(histogram.items())}")


if __name__ == '__main__':
    main()
