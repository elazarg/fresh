"""ER61. Test the cut inequalities directly on rational finite games."""
from fractions import Fraction as F
from functools import cache
from itertools import product


def value(w, prices, final=None):
    v = final or [F(0)]*(w+1)
    for price in reversed(prices):
        v = [max(price*r+(v[i-r]+v[i+r])/2 for r in range(min(i, w-i)+1))
             for i in range(w+1)]
    return v


@cache
def delayed(k, m):
    # Unnormalized flow. Inject enough new walks before each tick to
    # keep the active mass one. This is a mixture of single-start walks.
    x = [F(0)]*(k+1)
    total = F(0)
    for _ in range(m):
        fresh = 1-sum(x[1:k])
        assert fresh >= 0
        x[1] += fresh
        total += fresh
        y = [F(0)]*(k+1)
        y[0], y[k] = x[0], x[k]
        for i in range(1, k):
            y[i-1] += x[i]/2
            y[i+1] += x[i]/2
        x = y
    assert sum(x) == sum(i*z for i, z in enumerate(x)) == total
    assert sum(x[1:k]) <= 1 and total*(k-1) >= m
    assert k*x[k] >= total-k+1
    return total, x


def test(w, prefix, suffix):
    m, length = len(prefix), len(suffix)
    q = [i*(w-i) for i in range(w+1)]
    tail = value(w, suffix)
    scale = F(w-1)/value(w, prefix, tail)[1]
    v = [scale*z for z in tail]
    s, h = scale*sum(prefix), scale*sum(suffix)
    assert v[1] <= w-1 and s <= m+w*w and h <= length+w*w
    # Keep the actual final price sum so even suboptimal schedules work.
    assert all(length*v[i] >= (h-max(v))*q[i] for i in range(w+1))
    d = max(a-b for a, b in zip(q, v))
    if s+h >= m+length:
        assert 2*length*d <= w**4
    k = max(range(1, w//2+1), key=lambda j: v[j]/q[j])
    delta = max(F(0), v[k]/q[k]-1)
    if not delta:
        k = w
    assert k >= 2
    total, x = delayed(k, m)
    assert sum(z*q[i] for i, z in enumerate(x)) == total*(w-1)-m
    loss = sum(z*(q[i]-v[i]) for i, z in enumerate(x))
    assert s-m <= loss <= d-delta*(total-k+1)*(w-k)
    if m >= w*w:
        assert loss <= d-delta*(m-w*w)
    if m >= length+2*w*w:
        assert s+h-m-length <= d+h/(1+delta)-length
    return delta > 0


if __name__ == "__main__":
    count = expensive = long = 0
    for w in range(2, 10):
        for prices in product(range(3), repeat=5):
            if not any(prices):
                continue
            for cut in (1, 3, 4):
                expensive += test(w, prices[:cut], prices[cut:])
                count += 1
        for length in (1, w, w*w):
            m = length+2*w*w
            for left, right in ((1, 1), (0, 1), (1, 2), (2, 1)):
                expensive += test(w, [left]*m, [right]*length)
                count += 1
                long += 1
    assert expensive and long
    print("ER61 cuts", count, "interior excess", expensive, "long prefixes", long)
