"""Exact hidden-state checks for the two retained-output counters."""
from fractions import Fraction as F
from itertools import product

from check_debiaser import stationary


def matmul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def determinant(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j * v * determinant([row[:j] + row[j + 1:] for row in a[1:]])
               for j, v in enumerate(a[0]))


def literal_rates(kernel, sign):
    """Use the literal raw-pair update and a pending bit for the second filter."""
    n = len(kernel)
    states = list(product(range(n), (None, -1, 1)))
    indices = {state: i for i, state in enumerate(states)}
    prob = [[F(0) for _ in states] for _ in states]
    rates = [[F(0), F(0)] for _ in states]
    for i, (prev, pending) in enumerate(states):
        for u, v in product(range(n), repeat=2):
            weight = kernel[prev][u] * kernel[u][v]
            next_pending = pending
            if sign[u] != sign[v]:
                rates[i][0] += weight
                if pending is None:
                    next_pending = sign[u]
                else:
                    rates[i][1] += weight * (sign[u] != pending)
                    next_pending = None
            prob[i][indices[v, next_pending]] += weight
    pi = stationary(prob)
    return tuple(sum(q * r[k] for q, r in zip(pi, rates)) / 2 for k in (0, 1))


def hidden_kernel(x, h):
    """exp(generator * cadence), via the nilpotent exponential, in state coordinates."""
    g = (1, 1, -1, -1)
    u = (1, -1, 1, -1)
    w = tuple(i * j for i, j in zip(g, u))
    size = len(g)
    matrix = []
    for i in range(size):
        row = []
        for j in range(size):
            nilpotent = F(u[i] * g[j] + g[i] * w[j], size)
            squared = F(u[i] * w[j], size)
            row.append(F(1, size) + x * (int(i == j) - F(1, size) + h * nilpotent
                                         + h**2 * squared / 2))
        assert min(row) > 0 and sum(row) == 1
        matrix.append(row)
    return matrix


def joint(kernel, sign, power):
    n = len(sign)
    moment = F(0)
    for path in product(range(n), repeat=power):
        probability = F(1, n)
        value = 1
        for i in path:
            value *= sign[i]
        for i, j in zip(path, path[1:]):
            probability *= kernel[i][j]
        moment += value * probability
    return moment


def check():
    g = (1, 1, -1, -1)
    for x, h in product((F(1, 2), F(1, 3), F(1, 4)), (F(1, 8), F(1, 5), F(1, 4))):
        kernel = hidden_kernel(x, h)
        # Swap the two negative readout states to turn the kernel into its reverse.
        flip = (0, 1, 3, 2)
        assert all(kernel[flip[i]][flip[j]] == kernel[j][i] for i, j in product(range(4), repeat=2))
        power = kernel
        for k in range(1, 6):
            assert joint(power, g, 2) == x**k
            power = matmul(power, kernel)
        assert joint(kernel, g, 3) == h**2 * x**2
        assert joint(kernel, g, 4) == x**2 + h**4 * x**3 / 2
        r, r2 = literal_rates(kernel, g)
        z = r2 / r
        assert r == (1 - x) / 4 and z > (1 - 2*r) / (3 - 4*r)
        consistent = [[p if g[i] == g[j] else 0 for j, p in enumerate(row)]
                      for i, row in enumerate(kernel)]
        miss = matmul(consistent, kernel)
        d = determinant([[int(i == j) - value for j, value in enumerate(row)]
                         for i, row in enumerate(miss)])
        excess = (1 + x) * h**4 * x**3 * (1 - x)**2 / (32 * (2 + x) * d)
        assert z == (1 + x) / (2 * (2 + x)) + excess
        if (x, h) == (F(1, 2), F(1, 4)):
            assert z == F(36791, 122626)
    row = tuple(F(p, 80) for p in (41, 27, 9, 3))
    ring = [[row[(j-i) % 4] for j in range(4)] for i in range(4)]
    r, r2 = literal_rates(ring, g)
    assert r == F(3, 20) and r2 / r == F(41, 132)
    assert r2 / r - (1 - 2*r) / (3 - 4*r) == F(5, 264)
    tri_row = tuple(F(j, 14) for j in (9, 4, 1))
    tri = [[tri_row[(j - i) % 3] for j in range(3)] for i in range(3)]
    r_tri, s_tri = literal_rates(tri, (1, -1, -1))
    assert r_tri == F(5, 42) and s_tri / r_tri == F(305, 1002)
    assert s_tri / r_tri - (1 - 2*r_tri) / (3 - 4*r_tri) == F(133, 53106)
    print('Three-state minimum witness: z = 305/1002, excess = 133/53106.')
    print('Nine exact continuous-time hidden models passed all moment and cascade checks.')
    print('Identical-spectrum example: z = 36791/122626, excess = 8/306565.')
    print('Bidirectional ring: z = 41/132, excess = 5/264.')


if __name__ == '__main__':
    check()
