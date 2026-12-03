from functools import lru_cache

@lru_cache(maxsize=None)
def nim_mul(a, b):
    if a < b: a, b = b, a
    if b == 0: return 0
    if b == 1: return a
    # find largest Fermat 2-power F = 2^(2^k) <= a
    k = 1
    while (1 << (2 * k)) <= a: k *= 2
    F = 1 << k            # F = 2^k with k a power of two, F <= a < F^2
    a1, a0 = a >> k, a & (F - 1)
    b1, b0 = b >> k, b & (F - 1)
    if b1 == 0:
        return (nim_mul(a1, b0) << k) ^ nim_mul(a0, b0)
    # (a1 F + a0)(b1 F + b0), F*F = F + F/2
    hh = nim_mul(a1, b1)
    cross = nim_mul(a1, b0) ^ nim_mul(a0, b1)
    return ((hh ^ cross) << k) ^ nim_mul(hh, F >> 1) ^ nim_mul(a0, b0)

def nim_inv(a, size=None):
    size = size or 256
    for b in range(1, 1 << 16):
        if nim_mul(a, b) == 1: return b

if __name__ == "__main__":
    assert nim_mul(2, 2) == 3 and nim_mul(2, 3) == 1 and nim_mul(4, 4) == 6 and nim_mul(16, 16) == 24
    import itertools, random
    for _ in range(2000):
        a, b, c = (random.randrange(256) for _ in range(3))
        assert nim_mul(a, nim_mul(b, c)) == nim_mul(nim_mul(a, b), c)
        assert nim_mul(a, b ^ c) == nim_mul(a, b) ^ nim_mul(a, c)
    print("nim ok")
