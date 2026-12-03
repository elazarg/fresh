"""Integer checks for the constructions in The distance a witness makes."""

from collections import Counter
from itertools import combinations, product
from math import factorial


def symmetric_row(half):
    return (0, *half, *reversed(half))


def cyclic_matrix(row):
    n = len(row)
    return tuple(tuple(row[(i - j) % n] for j in range(n)) for i in range(n))


def count_witnesses(matrix):
    return tuple(tuple(sum(a != b for a, b in zip(row, other))
                       for other in matrix) for row in matrix)


def row_tick(row):
    n = len(row)
    return tuple(sum(row[i] != row[(i + g) % n] for i in range(n)) for g in range(n))


def join(components):
    n = len(components[0])
    assert all(len(c) == n for c in components)
    return tuple(tuple(value for j in range(len(components))
                       for value in (row if i == j else (2 * n,) * n))
                 for i, component in enumerate(components) for row in component)


def parity_space(zero, one, parity):
    branches = []
    for bits in product(range(2), repeat=3):
        if sum(bits) % 2 == parity:
            branches.append(join([one if bit else zero for bit in bits]))
    return join(branches)


def triangle_law(row):
    # Translation invariance allows the first vertex to be fixed at zero.
    return tuple(sorted(Counter(tuple(sorted((row[i], row[j], row[j-i])))
                                for i, j in combinations(range(1, len(row)), 2)).items()))


a = symmetric_row([6, 8, 8, 10, 10])
b = row_tick(a)
assert b == symmetric_row([6, 8, 10, 10, 8])
assert row_tick(b) == tuple(a[3 * i % 11] for i in range(11))
assert sorted(a) == sorted(b)
A, B = cyclic_matrix(a), cyclic_matrix(b)
assert count_witnesses(A) == B
for space, expected in ((A, 0), (B, 11)):
    triples = [(i, j, k) for i, j, k in combinations(range(11), 3)
               if space[i][j] == space[i][k] == space[j][k] == 10]
    assert len(triples) == expected
print("11-point phases: respectively 0 and 11 triangles with side 10.")

even = parity_space(A, B, 0)
odd = parity_space(A, B, 1)
# Applying the witness rule sends each address (b,j,x) to the same
# slot j in branch ~b. On old B cells use x -> 3x to identify F(B) with A.
even_words = [w for w in product(range(2), repeat=3) if sum(w) % 2 == 0]
odd_words = [w for w in product(range(2), repeat=3) if sum(w) % 2 == 1]
for source, target, source_words, target_words in (
        (even, odd, even_words, odd_words), (odd, even, odd_words, even_words)):
    changed = count_witnesses(source)
    permutation = []
    for word in source_words:
        branch = target_words.index(tuple(1 - bit for bit in word))
        for slot, bit in enumerate(word):
            for point in range(11):
                permutation.append(branch * 33 + slot * 11 + ((3 if bit else 1) * point % 11))
    assert len(set(permutation)) == 132
    assert all(changed[i][j] == target[u][v] for i, u in enumerate(permutation)
               for j, v in enumerate(permutation))
    # Count the ordered nine-point pattern via its rigid block structure.
    witness_count = 0
    for branch in range(4):
        count = factorial(3)
        for slot in range(3):
            start = branch * 33 + slot * 11
            triples = sum(source[i][j] == source[i][k] == source[j][k] == 10
                          for i, j, k in combinations(range(start, start + 11), 3))
            count *= triples * factorial(3)
        witness_count += count
    assert witness_count == (0 if source is even else 6 * 66**3)
print("132-point phases: verified both full updates and both nine-point witness counts.")

# At finite depth two the first disagreement has 11 possible witness
# prefixes per first digit. Multiply the root distance by 11 to use counts.
phase_rows = [a, b, row_tick(b)]
def two_digits(top, lower):
    return tuple(tuple(11 * top[(i // 11 - j // 11) % 11] if i // 11 != j // 11
                       else lower[(i - j) % 11] for j in range(121)) for i in range(121))
assert count_witnesses(two_digits(*phase_rows[:2])) == two_digits(*phase_rows[1:])
print("121 points: direct count verifies the depth-two time/scale construction.")

seed = symmetric_row([14, 16, 14, 10, 14, 14, 14, 14, 14, 14, 16])
current = seed
triangles = set()
for step in range(2805):
    if step:
        assert current != seed
    if step < 255:
        signature = triangle_law(current)
        assert signature not in triangles
        triangles.add(signature)
    if step == 255:
        assert current == tuple(seed[3 * i % 23] for i in range(23))
    current = row_tick(current)
assert current == seed
print("23 points: 255 distinct triangle laws, first labelled return at step 2805.")
