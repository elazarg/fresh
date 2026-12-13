"""Exact checks for XB3–XB5. Run from any directory with python-flint."""
from fractions import Fraction as F

from flint import fmpq_poly

from check import rejection_count


def bits(k, n):
    """First n digits with a dummy digit zero at index zero."""
    b = [0] * (n + 1)
    for i in range(k + 2, n + 1):
        b[i] = b[(i - k) // 2] ^ ((i - k) % 2)
    return b


def rounded(k, m):
    b = bits(k, m + 1)
    return sum(b[i] << (m - i) for i in range(1, m + 1)) + b[m + 1]


def check_profiles():
    for d in range(2, 17):
        n = 1 << d
        # Both counts are on the same denominator n^3.
        counts = [(n * rejection_count(n, t, 3), rejection_count(n, t, 4))
                  for t in range(n // 2 + 1)]
        for k in range(16):
            odds = (1 << (k + 1)) - 2
            profile = [odds * three + four for three, four in counts]
            peak = max(profile)
            t = n // 4 - rounded(k, d - 2)
            assert {i for i, r in enumerate(profile) if r == peak} == {t, n // 2 - t}
    print("XB3: all peak distances, d=2..16 and k=0..15")


def series(k, n):
    """Direct enumeration of single digits and ordered pairs, mod z^(n+1)."""
    b = bits(k, n)
    g, a = [0] * (n + 1), [0] * (n + 1)
    for i in range(k + 1, n + 1):
        g[i] = 1 - 2 * b[i - k]
        for j in range(k + 1, min(i, (n - i) // 2 + 1)):
            a[i + 2*j] += g[i] * g[j]
    return fmpq_poly(g), fmpq_poly(a)


def check_series():
    z = fmpq_poly([0, 1])
    n = 200
    for k in range(16):
        g, a = series(k, n)
        r = sum(z**i for i in range(k + 1, 2*k + 2))
        pairs = sum(z**(i + 2*j) for i in range(k + 1, 2*k + 2)
                    for j in range(k + 1, i))
        # Clear 1-z^6 in the recursion for V.
        b_num = (1-z) * ((1-z**6)*pairs - z**(6*k+7)) + (1-z**6)*r*r/2
        v = (1-z)*a - g*g/2 + r*g
        assert (g - (1-z)*g(z*z) - r).truncate(n+1) == 0
        assert ((1-z**6)*(v - (1-z)**2*v(z*z)) - b_num).truncate(n+1) == 0
        if k == 0:
            b0 = b_num
        else:
            diff, remainder = divmod(b_num - b0, 1-z**6)
            assert not remainder and diff.degree() == 6*k + 2
            assert list(diff)[-2:] == [2, -2]
            assert list(r)[-2:] == [1, 1]
    print("XB4: Mahler recursions through z^200 and leading terms, k=0..15")


def check_area():
    for k in range(16):
        n = 128
        b = bits(k, n)
        if k == 0:
            assert all(b[i] == 1 - i.bit_count() % 2 for i in range(1, n + 1))
        y = prefix = area = signed = pairs = F(0)
        for i, bit in enumerate(b[1:], 1):
            h = F(1, 2**i)
            y += bit*h
            area += bit*h*(prefix + h*h/6)
            prefix += bit*h*h
            pairs += (1 - 2*bit)*h*signed
            signed += (1 - 2*bit)*h*h
        # Extend the finite binary fraction by zeros, hence signs +1.
        # The ordered pairs straddling the cut add h*signed.
        pairs += h*signed + h**3/7
        assert area == F(1, 21) - (1 - 2*y)/12 + pairs/4
        lam = F(1, 2**k)
        p = lam/(2-lam)
        assert abs(y - lam*(F(1, 6) + prefix/2)) < h
        value = F(3, 8) - F(3, 4)*(1+p)*(y*y/2 - lam*(y/6 + area/2))
        size = 2**(n+2)
        t = int(size*(1-y)/4)
        assert value == ((1-p)*size*rejection_count(size, t, 3)
                         + p*rejection_count(size, t, 4))/size**3
        if k < 4:
            print(f"XB3/4: p={p}, s≈{float((1-y)/4):.15f}, r≈{float(value):.15f}")


def threshold(l, m):
    count = 1 << m
    digits = sum(((l >> i) & 1) << (2*i) for i in range(m))
    return F(6*count*(2*l+1), 2*count**2 + 6*digits + 1)


def descend(lam, depth):
    cells = [0]
    for m in range(depth):
        children = []
        for l in cells:
            split = threshold(l, m)
            if lam <= split:
                children.append(2*l)
            if lam >= split:
                children.append(2*l+1)
        cells = children
    return cells


def check_switches():
    assert descend(F(8, 11), 3) == [0, 1]
    for depth in range(1, 41):
        assert descend(F(20, 21), depth) == [(1 << depth)//6]
        for k in range(8):
            expected = int("".join(map(str, bits(k, depth)[1:])), 2)
            assert descend(F(1, 2**k), depth) == [expected]
    y, area = F(1, 6), F(1, 360) - F(9, 10*504)
    assert area == F(1, 1008)
    assert F(3, 8) - F(3, 4)*F(21, 11)*(y*y/2 - F(20, 21)*(y/6 + area/2)) == F(485, 1232)

    # Compare all reachable ties through depth 7 to the grid at d=13.
    n = 1 << 13
    counts = [(n * rejection_count(n, t, 3), rejection_count(n, t, 4))
              for t in range(n // 4 + 1)]
    ties = []
    resolved = 0
    for m in range(8):
        for l in range(1 << m):
            lam = threshold(l, m)
            assert lam.denominator % 2 and lam.numerator % (1 << (m+2)) == 1 << (m+1)
            if lam < 1 and descend(lam, m) == [l]:
                ties.append(lam)
                p = lam/(2-lam)
                profile = [(p.denominator-p.numerator)*a + p.numerator*b for a, b in counts]
                peak = max(profile)
                ys = [n//4 - i for i, r in enumerate(profile) if r == peak]
                center = (2*l+1) << (10-m)
                step, width = F(4, n), F(1, 2**m)
                split = 12*step <= lam*(width**2 + 2*step**2)
                assert (min(ys) < center < max(ys)) == split
                resolved += split
                assert set(ys) == {2*center - y for y in ys}
                assert len(descend(lam, 24)) == 2
    assert len(ties) == len(set(ties)) == 44
    assert resolved == 1
    print("XB5: 44 reachable switches through depth 7, only one resolved at d=13")


if __name__ == "__main__":
    check_profiles()
    check_series()
    check_area()
    check_switches()
