"""Check the genus-two scalar loci and least Frobenius twist over F_32."""

MODULUS = 0b100101  # X^5 + X^2 + 1
SIZE = 32


def multiply(a, b):
    answer = 0
    while b:
        if b & 1:
            answer ^= a
        b >>= 1
        a <<= 1
        if a & SIZE:
            a ^= MODULUS
    return answer


def power(a, exponent):
    value = 1
    while exponent:
        if exponent & 1:
            value = multiply(value, a)
        a = multiply(a, a)
        exponent >>= 1
    return value


def subspace_polynomial(space):
    coefficients = [1]
    for root in space:
        product = [0] * (len(coefficients) + 1)
        for i, c in enumerate(coefficients):
            product[i] ^= multiply(c, root)
            product[i + 1] ^= c
        coefficients = product
    return coefficients


def local_coefficient(t, polar_coefficients):
    # Cancel poles in descending order via y -> y + sqrt(c) u^(-j/2).
    remaining = [multiply(t, c) for c in polar_coefficients]
    for e in (4, 2):
        remaining[e // 2] ^= power(remaining[e], SIZE // 2)
    return remaining[1]


def shape(space):
    # Each normalization sends a nonzero vector to 1.
    return min(tuple(sorted(multiply(power(v, SIZE - 2), w) for w in space))
               for v in space if v)


def main():
    assert all(power(a, 31) == 1 for a in range(1, SIZE))
    for a in range(2, SIZE):
        v = power(a, SIZE - 2)
        w = power(a ^ 1, SIZE - 2)
        polar = subspace_polynomial([0, v, w, v ^ w])
        assert polar[3] == 0 and polar[4] == 1
        primitive = [t for t in range(SIZE) if local_coefficient(t, polar) == 0]
        assert len(primitive) == 4
        target = [power(t, 16) for t in primitive]
        costs = [4 << j for j in range(5)
                 if shape([power(t, 1 << j) for t in primitive]) == shape(target)]
        assert costs == [64]

        # Input z^16 attains this plane by direct reduction of its 64th-order pole.
        coeffs = {e * 16: power(c, 16) for e, c in enumerate(polar) if c}
        for t in range(SIZE):
            remaining = {e: multiply(t, c) for e, c in coeffs.items()}
            for e in (64, 32, 16, 8, 4, 2):
                remaining[e // 2] = remaining.get(e // 2, 0) ^ power(remaining.get(e, 0), 16)
            assert (remaining[1] == 0) == (t in target)
    print("30 marked abscissas, 960 degree-64 local reductions, minimum pole order 64")


if __name__ == "__main__":
    main()
