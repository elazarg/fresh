"""Exact finite comparisons for two classical greedy optimizers off contract."""
from fractions import Fraction
from functools import cache
from heapq import heapify, heappop, heappush
from itertools import combinations_with_replacement, permutations


@cache
def depth_vectors(n):
    if n == 1:
        return {(0,)}
    return {tuple(sorted(d + 1 for d in a + b))
            for k in range(1, n) for a in depth_vectors(k) for b in depth_vectors(n-k)}


def signed_huffman():
    cases = 0
    for n in range(2, 8):
        depths = {p for ds in depth_vectors(n) for p in permutations(ds)}
        for weights in combinations_with_replacement(range(-2, 3), n):
            heap = list(weights)
            heapify(heap)
            cost = 0
            while len(heap) > 1:
                value = heappop(heap) + heappop(heap)
                cost += value
                heappush(heap, value)
            assert cost == min(sum(x*y for x, y in zip(weights, p)) for p in depths)
            cases += 1
    return cases


def independence_greedy():
    n = 4
    weights = list(combinations_with_replacement(range(3), n))
    cases = 0
    for mask in range(1, 1 << (1 << n), 2):
        feasible = [s for s in range(1 << n) if mask >> s & 1]
        if len(feasible) < 2 or any((s ^ (1 << i)) not in feasible for s in feasible
                                   for i in range(n) if s >> i & 1):
            continue
        accepted = 0
        ratios = []
        for i in range(n):
            proposal = accepted | (1 << i)
            if proposal in feasible:
                accepted = proposal
            prefix = (1 << (i+1)) - 1
            rank = max((prefix & s).bit_count() for s in feasible)
            if rank:
                ratios.append(Fraction(accepted.bit_count(), rank))
        attained = []
        for w in weights:
            scores = {s:sum(w[n-i-1] for i in range(n) if s >> i & 1) for s in feasible}
            best = max(scores.values())
            if best:
                attained.append(Fraction(scores[accepted], best))
        assert min(attained) == min(ratios)
        cases += 1
    return cases


if __name__ == "__main__":
    print(f"{signed_huffman()} signed Huffman inputs agree with exhaustive full-tree optima")
    print(f"{independence_greedy()} hereditary systems on four items attain the predicted ratio")
