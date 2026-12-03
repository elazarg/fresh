"""Verify the first nonzero posterior term by direct polynomial enumeration."""

from fractions import Fraction
from math import comb


N = 4
WORDS = range(1 << N)


def subspaces():
    spaces = {frozenset([0])}
    for v in WORDS:
        spaces |= {space | {x ^ v for x in space} for space in spaces}
    return spaces


def noise_polynomial(distance):
    # The probability of this observation times 2**N, in powers of the channel bias.
    return tuple(sum((-1)**j * comb(distance, j) * comb(N - distance, degree - j)
                     for j in range(max(0, degree - N + distance), min(distance, degree) + 1))
                 for degree in range(N + 1))


KERNEL = [noise_polynomial(k) for k in range(N + 1)]


def posterior_parts(coset, observed):
    patterns = [(x ^ observed, KERNEL[(x ^ observed).bit_count()]) for x in coset]
    total = tuple(map(sum, zip(*(p for _, p in patterns))))
    correct = [tuple(sum(p[j] for changes, p in patterns if not (changes & (1 << i)))
                     for j in range(N + 1)) for i in range(N)]
    return total, correct


def coefficient_of_product(left, right, degree):
    return sum(left[i] * right[degree - i] for i in range(degree + 1))


def verify():
    spaces = subspaces()
    pairs = 0
    for space in spaces:
        source = [posterior_parts(space, u) for u in WORDS]
        unknown = set(WORDS) - space
        while unknown:
            shift = min(unknown)
            alternative = {x ^ shift for x in space}
            unknown -= alternative
            impossible = [mask for mask in WORDS
                          if not any((x & mask) == (shift & mask) for x in space)]
            d = min(mask.bit_count() for mask in impossible)
            minimal = [mask for mask in impossible if mask.bit_count() == d]
            dual = [h for h in WORDS if all((x & h).bit_count() % 2 == 0 for x in space)
                    and (shift & h).bit_count() % 2 == 1]
            assert d == min(h.bit_count() for h in dual)
            assert minimal == [h for h in dual if h.bit_count() == d]
            for u in WORDS:
                p, correct_p = source[u]
                q, correct_q = posterior_parts(alternative, u)
                for i in range(N):
                    expected = sum((-1)**((h & u).bit_count()) for h in minimal if h & (1 << i))
                    for k in range(d):
                        numerator = (coefficient_of_product(correct_p[i], q, k)
                                     - coefficient_of_product(correct_q[i], p, k))
                        assert numerator == (expected * p[0] * q[0] if k == d - 1 else 0)
            pairs += 1
    assert len(spaces) == 67
    print(f"Checked all {len(spaces)} four-bit spaces and their {pairs} distinct alternative "
          "cosets, at every proposed word and bit.")


def check_overlapping_laws():
    for t in range(1, N + 1):
        contrasts = [h for h in WORDS if h.bit_count() == t][:3]
        base = [5 + u % 5 for u in WORDS]
        changed = [base[u] + sum((-1)**((u & h).bit_count()) for h in contrasts)
                   for u in WORDS]
        assert min(changed) > 0 and sum(changed) == sum(base)
        # Repeated entries encode arbitrary integer weights in direct posterior enumeration.
        sources = [[u for u in WORDS for _ in range(w[u])] for w in (changed, base)]
        diff = {h: Fraction(sum((changed[u] - base[u]) * (-1)**((u & h).bit_count())
                                for u in WORDS), sum(base)) for h in WORDS}
        assert min(h.bit_count() for h in WORDS if diff[h]) == t
        observed_coeffs = {}
        for u in WORDS:
            (p, cp), (q, cq) = [posterior_parts(source, u) for source in sources]
            for i in range(N):
                for k in range(t):
                    num = coefficient_of_product(cp[i], q, k) - coefficient_of_product(cq[i], p, k)
                    if k < t - 1:
                        assert num == 0
                    else:
                        observed_coeffs[u, i] = Fraction(num, p[0] * q[0])
        for h in WORDS:
            if h.bit_count() == t:
                for i in range(N):
                    if h & (1 << i):
                        recovered = sum(observed_coeffs[u, i] * (-1)**((u & h).bit_count())
                                        for u in WORDS) * 2 / len(WORDS)
                        assert recovered == diff[h]
        mean_square = sum(v**2 for v in observed_coeffs.values()) / (N * len(WORDS))
        assert mean_square == Fraction(t, 4 * N) * sum(diff[h]**2 for h in contrasts)
    print("Overlapping laws at orders 1 through 4, coefficient recovery and mean square verified.")


if __name__ == "__main__":
    verify()
    check_overlapping_laws()
