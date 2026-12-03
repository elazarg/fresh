from itertools import combinations, permutations, product
from random import Random


def identity(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def transpose(matrix):
    return tuple(zip(*matrix))


def multiply(left, right):
    columns = transpose(right)
    return tuple(tuple(sum(a * b for a, b in zip(row, col)) for col in columns)
                 for row in left)


def field_rank(columns, n, p):
    """Eliminate on the live columns themselves, including all survivors."""
    rows = [list(row) for row in zip(*columns)]
    if not rows:
        return 0
    k = 0
    for column in range(len(columns)):
        pivot = next((j for j in range(k, n) if rows[j][column] % p), None)
        if pivot is None:
            continue
        rows[k], rows[pivot] = rows[pivot], rows[k]
        inverse = pow(rows[k][column] % p, -1, p)
        for j in range(k + 1, n):
            factor = rows[j][column] * inverse
            rows[j] = [(x - factor * y) % p for x, y in zip(rows[j], rows[k])]
        k += 1
        if k == n:
            return k
    return k


def exhaustive_schedule_cost(reductions):
    """Visit all safe states of the atomic-update model."""
    n = len(reductions[0][0])
    original = identity(n)
    full = (1 << n) - 1
    targets = [(transpose(matrix), p) for matrix, p in reductions]
    best = {(full, 0): 0}
    # Every operation strictly increases the number of completed writes/deletions.
    for done in range(2 * n):
        states = [state for state in best if n - state[0].bit_count() + state[1].bit_count() == done]
        for live, installed in states:
            missing = [j for j in range(n) if not (installed >> j & 1)]
            present = [i for i in range(n) if live >> i & 1]
            moves = [(live, installed | 1 << j) for j in missing]
            moves += [(live ^ 1 << i, installed) for i in present]
            moves += [(live ^ 1 << i, installed | 1 << j) for i in present for j in missing]
            for old, new in moves:
                peak = max(best[live, installed], old.bit_count() + new.bit_count() - n)
                if peak >= best.get((old, new), n + 1):
                    continue
                surviving = [original[i] for i in range(n) if old >> i & 1]
                if all(field_rank(surviving + [cols[i] for i in range(n) if new >> i & 1], n, p) == n
                       for cols, p in targets):
                    best[old, new] = peak
    return best[0, full]


def support_matrix(permutation):
    return tuple(tuple(int(column == value) for column in range(len(permutation)))
                 for value in permutation)


def layout_cost(perms):
    n = len(perms[0])
    required = [sum(1 << j for j in {perm[i] for perm in perms}) for i in range(n)]
    best = [0] * (1 << n)
    for mask in range(1, 1 << n):
        pending = mask.bit_count() - sum(available & mask == available for available in required)
        best[mask] = max(pending, min(best[mask ^ 1 << j] for j in range(n) if mask >> j & 1))
    return best[-1]


def valid_matrices(n, p):
    for entries in product(range(p), repeat=n * n):
        rows = tuple(entries[i:i + n] for i in range(0, n * n, n))
        if field_rank(transpose(rows), n, p) == n:
            yield rows


def small_field_checks():
    assert exhaustive_schedule_cost([(((3, 2), (4, 3)), 2), (((3, 2), (4, 3)), 3)]) == 1
    pairs = list(product(valid_matrices(2, 2), valid_matrices(2, 3)))
    for a, b in pairs:
        assert exhaustive_schedule_cost([(a, 2)]) == 0
        assert exhaustive_schedule_cost([(b, 3)]) == 0
        assert exhaustive_schedule_cost([(a, 2), (b, 3)]) <= 1
    rng = Random(6251)
    for n in (3, 4):
        for _ in range(12):
            reductions = []
            for p in (2, 3):
                while True:
                    rows = tuple(tuple(rng.randrange(p) for _ in range(n)) for _ in range(n))
                    if field_rank(transpose(rows), n, p) == n:
                        break
                reductions.append((rows, p))
            assert exhaustive_schedule_cost(reductions) <= 1
    return len(pairs) + 24


def permutation_checks():
    n = 3
    ps = (2, 3, 5)
    for others in product(permutations(range(n)), repeat=2):
        perms = (tuple(range(n)), *others)
        reductions = [(support_matrix(perm), p) for perm, p in zip(perms, ps)]
        assert exhaustive_schedule_cost(reductions) == layout_cost(perms)
    example = ((-15, -20, -24), (-18, -15, 20), (20, 18, -15))
    a, b, c = example
    det = sum(a[i] * (b[(i+1) % n] * c[(i+2) % n] - b[(i+2) % n] * c[(i+1) % n])
              for i in range(n))
    assert det == 1
    assert exhaustive_schedule_cost([(example, p) for p in ps]) == 2


def involution_layers(permutation, m):
    n = len(permutation)
    cycles = []
    visited = set()
    for i in range(n):
        if i not in visited:
            cycle = []
            while i not in visited:
                visited.add(i)
                cycle.append(i)
                i = permutation[i]
            cycles.append(cycle)
    for reflection in (0, 1):
        layer = [list(row) for row in identity(n)]
        inverse = [list(row) for row in identity(n)]
        for cycle in cycles:
            for k, i in enumerate(cycle):
                j = cycle[(reflection - k) % len(cycle)]
                if i < j:
                    # Signed transposition lifted by three elementary shears.
                    a, b = 1 - m * m, 2 * m - m ** 3
                    layer[i][i] = layer[j][j] = a
                    layer[i][j], layer[j][i] = b, -m
                    inverse[i][i] = inverse[j][j] = a
                    inverse[i][j], inverse[j][i] = -b, m
        yield tuple(map(tuple, layer)), tuple(map(tuple, inverse))


def sparse_lift_check():
    n = 16
    rng = Random(5505)
    perms = (tuple(range(n)), tuple(rng.sample(range(n), n)), tuple(rng.sample(range(n), n)))
    a = inverse = identity(n)
    for perm, m in zip(perms[1:], (10, 6)):
        for layer, undo in involution_layers(perm, m):
            assert multiply(layer, undo) == identity(n)
            a = multiply(a, layer)
            inverse = multiply(undo, inverse)
    assert multiply(a, inverse) == identity(n)
    for matrix in (a, inverse, transpose(a), transpose(inverse)):
        assert all(sum(x != 0 for x in row) <= 16 for row in matrix)
    for perm, p in zip(perms, (2, 3, 5)):
        assert all([j for j, x in enumerate(row) if x % p] == [perm[i]] for i, row in enumerate(a))
    smallest = n
    for half in combinations(range(n), n // 2):
        installed = set(half)
        eligible = {i for i in range(n) if all(perm[i] in installed for perm in perms)}
        # Verify by inspecting the coordinate removed by each putative deletion.
        for i, row in enumerate(a):
            assert (i in eligible) == all(any(row[j] % p for j in installed) for p in (2, 3, 5))
        smallest = min(smallest, n // 2 - len(eligible))
    assert smallest == 2
    assert 9 ** 18 < 2 ** 40 * 7 ** 7
    return smallest


def main():
    pairs = small_field_checks()
    permutation_checks()
    smallest = sparse_lift_check()
    print(f"{pairs} arbitrary two-field pairs and 36 permutation triples match exhaustive schedules.")
    print(f"Three-prime integral witness needs two spares; sparse 16-row example has half-set deficit ≥{smallest}.")


if __name__ == "__main__":
    main()
