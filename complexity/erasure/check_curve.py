"""Rational bounds for ER58–60. Only the standard library is needed."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def terms(x, t, f, g):
    """Tensor Bernstein coefficients of -U_xx/2 and -U_t.

    Each cell has space degree 3, time degree 2. Elevate derivatives back
    to these degrees. Yield the coefficient of x(1-x) as well.
    """
    for j, (start, end) in enumerate(zip(t, t[1:])):
        for i, (left, right) in enumerate(zip(x, x[1:])):
            dx = right-left
            shape = (left*(1-left), left*(1-left)+dx*(1-2*left)/3,
                     right*(1-right)-dx*(1-2*right)/3, right*(1-right))
            c = []
            for k in range(2*j, 2*j+3):
                c.append((f[k][i], f[k][i]+dx*g[k][i]/3,
                          f[k][i+1]-dx*g[k][i+1]/3, f[k][i+1]))
            for l, row in enumerate(c):
                a0 = 3*(2*row[1]-row[0]-row[2])/dx**2
                a1 = 3*(2*row[2]-row[1]-row[3])/dx**2
                for e in range(4):
                    a = ((3-e)*a0+e*a1)/3
                    b = ((2-l)*c[0][e]+(2*l-2)*c[1][e]-l*c[2][e])/(end-start)
                    yield j, l, i, e, a, b, shape[e]


def mean_stake(a, b, cap):
    # Maximize total stake for mass <= a and second moment <= b.
    if b >= cap*cap*a:
        return cap*a
    r = isqrt(b//a)
    assert r < cap and r*r*a <= b < (r+1)**2*a
    return (b+r*(r+1)*a)/(2*r+1)


def price(a, b):
    # Minimum over all positive integers. Monotone on either side of sqrt(b/a).
    r = max(1, isqrt(b//a))
    return min(a*r+b/r, a*(r+1)+b/(r+1))


def ratios(x, f, g, offset):
    # Cubic controls of U and of x(1-x) along one time seam.
    for i, (l, r) in enumerate(zip(x, x[1:])):
        h = r-l
        phi = (l*(1-l), l*(1-l)+h*(1-2*l)/3, r*(1-r)-h*(1-2*r)/3, r*(1-r))
        u = (f[i], f[i]+h*g[i]/3, f[i+1]-h*g[i+1]/3, f[i+1])
        for y, q in zip(u, phi):
            yield y+offset*q, q


def certify(path, lower):
    raw = json.loads(path.read_text())
    scale = raw['scale']
    assert type(scale) is int and scale > 0

    def unpack(row):
        assert all(type(item) is int for item in row)
        return [F(item, scale) for item in row]

    x, t = map(unpack, (raw['x'], raw['t']))
    f, g = [[unpack(row) for row in raw[key]] for key in ('f', 'g')]
    assert x[0] == t[0] == 0 and x[-1] == F(1, 2) and t[-1] == 1
    assert all(a < b for v in (x, t) for a, b in zip(v, v[1:]))
    assert len(f) == len(g) == 2*len(t)-1
    assert all(len(row) == len(x) for row in f+g) and all(row[-1] == 0 for row in g)
    assert all(row[0] >= 0 if lower else row[0] == 0 for row in f)
    cells = list(terms(x, t, f, g))
    assert len(cells) == 12*(len(x)-1)*(len(t)-1)
    # Add [da + db (1-t)] x(1-x). On the lower side an additive
    # db (1-t) alone suffices instead of db (1-t) x(1-x).
    da = max(0, -min(a for *_, a, b, shape in cells))+F(1, 10**12)
    db = max([0]+[-b/(1 if lower else s) for *_, b, s in cells if b < 0])
    scores = {}
    for j, l, i, e, a, b, s in cells:
        time = ((2-l)*t[j]+l*t[j+1])/2
        a += da if lower else da+db*(1-time)
        b += db if lower else db*s
        assert a > 0 and b >= 0
        key = j, l
        if lower:
            scores[key] = scores.get(key, 0)+(x[i+1]-x[i])*mean_stake(a, b, 128)/2
        else:
            v = price(a, b)
            scores[key] = min(scores.get(key, v), v)
    if lower:
        norm = f[0][-1]+da/4+db
        assert norm > 0
        c = min(scores.values())
        # Insert a stationary segment c*x*(1-x)+constant between two
        # surfaces differing from that shape by at most the seam range.
        def loss(j):
            gap = [y+db*(1-t[j])-c*q for y, q in ratios(x, f[2*j], g[2*j], da)]
            return max(max(gap), 0)-min(gap)
        extra, seam = min((loss(j), j) for j in range(len(t)))
        return c/norm, (norm+extra)/c-1, seam
    total = sum(value*(t[j+1]-t[j])/3 for (j, _), value in scores.items())
    assert total > 0
    initial = list(ratios(x, f[0], g[0], da+db))
    assert all(q or not y for y, q in initial)
    cap = max(y/q for y, q in initial if q)
    return (g[0][0]+da+db)/total, total/cap-1, None


if __name__ == "__main__":
    lo, high_penalty, seam = certify(HERE/"curve-lower.json", True)
    hi, low_penalty, _ = certify(HERE/"curve-upper.json", False)
    print("ER58: outward bounds in millionths", int(lo*10**6), -(-hi*10**6//1))
    print("ER59: outward penalties in millionths", int(low_penalty*10**6),
          -(-high_penalty*10**6//1), "seam", seam)
    assert F(914018, 10**6) < lo <= hi < F(915244, 10**6)
    assert F(92604, 10**6) < low_penalty <= high_penalty < F(94328, 10**6)
    assert seam == 25
