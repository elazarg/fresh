"""Finite checks for ER15–ER17. No random simulation or external packages."""
from fractions import Fraction as F
from functools import cache
from itertools import permutations
from math import log


def log_bounds(z, terms=24):
    """Positive series for log(z), with a geometric tail bound."""
    assert z > 1
    t = (z-1)/(z+1)
    lower = 2*sum(t**(2*i+1)/(2*i+1) for i in range(terms))
    return lower, lower + 2*t**(2*terms+1)/((2*terms+1)*(1-t*t))


def four_letter_root():
    # At a root of lambda mu' - mu the tilt z determines p exactly.
    def bounds(z):
        l0, l1 = log_bounds(z)
        m0, m1 = log_bounds(2*(z+1)/(z+3))
        slope = 2*z/((z+1)*(z+3))
        u1, u2 = z/(z+3), z/(z+1)
        return slope*l0-m1, slope*l1-m0, (1-u1)/(1+2*(u2-u1))

    left = bounds(F('2.2753471'))
    right = bounds(F('2.2753472'))
    assert left[0] > 0 > right[1]
    assert F('0.372480') < right[2] < left[2] < F('0.372482')
    print("ER17: rational root bounds", float(right[2]), float(left[2]))


def ratios(m, k, z):
    return tuple(F(m*(z if i < k else 1), m-k+k*z) for i in range(m))


def parameters(m, z):
    """Choose rational z and solve for the error in the two-size regime."""
    u1 = F(z, m-1+z)
    u2 = F(2*z, m-2+2*z)
    p = (1-u1)/(1+(m-2)*(u2-u1))
    a = (m-2)*p
    assert 0 < a < 1
    # Order by posterior divergence, which differs from drift by c.
    dr = [sum(float(r)*log(r) for r in ratios(m, k, z))/m for k in (1, 2)]
    assert abs(dr[0]-dr[1]) > 1e-4
    return (p, 1, 1-a) if dr[0] < dr[1] else (p, 2, a)


@cache
def group(target, k, z, L):
    """Return the source, and the worst error contribution per request.

    Work in input coordinates before renaming. For each actual letter,
    enumerate all renamings and the common swap threshold intervals.
    """
    m = len(target)
    r = ratios(m, k, z)
    b = max(F(0), target[-1] - L*(target[0]-target[-1]))
    src = tuple(v+b*(u-1) for v, u in zip(target, r))
    assert min(src) > 0 and sum(src) == sum(target)
    sheets = [frozenset((i+j) % m for j in range(k)) for i in range(m)]
    w = b*(r[0]-r[-1])
    laws = []
    partial = False
    for x in range(m):
        # Enumerate the permutation mixture itself, not just its mean formula.
        losing = [i for i in range(k) if x not in sheets[i]]
        gaining = [i for i in range(k, m) if x in sheets[i]]
        assert len(losing) == len(gaining)
        swaps = [(i, j, w/(src[i]-src[j])) for i, j in zip(losing, gaining) if w]
        partial |= any(0 < t < 1 for _, _, t in swaps)
        cuts = sorted({F(0), F(1)} | {t for _, _, t in swaps})
        law = [F(0)]*m
        for low, high in zip(cuts, cuts[1:]):
            perm = list(range(m))
            for i, j, t in swaps:
                if low < t:
                    perm[i], perm[j] = perm[j], perm[i]
            assert sorted(perm) == list(range(m))
            for i, j in enumerate(perm):
                law[j] += (high-low)*src[i]
        laws.append(law)
    # For every fresh letter, its index after uniform renaming is uniform.
    assert tuple(sum(col)/m for col in zip(*laws)) == target
    errors = [[F(0)]*m for _ in range(m)]
    perms = list(permutations(range(m)))
    for rename in perms:
        for x in range(m):
            law = laws[rename[x]]
            for q in range(m):
                errors[x][q] += sum(law[i] for i in range(m)
                                    if (rename[q] in sheets[i]) != (q == x))
    miss = errors[0][0]
    false = errors[0][1]
    for x in range(m):
        for q in range(m):
            assert errors[x][q] == (miss if q == x else false)
    return src, miss/len(perms), false/len(perms), partial


def machine(m, z, width, n, L, quarter=False):
    p, negative, theta = parameters(m, z)
    if quarter:
        # A nearby rational tilt gives slack at the original error target.
        assert (m, z, negative) == (3, 5, 2)
        p = theta = F(1, 4)
    target = [F(1, width)] * width
    correction = F(0)
    partial = 0
    for _ in range(n):
        target.sort(reverse=True)
        src = []
        mass = miss = false = F(0)
        for i in range(0, width, m):
            k = negative if mass < theta else 3-negative
            block = tuple(target[i:i+m])
            old, err1, err2, split = group(block, k, z, L)
            mass += sum(block)
            src.extend(old)
            miss += err1
            false += err2
            partial += split
        assert sum(src) == mass == 1
        error = max(miss, false)
        # Minimum probability of storing the current letter exactly.
        beta = max(F(0), 1-p/error)
        assert (1-beta)*error <= p
        correction += beta
        target = src
    assert 0 < correction <= 1 and partial
    print(f"ER15: m={m}, z={z}, p={p}, {width} slots × {n} ticks,"
          f" {partial} groups with partial swaps, correction mass {float(correction):.6g}")


def centered():
    # Check the centered comparison on two different zero-mean score laws.
    laws = [[(-1, F(1, 2)), (1, F(1, 2))], [(-1, F(2, 3)), (2, F(1, 3))]]
    assert all(sum(y*p for y, p in row) == 0 for row in laws)
    def potential(t, x):
        return t**(-0.03)/(1+x*x/(12*t))
    for s in range(10000, 10100):
        for x in range(-2000, 2001, 17):
            for row in laws:
                value = sum(p*potential(s-1, x+y) for y, p in row)
                assert value < potential(s, x)
    print("ER16: discrete potential for two centered laws with distinct variances")


if __name__ == "__main__":
    four_letter_root()
    machine(3, 4, 3*1024, 9, 16)
    machine(3, 5, 3*1024, 9, 8, quarter=True)
    machine(4, 2, 4*1024, 9, 16)
    machine(4, 3, 4*1024, 9, 16)
    centered()
