"""ER45 vector majorization and ER46 rational drift bounds."""
from fractions import Fraction as F
from itertools import accumulate, product
from check_tape import log_bounds


def drift(m, lo, hi):
    frac = F(m-2, 4)

    def hit(z):
        return z/(m-1+z)

    def avg(z):
        return (1-frac)*hit(z)+frac*(2*z)/(m-2+2*z)

    assert avg(lo) <= F(3, 4) <= avg(hi)
    assert hit(hi) < F(3, 4)

    def mu(z):
        return log_bounds((m-2+2*z)/(m-1+z))

    low = (hit(lo)-F(3, 4))*log_bounds(hi)[1]+frac*mu(lo)[0]
    high = (hit(hi)-F(3, 4))*log_bounds(lo)[0]+frac*mu(hi)[1]
    assert low > 0 and high-low < F(1, 10**8)
    return (low, high), (low*(1-frac)/frac, high*(1-frac)/frac)


def vectors():
    count = 0
    for d, q, spread in product(range(1, 7), (F(1, 5), F(1, 3)), (0, 1, 7)):
        m = 1 << d
        probs = [q**z.bit_count()*(1-q)**(d-z.bit_count()) for z in range(m)]
        assert sum(probs) == 1
        # Exact tilted mean and variance before multiplying by the log odds.
        assert sum(z.bit_count()*p for z, p in enumerate(probs)) == d*q
        assert sum((z.bit_count()-d*q)**2*p for z, p in enumerate(probs)) == d*q*(1-q)
        masses = [1000+spread*(m-i) for i in range(m)]
        b = min(masses)
        src = [v+b*(m*p-1) for v, p in zip(masses, sorted(probs, reverse=True))]
        upper = list(accumulate(src))
        total = [0]*m
        errors = [0]*d
        for shift in range(m):
            desired = [v+b*(m*probs[i ^ shift]-1) for i, v in enumerate(masses)]
            partial = list(accumulate(sorted(desired, reverse=True)))
            assert min(desired) > 0 and partial[-1] == upper[-1]
            assert all(x <= y for x, y in zip(partial, upper))
            for i, w in enumerate(desired):
                total[i] += w
                for j in range(d):
                    if (i ^ shift) >> j & 1:
                        errors[j] += w
            count += 1
        assert total == [m*v for v in masses]
        assert errors == [m*(m*b*q+F(sum(masses)-m*b, 2))]*d
    print("ER45:", count, "vector translations with exact majorization, variance and errors")


def switching(types):
    from math import e, log, sqrt

    def barrier(t):
        return sqrt(2*t*log(log(e**e+t)))

    # Enumerate equality ticks. Invert G by bisection to skip long gaps
    # without stepping through the individual vector ticks.
    a = b = 0.
    clock = 1
    old = count = flips = 0
    ratio = min(min(x, y)/max(x, y) for x, y in types)
    for j in range(2, 5):
        x, y = types[j % 2]
        for _ in range(2**(2**j)):
            before = min(a, b)
            if before >= barrier(clock):
                lo, hi = clock, 2*clock
                while before >= barrier(hi):
                    hi *= 2
                while hi-lo > 1:
                    mid = (hi+lo)//2
                    if before < barrier(mid):
                        hi = mid
                    else:
                        lo = mid
                clock = hi
            assert barrier(clock-1) <= before < barrier(clock)
            a += x
            b += y
            assert min(a, b) <= barrier(clock)+max(x, y)
            assert ratio*(min(a, b)-before) <= min(x, y)+1.e-10
            sign = 1 if a > b else -1
            flips += int(old*sign < 0)
            old = sign
            count += 1
        assert (a < b) == (j % 2 == 0)
    assert flips == 2
    print("ER47:", count, "numerical correction steps with", flips, "changes of direction")


if __name__ == "__main__":
    vectors()
    x, y = drift(3, F("4.64575131106"), F("4.64575131107"))
    u, v = drift(5, F(6), F(6))
    assert 31*x[1] < 1 and 31*v[1] < 1
    assert 31*(x[0]+u[0]) > 2 and 31*(y[0]+v[0]) > 2
    assert x[1]+u[1] < y[0]+v[0]
    print("ER46: certified both pure schedules below threshold, alternating above")
    # Switch between the two certified examples.
    switching([(float(x[0]), float(y[0])), (float(u[0]), float(v[0]))])
