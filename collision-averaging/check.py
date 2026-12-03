"""Direct meeting matrices, with integer heat counts and a numerical singular-value check."""
from itertools import product
from math import cos, isclose, pi, sin

import numpy as np


def heat_counts(p, frames, source):
    # Numerators with a common denominator 2**len(frames), including idle sites.
    counts = [int(x == source) for x in range(p)]
    for center in frames:
        counts = [counts[x] + counts[(2 * center - x) % p] for x in range(p)]
    return counts


def direct_norm(p, frames):
    matrix = np.array([heat_counts(p, frames, source) for source in range(p)], dtype=float)
    centered = matrix / 2**len(frames) - 1 / p
    return np.linalg.svd(centered, compute_uv=False)[0]


def geometric_frames(p, steps):
    frames = [0]
    delta = 1
    for _ in range(steps):
        frames.append((frames[-1] + delta) % p)
        delta = (-2 * delta) % p
    return frames


def attains_bound(p, frames):
    # The initial center is fixed by the first meeting. Its exact output recovers
    # the whole moving-frame convolution kernel, centered at the final frame.
    steps = len(frames) - 1
    counts = heat_counts(p, frames, frames[0])
    for sign in (-1, 1):
        if all(p * value == 2 * (2**steps - sign + sign*p*(x == frames[-1]))
               for x, value in enumerate(counts)):
            return True
    return False


def check_small(p, steps):
    optimum = 2**(-steps)
    admissible = (2**steps % p) in (1, p-1)
    clean_count = 0
    best_loss = float('inf')
    for tail in product(range(p), repeat=steps):
        frames = (0,) + tail
        rho = direct_norm(p, frames)
        assert rho >= optimum - 1e-12
        flat = attains_bound(p, frames)
        assert flat == isclose(rho, optimum, abs_tol=1e-12)
        if flat:
            clean_count += 1
            damaged = max(direct_norm(p, frames[:i] + frames[i+1:]) for i in range(steps+1))
            best_loss = min(best_loss, damaged)
    assert bool(clean_count) == admissible
    if admissible:
        assert isclose(best_loss, optimum / sin(pi/(2*p)), abs_tol=1e-12)
    print(f'p={p}, D={steps}: {p**steps} schedules (first frame zero), {clean_count} flat')


if __name__ == '__main__':
    for p, max_steps in ((3, 4), (5, 4), (7, 4)):
        for steps in range(1, max_steps + 1):
            check_small(p, steps)
    for p, steps in ((7, 3), (11, 5), (17, 4), (31, 5)):
        frames = geometric_frames(p, steps)
        assert attains_bound(p, frames)
        for i in range(len(frames)):
            rho = direct_norm(p, frames[:i] + frames[i+1:])
            assert isclose(rho, 2**(-steps) / sin(pi/(2*p)), abs_tol=1e-12)
    phases = geometric_frames(17, 4)
    counts = heat_counts(17, phases, 0)
    assert counts == [0 if x == 12 else 2 for x in range(17)]
    for p in (3, 5, 7, 11, 17, 31, 101):
        zigzag = [0] + [x % p for m in range(1, (p+1)//2) for x in (-m, m)]
        assert len(set(zigzag)) == p and attains_bound(p, zigzag)
        natural = direct_norm(p, list(range(p)))
        assert isclose(natural, cos(pi/p)**(p-1), abs_tol=1e-12)
    print('17-site cold particle and seven complete round-robin sweeps verified')
