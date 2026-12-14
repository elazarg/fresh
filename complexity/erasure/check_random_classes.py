"""ER102–106. Cross-check against principal ideals, sparse witnesses and phase counts."""
from collections import Counter
from itertools import combinations, permutations, product

from check_regular_classes import alternating, binary_tasks
from regular_classes import classify


def multiply(x, y):
    return tuple(y[i] for i in x)


def generated(gens, identity):
    todo = [identity]
    seen = {identity}
    while todo:
        x = todo.pop()
        for g in gens:
            z = multiply(x, g)
            if z not in seen:
                seen.add(z)
                todo.append(z)
    return seen


def algebra(rows):
    # After m steps from *all* starts this image is exactly the live set.
    live = set(range(len(rows)))
    for _ in rows:
        live = {j for i in live for j in rows[i]}
    live = sorted(live)
    identity = tuple(range(len(live)))
    gens = list(zip(*(tuple(live.index(j) for j in rows[i]) for i in live)))
    m = generated(gens, identity)
    e = generated([x for x in m if multiply(x, x) == x], identity)
    right = {frozenset(multiply(x, y) for y in e) for x in e}
    left = {frozenset(multiply(y, x) for y in e) for x in e}
    if len(right) < len(e):
        return "linear"
    return "bounded" if len(left) == len(e) else "logarithmic"


def sketch():
    # All nonempty subsets of S3, including noncommuting products.
    group = list(permutations(range(3)))
    sets = [s for k in range(1, 7) for s in combinations(group, k)]
    # Dynamic program for the least deviations per reachable element. Exhaust
    # all reachable profiles, not just words up to a fixed length.
    ix = {g: i for i, g in enumerate(group)}
    table = [[ix[multiply(x, y)] for y in group] for x in group]
    start = (0, 99, 99, 99, 99, 99)
    todo = [start]
    seen = {start}
    while todo:
        cost = todo.pop()
        for subset in sets:
            dest = [99]*6
            for i, x in enumerate(cost):
                for y in subset:
                    j = table[i][ix[y]]
                    dest[j] = min(dest[j], x+int(y != subset[0]))
            state = tuple(dest)
            assert max(v for v in state if v < 99) < 6
            if state not in seen:
                todo.append(state)
                seen.add(state)
    # Evaluate the truncated group-algebra update against explicit paths.
    lifts = [sets[i] for i in (7, 18, 31, 14, 20, 8, 9)]
    p = 127
    coeff = [[int(i == j == 0) for j in range(6)] for i in range(6)]
    for t, subset in enumerate(lifts):
        dest = [[0]*6 for _ in range(6)]
        for degree, row in enumerate(coeff):
            for i, value in enumerate(row):
                for y in subset:
                    extra = int(y != subset[0])
                    if degree+extra < 6:
                        weight = (t+2)**(ix[y]+1) if extra else 1
                        dest[degree+extra][table[i][ix[y]]] += value*weight
        coeff = [[v % p for v in row] for row in dest]
    explicit = [[0]*6 for _ in range(6)]
    for path in product(*lifts):
        degree = end = 0
        weight = 1
        for t, y in enumerate(path):
            end = table[end][ix[y]]
            if y != lifts[t][0]:
                weight *= (t+2)**(ix[y]+1)
                degree += 1
        if degree < 6:
            explicit[degree][end] = (explicit[degree][end]+weight) % p
    assert coeff == explicit
    return len(seen)


def ordered():
    for d in range(1, 9):
        for h in range(1, d+1):
            final = {i for i in range(d-h+1, d+1) if (i-d+h) % 2}
            r = classify(alternating(d), final)
            assert (r["exact_degree"], r["simultaneous_degree"], r["individual_bits"]) == (
                d, h, "bounded")
    for d in range(1, 5):
        rows = [[i] + [i | 1 << j for j in range(d)] for i in range(1 << d)]
        r = classify(rows, {i for i in range(len(rows)) if i.bit_count() % 2})
        assert r["simultaneous_degree"] == r["exact_degree"] == d
        runs = []
        for ts in product(range(4), repeat=d):
            word = [0 if i < t else j+1 for j, t in enumerate(ts) for i in range(4)]
            states = [0]
            for a in word:
                states.append(rows[states[-1]][a])
            runs.append((word, [q.bit_count() % 2 for q in states]))
        for (x, f), (y, g) in combinations(runs, 2):
            t = max(i for i in range(len(x)) if x[i] != y[i])+1
            assert f[t] != g[t]


def main():
    tally = Counter()
    for rows, final in set(binary_tasks()):
        expected = algebra(rows)
        result = classify(rows, final)
        assert result["individual_bits"] == expected, (rows, final, expected, result)
        tally[expected] += 1
    print("Algebraic cross-check", sorted(tally.items()))
    print("S3 deviation profiles", sketch())
    ordered()
    print("All (d,h) through degree 8 and delayed phases through degree 4 checked")


if __name__ == "__main__":
    main()
