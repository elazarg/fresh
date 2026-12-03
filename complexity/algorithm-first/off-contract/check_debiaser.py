"""Compute exact output rates by running both pair filters inside a finite Markov chain."""
from fractions import Fraction as F
from itertools import product


def stationary(matrix):
    """Solve (P-transpose - I)x=0 with sum(x)=1 by exact elimination."""
    n = len(matrix)
    rows = [
        [matrix[j][i] - int(i == j) for j in range(n)] + [F(0)]
        for i in range(n - 1)
    ]
    rows.append([F(1)] * (n + 1))
    for i in range(n):
        pivot = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[pivot] = rows[pivot], rows[i]
        scale = rows[i][i]
        rows[i] = [x / scale for x in rows[i]]
        for j in range(n):
            if j != i:
                factor = rows[j][i]
                rows[j] = [x - factor * y for x, y in zip(rows[j], rows[i])]
    return [row[-1] for row in rows]


def direct_rates(a, b):
    trans = ((1 - a, a), (b, 1 - b))
    states = list(product((0, 1), (None, 0, 1)))
    matrix = [[F(0) for _ in states] for _ in states]
    rewards = [[F(0), F(0)] for _ in states]
    for i, (last, pending) in enumerate(states):
        for x, y in product((0, 1), repeat=2):
            weight = trans[last][x] * trans[x][y]
            new_pending = pending
            if x != y:
                rewards[i][0] += weight
                if pending is None:
                    new_pending = x
                else:
                    rewards[i][1] += weight * (pending != x)
                    new_pending = None
            matrix[i][states.index((y, new_pending))] += weight
    pi = stationary(matrix)
    return tuple(sum(p * r[j] for p, r in zip(pi, rewards)) / 2 for j in (0, 1))


def timing_law(a, b, pairs):
    """Probability of each keep/discard pattern, integrating out all output bits."""
    trans = ((1 - a, a), (b, 1 - b))
    states = {(0, 0): b / (a + b), (1, 0): a / (a + b)}
    for _ in range(pairs):
        updated = {}
        for (last, history), mass in states.items():
            for x, y in product((0, 1), repeat=2):
                key = (y, 2 * history + int(x != y))
                updated[key] = updated.get(key, 0) + mass * trans[last][x] * trans[x][y]
        states = updated
    return [states[0, h] + states[1, h] for h in range(2 ** pairs)]


def physical_counts():
    """Three independent telegraph spins at unit cadence, all binary readouts."""
    # Spin j has relaxation rate weight[j] * log(2). Its chance to switch
    # in an interval of length lag is (1 - 2**(-lag * weight[j])) / 2.
    weights = (1, 2, 4)
    states = range(8)
    kernels = []
    for lag in (1, 2, 3):
        flip = [(1 - F(1, 2 ** (lag * w))) / 2 for w in weights]
        kernel = []
        for mask in states:
            p = F(1)
            for j, switch in enumerate(flip):
                p *= switch if mask & (1 << j) else 1 - switch
            kernel.append(p)
        kernels.append(kernel)
    total = lumpable = 0
    for labeling in range(1, 255):
        bit = [(labeling >> x) & 1 for x in states]
        # Conditional probability of a kept pair, averaged over starting
        # state and divided by the two raw samples consumed per pair.
        cuts = [sum(bit[x] != bit[x ^ mask] for x in states) for mask in states]
        rates = [sum(p * n for p, n in zip(kernel, cuts)) / 16 for kernel in kernels]
        a, b, c = rates[0], rates[1] - rates[0], rates[2] - rates[1]
        determinant = a * c - b * b
        # Generator exit rates into the other observed class, in common units.
        exits = [sum(w for j, w in enumerate(weights) if bit[x] != bit[x ^ (1 << j)])
                 for x in states]
        autonomous = all(len({exits[x] for x in states if bit[x] == i}) == 1 for i in (0, 1))
        assert determinant >= 0 and (determinant == 0) == autonomous
        lumpable += autonomous
        total += 1
    print(f'{total} binary readouts of three telegraph spins: three-cadence equality for '
          f'exactly the {lumpable} with autonomous binary kinetics.')


def check():
    grid = sorted({F(i, d) for d in range(2, 9) for i in range(1, d)})
    for a, b in product(grid, repeat=2):
        r1, r2 = direct_rates(a, b)
        assert r1 == a * b / (a + b)
        ratio = r2 / r1
        assert ratio == (2 - a - b) / (2 * (3 - a - b))
        history = timing_law(a, b, 3)
        p_keep = 2 * r1
        for lag in (1, 2):
            joint = sum(weight for h, weight in enumerate(history)
                        if (h & 4) and (h & (4 >> lag)))
            s = a + b
            covariance = p_keep * (a - b) ** 2 * (1 - s) ** (2 * lag - 1) / (2 * s)
            assert joint - p_keep ** 2 == covariance
        inferred_sum = (2 - 6 * ratio) / (1 - 2 * ratio)
        assert inferred_sum == a + b and r1 * inferred_sum == a * b
    iid = (F(1, 4), F(3, 4))
    persistent = (F(3, 8), F(3, 8))
    assert timing_law(*iid, 8) == timing_law(*persistent, 8)
    assert direct_rates(*iid) == (F(3, 16), F(3, 64))
    assert direct_rates(*persistent) == (F(3, 16), F(5, 96))
    print(f'{len(grid) ** 2} exact cascades, inversions and pairs of timing covariances verified.')
    print('All 256 length-eight timing patterns agree for the two example sources.')


if __name__ == '__main__':
    check()
    physical_counts()
