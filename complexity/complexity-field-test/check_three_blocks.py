"""TM47–50. Test the rank decomposition, trace identities and reversible constructions."""
from itertools import product
from random import Random


def dot(x, y):
    return (x & y).bit_count() & 1


def apply(rows, x):
    return sum(dot(row, x) << i for i, row in enumerate(rows))


def rank(rows):
    basis = {}
    for v in rows:
        while v and v.bit_length() in basis:
            v ^= basis[v.bit_length()]
        if v:
            basis[v.bit_length()] = v
    return len(basis)


def split(matrix):
    """Return masks b,a and a symmetric residual, M = S + sum b_i a_i^T."""
    n = len(matrix)
    s = list(matrix)
    b, a = [], []
    while True:
        sym = [v ^ apply(s, 1 << i) for i, v in enumerate(s)]
        if not any(sym):
            return b, a, s
        if not b:
            expected = rank(sym)
        i = next(i for i, row in enumerate(sym) if row)
        j = sym[i].bit_length()-1
        b.append(sym[i])
        a.append(sym[j])
        s = [row ^ (a[-1] if b[-1] >> k & 1 else 0) for k, row in enumerate(s)]
        assert 2*len(b) <= expected


def quadratic(s, x):
    value = 0
    for i, row in enumerate(s):
        if x >> i & 1:
            value += (row >> i & 1) + 2*dot(row >> (i+1), x >> (i+1))
    return value % 4


def check_forms():
    count = 0
    for n in range(1, 4):
        for m in product(range(1 << n), repeat=n):
            b, a, s = split(m)
            assert rank([v ^ apply(m, 1 << i) for i, v in enumerate(m)]) == 2*len(b)
            for x, y in product(range(1 << n), repeat=2):
                carry = (quadratic(s, x)+quadratic(s, y)-quadratic(s, x ^ y)) % 4
                assert carry == 2*dot(x, apply(s, y))
                assert dot(x, apply(m, y)) == (carry//2 ^ dot(apply(b, x), apply(a, y)))
                count += 1
    return count


def trace_test():
    # Evaluate tr(P_x P_y P_z^T) on basis vectors, including zero terms.
    for r in range(1, 3):
        d = 1 << r
        for a, b, c, e, f, g in product(range(d), repeat=6):
            trace = 0
            for u in range(d):
                if (u ^ c ^ a) == (u ^ f):
                    trace += (-1)**(dot(u, g) ^ dot(u, e) ^ dot(u ^ c, b))
            assert trace == (d*(-1)**dot(b, c) if (a ^ c, b ^ e) == (f, g) else 0)


def lane(path, b, a, v):
    """v is (x,y,z). The correction table contains only one-block products."""
    size = len(a)
    forms = list(a)
    for i in reversed(range(size)):
        for j in range(i+1, size):
            if path[i] != path[j+1]:
                forms[i] ^= forms[j]

    parity = register = 0
    for j in range(size+1):
        value = v[path[j]]
        if j:
            parity ^= register & dot(forms[j-1], value)
        if j < size:
            register ^= dot(b[j], value)

    # Expand the quadratic expression modulo z=x+y. For distinct blocks
    # the off-diagonal coefficients differ by a swap or agree exactly.
    local = [0]*3
    for i in range(size):
        for j in range(i, size):
            left, right = path[i], path[j+1]
            if left == right:
                blocks = [left]
            else:
                # X=(1,0), Y=(0,1), Z=(1,1). A reverse term is
                # interchangeable with a forward term plus all three locals.
                blocks = [k for k in (0, 1) if left != 1-k and right != 1-k]
                if left != 0 and right != 1:
                    blocks.extend(range(3))
            for k in blocks:
                local[k] ^= dot(b[i], v[k]) & dot(forms[j], v[k])
    return parity ^ local[0] ^ local[1] ^ local[2]


def itinerary_test():
    rng = Random(20261214)
    count = 0
    for length in range(3, 9):
        for path in product(range(3), repeat=length):
            if len(set(path)) < 3 or any(i == j for i, j in zip(path, path[1:])):
                continue
            for n in (4, 9, 18):
                matrix = [rng.getrandbits(n) for _ in range(n)]
                b, a, s = split(matrix)
                q = length-1
                for _ in range(8):
                    x, y = rng.getrandbits(n), rng.getrandbits(n)
                    v = x, y, x ^ y
                    carry = (quadratic(s, x)+quadratic(s, y)-quadratic(s, x ^ y)) % 4
                    ans = carry//2
                    for i in range(0, len(a), q):
                        ans ^= lane(path, b[i:i+q], a[i:i+q], v)
                    assert ans == dot(x, apply(matrix, y))
                    count += 1
    return count


def bit_order():
    for r in range(1, 5):
        half = (r+1)//2
        mask = (1 << half)-1
        for b, c, d in product(range(1 << r), repeat=3):
            f = b ^ d
            u = b & mask
            ans = dot(u, b >> half) ^ dot(u, c)
            u ^= c >> half
            ans ^= dot(u, d >> half) ^ dot(u, f >> half)
            assert ans == dot(b, c)
            for cut in range(r+1):
                low = (1 << cut)-1
                assert ans == dot(b, c & low) ^ dot(d ^ f, c & ~low)


if __name__ == "__main__":
    print("Bilinear identities:", check_forms())
    trace_test()
    print("Whole-block simulations:", itinerary_test())
    bit_order()
    print("Signed traces and binary ordering passed")
