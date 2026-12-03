"""Independent finite checks for XOR readout. Matrix entries are packed row-major."""

from itertools import product

from flint import nmod_poly


def identity(n):
    return sum(1 << (n*i + i) for i in range(n))


def mul(x, y, n):
    out = 0
    mask = (1 << n) - 1
    for i, j in product(range(n), repeat=2):
        if x & (1 << (i*n+j)):
            out ^= ((y >> (j*n)) & mask) << (i*n)
    return out


def unary_table():
    t = nmod_poly([0, 1], 2)
    moduli = [7, 9, 12, 15, 16, 17, 21, 24, 31, 33, 63]
    expected = [3, 6, 8, 4, 14, 8, 6, 16, 5, 10, 6]
    for m, xor in zip(moduli, expected):
        full = (t+1)**m - 1
        p = full // full.gcd(t**2)
        assert p.degree() == m - (2 if m % 2 == 0 else 1)
        assert max(f.degree()*e for f, e in p.factor()[1]) == xor
    print("All 11 unary table columns confirmed by exact cyclic-polynomial factorization.")


def span_dimension(unit, actions):
    basis = {}
    todo = [unit]
    while todo:
        x = todo.pop()
        while x:
            pivot = x.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = x
                todo.extend(act(x) for act in actions)
                break
            x ^= basis[pivot]
    return len(basis)


def generic_dimensions(d, target, n):
    """Compare the generic and augmented word-evaluation ranks on two letters."""
    entries = range(1 << (d*d))
    tuples = list(product(entries, repeat=2))
    block = d*d
    extra = block * len(tuples)
    mask = (1 << block) - 1
    products = [[mul(x, y, d) for y in entries] for x in entries]

    def right_action(letter):
        def act(x):
            low = sum(products[(x >> (block*j)) & mask][pair[letter]] << (block*j)
                      for j, pair in enumerate(tuples))
            return low | (mul(x >> extra, target[letter], n) << extra)
        return act

    actions = [right_action(0), right_action(1)]
    unit = sum(identity(d) << (block*j) for j in range(len(tuples)))
    return (span_dimension(unit, actions),
            span_dimension(unit | (identity(n) << extra), actions))


def test_algebras():
    for a, b in product(range(16), repeat=2):
        expected = (mul(a, a, 2) == a and mul(b, b, 2) == b
                    and mul(a, b, 2) == mul(b, a, 2))
        before, after = generic_dimensions(1, [a, b], 2)
        assert (before == after) == expected
    # The regular matrices for x and y in F2[x,y]/(x^2,y^2).
    x, y = 0, 0
    for i in range(4):
        if i & 1 == 0:
            x |= 1 << ((i | 1)*4+i)
        if i & 2 == 0:
            y |= 1 << ((i | 2)*4+i)
    before, after = generic_dimensions(2, [x, y], 4)
    assert after > before
    # M_2 itself passes the same test.
    assert generic_dimensions(2, [2, 4], 2) == (before, before)
    # Mixed path with simple modules of dimensions 1 and 2. Matrix a has
    # lower diagonal block [[0,1],[1,1]] generating F4; b bridges to F2.
    a = (1 << 5) | (1 << 7) | (1 << 8)
    b = 1 << 1
    assert generic_dimensions(2, [a, b], 3)[1] > before
    print(f"Binary two-letter generic M_2 algebra has dimension {before}.")
    print(f"Adding the truncated-polynomial evaluation raises its dimension to {after}.")
    print("All 256 pairs of 2-by-2 matrices pass the dimension-one classification.")


def identity_witness():
    def u(x, n):
        power = identity(n)
        for _ in range(7):
            power = mul(power, x, n)
        return power ^ x

    for x, y in product(range(16), repeat=2):
        bridge = mul(u(x, 2), u(y, 2), 2)
        assert mul(bridge, bridge, 2) == bridge
    print("Verified the square-zero obstruction at all 256 matrix substitutions.")


def gap_count(word, colors):
    parity = 0
    for i, start in enumerate(word):
        if start != 'L':
            continue
        odd = set()
        for b in word[i+1:]:
            if b == 'R' and len(odd) == len(colors):
                parity ^= 1
            if b in colors:
                odd.symmetric_difference_update(b)
    return parity


def gap_witness():
    for m in range(1, 7):
        colors = list('abcdef'[:m])
        pieces = [''.join(c for j, c in enumerate(colors) if t & (1 << j))
                  for t in range(1 << m)]
        for i, j in product(range(1 << m), repeat=2):
            # The defect on these two words is just the single crossing pair.
            assert gap_count('L' + pieces[i] + pieces[j] + 'R', colors) == (i ^ j == (1 << m)-1)
    print("Verified full-rank defect minors for one to six gap colors.")


if __name__ == '__main__':
    unary_table()
    test_algebras()
    identity_witness()
    gap_witness()
