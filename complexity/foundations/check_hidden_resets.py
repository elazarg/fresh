"""FC30/33. Exact forward laws, cut sums and compressed local views."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def rows(k):
    strings = []
    used = set()
    for _ in range(k-1):
        x = 0
        while x in strings or (strings and x ^ strings[-1] in used):
            x += 1
        if strings:
            used.add(x ^ strings[-1])
        strings.append(x)
    return [1]+[2+4*x for x in strings]


def local(k):
    v = rows(k)
    n = 1 << max(v).bit_length()
    assert n < 16*k
    edges = [{j, (j+1) % k} for j in range(k)]
    for a, b in product(edges, repeat=2):
        subset = sorted(a | b | {0})
        # Check the whole projection on every pair of neighborhoods.
        view = Counter(tuple((x & v[j]).bit_count() % 2 for j in subset)
                       for x in range(n))
        assert len(view) == 1 << len(subset) and len(set(view.values())) == 1


def bit(x, j):
    return x >> j & 1


def clock(i, k, s, z):
    if i == k and i % 2:
        return s, z
    j = (i-1)//2
    r = (j//5) % (k.bit_length())
    if bit(z, 0) != bit(z, r):
        z ^= 1 | (1 << r)
    return (j-s) % 5, z


def reading(x, s, z, enabled):
    return (bit(x, 0), 1, 0, 0, bit(z, 0))[s] if enabled else 0


def expected(i, k, word, start):
    if i == 0 or i == k:
        return start ^ (i == k)
    if i % 2 == 0:
        return None
    j = (i-1)//2
    return (None, 1, 0, 0, bit(word, (j//5) % k.bit_length()))[j % 5]


def obligations(k):
    # Only list assignments on unknown letters actually tested.
    return product(range(1 << min(k.bit_length(), k//10)), range(2))


def next_ring(x, i, k, twist):
    a, b = i-1, i % k
    if bit(x, a) ^ bit(x, b) ^ (twist and i == k):
        x ^= (1 << a) | (1 << b)
    return x


def forward(k, twist, p, D, redraw):
    """Enumerate the entire machine, filtering each reading. Integer weights."""
    seeds = list(product(range(1 << k), range(5), range(1 << k.bit_length()), range(2)))
    initial = {u: 1 if u[-1] else D-1 for u in seeds}
    mass = sum(initial.values())
    num, den = p.numerator, p.denominator
    total = 0
    for word, start in obligations(k):
        counts = {u: initial[u] for u in seeds if reading(*u) == start}
        for i in range(1, k+1):
            # The intended permutation can be followed by a uniform
            # draw on all off-edge bits, computed via a marginal.
            mask = ((1 << (i-1)) | (1 << (i % k))) if redraw else (1 << k)-1
            copies = 1 << (k-mask.bit_count())
            moved = Counter()
            for (x, s, z, enabled), amount in counts.items():
                y = next_ring(x, i, k, twist)
                moved[y & mask, *clock(i, k, s, z), enabled] += amount
            lost = sum(counts.values())*(den-num)
            want = expected(i, k, word, start)
            counts = {}
            for u in seeds:
                if want is not None and reading(*u) != want:
                    continue
                x, s, z, enabled = u
                counts[u] = (mass//copies)*num*moved[x & mask, s, z, enabled]+lost*initial[u]
        total += sum(counts.values())
    return Fraction(total, mass*(den*mass)**k)


def piece(k, twist, D, word, start, left, right):
    """Independent constant-offset computation for a reset-free interval.

    Only the two endpoints can inspect the same ring bit. The other odd
    readings inspect distinct fresh bits in the redraw model.
    """
    count = 0
    d = k.bit_length()
    for s, z, enabled in product(range(5), range(1 << d), range(2)):
        weight = Fraction(1 if enabled else D-1)
        for i in range(left, right+1):
            want = expected(i, k, word, start)
            if want is None:
                continue
            j = (i-1)//2
            odd = i % 2 and i != k
            phase = (j-s) % 5 if odd else s
            digit = bit(z, (j//5) % d if odd else 0)
            if enabled and phase == 0:
                if i == k and left == 0:
                    weight *= twist
                else:
                    weight /= 2
            elif want != (enabled and (phase == 1 or (phase == 4 and digit))):
                weight = 0
            if not weight:
                break
        count += weight
    return count / (D*5*(1 << d))


def cuts(k, twist, p, D):
    total = 0
    for word, start in obligations(k):
        blocks = {(a, b): piece(k, twist, D, word, start, a, b)
                  for a in range(k+1) for b in range(a, k+1)}
        for mask in range(1 << k):
            w = p**(k-mask.bit_count())*(1-p)**mask.bit_count()
            left = 0
            for i in range(k):
                if bit(mask, i):
                    w *= blocks[left, i]
                    left = i+1
            total += w*blocks[left, k]
    return total


def verify_code(k):
    # Test the repeated-letter condition beyond one period, even after
    # beginning in the middle of a pair with a virtual phase and word.
    d = k.bit_length()
    for s, z in product(range(5), range(1 << d)):
        t, word = s, z
        for i in range(1, k+1):
            t, word = clock(i, k, t, word)
            want = expected(i, k, z, 0)
            if s == 0 and i < k and want is not None:
                assert t and reading(0, t, word, True) == want
        assert (s, z) == (t, word)
    for s in range(1, 5):
        assert any((j-s) % 5 in (1, 2, 3) and (j == 1) != ((j-s) % 5 == 1)
                   for j in (1, 2, 3))
    for j in range(k//2):
        i = 2*j+1
        if j % 5 == 4:
            n = j//5 % d
            assert expected(i, k, 1 << n, 0) == 1


if __name__ == "__main__":
    for k in (*range(3, 13), 23, 41):
        local(k)
    for k in (3, 6, 11, 38, 95, 150):
        verify_code(k)
    for k in (3, 4, 5, 6, 7, 10, 11):
        p, D = Fraction(2, 3), 4
        values = [cuts(k, twist, p, D) for twist in range(2)]
        assert values[1]-values[0] == p**k/(5*D)
        if k <= 7:
            for t, exact in enumerate(values):
                assert exact == forward(k, t, p, D, True)
                # Before repeated letters are tested the unrefreshed
                # ring version has the same endpoint contrast, but not
                # necessarily the same accidental-match probabilities.
            assert forward(k, 1, p, D, False)-forward(k, 0, p, D, False) == p**k/(5*D)
    print("Hidden resets: forward laws and reset cuts agree, "
          "local views through k=41, repeated checks through k=150")
