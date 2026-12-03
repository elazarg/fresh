from fractions import Fraction
from itertools import product
from collections import deque

PAIRINGS = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))


def pairings_from_word(word):
    halfedges = [[] for _ in range(len(word) // 2)]
    for i, v in enumerate(word):
        halfedges[v].extend((2 * ((i - 1) % len(word)) + 1, 2 * i))
    return [[tuple((row[a], row[b]) for a, b in pairing) for pairing in PAIRINGS]
            for row in halfedges]


def routing(word, setting):
    match = [None] * (2 * len(word))
    for row, option in zip(pairings_from_word(word), setting):
        for a, b in row[option]:
            match[a], match[b] = b, a
    found = set()
    loops = []
    for h in range(len(match)):
        if h in found:
            continue
        loop = []
        k = h
        while k not in found:
            loop.append(word[k // 2] if k % 2 == 0 else word[(k // 2 + 1) % len(word)])
            found.update((k, k ^ 1))
            k = match[k ^ 1]
        assert k == h
        loops.append(tuple(loop))
    return loops


def one_change(t, v, c):
    return t[:v] + (c,) + t[v+1:]


def interlacement(word):
    positions = [(word.index(v), word.index(v, word.index(v) + 1)) for v in range(len(word) // 2)]
    return tuple(tuple(int((p < r < q) != (p < s < q)) for r, s in positions)
                 for p, q in positions)


def rank_binary(rows):
    pivots = {}
    for row in rows:
        value = sum(bit << i for i, bit in enumerate(row))
        while value:
            lead = value.bit_length()
            if lead in pivots:
                value ^= pivots[lead]
            else:
                pivots[lead] = value
                break
    return len(pivots)


def check_patchboards():
    for n in range(5, 101):
        word = tuple(v for i in range(n) for v in (i, (i - 1) % n))
        edge_set = {frozenset((u, v)) for u, v in zip(word, word[1:] + word[:1])}
        target_edges = {frozenset((i, (i + d) % n)) for i in range(n) for d in (1, 2)}
        assert len(edge_set) == 2 * n and edge_set == target_edges
        A = interlacement(word)
        assert all(A[i][j] == int((i - j) % n in (1, n - 1))
                   for i in range(n) for j in range(n))
        R, B = (0,) * n, (1,) * n
        assert len(routing(word, R)) == 1
        assert (len(routing(word, B)) == 1) == (n % 3 != 0)
        if n % 3 != 0:
            for v in range(n):
                assert len(routing(word, one_change(R, v, 2))) == 2
                assert len(routing(word, one_change(B, v, 2))) == 2
        if n == 5:
            print("K5 red:", routing(word, R), "blue:", routing(word, B))
            check_all_patchboards(word)


def check_all_patchboards(word):
    n = len(word) // 2
    setting_space = list(product(range(3), repeat=n))
    euler = {t: routing(word, t)[0] for t in setting_space if len(routing(word, t)) == 1}
    frozen = []
    for red, red_word in euler.items():
        actual_partners = []
        for blue in euler:
            if any(a == b for a, b in zip(red, blue)):
                continue
            unused = [3 - a - b for a, b in zip(red, blue)]
            if all(one_change(red, v, unused[v]) not in euler
                   and one_change(blue, v, unused[v]) not in euler for v in range(n)):
                actual_partners.append(blue)
        A = interlacement(red_word)
        M = tuple(tuple(bit ^ (i == j) for j, bit in enumerate(row)) for i, row in enumerate(A))
        assert len(actual_partners) == int(all(sum(row) % 2 == 0 for row in A) and rank_binary(M) == n)
        frozen.extend((red, blue) for blue in actual_partners)
    print("K5 Euler settings and ordered frozen pairs:", len(euler), len(frozen))


def check_actuators():
    for n in range(1, 6):
        pairs = [(i, j) for i in range(n) for j in range(i+1, n)]
        for chooser in range(1 << len(pairs)):
            nbrs = [set() for _ in range(n)]
            for i, (u, v) in enumerate(pairs):
                if chooser >> i & 1:
                    nbrs[u].add(v)
                    nbrs[v].add(u)
            odd_girth = None
            for m in range(3, n+1, 2):
                if any(neck[-1] in nbrs[neck[0]]
                       and all(v in nbrs[u] for u, v in zip(neck, neck[1:]))
                       for neck in product(range(n), repeat=m) if len(set(neck)) == m):
                    odd_girth = m
                    break

            def neighbors(state):
                v, bits = state
                return [(w, bits ^ (1 << v)) for w in nbrs[v]
                        if (bits >> v ^ bits >> w) & 1]

            period = None
            for seed in product(range(n), range(1 << n)):
                queue = deque([(seed, 0)])
                seen = {seed}
                while queue:
                    node, distance = queue.popleft()
                    if period is not None and distance + 1 >= period:
                        continue
                    for target in neighbors(node):
                        if target == seed:
                            period = distance + 1
                        elif target not in seen:
                            seen.add(target)
                            queue.append((target, distance + 1))
            assert period == (2 * odd_girth if odd_girth is not None else None), (nbrs, period, odd_girth)
    print("Actuator period verified on every simple graph with <=5 labeled vertices")


def check_rack():
    for nodes, weights in [([Fraction(1,4), Fraction(5,6)], [Fraction(4,7), Fraction(3,7)]),
                           ([Fraction(1,6), Fraction(3,4)], [Fraction(3,7), Fraction(4,7)])]:
        for d in range(3):
            assert sum(w * x**d for x, w in zip(nodes, weights)) == Fraction(1,d+1)
    print("Rack example moments verified")


if __name__ == "__main__":
    check_patchboards()
    check_actuators()
    check_rack()
