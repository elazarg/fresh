"""Exact checks for identifying diffusion scales from a spline snapshot."""
from fractions import Fraction as Q
from math import prod


def stieltjes(measure, s):
    return sum(mass / (1 + scale * s) for scale, mass in measure)


def coefficients(rows):
    """Solve a square augmented rational system by elimination."""
    n = len(rows)
    for j in range(n):
        pivot = next(i for i in range(j, n) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        value = rows[j][j]
        rows[j] = [a / value for a in rows[j]]
        for i in range(n):
            if i != j:
                value = rows[i][j]
                rows[i] = [a - value*b for a, b in zip(rows[i], rows[j])]
    return [row[-1] for row in rows]


def poly(cs, s):
    return sum(c * s**i for i, c in enumerate(cs))


def check_budget(r):
    scales = [Q(j, j + 1) for j in range(1, 2*r + 1)]
    sites = [Q(k*k) for k in range(1, 4*r, 2)][:2*r - 1]
    signed = []
    for scale in scales:
        pole = -1 / scale
        top = prod(pole - s for s in sites)
        bottom = prod(1 + a*pole for a in scales if a != scale)
        signed.append((scale, top / bottom))
    plus = [(a, b) for a, b in signed if b > 0]
    minus = [(a, -b) for a, b in signed if b < 0]
    assert len(plus) == len(minus) == r
    assert stieltjes(plus, 0) != stieltjes(minus, 0)
    assert all(stieltjes(plus, s) == stieltjes(minus, s) for s in sites)
    extra = Q((4*r + 1)**2)
    assert stieltjes(plus, extra) != stieltjes(minus, extra)
    for measure in (plus, minus):
        rows = []
        for s in sites + [extra]:
            y = stieltjes(measure, s)
            rows.append([s**j for j in range(r)] + [-y*s**j for j in range(1, r+1)] + [y])
        sol = coefficients(rows)
        numerator, denominator = sol[:r], [Q(1)] + sol[r:]
        derivative = [j*denominator[j] for j in range(1, r+1)]
        for scale, mass in measure:
            pole = -1 / scale
            assert poly(denominator, pole) == 0
            assert scale * poly(numerator, pole) / poly(derivative, pole) == mass


def check_episodes():
    episodes = [(Q(3, 5), Q(2, 7), Q(5)), (Q(3, 5), Q(3), Q(2, 9)),
                (Q(11, 4), Q(7, 2), Q(1, 3))]
    measure = [(a, kappa*t/a) for a, kappa, t in episodes]
    total = sum(mass for _, mass in measure)
    for k in range(25):
        direct = -sum(kappa*t*k*k / (1 + a*k*k) for a, kappa, t in episodes)
        assert direct == stieltjes(measure, k*k) - total
    assert stieltjes(measure, 0) == total


if __name__ == "__main__":
    check_episodes()
    for r in range(1, 7):
        check_budget(r)
    print("Exact episode multipliers at 25 modes; sharp collisions and unique reconstruction for r=1..6.")
