"""Enclose the stationary mean without truncating the actual job-size law.

P(S=2**j) = 2 / 3**(j+1), j >= 0.  Rate 3/8, and q0 = V = 1.
All proof bounds use rational arithmetic. Intermediate endpoints are rounded
outward to keep their representation small.
"""
from fractions import Fraction as F


RATE = F(3, 8)
MEAN = 2
LOAD = RATE * MEAN
GRID = 10**24


def down(x):
    return F(x * GRID // 1, GRID)


def up(x):
    return -down(-x)


def empty_chunk_bounds(depth):
    """Bounds for exp(-RATE*q) for q = 0,...,depth."""
    term = upper = F(1)
    for k in range(1, 21):
        term *= -RATE / k
        upper += term
    lower = upper + term * (-RATE / 21)
    result = [(F(1), F(1))]
    for _ in range(depth):
        lo, hi = result[-1]
        result.append((down(lo * lower), up(hi * upper)))
    return result


def list_parameters(q, atoms, empty):
    # The final chunk is in [1,q] on every omitted atom. The mean size,
    # including the full tail, gives E[J] = (MEAN - E[final_chunk]) / q.
    remaining_mass = F(1, 3**atoms)
    first = second = F(0)
    for j in range(atoms):
        probability = F(2, 3**(j + 1))
        final = 1 + (2**j - 1) % q
        first += probability * final
        second += probability * final**2
    min_chunks = (MEAN - first - q * remaining_mass) / q
    max_chunks = (MEAN - first - remaining_mass) / q
    # Zero is also a lower bound, even when using very few atoms.
    bounds = [
        (max(0, min_chunks), second + remaining_mass, 1 - empty[1]),
        (max_chunks, second + q*q*remaining_mass, 1 - empty[0]),
    ]
    for chunks, last_square, pause_probability in bounds:
        active = MEAN + chunks * pause_probability
        nonterminal_children = RATE * chunks * (q + pause_probability)
        list_wait = RATE * (last_square + chunks * (q*q + 2*q + pause_probability)) / 2
        yield active, nonterminal_children, list_wait


def enclose(depth, atoms):
    empty = empty_chunk_bounds(depth)
    family_cap = MEAN * (2 - LOAD) / (1 - LOAD)**2
    list_cap = RATE + family_cap * (RATE + RATE**2 / 2)
    cubic_series = (1 + 4*LOAD + LOAD**2) / (1 - LOAD)**4
    reward_cap = family_cap + (1 + MEAN) * list_cap * (depth + 2)**2 * cubic_series
    # Each pair contains family duration H and family response reward G.
    endpoints = [(F(0), F(0)), (family_cap, reward_cap)]
    for q in range(depth, 0, -1):
        next_endpoints = []
        for (h, g), (a, u, b), round_out in zip(
            endpoints, list_parameters(q, atoms, empty[q]), (down, up)
        ):
            m = RATE * a
            next_endpoints.append((
                round_out(a + m*h),
                round_out(a + b + (u + RATE*b)*h + m*g),
            ))
        endpoints = next_endpoints
    (h_lo, g_lo), (h_hi, g_hi) = endpoints
    return down(g_lo / (1 + RATE*h_hi)), up(g_hi / (1 + RATE*h_lo))


if __name__ == "__main__":
    lo, hi = enclose(depth=192, atoms=48)
    assert 0 < lo <= hi and hi - lo < F(1, 10**12)
    digits = 10**12
    print(f"stationary mean lies in [{lo*digits//1}, {-(-hi*digits//1)}] / {digits}")
