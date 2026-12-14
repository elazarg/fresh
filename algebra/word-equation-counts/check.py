"""Exact linear-algebra certificates for the word-equation counting examples."""

from collections import Counter
from itertools import product
from math import prod

from sympy import Matrix, Poly, eye, symbols


F = range(3)
GL2 = [(a, b, c, d) for a, b, c, d in product(F, repeat=4) if (a*d - b*c) % 3]


def companion(coefficients):
    """Multiplication by x in the ascending power basis of F3[x]/(f)."""
    n = len(coefficients)
    matrix = Matrix.zeros(n)
    for j in range(n-1):
        matrix[j+1, j] = 1
    for i, value in enumerate(coefficients):
        matrix[i, n-1] = -value
    return matrix


def check_eight_variables():
    x = symbols("x")
    f = Poly(x**4+x+2, x, modulus=3)
    g = Poly(x**2+1, x, modulus=3)
    assert f.is_irreducible and g.is_irreducible
    plus = companion([2, 1, 0, 0])
    minus = Matrix.diag(companion([1, 0]), companion([1, 0]))
    assert Poly(plus.charpoly(x).as_expr(), x, modulus=3) == f
    assert Poly(minus.charpoly(x).as_expr(), x, modulus=3) == g**2
    for a, b in product(F, repeat=2):
        if (a, b) != (0, 0):
            for matrix in [plus, minus]:
                assert (a*eye(4) + b*matrix).det() % 3 != 0

    symmetries = []
    for a, b, c, d in GL2:
        numerator, denominator = c+d*x, a+b*x
        at_ratio = numerator**4 + numerator*denominator**3 + 2*denominator**4
        if Poly(at_ratio, x, modulus=3).rem(f).is_zero:
            symmetries.append((a, b, c, d))
    assert len(GL2) == 48 and len(symmetries) == 8
    assert len(symmetries)*81*(81**2-1) == 4_250_880
    print("Eight-variable witness: full-rank pencils and 4,250,880 excess invertible maps.")


def check_norm_blocks():
    x, y = symbols("x y")
    assert Poly(x**5-x+1, x, modulus=3).is_irreducible
    def coefficient_key(expression):
        poly = Poly(expression, x, y, modulus=3).monic()
        return tuple(int(poly.coeff_monomial(x**j*y**(5-j))) % 3 for j in range(6))

    records = {1: Counter(), 2: Counter()}
    actions = {1: [], 2: []}
    for a, b, c, d in GL2:
        sign = (a*d-b*c) % 3
        u, v = a*x+b*y, c*x+d*y
        # Norm(u+theta*v) for theta of minimal polynomial X^5-X+1.
        norm = coefficient_key(u**5-u*v**4-v**5)
        records[sign][norm] += 1
        actions[sign].append((a, b, c, d))
    assert not (records[1].keys() & records[2].keys())
    anchor = coefficient_key(x**5-x*y**4-y**5)
    for sign in [1, 2]:
        assert len(records[sign]) == 12 and set(records[sign].values()) == {2}
        records[sign][anchor] += 1
    assert max(records[1].values())*2 == 6 and max(records[2].values())*2 == 4

    for u, v in product(F, repeat=2):
        def images(sign):
            return Counter(((a*u+b*v) % 3, (c*u+d*v) % 3) for a,b,c,d in actions[sign])
        assert images(1) == images(2)
    print("All marked lines match for the order-five norm construction; global multiplicities differ.")

    # For s=4 verify a negative determinant completion on every hyperplane.
    vectors = list(product(F, repeat=4))
    normals = [n for n in vectors if next((x for x in n if x), 0) == 1]
    for normal in normals:
        first = normal.index(1)
        reflection = eye(4)
        for j in range(4):
            reflection[first, j] += normal[j]
        assert reflection.det() % 3 == 2
        for v in vectors:
            if sum(a*b for a,b in zip(normal,v)) % 3 == 0:
                assert all(x % 3 == 0 for x in reflection*Matrix(v) - Matrix(v))
    assert len(normals) == 40 and prod(3**4-3**j for j in range(4)) % 7 != 0
    print("Verified all 40 parameter hyperplanes for four-equation witnesses.")


def multiply(left, right):
    x, y, z = left
    a, b, c = right
    return ((x+a) % 3, (y+b) % 3, (z+c+2*(x*b-y*a)) % 3)


def direct_word(word, assignment):
    value = (0, 0, 0)
    for letter in word:
        item = assignment[abs(letter)-1]
        if letter < 0:
            item = tuple(-x for x in item)
        value = multiply(value, item)
    return value


def linear_and_exterior(word, variables):
    exponents = [0]*variables
    wedge = Counter()
    for letter in word:
        slot = abs(letter)-1
        sign = 1 if letter > 0 else -1
        for i in range(slot):
            wedge[i, slot] += 2*sign*exponents[i]
        for i in range(slot+1, variables):
            wedge[slot, i] -= 2*sign*exponents[i]
        exponents[slot] += sign
    return exponents, wedge


def reduced_count(words, variables):
    forms = [linear_and_exterior(word, variables) for word in words]
    rows = [row for row, _ in forms]
    relations = [c for c in product(F, repeat=len(rows))
                 if all(sum(ci*ri for ci, ri in zip(c, col)) % 3 == 0 for col in zip(*rows))]
    central_solutions = len(relations)*3**variables // 3**len(rows)
    result = 0
    for v in product(product(F, repeat=2), repeat=variables):
        if any(sum(a*vi[k] for a, vi in zip(row, v)) % 3 for row in rows for k in range(2)):
            continue
        offsets = [sum(w*(v[i][0]*v[j][1]-v[i][1]*v[j][0]) for (i,j),w in biv.items())
                   for _, biv in forms]
        if all(sum(a*b for a,b in zip(c,offsets)) % 3 == 0 for c in relations):
            result += central_solutions
    return result


def check_word_counts():
    comm = (1, 2, -1, -2)
    tests = [[comm], [(1, 2), (2, 1), comm], [(1, 2, 3), (3, 1, 2)],
             [comm, (2, 3, -2, -3)], [(2, 1, -2), (1,), (3, -1, -3, 1)]]
    group = list(product(F, repeat=3))
    for words in tests:
        variables = max(abs(i) for word in words for i in word)
        count = sum(all(direct_word(w, assignment) == (0, 0, 0) for w in words)
                    for assignment in product(group, repeat=variables))
        assert count == reduced_count(words, variables)
    print("Word-count reduction agrees with direct enumeration on five Heisenberg-group systems.")


if __name__ == "__main__":
    check_eight_variables()
    check_norm_blocks()
    check_word_counts()
