from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations
from math import comb, factorial
from random import Random


def brute(edges, burners, terminals):
    counts = Counter()
    for order in permutations(burners):
        current = set(edges)
        parity = set()
        ones = set()
        for pivot in order:
            if pivot not in parity:
                ones.add(pivot)
            neighbors = {b if a == pivot else a for a, b in current
                         if pivot in (a, b)}
            current = {edge for edge in current if pivot not in edge}
            current ^= set(combinations(sorted(neighbors), 2))
            parity ^= neighbors
        counts[frozenset(ones), terminals in current] += 1
    return counts


def interval_counts(edges, size):
    terminals = (size, size + 1)

    @cache
    def table(lo, hi):
        if lo > hi:
            return {(frozenset(), frozenset()): 1}
        boundary = set(terminals) | ({lo - 1, hi + 1} & set(range(size)))
        counts = Counter()
        for pivot in range(lo, hi + 1):
            original = {edge for edge in edges if pivot in edge and
                        set(edge) <= boundary | {pivot}}
            shuffles = comb(hi - lo, pivot - lo)
            for (left, left_ones), left_count in table(lo, pivot - 1).items():
                for (right, right_ones), right_count in table(pivot + 1, hi).items():
                    pre_burn = original ^ left ^ right
                    neighbors = {v for v in boundary
                                 if tuple(sorted((v, pivot))) in pre_burn}
                    update = frozenset(edge for edge in pre_burn if pivot not in edge)
                    update ^= frozenset(combinations_with_replacement(sorted(neighbors), 2))
                    ones = left_ones | right_ones
                    if (pivot, pivot) not in pre_burn:
                        ones |= {pivot}
                    counts[update, ones] += shuffles * left_count * right_count
        return counts

    result = Counter()
    for (update, ones), count in table(0, size - 1).items():
        result[ones, (terminals in edges) ^ (terminals in update)] += count
    return result


def check():
    random = Random(5)
    cases = 0
    for size in range(8):
        terminals = (size, size + 1)
        optional = [(v, t) for t in terminals for v in range(size)] + [terminals]
        for trial in range((1 << len(optional)) if size <= 4 else 20):
            mask = trial if size <= 4 else random.randrange(1 << len(optional))
            edges = {(v, v + 1) for v in range(size - 1)}
            edges |= {edge for i, edge in enumerate(optional) if mask >> i & 1}
            actual = interval_counts(edges, size)
            assert sum(actual.values()) == factorial(size)
            assert actual == brute(edges, range(size), terminals)
            cases += 1

    def edges(words):
        return {tuple(sorted(word)) for word in words.split()}

    for side, expected in [('uv ux vx vy xy', 4), ('uv ux vx uy xy', 5)]:
        private = brute(edges(side), 'xy', ('u', 'v'))
        assert sum(count for (_, edge), count in private.items() if edge) == 1
        glued = brute(edges(side + ' ub vb'), 'vxy', ('b', 'u'))
        assert sum(count for (_, edge), count in glued.items() if edge) == expected
    print(f'{cases} interval cases and both triangle gluings passed')


if __name__ == '__main__':
    check()
