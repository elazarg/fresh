from itertools import combinations, permutations
from math import comb
from random import Random


def erase(edges, vertices, pivot):
    remainder = vertices - {pivot}
    result = set()
    for a, b in combinations(sorted(remainder), 2):
        if (a, b) not in edges:
            a, b = b, a
        if (b, pivot) in edges and (pivot, a) in edges:
            a, b = b, a
        result.add((a, b))
    return result, remainder


def run(edges, vertices, schedule):
    for pivot in schedule:
        edges, vertices = erase(edges, vertices, pivot)
    return edges


def pruned_schedule(edges, survivors, vertices, schedule):
    blocks = [vertices]
    kept = []
    for pivot in schedule:
        index = next(i for i, block in enumerate(blocks) if pivot in block)
        block = blocks[index] - {pivot}
        left = {v for v in block if (v, pivot) in edges}
        right = block - left
        if left & survivors and right & survivors:
            kept.append(pivot)
        blocks[index:index + 1] = [child for child in (left, right) if child]
    return kept


def tournaments(n):
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        yield {
            pair[::-1] if (mask >> i) & 1 else pair
            for i, pair in enumerate(pairs)
        }


def check_pruning():
    vertices = set(range(6))
    survivors = {0, 1, 2}
    schedules = list(permutations(sorted(vertices - survivors)))
    checks = 0
    for edges in tournaments(len(vertices)):
        for schedule in schedules:
            kept = pruned_schedule(edges, survivors, vertices, schedule)
            assert len(kept) <= len(survivors) - 1
            retained = survivors | set(kept)
            projected = {(a, b) for a, b in edges if a in retained and b in retained}
            assert run(projected, retained, kept) == run(edges, vertices, schedule)
            checks += 1
    print(f"Pruning agrees with direct erasure for {checks:,} tournament/schedule pairs.")


def check_layers():
    rng = Random(1)
    checks = 0
    for n in range(2, 6):
        survivors = set(range(n))
        vertices = set(range(n * n))

        def arc(a, b):
            if a // n == b // n:
                return (a, b) if rng.randrange(2) else (b, a)
            if a in survivors and b % n != a:
                return b, a
            return a, b

        edges = {arc(a, b) for a, b in combinations(sorted(vertices), 2)}
        for target in permutations(sorted(survivors)):
            selected = [i * n + x for i, x in enumerate(target[:-1], 1)]
            cleanup = sorted(vertices - survivors - set(selected))
            rng.shuffle(cleanup)
            assert run(edges, vertices, selected + cleanup) == set(combinations(target, 2))
            checks += 1
    print(f"Layers produce all {checks} target orders for 2 through 5 survivors.")


def check_catalan_inequality():
    for k in range(1, 7):
        catalan = [comb(2 * j, j) // (j + 1) for j in range(k + 1)]
        for edges in tournaments(k):
            indegree = [0] * k
            for _, vertex in edges:
                indegree[vertex] += 1
            assert sum(catalan[d] * catalan[k - 1 - d] for d in indegree) <= catalan[k]
    print("Catalan degree inequality verified for all auxiliary tournaments through size 6.")


if __name__ == "__main__":
    check_pruning()
    check_layers()
    check_catalan_inequality()
