"""DT31. Count trees, unrestricted binary advice, and a finite witness."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import ceil


def sound_mass(fields, demand, errors, n, node=1):
    """Probability a walk ends without a certificate. Heap index of root is 1."""
    if node >= n:
        return F(demand == 1 and (node-n) in errors)
    left = fields[node-1]
    if left > demand:
        return F(0)
    return sum(F(d, demand)*sound_mass(fields, d, errors, n, child)
               for d, child in ((left, 2*node), (demand-left, 2*node+1)) if d)


def honest(errors, m, n):
    counts = [0]*(2*n)
    for i in sorted(errors)[:m]:
        counts[n+i] = 1
    for i in reversed(range(1, n)):
        counts[i] = counts[2*i]+counts[2*i+1]
    return tuple(counts[2*i] for i in range(1, n))


def trees():
    checked = 0
    for b in (1, 2):
        n = 1 << b
        for m, mask in product(range(1, n), range(1 << n)):
            errors = {i for i in range(n) if mask >> i & 1}
            if len(errors) >= m:
                assert sound_mass(honest(errors, m, n), m, errors, n) == 1
            for fields in product(range(2*n), repeat=n-1):
                prob = sound_mass(fields, m, errors, n)
                assert 0 <= prob <= min(1, F(len(errors), m))
                checked += 1
    print(checked, "demand, disagreement and field combinations passed.")


def advice_optimum(n, m, width):
    """Optimal mean cost on a uniform guide, allowing every binary partition.

    A guide question costs 1. Any other yes/no question costs width.
    A leaf needs a single address correct on its entire surviving set.
    Compute total cost over the surviving rows, then divide once.
    """
    if m == 1:
        # Exact identification of a uniform n-bit string takes n binary
        # answers on average by the prefix bound. Reading it attains n.
        return F(n)
    size = 1 << n
    full = (1 << size)-1
    balls = [sum(1 << x for x in range(size) if (r ^ x).bit_count() < m)
             for r in range(size)]
    columns = [sum(1 << x for x in range(size) if x >> j & 1)
               for j in range(n)]

    @cache
    def total(rows):
        if any(rows & ball == rows for ball in balls):
            return 0
        count = rows.bit_count()
        best = n*count
        for col in columns:
            x = rows & col
            if x and x != rows:
                best = min(best, count+total(x)+total(rows ^ x))
        if width*count >= best:
            return best
        # Any partition still needs two child solutions. Each child
        # outside a ball costs at least its number of surviving rows.
        capacity = balls[0].bit_count()
        if count > 2*capacity and width*count + count-capacity >= best:
            return best
        # All strict nonempty submasks, identifying complementary splits.
        x = (rows-1) & rows
        while x > (rows ^ x):
            best = min(best, width*count+total(x)+total(rows ^ x))
            x = (x-1) & rows
        return best

    return F(total(full), size)


def advice():
    tests = 0
    for n in range(1, 5):
        for m, w in product(range(1, n+1), range(1, 6)):
            result = advice_optimum(n, m, w)
            assert result >= n-2*m-F(n, 2*w)
            if m == 1:
                assert result == n
            tests += 1
    assert advice_optimum(3, 2, 1) == 1  # Majority chooses 000 or 111.
    print(tests, "optimal decision trees with unrestricted binary advice passed.")


def finite():
    b, w = 26, 16
    n = 1 << b
    m, d0, t = 17*n//128, 33*n//256, 34*b
    s = F(m-d0, m)
    assert 0 < s < 1 and t*s == b
    p = F(7*n, 64)/(d0-F(n, 8))**2
    h = 3*(w*b*(b+1)+1)
    assert (1-s)**t <= F(1, n)
    a = n+3*w+h*(1/s+t*p)+(3*n+3*w+h)*(p+F(1, n))
    replacement = F(3, 2)*(n-2*m-F(n, 2*w))
    assert ceil(a) == 68279371 and replacement == 70778880
    assert replacement-a > 2_499_509
    print("A at most", a, "B at least", replacement, "strict reversal.")


if __name__ == "__main__":
    trees()
    advice()
    finite()
