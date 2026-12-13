"""DT116–117. Exact arithmetic for the source, relaxed target and tail proof."""
from fractions import Fraction as F
from functools import cache
from math import comb, isqrt


def width(k):
    return 1 + isqrt(k-1)


def cost(w, h):
    return w*(1+3*h)


def menu(k):
    w = width(k)
    return 2*k + 2**k*sum(cost(w, h)+1 for h in range(w+1))


def check_source(k):
    """Convolve sign errors at each possible number of discrepancies."""
    w = width(k)
    bills = []
    for distance in range(k+1):
        level = next(h for h in range(w+1) if 8*distance <= k+8*h*w)
        bills.append(sum(1+cost(w, h) for h in range(level+1)))
    worst = 0
    for j in range(k+1):
        counts = [1]
        for i in range(k):
            weight = 7 if i < j else 1
            counts = [(8-weight)*a + weight*b
                      for a, b in zip(counts+[0], [0]+counts)]
        assert sum(counts) == 8**k
        assert sum(t*c for t, c in enumerate(counts)) == (k+6*j)*8**(k-1)
        tests = F(sum(a*b for a, b in zip(bills, counts)), 8**k)
        spent = k + F(4*k, w) + F(w-1, w)**j*tests
        worst = max(worst, spent)
    assert worst <= k+22*w
    return worst


def target(k):
    """Bellman optimum on the hard distribution in the relaxed game.
    A failed test removes a whole Hamming ball from the posterior.
    Direct reads and either B position may be used at every step.
    """
    w = width(k)
    vectors = frozenset(range(2**k))
    balls = {frozenset(y for y in vectors if (y ^ r).bit_count() <= k//8+h*w):
             cost(w, h) for h in reversed(range(w+1)) for r in vectors}

    @cache
    def best(rows, blanks):
        options = []
        size = len(rows)
        for i in range(k):
            flag = 1 << i
            pos = frozenset(y for y in rows if y & flag)
            neg = rows-pos
            if pos and neg:
                after = (len(pos)*best(pos, blanks) + len(neg)*best(neg, blanks))/size
                options.append(2 + after)
                if blanks & flag:
                    options.append(1 + after)
                else:
                    options.append(1 + (after + best(rows, blanks | flag))/2)
        for ball, price in balls.items():
            rem = rows-ball
            if len(rem) == size:
                continue
            options.append(price + F(len(rem), size)*(best(rem, blanks) if rem else 0))
        return min(options)

    optimum = best(vectors, 0)
    assert optimum >= F(9*k, 8) - F(9*w, 4)
    assert optimum <= F(3*k, 2) + w
    return optimum, best.cache_info().currsize


def check_tail(k):
    """At each attempt use the smallest possible accumulated cost.
    Bound the exact conditional probability by the exponential estimate
    rounded up using exp(t) >= (1+t/128)^128.
    """
    w = width(k)
    for u in range(1, k+1):
        for h in range(w+1):
            radius = k//8+h*w
            tail = F(sum(comb(u, t) for t in range(min(radius, u)+1)), 2**u)
            for ell in range(1, 2*k+1):
                charged = (ell+3*h)*w
                x = (F(3*u, 2)-F(3*k, 8)-charged)/w
                if x <= 0:
                    break
                assert F(u, 2)-radius >= (x+ell)*w/3
                assert tail <= (1 + F(2, 9*128)*(x+ell)**2)**-128


if __name__ == "__main__":
    for k in range(1, 4):
        optimum, states = target(k)
        print(f"k={k} relaxed target optimum {optimum} in {states} states")
    for k in [*range(1, 19), 32, 49, 64, 81]:
        check_source(k)
        check_tail(k)
        assert menu(k) == 2*k + 2**k*(width(k)+1)*(2+2*width(k)+3*width(k)**2)//2
    print("Source costs, test tails and menu counts passed")
