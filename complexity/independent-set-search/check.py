from functools import cache
from itertools import combinations, product
from math import isqrt


def direct_costs(n, edges):
    full = (1 << n) - 1
    forbidden = [(1 << i) | (1 << j) for i, j in edges]
    tests = [
        mask for mask in range(1, full + 1)
        if all(mask & edge != edge for edge in forbidden)
    ]

    @cache
    def adaptive(candidates):
        if candidates.bit_count() <= 1:
            return 0
        return 1 + min(
            max(adaptive(yes), adaptive(candidates ^ yes))
            for test in tests
            if 0 < (yes := candidates & test) < candidates
        )

    @cache
    def all_no(candidates, budget):
        if candidates.bit_count() <= 1:
            return True
        return budget > 0 and any(
            (part := candidates & test).bit_count() <= 1 << (budget - 1)
            and part and all_no(candidates ^ part, budget - 1)
            for test in tests
        )

    @cache
    def batched(candidates, rounds):
        count = candidates.bit_count()
        if count <= 1:
            return 0
        if not rounds:
            return count + 1
        best = count - 1
        for size in range(1, best):
            for batch in combinations(tests, size):
                cells = {}
                for vertex in range(n):
                    bit = 1 << vertex
                    if candidates & bit:
                        key = tuple(bool(test & bit) for test in batch)
                        cells[key] = cells.get(key, 0) | bit
                best = min(best, size + max(batched(cell, rounds - 1) for cell in cells.values()))
        return best

    depth = adaptive(full)
    assert all_no(full, depth)
    assert depth == 0 or not all_no(full, depth - 1)
    return depth, batched(full, 1), batched(full, 2)


def residual_one_round(parts):
    if not parts:
        return 0
    return min(
        sum((n - (i == zero_owner)).bit_length() for i, n in enumerate(parts))
        for zero_owner in range(len(parts))
    )


def multipartite_two_round(parts):
    best = residual_one_round(parts)
    # Fix a total budget in the last batch and search every allocation
    # of first-batch bits to parts. Distinct positive signatures cannot
    # mix parts, and each admits at most 2**last candidates.
    for last in range(best):
        for allocation in product(*(range(n.bit_length() + 1) for n in parts)):
            total = last + sum(allocation)
            if total >= best:
                continue
            residual = [
                max(0, n - ((1 << bits) - 1) * (1 << last))
                for n, bits in zip(parts, allocation)
            ]
            if residual_one_round([n for n in residual if n]) <= last:
                best = total
    return best


def two_round_formula(d):
    return 0 if d == 0 else 2 * d - (1 + isqrt(8 * (d - 1) + 1)) // 2


def main():
    graph_count = 0
    for n in range(1, 5):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            edges = [edge for i, edge in enumerate(pairs) if mask & (1 << i)]
            depth, one, two = direct_costs(n, edges)
            assert one <= depth * (depth + 1) // 2
            assert two <= two_round_formula(depth)
            graph_count += 1
    for d in range(1, 7):
        parts = [1 << j for j in range(d)] + [1]
        assert residual_one_round(parts) == d * (d + 1) // 2
        assert multipartite_two_round(parts) == two_round_formula(d)
    for parts in ([1, 1], [2, 1, 1], [2, 2], [3, 1]):
        labels = [i for i, n in enumerate(parts) for _ in range(n)]
        edges = [(i, j) for i, j in combinations(range(len(labels)), 2) if labels[i] != labels[j]]
        _, one, two = direct_costs(len(labels), edges)
        assert one == residual_one_round(parts)
        assert two == multipartite_two_round(parts)
    print(f'{graph_count} labeled small graphs and 6 extremal multipartite allocations passed.')


if __name__ == '__main__':
    main()
