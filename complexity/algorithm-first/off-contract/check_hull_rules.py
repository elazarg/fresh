"""Check hull-stack contracts for arbitrary predicates on ordered triples."""

from functools import cache
from itertools import combinations
from random import Random


def stack(word, bad):
    live = []
    for c in word:
        while len(live) > 1 and (live[-2], live[-1], c) in bad:
            live.pop()
        live.append(c)
    return tuple(live)


def global_boundary(word, bad):
    hidden = {b for a, b, c in combinations(word, 3) if (a, b, c) in bad}
    return tuple(t for t in word if t not in hidden)


def contracts(vertices, bad):
    positive_left = positive_right = negative = replacement = True
    for a, b, c, d in combinations(vertices, 4):
        first = (a, b, c) in bad
        last = (b, c, d) in bad
        if first and last:
            positive_left &= (a, b, d) in bad
            positive_right &= (a, c, d) in bad
        if not first and not last:
            negative &= (a, b, d) not in bad and (a, c, d) not in bad
    for a, b, c, t, u in combinations(vertices, 5):
        if (a, b, c) in bad and (b, t, u) in bad:
            replacement &= (a, t, u) in bad or (c, t, u) in bad
    confluence = positive_left and positive_right
    return (negative and positive_right and replacement, confluence,
            negative and confluence)


def observe(vertices, bad):
    @cache
    def all_terminals(word):
        starts = [i for i in range(1, len(word) - 1) if word[i-1:i+2] in bad]
        if not starts:
            return {word}
        return set().union(*(all_terminals(word[:i] + word[i+1:]) for i in starts))

    seen = [True, True, True]
    for size in range(3, len(vertices) + 1):
        for word in combinations(vertices, size):
            target = global_boundary(word, bad)
            outcomes = all_terminals(word)
            seen[0] &= stack(word, bad) == target
            seen[1] &= len(outcomes) == 1
            seen[2] &= outcomes == {target}
    return tuple(seen)


def main():
    for n in (4, 5):
        vertices = tuple(range(n))
        triples = tuple(combinations(vertices, 3))
        totals = [0, 0, 0]
        for mask in range(1 << len(triples)):
            bad = {t for i, t in enumerate(triples) if mask >> i & 1}
            observed = observe(vertices, bad)
            assert observed == contracts(vertices, bad)
            totals = [a + b for a, b in zip(totals, observed)]
        print(n, "vertices; predicates with stack/global, confluence, all/global:", totals)
    vertices = tuple(range(7))
    rng = Random(20261202)
    for _ in range(200):
        bad = {t for t in combinations(vertices, 3) if rng.randrange(2)}
        assert observe(vertices, bad) == contracts(vertices, bad)
    bad = {(0, 1, 2), (0, 2, 3), (1, 2, 3), (1, 3, 4)}
    full = (0, 1, 2, 3, 4)
    for sublist in combinations(full, 4):
        assert stack(sublist, bad) == global_boundary(sublist, bad)
    assert stack(full, bad) == (0, 3, 4) and global_boundary(full, bad) == (0, 4)
    print("200 sampled seven-vertex predicates and the minimal five-point witness passed.")


if __name__ == "__main__":
    main()
