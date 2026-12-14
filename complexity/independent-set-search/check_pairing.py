"""IS11–12. Integer checks of the weight argument and finite certificates."""
from math import isqrt

from check_wide import inverse as J, pooled, tri as D


def weight(x, P, n, s):
    """s times the weight in IS11."""
    if x > P:
        return s*P
    if 2*x > P:
        return s*P - weight(P-x, P, n, s)
    return min(x*s, n*max(0, x-n+s))


def check_weights():
    count = 0
    for P in range(2, 34):
        for n in range(1, P//2+1):
            for s in range(1, n+1):
                w = [weight(x, P, n, s) for x in range(P+2)]
                assert all(0 <= b-a <= n for a,b in zip(w, w[1:]))
                assert all(w[x]+w[P-x] == P*s for x in range(P+1))
                # Unbounded integer knapsack over all lists, including
                # overloaded lists through twice the batch capacity.
                best = [0]
                for t in range(1, 2*P+1):
                    best.append(max(w[x]+best[t-x] for x in range(1, min(t,P)+1)))
                    assert best[t] <= s*P+n*max(0, t-P)
                count += 1
    print(count, 'weight functions checked')


def pairing_count(d, p, n, e):
    """Directly assign touched parts by decreasing exponent."""
    remaining = set(range(n, d))
    labels = 1
    for m in range(d-1, n-1, -1):
        if m not in remaining:
            continue
        remaining.remove(m)
        labels += 1
        partner = p-e-m
        if partner in remaining:
            remaining.remove(partner)
            assert m+partner+e == p
    return labels


def certificate(k):
    assert k >= 3 and k % 2
    d = 2*k*(k+1)
    delay = D(k)
    width = 1+(d+k-1)//2
    cost = 2*d+delay-3*k
    assert pooled(d, delay, delay) == cost < D(d)
    # Achievability uses the pairing construction, counting the orbits
    # directly for smaller examples.
    for e in (0, 1):
        g = k-1-e
        p = d-1-g
        n = J(p+delay-D(g))
        assert n >= 1 and n <= p and d-n+p+delay == cost+e
        assert 1+(d+g+e+1)//2 <= width
        if k < 200:
            assert pairing_count(d, p, n, e) <= width

    # Equality at the unlimited-width optimum forces g-r = k-1 or k.
    winners = [j for j in range(k+1) if
               j+J(d-1-j+delay-D(j)) == 3*k-1]
    assert winners == [k-1, k]
    # At g = k+1 even the largest possible r = g-(k-1) fails.
    # Thereafter D(g) grows faster than r.
    assert D(k+1) > delay+2+1
    gaps = []
    for j in winners:
        for g in range(j, k+1):
            r = g-j
            n = 3*k-1-j
            p = d-1-g
            P = p-1
            A = delay-D(g)+r+1
            T = p+A-D(n)
            assert 0 <= T < p-(n-1) and 2*n <= P
            irregular = r+g+A+T+1
            delta = 2*T+A+r+1+irregular
            s = min(n, isqrt(delta)+1)
            # Multiply (5) by 2s to use integers throughout.
            lhs = s*P*(d+g+1-2*(width-1))
            rhs = 2*n*(s*s+delta)
            assert lhs > rhs, (k, j, g, lhs, rhs)
            gaps.append(lhs-rhs)
    print(f'k={k} d={d} delay={delay} W={width} costs={cost+1},{cost}'
          f' minimum certificate margin={min(gaps)}')


def check_crossing():
    count = 0
    for d in (256, 1024, 4096):
        delay = d//4
        for W in range(d//2-isqrt(d)//2, d//2+isqrt(d)+1):
            for e in (0, 1):
                g = min(2*(W-1)-d-e, J(delay))
                p = d-1-g
                n = J(p+delay-D(max(g, 0)))
                assert p-e-d < n
                assert pairing_count(d, p, n, e) <= W
                count += 1
    print(count, 'pairing constructions across half the depth')


if __name__ == '__main__':
    check_crossing()
    check_weights()
    for k in (101, 1001, 10001):
        certificate(k)
