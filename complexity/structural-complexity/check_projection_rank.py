"""DT71. Exact finite tests for conditional rank, fibers and simultaneous extensions."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def subsets(n):
    return [frozenset(j for j in range(n) if mask >> j & 1) for mask in range(1 << n)]


def project(word, s):
    return tuple(word[i] for i in sorted(s))


def ranks(words, q, sets):
    powers = {q**i: i for i in range(len(sets[-1])+1)}
    table = {}
    for s in sets:
        counts = Counter(project(x, s) for x in words)
        if len(counts) not in powers:
            return None
        table[s] = powers[len(counts)]
    return table


def check_code(words, q):
    sets = subsets(len(words[0]))
    rank = ranks(words, q, sets)
    assert rank is not None
    tests = 0
    for h in sets:
        fibers = {}
        for x in words:
            fibers.setdefault(project(x, h), []).append(x)
        for f in fibers.values():
            rows = {s: {project(x, s) for x in f} for s in sets}
            for s in sets:
                assert len(rows[s]) == q**(rank[s | h]-rank[h])
            for s, v in product(sets, repeat=2):
                deficit = rank[h | s]+rank[h | v]-rank[h]-rank[h | s | v]
                assert deficit >= 0
                full = len(rows[s | v]) == len(rows[s])*len(rows[v])
                assert full == (deficit == 0)
                tests += 1
    return tests


def sample(words, q, paths, alpha, size):
    sets = subsets(len(words[0]))
    rank = ranks(words, q, sets)
    total = len(paths)
    t = max(map(len, paths))

    def objective(h):
        return sum(rank[s | h]-rank[h] for s in paths)+total*alpha*rank[h]

    h = min(sets, key=objective)
    assert alpha*rank[h] <= t
    for v in sets:
        penalty = sum(rank[h | s]+rank[h | v]-rank[h]-rank[h | s | v] for s in paths)
        assert 0 <= penalty <= total*alpha*(rank[h | v]-rank[h])
    bad = 0
    for indices in product(paths, repeat=size):
        budget = sum(rank[h | s]-rank[h] for s in indices)
        independent = rank[h.union(*indices)]-rank[h] == budget
        bad += int(not independent)
        if independent:
            # Inspect every assignment in each fiber, including repeated draws.
            for value in {project(x, h) for x in words}:
                f = [x for x in words if project(x, h) == value]
                realizable = {tuple(project(x, s) for s in indices) for x in f}
                choices = [{project(x, s) for x in f} for s in indices]
                assert realizable == set(product(*choices))
    assert F(bad, total**size) <= alpha*t*size*(size-1)/2
    return rank[h], bad, total**size


if __name__ == "__main__":
    cube = list(product(range(2), repeat=3))
    codes = 0
    tests = 0
    for n in (1, 2, 4, 8):
        for z in combinations(cube, n):
            if ranks(z, 2, subsets(3)) is not None:
                codes += 1
                tests += check_code(z, 2)
    # Mod-four addition and a nonassociative order-five Latin square.
    latin = ["01234", "10342", "23401", "34120", "42013"]
    for q, op in ((4, lambda i, j: (i+j) % 4), (5, lambda i, j: int(latin[i][j]))):
        words = [(i, j, op(i, j)) for i, j in product(range(q), repeat=2)]
        tests += check_code(words, q)
    print("DT71:", codes, "binary codes and two Latin squares,", tests, "fiber tests")
    forms = [1, 2, 4, 8, 3, 15]
    words = [tuple((x & f).bit_count() % 2 for f in forms) for x in range(16)]
    paths = [frozenset(s) for s in ((0, 1), (0, 4), (0, 1), (2,), (3,), (5,))]
    for alpha in (F(1, 108), F(1, 3), F(3, 4)):
        print("DT71: rank, deficient triples, all triples", sample(words, 2, paths, alpha, 3))
