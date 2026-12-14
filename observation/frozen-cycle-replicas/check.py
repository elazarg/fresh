"""Exact total variation for small frozen rings, with and without edge labels."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, factorial, prod


def multinomial(counts):
    return factorial(sum(counts)) // prod(factorial(n) for n in counts)


def labeled_tv(length, repeats, bias):
    plus = (1+bias)/2
    minus = (1-bias)/2
    effect = [sum(comb(n, i) * abs(plus**i * minus**(n-i) - minus**i * plus**(n-i))
                  for i in range(n+1))/2 for n in range(repeats+1)]
    answer = F(0)
    for labels in combinations_with_replacement(range(length), repeats):
        counts = Counter(labels)
        if len(counts) == length:
            answer += multinomial(counts.values()) * prod(effect[n] for n in counts.values())
    return answer / length**repeats


def hidden_tv(length, repeats, bias):
    # Enumerate actual spin configurations and then group the two configurations
    # with identical edge-product vectors, which have equal likelihood.
    spins = list(product((-1, 1), repeat=length))
    types = Counter(tuple(x[j]*x[(j+1) % length] for j in range(length)) for x in spins)
    assert all(m == 2 for m in types.values())
    edge_vectors = list(types)
    divisor = bias.denominator*length
    weights = [[divisor + bias.numerator * sum(b*x for b, x in zip(pattern, sample))
                for sample in edge_vectors] for pattern in spins]
    for row in weights:
        assert sum(row) == len(row)*divisor
        second = F(sum(x*x for x in row), len(row)*divisor**2)
        assert second**repeats == (1 + bias**2/length)**repeats

    difference = 0
    for samples in combinations_with_replacement(range(len(edge_vectors)), repeats):
        multiplicity = multinomial(Counter(samples).values())
        signed = sum(prod(pattern)*prod(row[j] for j in samples)
                     for pattern, row in zip(spins, weights))
        difference += multiplicity * abs(signed)
    return F(difference, 2**length * (divisor*len(edge_vectors))**repeats)


def main():
    checks = 0
    for length, max_repeats in ((3, 7), (4, 6), (5, 5)):
        bias = F(1, length+1)
        for repeats in range(1, max_repeats+1):
            hidden = hidden_tv(length, repeats, bias)
            lower = labeled_tv(length, repeats, bias/length)
            upper = labeled_tv(length, repeats, bias)
            assert lower <= hidden <= upper
            assert (hidden == 0) == (repeats < length)
            if repeats == length:
                assert upper == factorial(length) * (bias/length)**length
                print(f"L={length}, a={bias}, r=L: hidden TV {hidden}, labeled TV {upper}")
            checks += 1
    print(f"{checks} exact hidden-bond experiments verified, together with both labeled bounds.")


if __name__ == "__main__":
    main()
