"""Exact two-state maps for TM5. Check all symbol pairs and both growth inequalities."""
from fractions import Fraction as F


def interpolate(ends, t):
    return (1-t)*ends[0]+t*ends[1]


def rules(m, p):
    R = (1-p)/p
    delta = 1/(2*sum(R**(2*i) for i in range(m)))
    a = [delta]
    for _ in range(1, m):
        a.insert(0, R*R*a[0]+delta)
    assert a[0] == F(1, 2)
    x = [(0, 1-v) for v in a] + [(v, 1) for v in reversed(a)]
    b = [(R*w+v/R)/2 for v, w in zip(a, a[1:])]
    y = [(v/(1+v), 1) for v in b] + [(0, 1)] + [(0, 1/(1+v)) for v in reversed(b)]
    return x, y, delta


def check(m, p):
    xs, ys, delta = rules(m, p)
    worst = F(1)
    for i, x in enumerate(xs, 1):
        for j, y in enumerate(ys, 1):
            start = p if i <= j else 1-p
            end = interpolate(y, interpolate(x, start))
            worst = min(worst, p-end if i <= j else end-(1-p))
    R = (1-p)/p
    assert delta*p/(4*R) <= worst <= delta
    lo, hi = p-worst, 1-p+worst
    gap = 2*worst
    u = [interpolate(x, p)-p for x in xs]
    v = [interpolate(x, 1-p)-(1-p) for x in xs]
    for i, (a, b) in enumerate(ys):
        c = (lo-a)/(b-a)-p
        d = (hi-a)/(b-a)-(1-p)
        assert u[i] <= c < d <= v[i+1]
        assert u[i+1]-u[i] >= gap+(1-2*p)*(abs(u[i+1])+abs(c+worst))
        if u[i] >= 0:
            assert u[i+1] >= R*hi/lo*u[i]+gap
        if u[i+1] <= -worst:
            assert -worst-u[i] >= R*hi/lo*(-worst-u[i+1])+gap
    return len(xs)*len(ys)


if __name__ == "__main__":
    pairs = sum(check(m, p) for m in range(1, 13)
                for p in (F(1, 5), F(1, 3), F(2, 5), F(49, 100), F(1, 2)))
    print(f"TM5: {pairs} exact symbol pairs and geometric growth bounds through alphabet 24")
