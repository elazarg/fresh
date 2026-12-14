"""Finite exact checks for masked Fourier profiles, using Gaussian rationals."""

from collections import Counter
from itertools import combinations, product
from math import isqrt

from sympy import QQ_I


def conj(z):
    return QQ_I(z.x, -z.y)


def profile(signal, mask):
    wave = {k: a * mask[k] for k, a in signal.items()}
    return {
        lag: sum((a * conj(wave[k - lag]) for k, a in wave.items() if k - lag in wave),
                 QQ_I.zero)
        for lag in range(max(mask) - min(mask) + 1)
    }


def recover(aperture, masks, profiles):
    """Return all a_k/a_A, including zeros, using just the measured profiles."""
    flat = profiles[0]
    width = max(lag for lag in flat if flat[lag])
    outer_product = flat[width]
    candidates = [
        (a, a + width) for a in aperture if a + width in aperture
        and all(data[width] == outer_product * mask[a + width] * conj(mask[a])
                for mask, data in zip(masks, profiles))
    ]
    (left, right), = candidates
    u, v = [QQ_I.one], [QQ_I.one]

    def residual(j, mask, data):
        lag = width - j
        known = QQ_I.zero
        for k in range(1, j):
            lo, hi = left + k, left + k + lag
            if lo in aperture and hi in aperture:
                known += u[j - k] * v[k] * mask[hi] * conj(mask[lo])
        return data[lag] / outer_product - known

    for j in range(1, width):
        total = residual(j, masks[0], flat)
        if right - j not in aperture:
            x = QQ_I.zero
        elif left + j not in aperture:
            x = total
        else:
            for mask, data in zip(masks[1:], profiles[1:]):
                s = mask[right - j] * conj(mask[left])
                t = mask[right] * conj(mask[left + j])
                if s != t:
                    x = (residual(j, mask, data) - t * total) / (s - t)
                    break
            else:
                raise AssertionError("No separating mask")
        u.append(x)
        v.append(total - x)
    interior = next(j for j in range(1, width) if v[j])
    ratio = conj(v[interior]) / u[width - interior]
    left_norm = outer_product / ratio
    assert left_norm.y == 0 and left_norm.x > 0
    relative = {left: QQ_I.one}
    relative.update({k: ratio * u[right - k] for k in aperture if left < k <= right})
    return left_norm, {k: relative.get(k, QQ_I.zero) for k in aperture}


def check_recovery():
    count = 0
    for aperture in [tuple(range(-2, 5)), (-5, -3, -2, 0, 1, 4, 6)]:
        masks = [dict.fromkeys(aperture, QQ_I.one)]
        for s in aperture:
            masks.append({k: QQ_I(0, 1) if k == s else QQ_I.one for k in aperture})
        for size in range(3, len(aperture) + 1):
            for support in combinations(aperture, size):
                signal = {k: QQ_I((k % 4) - 2, (i % 3) + 1) for i, k in enumerate(support)}
                norm, relative = recover(aperture, masks, [profile(signal, m) for m in masks])
                left = signal[min(support)]
                assert norm == left * conj(left)
                assert all(relative[k] == signal.get(k, QQ_I.zero) / left for k in aperture)
                count += 1
    print(f"Recovered all coefficients and endpoint norms on {count} complex signals.")


def first_width(period):
    return min(a + period // a for a in range(1, isqrt(period) + 1) if period % a == 0)


def time_profile(signal, modulus):
    # Record the exact coefficient of each power of exp(-i*pi/q), at each lag.
    bins = Counter()
    for x, y in product(signal, repeat=2):
        bins[x - y, (x*x - y*y) % modulus] += signal[x] * signal[y]
    return bins


def check_widths():
    for period in range(1, 151):
        brute = next(d for d in range(2, period + 2)
                     if any(i * (d - i) % period == 0 for i in range(1, d)))
        assert brute == first_width(period)
    for period, width in [(100, 20), (101, 102), (2520, 101), (232792560, 30518)]:
        assert first_width(period) == width
    for i, j, denominators in [(45, 56, [5, 7, 8, 9]),
                               (15048, 15470, [5, 7, 9, 11, 13, 16, 17, 19])]:
        original, reflected = {0: 1, i: 1, i + j: 2}, {0: 2, j: 1, i + j: 1}
        for modulus in [1] + [2 * q for q in denominators]:
            assert time_profile(original, modulus) == time_profile(reflected, modulus)
        # At lag i each side has a single nonzero monomial. Different residues
        # at an additional primitive root certify distinguishability.
        def single_term(signal):
            return [(r, v) for (lag, r), v in time_profile(signal, 46).items() if lag == i]
        lhs, rhs = single_term(original), single_term(reflected)
        assert len(lhs) == len(rhs) == 1 and lhs[0][0] != rhs[0][0] and lhs[0][1] == rhs[0][1]
    print("Verified 150 first widths and both exact rational-time collisions.")


def check_quadratic_forms():
    def spacetime_profile(signal, energy):
        bins = Counter()
        for x, y in product(signal, repeat=2):
            bins[x[0]-y[0], x[1]-y[1], energy(*x)-energy(*y)] += signal[x] * signal[y]
        return bins

    a = {(0, 0): 1, (1, 0): 1, (1, 1): 2}
    b = {(0, 0): 2, (0, 1): 1, (1, 1): 1}
    for energy, equal in [(lambda x, y: x*x + y*y, True),
                          (lambda x, y: (x+y)**2 + y*y, False)]:
        assert (spacetime_profile(a, energy) == spacetime_profile(b, energy)) == equal
    print("Verified a two-dimensional collision at every isotropic propagation time.")


def check_phase_separation():
    for prime in [3, 5, 17, 31, 101]:
        for masks in range(1, 6):
            base = next(b for b in range(2, prime + 1) if b**masks >= prime)
            residues = [pow(base, j, prime) for j in range(masks)]
            def distance(k):
                return max(min(k*r % prime, -k*r % prime) for r in residues)
            margin = min(distance(k) for k in range(1, prime))
            assert 2 * base * margin >= prime
            if prime == 101 and masks == 4:
                assert margin == 21
    print("Verified deterministic separation at five primes for one to five masks.")


if __name__ == "__main__":
    check_recovery()
    check_widths()
    check_quadratic_forms()
    check_phase_separation()
