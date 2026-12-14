"""TM54–56. Integer Fourier calculation on S3^2 and rational interpolation checks."""
from fractions import Fraction as F
from itertools import product
from math import factorial, isqrt
from random import Random

# S3 = C3 semidirect C2. The rotation is a noncentral commutator.
H = tuple(product(range(3), range(2)))
G = tuple(product(H, repeat=2))
U = tuple(product(range(2), repeat=2))
R = tuple(product(range(3), repeat=2))
identity = ((1, 0), (0, 1))
rotation = ((0, -1), (1, -1))
reflection = ((1, -1), (0, -1))


def mul(x, y):
    return tuple(((a+(-1)**b*c) % 3, b ^ d) for (a, b), (c, d) in zip(x, y))


def matmul(a, b):
    cols = list(zip(*b))
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in cols) for row in a)


def rep(i, x):
    a, b = x
    if i < 2:
        return (((-1)**(i*b),),)
    matrix = reflection if b else identity
    for _ in range(a):
        matrix = matmul(rotation, matrix)
    return matrix


def tensor(a, b):
    return tuple(tuple(x*y for x in v for y in w) for v in a for w in b)


def inv(x):
    return tuple(((-a*(-1)**b) % 3, b) for a, b in x)


def add(matrices, d):
    return tuple(tuple(sum(a[i][j] for a in matrices) for j in range(d)) for i in range(d))


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def boxes():
    # The integral basis is not orthonormal. Use rho(z^{-1}) for the adjoint.
    rho = {r: {x: tensor(rep(r[0], x[0]), rep(r[1], x[1])) for x in G} for r in R}
    for table in rho.values():
        for x, y in product(G, repeat=2):
            assert table[mul(x, y)] == matmul(table[x], table[y])
    rng = Random(5455)
    n = len(G)
    for _ in range(80):
        a, b, c = ([x for x in G if rng.randrange(2)] for _ in range(3))
        parts = {}
        for r, table in rho.items():
            d = len(table[G[0]])
            support = tuple(i for i, j in enumerate(r) if j == 2)
            sums = [add([table[x] for x in box], d) for box in (a, b, list(map(inv, c)))]
            norms = [trace(matmul(sums[i], add([table[inv(x)] for x in box], d)))
                     for i, box in enumerate((a, b, list(map(inv, c))))]
            assert min(norms) >= 0
            for u in U:
                shift = tuple((v, 0) for v in u)
                p = matmul(matmul(sums[0], sums[1]), matmul(table[shift], sums[2]))
                term = d*trace(p)
                assert term**2 <= d*d*norms[0]*norms[1]*norms[2]
                parts.setdefault(support, dict()).setdefault(u, 0)
                parts[support][u] += term
        for s, values in parts.items():
            for u in U:
                reduced = tuple(v if i in s else 0 for i, v in enumerate(u))
                assert values[u] == values[reduced]
        for u in U:
            shift = tuple((v, 0) for v in u)
            direct = sum(mul(mul(x, y), shift) in c for x in a for y in b)
            assert sum(v[u] for v in parts.values()) == n*direct
        # Square the weighted sum and compare using exact arithmetic in Q(sqrt(2)).
        maxima = {s: max(map(abs, values.values())) for s, values in parts.items()}
        even = maxima[()] + 2*maxima[(0, 1)]
        odd = maxima[(0,)] + maxima[(1,)]
        diff = n**3*len(a)*len(b)*len(c) - even**2 - 2*odd**2
        assert diff >= 0 and diff**2 >= 8*even**2*odd**2
    return 80*len(U)


def polynomials():
    eta = F(1, 3)+F(1, 32)
    assert eta*(F(8, 7)+F(4, 15)) < 1-eta
    for d in range(1, 61):
        nodes = [1]+[16*i*i for i in range(1, d+1)]
        weights = []
        for i, x in enumerate(nodes):
            w = F(1)
            for y in nodes:
                if x != y:
                    w *= F(y, y-x)
            if i:
                assert abs(w) == F(2*factorial(d)**2,
                                   (x-1)*factorial(d-i)*factorial(d+i))
            weights.append(w)
        assert sum(map(abs, weights)) <= F(8, 7)+F(4, 15)
        assert sum(weights) == 1 and sum(x**d*w for x, w in zip(nodes, weights)) == 0
    for n in range(2, 81):
        j = isqrt(4*n-1)+1
        values = []
        for t in range(n+1):
            x = 1+F(2*(1-t), n-1)
            prev, cur = 1, x
            for _ in range(j-1):
                prev, cur = cur, 2*x*cur-prev
            values.append(cur)
        assert values[0] > 27 and max(map(abs, values[1:])) == 1


if __name__ == "__main__":
    print("Exact S3 squared shifted box checks:", boxes())
    polynomials()
    print("Interpolation and Chebyshev checks passed")
