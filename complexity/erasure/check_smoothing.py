"""Finite checks for ER56 and ER57. Only the trigonometric test uses floats."""
from fractions import Fraction as F
from functools import cache
from math import cos, pi


def renewals(w, n):
    # Distribution of first absorption, with tick t numbered from 1.
    p = [F(k == 1) for k in range(w+1)]
    duration, starts, survival = [F(0)], [F(1)], [F(1)]
    # Walk on the cycle of size W-1 checks the generating function identity
    # by exact coefficients, without evaluating any trigonometric functions.
    cycle = [F(j == 0) for j in range(w-1)]
    for t in range(1, n+1):
        duration.append((p[1]+p[w-1])/2)
        p = [F(0)]+[(p[k-1]+p[k+1])/2 for k in range(1, w)]+[F(0)]
        survival.append(sum(p))
        starts.append(sum(duration[j]*starts[t-j] for j in range(1, t+1)))
        assert sum(starts[j]*survival[t-j] for j in range(t+1)) == 1
        prev = cycle[0]
        cycle = [(cycle[j-1]+cycle[(j+1) % (w-1)])/2 for j in range(w-1)]
        assert starts[t] == (cycle[0]+prev)/2
        assert sum(starts) <= F(t+1, w-1)+F(w-1, 6)+2


def trigonometric(w):
    d = 1-cos(2*pi/w)
    h = [k*(w-k) for k in range(w+1)]
    g = [(1-cos(2*pi*k/w))/d for k in range(w+1)]
    count = 0
    for c in (0, .125, .5):
        v = [x-c*y for x, y in zip(h, g)]
        for k in range(w+1):
            for r in range(min(k, w-k)+1):
                diff = h[k]-(1-d)*c*g[k]-(v[k+r]+v[k-r])/2
                assert diff+1e-9 >= r*(1+c)
                count += 1
    return count


def fine_steps(w, h, limit, m):
    # Unnormalized integer weights. Every substep tested at every legal
    # capital/stake, including the boundary of the shifted interval.
    weights = (1, 3, 2, 0, 4)
    margin = h+limit
    u = w-2*margin
    bound = F(2*max(weights)*w, h*h)
    cost = max(F(max(weights), limit), bound*(1+F(limit, 3)))
    v = [F(0)]*(w+1)
    count = 0

    def smooth(values):
        # Integrate the linear interpolant against the triangular density.
        slopes = [y-x for x, y in zip(values, values[1:])]

        @cache
        def average(y):
            x = margin+F(y, m)
            result = slopes[0]*x
            for i in range(1, w):
                z = x-i
                integral = (max(z+h, 0)**3-2*max(z, 0)**3+max(z-h, 0)**3)/F(6*h*h)
                result += (slopes[i]-slopes[i-1])*integral
            return result
        return average

    after = smooth(v)
    size = m*u
    for weight in reversed(weights):
        v = [max(weight*r+(v[k-r]+v[k+r])/2 for r in range(min(k, w-k)+1))
             for k in range(w+1)]
        before = smooth(v)
        nxt = [m*m*after(i) for i in range(size+1)]
        for j in reversed(range(m*m)):
            curr = [(m*m-j)*before(i)+j*after(i) for i in range(size+1)]
            for k in range(size+1):
                for r in range(min(k, size-k)+1):
                    drop = curr[k]-(nxt[k-r]+nxt[k+r])/2
                    assert drop >= weight*r-cost*r*r
                    count += 1
            nxt = curr
        after = before
    return count


if __name__ == "__main__":
    cases = sum(fine_steps(*args) for args in ((10, 2, 1, 2), (17, 3, 2, 3), (24, 6, 3, 2)))
    print("ER56:", cases, "exact shifted fine-step inequalities")
    for w in range(2, 23):
        renewals(w, 48)
    print("ER57: exact renewal and cyclic walk coefficients through 48 steps for 21 widths")
    print("ER57:", sum(trigonometric(w) for w in range(5, 100)), "floating-point dual checks")
