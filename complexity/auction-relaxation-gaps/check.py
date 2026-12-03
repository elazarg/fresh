from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations

from mpmath import mp


A = ((0, 1, 1, 1), (1, 0, 1, 1), (1, 2, 0, 2), (1, 2, 2, 0))
B = ((0, 1, 1, 1), (1, 0, 1, 1), (1, 1, 0, 2), (2, 2, 2, 0))


def matching_costs(costs):
    n = len(costs)
    return [(perm, sum(costs[i][j] for i, j in enumerate(perm)))
            for perm in permutations(range(n))]


def reduced_costs(costs, potential):
    return [[value + potential[i] - potential[j] for j, value in enumerate(row)]
            for i, row in enumerate(costs)]


def verify_minimum_balance(costs):
    n = len(costs)
    for mask in range(1, (1 << n) - 1):
        arc_pairs = [(i, j) for i, j in permutations(range(n), 2)
                     if mask >> i & 1 and not mask >> j & 1]
        assert min(costs[i][j] for i, j in arc_pairs) == min(costs[j][i] for i, j in arc_pairs)


def entry_exponents_from_permutations(costs):
    table = matching_costs(costs)
    n = len(costs)
    return [[min(c for perm, c in table if perm[i] == j) for j in range(n)] for i in range(n)]


def merge_levels(values):
    n = len(values)
    edges = sorted((min(values[i][j], values[j][i]), i, j)
                   for i, j in combinations(range(n), 2))
    components = list(range(n))
    levels = []
    for weight, i, j in edges:
        left, right = components[i], components[j]
        if left != right:
            components = [left if group == right else group for group in components]
            levels.append(weight)
    return levels


def row_matrix(costs, beta, log_v):
    rows = [[mp.exp(log_v[j] - beta * c) for j, c in enumerate(row)] for row in costs]
    return mp.matrix([[z / total for z in row] for row in rows for total in (sum(row),)])


def scaled_matrix(costs, target_beta):
    """Solve the finite-temperature column equations without tropical inputs."""
    n = len(costs)
    log_v = mp.zeros(n, 1)
    tolerance = mp.mpf("1e-100")

    def residual(matrix):
        return mp.matrix([sum(matrix[i, j] for i in range(n)) - 1 for j in range(n - 1)])

    for beta in range(1, target_beta + 1):
        for _ in range(40):
            x = row_matrix(costs, beta, log_v)
            error = residual(x)
            if max(abs(z) for z in error) <= tolerance:
                break
            hessian = - (x.T * x)[:n - 1, :n - 1]
            for j in range(n - 1):
                hessian[j, j] += error[j] + 1
            shift = mp.lu_solve(hessian, error)
            full_shift = mp.matrix([*shift, 0])
            initial_norm = mp.norm(error)
            step = mp.mpf(1)
            while mp.norm(residual(row_matrix(costs, beta, log_v - step * full_shift))) >= initial_norm:
                step /= 2
                assert step > mp.mpf("1e-20")
            log_v -= step * full_shift
        else:
            raise AssertionError(f"matrix scaling failed to converge at beta={beta}")
    return x


def gibbs_matrix(costs, beta):
    n = len(costs)
    out = mp.zeros(n)
    normalizer = mp.mpf(0)
    for perm, cost in matching_costs(costs):
        weight = mp.exp(-beta * cost)
        normalizer += weight
        for i, j in enumerate(perm):
            out[i, j] += weight
    return out / normalizer


def measured_rates(matrix, beta):
    # Form the Laplacian from positive off-diagonal entries to avoid
    # catastrophic cancellation on its diagonal.
    overlap = matrix * matrix.T
    n = matrix.rows
    laplacian = mp.matrix([[-overlap[i, j] if i != j else
                            sum(overlap[i, k] for k in range(n) if k != i)
                            for j in range(n)] for i in range(n)])
    values = list(mp.eigsy(laplacian, eigvals_only=True))
    return [-mp.log(value) / beta for value in reversed(values[1:])]


def off_diagonal_costs(n, cheap, default):
    return tuple(tuple(0 if i == j else cheap.get((i, j), default) for j in range(n))
                 for i in range(n))


def main():
    mp.dps = 120
    histogram = Counter({0: 1, 2: 3, 3: 4, 4: 5, 5: 8, 6: 3})
    assert Counter(cost for _, cost in matching_costs(A)) == histogram
    assert Counter(cost for _, cost in matching_costs(B)) == histogram
    cheap = {(0, 1): 1, (1, 0): 1, (0, 2): 2, (2, 3): 2, (3, 0): 2}
    mixed = off_diagonal_costs(4, cheap, 7)
    cheap_cycle = {(i, (i + 1) % 5): 1 for i in range(5)}
    upper = off_diagonal_costs(5, cheap_cycle, 6)
    lower = off_diagonal_costs(5, {}, 1)
    zero = (0, 0, 0, 0, 0)
    cases = [
        ("shared partition A", A, zero[:4], [1, 1, 1], [2, 2, 2]),
        ("shared partition B", B, (0, 0, 0, Fraction(-1, 2)), [1, 1, Fraction(3, 2)], [2, 2, 3]),
        ("different mode ratios", mixed, zero[:4], [1, 2, 2], [2, 6, 6]),
        ("sharp lower ratio", lower, zero, [1] * 4, [2] * 4),
        ("sharp upper ratio", upper, zero, [1] * 4, [5] * 4),
    ]
    for label, costs, potential, expected_entry, expected_matching in cases:
        reduced = reduced_costs(costs, potential)
        verify_minimum_balance(reduced)
        assert merge_levels(reduced) == expected_entry
        assert merge_levels(entry_exponents_from_permutations(costs)) == expected_matching
        beta = 38
        measured = (measured_rates(scaled_matrix(costs, beta), beta),
                    measured_rates(gibbs_matrix(costs, beta), beta))
        for rates, expected in zip(measured, (expected_entry, expected_matching)):
            assert all(abs(actual - mp.mpf(target.numerator) / target.denominator) < mp.mpf("0.09")
                       for actual, target in zip(rates, expected)), (label, rates)
        text = " vs ".join(", ".join(mp.nstr(r, 6) for r in rates) for rates in measured)
        print(f"{label}: {text}")
    print("Exact matching histograms, rational cut certificates, and finite-temperature spectra verified.")


if __name__ == "__main__":
    main()
