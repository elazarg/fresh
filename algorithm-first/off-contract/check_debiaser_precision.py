"""Exact asymptotic covariance of two cascade counts, literal finite checks and simulation."""
from fractions import Fraction as F
from itertools import product
from math import ceil, exp, lgamma, log, log1p, pi, sqrt
from random import Random

from check_debiaser import stationary
from check_debiaser_hidden import hidden_kernel


def solve(mat, rhs):
    rows = [list(row) + list(r) for row, r in zip(mat, rhs)]
    n = len(rows)
    for i in range(n):
        pivot = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[pivot] = rows[pivot], rows[i]
        divisor = rows[i][i]
        rows[i] = [x / divisor for x in rows[i]]
        for j in range(n):
            if j != i:
                factor = rows[j][i]
                rows[j] = [x - factor*y for x, y in zip(rows[j], rows[i])]
    return [r[n:] for r in rows]


def hidden_cascade(source, labels):
    states = list(product(range(len(source)), (None, 0, 1)))
    steps = []
    for last, buffer in states:
        outgoing = []
        for x, y in product(range(len(source)), repeat=2):
            first, second = labels[x], labels[y]
            prob = source[last][x] * source[x][y]
            keep = int(first != second)
            emit = int(keep and buffer is not None and first != buffer)
            if keep:
                new_buffer = first if buffer is None else None
            else:
                new_buffer = buffer
            outgoing.append((states.index((y, new_buffer)), prob, (keep, emit)))
        steps.append(outgoing)
    return steps


def cascade(a, b):
    return hidden_cascade(((1-a, a), (b, 1-b)), (0, 1))


def covariance(a, b):
    return reward_covariance(cascade(a, b))


def reward_covariance(steps, block_size=2):
    """Mean and asymptotic covariance for rewards summed per raw input sample."""
    n = len(steps)
    kernel = [[F(0)]*n for _ in steps]
    mean = [[F(0)]*2 for _ in steps]
    for i, outcomes in enumerate(steps):
        for j, prob, reward in outcomes:
            kernel[i][j] += prob
            for k in range(2):
                mean[i][k] += prob * reward[k]
    pi = stationary(kernel)
    mu = [sum(pi[i] * mean[i][k] for i in range(n)) for k in range(2)]
    mat = [[int(i == j)-row[j]+pi[j] for j in range(n)] for i, row in enumerate(kernel)]
    g = solve(mat, [[v-m for v,m in zip(row,mu)] for row in mean])
    sigma = [[F(0)]*2 for _ in range(2)]
    for i, outcomes in enumerate(steps):
        for j, prob, reward in outcomes:
            centered = [r-m+end-start for r,m,end,start in zip(reward,mu,g[j],g[i])]
            for u, v in product(range(2), repeat=2):
                sigma[u][v] += pi[i]*prob*centered[u]*centered[v]/block_size
    return [m/block_size for m in mu], sigma


def finite_moments(a, b, pairs):
    """Track count moments with stationary raw input and an empty second buffer."""
    steps = cascade(a, b)
    # Six moments per state: probability, two unnormalised means, three raw seconds.
    values = [[F(0)]*6 for _ in steps]
    values[0][0] = b/(a+b)
    values[3][0] = a/(a+b)
    for _ in range(pairs):
        new = [[F(0)]*6 for _ in steps]
        for i, outcomes in enumerate(steps):
            p, m, n, mm, mn, nn = values[i]
            for j, weight, (c,d) in outcomes:
                entries = (p, m+c*p, n+d*p, mm+2*c*m+c*c*p,
                           mn+c*n+d*m+c*d*p, nn+2*d*n+d*d*p)
                for k, val in enumerate(entries):
                    new[j][k] += weight*val
        values = new
    return tuple(map(sum, zip(*values)))


def enumerate_moments(a, b, pairs):
    trans = ((1-a, a), (b, 1-b))
    pi = (b/(a+b), a/(a+b))
    totals = [F(0)]*6
    for word in product((0,1), repeat=2*pairs):
        weight = pi[word[0]]
        for x,y in zip(word, word[1:]):
            weight *= trans[x][y]
        kept = [x for x,y in zip(word[::2], word[1::2]) if x!=y]
        c = len(kept)
        d = sum(x!=y for x,y in zip(kept[::2], kept[1::2]))
        for k, v in enumerate((1,c,d,c*c,c*d,d*d)):
            totals[k] += weight*v
    return tuple(totals)


def optimum(power):
    lo, hi = .01, 5.
    for _ in range(70):
        y = (lo+hi)/2
        x = exp(-y)
        slope = 2-x/(1+x)-2*x/(2+x)-x/(1-x)-power/y
        if slope > 0:
            hi = y
        else:
            lo = y
    return (lo+hi)/2


def mixture_interval(successes, trials, alpha=.05):
    """Invert the Jeffreys beta-mixture likelihood-ratio test by bisection."""
    if trials == 0:
        return (0., 1.)
    failures = trials-successes
    constant = (lgamma(successes+.5)+lgamma(failures+.5)-lgamma(trials+1)
                -log(pi)+log(alpha))
    lower, upper = 0., 1.
    for side in (0, 1):
        if (side == 0 and successes == 0) or (side == 1 and failures == 0):
            continue
        outside, inside = float(side), successes/trials
        for _ in range(52):
            test = (outside+inside)/2
            if test == inside or test == outside:
                break
            value = constant-successes*log(test)-failures*log1p(-test)
            if value > 0:
                outside = test
            else:
                inside = test
        if side == 0:
            lower = inside
        else:
            upper = inside
    return lower, upper


