"""Check literal FFT rows against all univariate evaluations over small finite rings."""


def fft(coefficients, w, modulus):
    n = len(coefficients)
    if n == 1:
        return coefficients
    even = fft(coefficients[::2], w*w % modulus, modulus)
    odd = fft(coefficients[1::2], w*w % modulus, modulus)
    products = [(pow(w, r, modulus) * y) % modulus for r, y in enumerate(odd)]
    return [(x+y) % modulus for x, y in zip(even, products)] + [
        (x-y) % modulus for x, y in zip(even, products)
    ]


if __name__ == "__main__":
    cases = 0
    for modulus in range(2, 21):
        for n in (2, 4, 8, 16):
            evaluations = {tuple(pow(v, j, modulus) for j in range(n)): v for v in range(modulus)}
            for w in range(modulus):
                columns = [fft([int(i == j) for i in range(n)], w, modulus) for j in range(n)]
                valid = pow(w, n//2, modulus) == modulus - 1
                for k, row in enumerate(zip(*columns)):
                    point = evaluations.get(row)
                    assert (point == pow(w, k, modulus)) == (valid or k == 0)
                    assert (point is not None) == (valid or k in (0, n//2))
                    cases += 1
    print(f"{cases} transform rows agree with every-point evaluation classification")
