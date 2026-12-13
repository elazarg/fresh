"""BS1–BS4 checks. Run from any directory. No random choices or network."""
from itertools import combinations, product
from math import pi, prod, sqrt

import mpmath as mp
import numpy as np


def eight_state():
    # Exponentiate the actual physical generator. The contrast is about 10^-136.
    with mp.workdps(190):
        n = 8
        states = list(product((-1, 1), repeat=3))

        def vec(name):
            return mp.matrix([prod(state[i] for i in name)/mp.sqrt(n) for state in states])

        u, f, v, w = (vec(a) for a in [(), (0,), (1,), (0, 1)])
        pairs = [((f+v)/mp.sqrt(2), vec((2,))),
                 (vec((0, 2)), vec((1, 2))),
                 (vec((0, 1, 2)), (f-v)/mp.sqrt(2))]
        obs = mp.diag([s[0] for s in states])
        q = -13*(mp.eye(n)-u*u.T)
        for j, ((p, r), period) in enumerate(zip(pairs, (2, 3, 5)), 1):
            q += (mp.pi/period)*(p*r.T-r*p.T) - mp.mpf(j)/100*(p*p.T+r*r.T)
        assert min(q[i, j] for i in range(n) for j in range(n) if i != j) > 0
        assert mp.norm(q*u) + mp.norm(q.T*u) < mp.mpf("1e-182")
        assert mp.norm(q*q.T-q.T*q) < mp.mpf("1e-182")

        ticks = {t: mp.expm(t*q) for t in (2, 3, 4, 5, 15)}
        for j, step in enumerate((2, 3, 5)):
            # Reflect both endpoints of each later swap consistently.
            sign = 1
            h = u*u.T + w*w.T
            for i, (p, r) in enumerate(pairs):
                h += sign*p*p.T
                if i != j:
                    sign *= -1
                h += sign*r*r.T
            assert sign == 1
            assert mp.norm(h*u-u) + mp.norm(h*obs-obs*h) < mp.mpf("1e-181")
            assert mp.norm(h*ticks[step]*h.T-ticks[step].T) < mp.mpf("1e-181")
            assert mp.norm(ticks[step]-ticks[step].T) > mp.mpf("1e-50")

        def moment(gaps):
            row = u.T*obs
            for t in gaps:
                row = row*ticks[t]*obs
            return (row*u)[0]

        diff = moment((15, 5, 4)) - moment((4, 5, 15))
        exact = mp.exp(-mp.mpf("312.37")) * mp.sqrt(3)/2 * mp.sin(mp.pi/5)
        assert abs(diff/exact-1) < mp.mpf("1e-42")
        print("BS3: 190-digit physical matrix exponential, fourth moment difference",
              mp.nstr(diff, 14))


def clock_groups():
    # All 30 integer wait residues. Nonblind homogeneous grids always have
    # nonzero sine transfers at their first step. For pooled periods, seek
    # four timestamps with an exactly one-sided product (integer test).
    periods = (2, 3, 5)

    def survives(gaps):
        return all(t % p for t, p in zip(gaps, periods))

    assert [d for d in range(1, 31) if survives([d]*3)] == [1, 7, 11, 13, 17, 19, 23, 29]
    for schedule, needed in [((15, 10, 6), 3), ((2, 3, 5), 2)]:
        for k in range(1, 4):
            for group in combinations(schedule, k):
                times = [t for t in range(61) if any(t % h == 0 for h in group)]
                if k < needed:
                    assert any(all(t % p == 0 for t in times) for p in periods)
                    continue
                for a, b, c, d in combinations(times, 4):
                    gaps = (b-a, c-b, d-c)
                    if survives(gaps) != survives(gaps[::-1]):
                        print("BS4: one-sided witness", group, (a, b, c, d))
                        break
                else:
                    raise AssertionError(group)

    # Test every nonconstant monotone access rule on four observers.
    primes = (2, 3, 5, 7, 11, 13)
    count = 0
    for mask in range(1, 1 << 15):
        blocked = [i for i in range(15) if mask >> i & 1]
        if any((a & b) in (a, b) for a, b in combinations(blocked, 2)):
            continue
        assigned = list(zip(blocked, primes, strict=False))
        assert len(assigned) == len(blocked)
        clocks = [prod(p for group, p in assigned if group >> i & 1) for i in range(4)]
        for s in range(16):
            members = [clocks[i] for i in range(4) if s >> i & 1]
            authorized = all(s & ~group for group in blocked)
            assert authorized == all(any(h % p for h in members) for _, p in assigned)
        count += 1
    assert count == 166
    print("BS4: all 166 nonconstant monotone rules on four observers")