def simulation(a, b, samples, replicates, exact):
    rng = Random(37041)
    totals = [0]*5
    for _ in range(replicates):
        raw = int(rng.random() < a/(a+b))
        pending = None
        c = d = 0
        for _ in range(samples//2):
            first = raw ^ int(rng.random() < (b if raw else a))
            raw = first ^ int(rng.random() < (b if first else a))
            if first != raw:
                c += 1
                if pending is None:
                    pending = first
                else:
                    d += (first != pending)
                    pending = None
        for k, v in enumerate((c,d,c*c,c*d,d*d)):
            totals[k] += v
    m,n,mm,mn,nn = [v/replicates for v in totals]
    empirical = [(mm-m*m)/samples, (mn-m*n)/samples, (nn-n*n)/samples]
    goal = [float(exact[0][0]), float(exact[0][1]), float(exact[1][1])]
    assert all(abs(v-w) < .09*w for v,w in zip(empirical,goal))
    print('Seeded simulation normalized covariance (11,12,22):', empirical)


def four_reading_rewards(source, labels):
    states = range(len(source))
    steps = []
    for previous in states:
        outcomes = []
        for a, b, c, d in product(states, repeat=4):
            left = labels[a] != labels[c]
            right = labels[b] != labels[d]
            score = 2 * int(left and right) - int(left != right)
            mass = source[previous][a] * source[a][b] * source[b][c] * source[c][d]
            outcomes.append((d, mass, (score, 0)))
        steps.append(outcomes)
    return steps


def driven_benchmark():
    row = [F(k, 80) for k in (41, 27, 9, 3)]
    ring = [[row[(j-i) % 4] for j in range(4)] for i in range(4)]
    matched = hidden_kernel(F(1, 2), F(1, 4))
    labels = (0, 0, 1, 1)
    for name, source, expected_score, expected_excess in (
            ('Ring', ring, F(27, 400), F(5, 264)),
            ('Telegraph-spectrum model', matched, F(1, 4096), F(8, 306565))):
        (r, t), cov = reward_covariance(hidden_cascade(source, labels))
        z = t / r
        excess = z - (1 - 2*r) / (3 - 4*r)
        assert excess == expected_excess
        gradient = (-z/r + 2/(3 - 4*r)**2, 1/r)
        cascade_var = sum(gradient[i] * cov[i][j] * gradient[j]
                          for i, j in product(range(2), repeat=2))
        (score, _), score_cov = reward_covariance(four_reading_rewards(source, labels), block_size=4)
        assert 4 * score == expected_score
        cascade_n = ceil(9 * cascade_var / excess**2)
        four_n = 4 * ceil(9 * score_cov[0][0] / score**2 / 4)
        print(f'{name}: raw samples at three alternative-model SEs, '
              f'cascade {cascade_n:,}, four-reading score {four_n:,}.')


def main():
    for a,b in product((F(1,8), F(1,2), F(2,3), F(3,4)), repeat=2):
        (r1,r2), cov = covariance(a,b)
        z = r2/r1
        x = 1-a-b
        # First variance also follows by summing the lagged keep covariances.
        cov11 = r1*(1-2*r1) + r1*(a-b)**2*x/((a+b)*(1-x*x))
        assert cov[0][0] == cov11
        varz = (cov[1][1] - 2*z*cov[0][1] + z*z*cov[0][0])/r1**2
        assert varz == z*(1-2*z)/r1
    a,b = F(1,8), F(3,8)
    for pairs in range(1,6):
        assert finite_moments(a,b,pairs) == enumerate_moments(a,b,pairs)
    (r1,r2), cov = covariance(a,b)
    print('Exact rates:', r1, r2, 'Exact covariance per raw sample:', cov)
    print('Optimal kappa*Delta (fixed time, then fixed samples):', optimum(1), optimum(2))
    variance = F(5283,256000)-2*F(3,10)*F(723,25600)+F(9,100)*F(43,512)
    assert variance/r1**2 == F(32,25)
    x = 1-a-b
    d_kappa_d_z = 2*(2+x)**2/x  # Absolute derivative for unit sampling interval.
    var_kappa = d_kappa_d_z**2 * variance/r1**2
    full = (a*(1-a)/(1-F(1,4)) + b*(1-b)/F(1,4))/x**2
    print('Variance of sqrt(N)*Delta*kappa estimate (counters, full):', var_kappa, full)
    interval = mixture_interval(28125, 46875)
    print('Illustrative 95% mixture interval, units per second:',
          sorted(-1000*log((2*t-1)/(1-t)) for t in interval))
    _, symmetric_cov = covariance(F(1,4), F(1,4))
    dh = (52, -200)
    assert sum(symmetric_cov[i][j]*dh[i]*dh[j] for i,j in product(range(2), repeat=2)) == 618
    driven_benchmark()
    simulation(float(a), float(b), 4000, 2500, cov)


if __name__ == '__main__':
    main()
