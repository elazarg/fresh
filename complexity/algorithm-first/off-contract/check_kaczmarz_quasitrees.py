"""Compare literal fixed-point pulse responses with enumerated one-boundary subgraphs."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import prod

from check_kaczmarz import response


def determinant(rows):
    a = [list(map(Q, row)) for row in rows]
    result = Q(1)
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return Q(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            result = -result
        result *= a[j][j]
        for i in range(j+1, len(a)):
            if a[i][j]:
                factor = a[i][j] / a[j][j]
                for k in range(j+1, len(a)):
                    a[i][k] -= factor * a[j][k]
    return result


def one_boundary(n, edges, order, chosen):
    # Walk the boundary of the vertex disks and the chosen bands directly.
    stars = [[] for _ in range(n)]
    for e in order:
        if e in chosen:
            u, v = edges[e]
            stars[u].append(2*e)
            stars[v].append(2*e+1)
    if not all(stars):
        return False  # An isolated vertex contributes its own boundary (n >= 2).
    successor = {}
    for star in stars:
        for i, dart in enumerate(star):
            successor[dart ^ 1] = star[(i+1) % len(star)]
    start = stars[0][0]
    dart = successor[start]
    length = 1
    while dart != start:
        dart = successor[dart]
        length += 1
    return length == 2*len(chosen)


def subsets(items):
    return (subset for k in range(len(items)+1) for subset in combinations(items, k))


def check(n, edges, order, weights=None):
    m = len(edges)
    indices = range(m)
    pulses = [[int(i == j) for j in indices] for i in indices]
    readings = response(n, edges, order, pulses, weights)
    weights = [1]*m if weights is None else weights
    kernel = [[weights[i]*readings[j][i] for j in indices] for i in indices]

    avoid = Counter()
    by_genus = Counter()
    for omitted in subsets(indices):
        chosen = set(indices).difference(omitted)
        if one_boundary(n, edges, order, chosen):
            weight = prod(weights[e] for e in omitted)
            cycle_rank = len(chosen) - n + 1
            assert cycle_rank >= 0 and cycle_rank % 2 == 0
            by_genus[cycle_rank // 2] += weight
            for subset in subsets(omitted):
                avoid[subset] += weight

    for subset in subsets(indices):
        minor = determinant([[kernel[i][j] for j in subset] for i in subset])
        assert minor * avoid[()] == avoid[subset], (order, subset, minor, avoid[subset])
    return kernel, by_genus


def main():
    k4 = list(combinations(range(4), 2))
    for tail in permutations(range(1, 6)):
        check(4, k4, (0,) + tail)
    print("Every principal minor passed for all 120 K4 orders starting with edge 0.")

    triangles = [(0,1), (1,2), (2,0), (0,3), (3,4), (4,0)]
    order = (0,3,1,2,4,5)
    kernel, counts = check(5, triangles, order)
    assert counts == {0: 9, 1: 1}
    assert kernel[0][0] == kernel[3][3] == Q(3,10)
    assert kernel[0][3] * kernel[3][0] == Q(-1,100)
    _, planar = check(5, triangles, range(6))
    assert planar == {0: 9}
    check(6, triangles + [(5,4)], (6,) + order, [Q(i+1, 3) for i in range(7)])
    check(4, [(0,1), (2,1), (2,3)], (2,0,1))
    print("Two triangles, a weighted example with a bridge, and a tree passed.")

    k33 = [(u, v) for u in range(3) for v in range(3, 6)]
    order = (8,5,6,2,3,7,4,1,0)
    kernel, counts = check(6, k33, order)
    assert counts == {0: 81, 1: 21, 2: 1}
    # Five points determine both polynomials, whose degree is at most the cycle rank 4.
    for z in range(-2, 3):
        shifted = [[int(i == j) + (z-1)*entry for j, entry in enumerate(row)]
                   for i, row in enumerate(kernel)]
        assert 103*determinant(shifted) == 81*z**4 + 21*z**2 + 1
    print(f"K3,3 quasi-trees by genus: {dict(sorted(counts.items()))}.")
    weights = [Q(i+1, 4) for i in range(9)]
    check(6, k33, order[::-1], weights)
    print("Every weighted principal minor passed on the reversed genus-two order.")


if __name__ == '__main__':
    main()
