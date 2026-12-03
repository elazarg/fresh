"""Check the excursion representation and cut-vertex product by enumeration."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb

from tour_check import acyclic, arcs_of, enumerate_tours, precedence, trees


def pairing_counts(n, edges, first, last):
    arcs = arcs_of(edges)
    choices = []
    for v, (p, q) in enumerate(zip(first, last), 1):
        arrivals = [a for a in arcs if a[1] == v]
        departures = [a for a in arcs if a[0] == v]
        choices.append([
            list(zip(arrivals, order))
            for order in permutations(departures)
            if len(arrivals) == 1 or order[arrivals.index((p, v))] != (v, q)
        ])

    total = covering = 0
    for local in product(*choices):
        successor = dict(pair for pairs in local for pair in pairs)
        where = {}
        starts = [a for a in arcs if a[0] == 0]
        for i, arc in enumerate(starts):
            offset = 0
            while True:
                where[arc] = (i, offset)
                if arc[1] == 0:
                    break
                arc = successor[arc]
                offset += 1
        if len(where) != len(arcs):
            continue
        covering += 1

        before = [set() for _ in starts]
        consistent = True
        for v, (p, q) in enumerate(zip(first, last), 1):
            marked_first = where[p, v]
            marked_last = where[next(a for a, b in successor.items() if b == (v, q))]
            for a in (a for a in arcs if a[1] == v):
                visit = where[a]
                for (i, x), (j, y) in ((marked_first, visit), (visit, marked_last)):
                    if i != j:
                        before[j].add(i)
                    elif x > y:
                        consistent = False
        if consistent:
            for order in permutations(range(len(starts))):
                rank = {excursion: i for i, excursion in enumerate(order)}
                total += all(rank[i] < rank[j] for j, sources in enumerate(before)
                             for i in sources)
    return total, covering


def check_gluing(a, b, attach):
    size_a = 1 + max(v for edge in a for v in edge)
    size_b = 1 + max(v for edge in b for v in edge)

    def embed(v):
        return attach if v == 0 else size_a + v - 1

    glued = a + [(embed(u), embed(v)) for u, v in b]
    count_a = enumerate_tours(size_a, a)
    count_b = enumerate_tours(size_b, b)
    gaps = sum(attach in edge for edge in a) + (attach == 0)
    excursions = sum(0 in edge for edge in b)
    factor = comb(gaps + excursions - 1, excursions)
    expected = Counter()
    for (fa, la), na in count_a.items():
        for (fb, lb), nb in count_b.items():
            first = fa + tuple(map(embed, fb))
            last = la + tuple(map(embed, lb))
            expected[first, last] = factor * na * nb
    assert expected == enumerate_tours(size_a + size_b - 1, glued)


def main():
    obstruction = None
    for n in range(1, 5):
        possible = list(combinations(range(n), 2))
        for size in range(n - 1, len(possible) + 1):
            for edges in combinations(possible, size):
                spanning = list(trees(n, edges))
                if not spanning:
                    continue
                counts = enumerate_tours(n, edges)
                for first, last in product(spanning, repeat=2):
                    count, covering = pairing_counts(n, edges, first, last)
                    assert count == counts[first, last]
                    if n == 4 and len(edges) == 6 and count == 0 and covering:
                        if acyclic(precedence(edges, first, last)[1]):
                            if obstruction is None or covering > obstruction[2]:
                                obstruction = first, last, covering
    triangle = [(0, 1), (0, 2), (1, 2)]
    diamond = triangle + [(0, 3), (1, 3)]
    for a, b in ((triangle, triangle), (diamond, triangle), (triangle, diamond)):
        for attach in (0, 1):
            check_gluing(a, b, attach)
    assert obstruction is not None
    print("Pairing and gluing checks passed.")
    print("K4 obstruction (first parents, last parents, covering pairings):", obstruction)


if __name__ == "__main__":
    main()
