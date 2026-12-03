"""Exact checks for the decoder hierarchy. Uses only the Python standard library."""

from fractions import Fraction as Q
from itertools import combinations, product


def linear_solve(rows, values):
    size = len(rows)
    augmented = [list(map(Q, row)) + [Q(y)] for row, y in zip(rows, values)]
    for i in range(size):
        pivot = next(j for j in range(i, size) if augmented[j][i])
        augmented[i], augmented[pivot] = augmented[pivot], augmented[i]
        scale = augmented[i][i]
        augmented[i] = [v / scale for v in augmented[i]]
        for j in range(size):
            if j != i:
                scale = augmented[j][i]
                augmented[j] = [x - scale * y for x, y in zip(augmented[j], augmented[i])]
    return [row[-1] for row in augmented]


def vanishing_coefficients(degrees, nodes):
    assert len(degrees) == len(nodes) + 1
    rows = [[s**d for d in degrees[:-1]] for s in nodes]
    values = [-(s ** degrees[-1]) for s in nodes]
    coefficients = linear_solve(rows, values) + [Q(1)]
    assert all(a * b < 0 for a, b in zip(coefficients, coefficients[1:]))
    assert all(moment(coefficients, degrees, s) == 0 for s in nodes)
    return coefficients


def moment(coefficients, degrees, node):
    return sum(c * node**d for c, d in zip(coefficients, degrees))


def diagonal_factors(coefficients):
    # A coordinate is a signed square root of a positive rational.
    # A pair of opposite-sign diagonal coefficients fits into one factor pair.
    positive = [i for i, c in enumerate(coefficients) if c > 0]
    negative = [i for i, c in enumerate(coefficients) if c < 0]
    factors = []
    for j in range(max(len(positive), len(negative))):
        left, right = {}, {}
        if j < len(positive):
            i = positive[j]
            left[i] = right[i] = (1, coefficients[i])
        if j < len(negative):
            i = negative[j]
            left[i] = (1, -coefficients[i])
            right[i] = (-1, -coefficients[i])
        factors.append((left, right))
    return factors


def factor_diagonal(factors, size):
    diagonal = [Q(0)] * size
    for left, right in factors:
        indices = sorted(left)
        for i in indices:
            ls, lr = left[i]
            rs, rr = right[i]
            assert lr == rr
            diagonal[i] += ls * rs * lr
        for i, j in combinations(indices, 2):
            # The two exact radicals for this off-diagonal entry cancel.
            assert left[i][1] * right[j][1] == left[j][1] * right[i][1]
            assert left[i][0] * right[j][0] == -left[j][0] * right[i][0]
    return diagonal


def check_fixed_and_adaptive_witnesses():
    for m in range(8):
        all_degrees = [i * (i + 1) // 2 for i in range(m + 1)]
        for pair_budget in (1, 2, 3):
            fixed_q = min(m, 4 * pair_budget - 1)
            degrees = all_degrees[:fixed_q + 1]
            nodes = [(i + 1)**2 for i in range(fixed_q)]
            p = vanishing_coefficients(degrees, nodes)
            factors = diagonal_factors(p)
            assert len(factors) <= 2 * pair_budget
            first = factor_diagonal(factors[:pair_budget], len(p))
            second = [-c for c in factor_diagonal(factors[pair_budget:], len(p))]
            assert first[0] != second[0]
            assert all(moment(first, degrees, s) == moment(second, degrees, s) for s in nodes)

            adaptive_q = min(m, 2 * pair_budget)
            degrees = all_degrees[:adaptive_q + 1]
            reference = [Q(0)] * adaptive_q + [Q(-1)]
            # One deterministic adaptive rule. The witness is constructed after
            # seeing the complete path of the same rule on the reference.
            nodes, last_value = [], 0
            for i in range(adaptive_q):
                root = 3 * i + 1 + abs(int(last_value)) % 3
                nodes.append(root**2)
                last_value = moment(reference, degrees, nodes[-1])
            alternative = vanishing_coefficients(degrees, nodes)
            alternative[-1] -= 1
            factors = diagonal_factors(alternative)
            assert len(factors) <= pair_budget
            assert factor_diagonal(factors, len(alternative)) == alternative
            assert reference[0] != alternative[0]
            assert all(moment(reference, degrees, s) == moment(alternative, degrees, s)
                       for s in nodes)


def check_dense_zero_transcripts():
    # Each bit j includes the monomial x_j in the input mask.
    for roots in ([], [2], [2, 2], [1, 2, 3], [2, 4, 3, 5]):
        left = {0: 1}
        right = {0: 1}
        for j, t in enumerate(roots):
            bit = 1 << j
            left = {**{u: -t * c for u, c in left.items()},
                    **{u | bit: c for u, c in left.items()}}
            right = {**{v: t * c for v, c in right.items()},
                     **{v | bit: c for v, c in right.items()}}
        for s in [0] + [t**2 for t in roots]:
            result = [0] * (1 << len(roots))
            for u, a in left.items():
                for v, b in right.items():
                    result[u ^ v] += a * b * s**((u & v).bit_count())
            assert all(c == 0 for c in result[1:])
            assert (result[0] != 0) == (s == 0)


def check_small_exact_reconstruction():
    # The proof allows arbitrary real entries. Here all possible observations
    # for a finite input alphabet are compared using exact integer arithmetic.
    m = 4
    degrees = [0, 1, 3, 4, 6]
    nodes = [1, 4, 9, 16]
    multipliers = [[s**a for a in degrees] for s in nodes]
    indices = list(combinations(range(m + 1), 2))
    vectors = list(product((-1, 0, 1), repeat=m + 1))
    known = {}
    for i, left in enumerate(vectors):
        for right in vectors[i:]:
            diag = tuple(u * v for u, v in zip(left, right))
            off = tuple(left[i] * right[j] + left[j] * right[i] for i, j in indices)
            sampled = tuple(sum(c * w for c, w in zip(diag, row)) for row in multipliers)
            key = (off, sampled)
            assert known.setdefault(key, diag) == diag


if __name__ == "__main__":
    check_fixed_and_adaptive_witnesses()
    check_dense_zero_transcripts()
    check_small_exact_reconstruction()
    print("Exact decoder witnesses, dense zero transcripts and finite reconstruction passed.")
