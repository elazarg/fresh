"""Compute actual coincidence lattices by exact integer dual-sum normal forms."""
from itertools import combinations, combinations_with_replacement, product
from math import lcm
from random import Random

from sympy import Matrix, ZZ, diag, eye, factorint
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form


def conjugation(q):
    a, b, c, d = q
    return Matrix([
        [a*a+b*b-c*c-d*d, 2*(b*c-a*d), 2*(b*d+a*c)],
        [2*(b*c+a*d), a*a-b*b+c*c-d*d, 2*(c*d-a*b)],
        [2*(b*d-a*c), 2*(c*d+a*b), a*a-b*b-c*c+d*d],
    ]) / sum(value**2 for value in q)


def left_multiplication(q):
    a, b, c, d = q
    return Matrix([
        [a, -b, -c, -d],
        [b, a, -d, c],
        [c, d, a, -b],
        [d, -c, b, a],
    ])


def integer_matrix(matrix):
    assert all(value.q == 1 for value in matrix)
    return matrix.applyfunc(int)


def intersection(frames):
    columns = Matrix.hstack(*frames)
    denominator = lcm(*(int(value.q) for value in columns))
    hnf = hermite_normal_form(integer_matrix(denominator * columns))
    return denominator * hnf.inv().T


def pair_table(frames):
    pair_factors = {}
    for i, j in combinations(range(len(frames)), 2):
        factors = factorint(abs(intersection([frames[i], frames[j]]).det()))
        pair_factors[i, j] = factors
    return pair_factors


def test_cubic(frames):
    dimension = 3
    assert all(frame.T * frame == eye(dimension) for frame in frames)
    count = len(frames)
    actual = intersection(frames)
    quotient = integer_matrix(frames[0].T * actual)
    smith = smith_normal_form(quotient, domain=ZZ)
    actual_factors = [factorint(abs(smith[i, i])) for i in reversed(range(dimension))]
    pairs = pair_table(frames)
    primes = {prime for factors in pairs.values() for prime in factors}
    assert primes == {prime for factors in actual_factors for prime in factors}
    assert 2 not in primes
    for p in primes:
        def distance(i, j):
            return pairs.get(tuple(sorted((i, j))), {}).get(p, 0)

        def tripod(i, j, k):
            perimeter = distance(i, j) + distance(j, k) + distance(k, i)
            assert perimeter % 2 == 0
            return perimeter // 2

        one = max(distance(0, i) for i in range(count))
        two = max(tripod(0, i, j) for i, j in product(range(count), repeat=2))
        three = max(tripod(*triple) for triple in combinations_with_replacement(range(count), 3))
        assert [one, two-one, three-two] == [factors.get(p, 0) for factors in actual_factors]


def test_four_dimensional_witness():
    numerators = [(-1, 2, 2, 0), (-1, 2, -2, 0), (-1, -2, 2, 0)]
    left = [left_multiplication(q)/3 for q in numerators]
    inner = [diag(1, conjugation(q)) for q in numerators]
    for depth in (1, 2, 3):
        left_power = [frame**depth for frame in left]
        inner_power = [frame**depth for frame in inner]
        assert all(frame.det() == 1 and frame.T * frame == eye(4)
                   for frame in left_power + inner_power)
        assert pair_table(left_power) == pair_table(inner_power) == {
            pair: {3: 4*depth} for pair in combinations(range(3), 2)
        }
        assert intersection(left_power) == (3**depth)*eye(4)
        assert intersection(inner_power) == diag(1, *([3**(2*depth)] * 3))


if __name__ == "__main__":
    q_examples = [(1, 1, 1, 0), (1, 1, -1, 0), (1, -1, 1, 0), (1, 1, 0, 0)]
    choices = [conjugation(q) for q in q_examples]
    test_cubic(choices)
    test_cubic([eye(3)] + choices)
    test_cubic([eye(3)] + [m**3 for m in choices])
    test_cubic([eye(3), choices[0]**2, choices[1], choices[2]])
    rng = Random(20261126)
    for _ in range(30):
        count = rng.randrange(2, 7)
        qs = [tuple(rng.randint(1, 5) for _ in range(4)) for _ in range(count)]
        test_cubic([conjugation(q) for q in qs])
    print("34 cubic families: prime-by-prime tripods and full Smith type match exact normal forms.")
    test_four_dimensional_witness()
    print("Dimension four: all pair indices are 81, but the joint indices are 81 and 729.")