def factor(t, period, modified):
    if period is None:
        a, b = np.cosh(t), np.sinh(t)
        return np.array([[a, b], [b, a]]), 1
    theta = pi*t/period * (2 if modified else 1)
    c, s = np.cos(theta), np.sin(theta)
    if not modified:
        return np.array([[c, s], [-s, c]]), -1
    basis = np.array([[1, 1, 0], [1, -1, 0], [0, 0, sqrt(2)]])/sqrt(2)
    return basis.T @ np.array([[1, 0, 0], [0, c, s], [0, -s, c]]) @ basis, 1


def test_spaces(b, m):
    # Work on the active spaces with endpoints first and last. The unused
    # balancing directions have no effect on these moments. Strip the common
    # damping by comparing only the first possible odd traversal and use
    # smaller distinct shifts here to avoid loss of numerical significance.
    periods = [2, 3, 5, 7, 11, 13, 17][:m]
    spaces = [periods[j::b] or [None] for j in range(b)]

    def blocks(t):
        result = []
        sign = 1
        for j, group in enumerate(spaces, 1):
            mat = np.ones((1, 1))
            for period in group:
                part, eps = factor(t, period, m % 2 == 0 and period == periods[0])
                mat = np.kron(mat, part)
                sign *= eps
            # In a modified factor the second coordinate is its endpoint.
            endpoint = sum(prod(3 if m % 2 == 0 and p == periods[0] else 2
                                for p in group[i+1:]) for i in range(len(group)))
            order = [0] + [i for i in range(1, len(mat)) if i != endpoint] + [endpoint]
            result.append(np.exp(-0.1*j*t)*mat[np.ix_(order, order)])
        assert sign == -1
        return result

    sizes = [len(a) for a in blocks(0)]
    n = 2 + sum(sizes)
    ends = np.cumsum([2] + sizes)
    obs = np.eye(n)
    i, j = 2, n-1
    obs[0, 0] = obs[1, 1] = obs[i, i] = obs[j, j] = 0
    for r, s, sign in [(0, i, 1), (0, j, 1), (1, i, 1), (1, j, -1)]:
        obs[r, s] = obs[s, r] = sign/sqrt(2)
    for z in ends[1:-1]:
        obs[z-1, z-1] = obs[z, z] = 0
        obs[z-1, z] = obs[z, z-1] = 1
    assert np.allclose(obs @ obs, np.eye(n))

    def transition(t):
        result = np.eye(n)
        for left, right, a in zip(ends, ends[1:], blocks(t)):
            result[left:right, left:right] = a
        return result

    def moment(gaps):
        state = obs[0]
        for t in gaps:
            state = state @ transition(t) @ obs
        return state[0]

    for k in range(1, b+1):
        times = [0.17 + j*0.13 for j in range(k)]
        delta = moment(times)-moment(times[::-1])
        if k < b:
            assert abs(delta) < 1e-11
        else:
            def traversal(gaps):
                return prod(blocks(t)[j][0, -1] for j, t in enumerate(gaps))
            expected = traversal(times)-traversal(times[::-1])
            assert abs(expected) > 1e-12 and abs(delta-expected) < 1e-11

    # Test the all-order conjugacy identity for each assigned period.
    for t in periods:
        h = np.eye(n)
        sign = 1
        for left, right, group in zip(ends, ends[1:], spaces):
            local = np.ones((1, 1))
            for period in group:
                modified = m % 2 == 0 and period == periods[0]
                signs = ([1, 1, -1] if modified else
                         [1, 1] if period is None else [1, -1])
                if period == t:
                    signs[1] *= -1
                local = np.kron(local, np.diag(signs))
            endpoint = sum(prod(3 if m % 2 == 0 and p == periods[0] else 2
                                for p in group[k+1:]) for k in range(len(group)))
            order = [0] + [i for i in range(1, len(local)) if i != endpoint] + [endpoint]
            h[left:right, left:right] = sign*local[np.ix_(order, order)]
            sign *= local[endpoint, endpoint]
        assert sign == 1 and np.allclose(h @ obs, obs @ h)
        e = transition(t)
        assert np.allclose(h @ e @ h.T, e.T, atol=1e-9)


if __name__ == "__main__":
    eight_state()
    clock_groups()
    for args in [(2, 1), (2, 2), (3, 3), (2, 6), (3, 7), (5, 4)]:
        test_spaces(*args)
    print("BS3: transfers and conjugacies for six space configurations")
