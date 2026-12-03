"""Given a formula in n, list the generators that produce it.

    .venv/bin/python -B complexity/complexity-generators/tools/read.py "n*lg(n)"
    .venv/bin/python -B complexity/complexity-generators/tools/read.py "n**2 * 2**n"
    .venv/bin/python -B complexity/complexity-generators/tools/read.py --selftest

The formula may use n, lg (log base 2), ln, sqrt, factorial, binomial.  The tool builds every
generator of small depth from [n], [2], [3] and Lev [n] with the constructors Sub, Sub_2, Ord, Lev,
x and ->, measures `name` and `visit` of each at n = 2^4, 2^8, 2^16, 2^32, 2^64 (in high precision),
and prints those that agree with the formula: exactly (the six shortest), or in the leading term
(the six closest, each with measure/formula - 1 at n = 2^64, which is what tells them apart).
Leading-term agreement is judged from the five sizes: the gap must shrink steadily.
Readings that a bridge law makes equal to a simpler one are left out (name Sub A = visit A, ...).

A number can have several generators.  The list is a set of questions to ask about a bound, not
an answer: which of these collections of cases is the procedure really going through, or naming?
"""
import os
import sys

import mpmath as mp
import sympy as sp

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
from gen import Both, Fun, Gen, Lev, One, Order, Sub

mp.mp.dps = 60
n = sp.Symbol("n", positive=True)
POINTS = [2 ** 4, 2 ** 8, 2 ** 16, 2 ** 32, 2 ** 64]
LN2 = mp.log(2)
BIG = mp.mpf(10) ** 400            # larger log-sizes are not followed


def lg_size(g, v):
    """log2 of the number of cases of g at n = v, as an mpf; None if too large to follow."""
    if isinstance(g, One):
        return mp.log(mp.mpf(sp.N(g.n.subs(n, v), 40)), 2)
    if isinstance(g, Both):
        a, b = lg_size(g.a, v), lg_size(g.b, v)
        return None if a is None or b is None else a + b
    if isinstance(g, Fun):
        k, a = lg_size(g.k, v), lg_size(g.a, v)
        if k is None or a is None or k > 1e12:
            return None
        return mp.mpf(2) ** k * a
    if isinstance(g, (Sub, Order)):
        a = lg_size(g.a, v)
        if a is None or a > 1e12:
            return None
        size = mp.mpf(2) ** a
        if isinstance(g, Order):
            return mp.loggamma(size + 1) / LN2
        if g.k is None:
            return size
        k = int(g.k)                    # C(size, k) = size (size-1) ... / k!, without cancellation
        if size < k:
            return None
        return k * a + sum(mp.log1p(-i / size) for i in range(k)) / LN2 - mp.log(mp.factorial(k), 2)
    if isinstance(g, Lev):
        a = lg_size(g.a, v)
        return None if a is None or a <= 1 else mp.log(a, 2)
    raise TypeError(g)


def candidates():
    base = [One(n), One(2), One(3), Lev(One(n))]
    small = lambda g: isinstance(g, One) and g.n.is_number
    level1 = list(base)
    for a in base:
        if not small(a):
            level1 += [Sub(a), Order(a), Sub(a, 2), Lev(a)]
    for i, a in enumerate(base):
        for b in base[i:]:
            if not (small(a) and small(b)):
                level1.append(Both(a, b))
        for b in base:
            if not (small(a) and small(b)):
                level1.append(Fun(a, b))
    level2 = list(level1)
    for g in level1[len(base):]:
        level2 += [Sub(g), Order(g), Sub(g, 2), Lev(g)]
        for a in base:
            level2 += [Fun(a, g), Fun(g, a)]
    for i, g in enumerate(level1):
        for f in level1[i:]:
            if not (isinstance(g, One) and isinstance(f, One)) and not (g in base and f in base):
                level2.append(Both(g, f))
    return level2


def redundant(g, kind):
    """Readings that a bridge law makes the same as a simpler one already in the table:
    name Sub A = visit A,  visit Lev A = name A,  Sub Lev A = A,  Lev Sub A = A;
    and a name with a constant-size factor on top, which only adds a constant."""
    small = lambda x: isinstance(x, One) and x.n.is_number
    if kind == "name" and isinstance(g, Sub) and g.k is None:
        return True
    if kind == "visit" and isinstance(g, Lev):
        return True
    if kind == "name" and isinstance(g, Both) and (small(g.a) or small(g.b)):
        return True
    stack = [g]
    while stack:
        x = stack.pop()
        inner = getattr(x, "a", None)
        if isinstance(x, Fun) and small(x.a) and x.a.n == 2:        # (K -> [2]) is Sub K
            return True
        if isinstance(x, Sub) and x.k is None and isinstance(inner, Lev):
            return True
        if isinstance(x, Lev) and isinstance(inner, Sub) and inner.k is None:
            return True
        stack += [y for y in (getattr(x, "a", None), getattr(x, "b", None), getattr(x, "k", None)) if isinstance(y, Gen)]
    return False


def table():
    """Every demand `name g`, `visit g`: (text, words, log2 of its measure at each point)."""
    rows, seen = [], set()
    for g in candidates():
        sizes = [lg_size(g, v) for v in POINTS]
        if any(s is None or s <= 0 or s > BIG for s in sizes):
            continue
        for kind, values in (("visit", sizes), ("name", [mp.log(s, 2) for s in sizes])):
            text = f"{kind} {g._wrap()}"
            if text in seen or redundant(g, kind):
                continue
            if kind == "name" and isinstance(g, Both):
                # a name of a pair is a sum of two names; keep it only if neither part is negligible
                parts = lg_size(g.a, POINTS[-1]), lg_size(g.b, POINTS[-1])
                if min(parts) < max(parts) / 4:
                    continue
            seen.add(text)
            rows.append((text, g.words(), values))
    return rows


def read(formula, rows=None, limit=6):
    local = {"n": n, "lg": lambda x: sp.log(x, 2), "ln": sp.log, "log2": lambda x: sp.log(x, 2)}
    expr = sp.sympify(formula, locals=local)
    f = sp.lambdify(n, expr, "mpmath")
    target = [mp.log(f(mp.mpf(v)), 2) for v in POINTS]
    rows = rows or table()
    exact, leading = [], []
    for text, words, values in rows:
        gaps = [abs(a - b) for a, b in zip(values, target)]
        if all(gap < mp.mpf(10) ** -25 * max(1, abs(t)) for gap, t in zip(gaps, target)):
            exact.append((text, words))
        elif gaps[-1] < 0.1 and gaps[-1] < 0.75 * gaps[-2] < 0.75 ** 2 * gaps[-3]:
            rel = mp.mpf(2) ** (values[-1] - target[-1]) - 1          # measure / formula - 1 at n = 2^64
            leading.append((abs(rel), text, words, rel))
    exact.sort(key=lambda r: len(r[0]))
    exact = exact[:6]
    leading.sort(key=lambda r: (r[0], len(r[1])))
    return exact, [(t, w, float(r)) for _, t, w, r in leading[:limit]]


def show(formula, rows=None):
    exact, leading = read(formula, rows)
    print(f"{formula}")
    for text, words in exact:
        print(f"   =  {text:30}  {words}")
    for text, words, rel in leading:
        print(f"   ~  {text:30}  {words}   ({rel:+.2g} at n = 2^64)")
    if not exact and not leading:
        print("   no generator of this depth")
    return exact, leading


def selftest():
    rows = table()
    texts = lambda pairs: {t for t, *_ in pairs}
    exact, leading = show("n*lg(n)", rows)
    assert "name ([n] -> [n])" in texts(exact) and "visit ([n] x Lev [n])" in texts(exact)
    assert "name Ord [n]" in texts(leading)
    exact, _ = show("n*(n-1)/2", rows)
    assert "visit Sub_2 [n]" in texts(exact)
    exact, _ = show("2**n", rows)
    assert "visit Sub [n]" in texts(exact)
    exact, _ = show("n**2 * 2**n", rows)
    assert any("Sub [n]" in t and t.startswith("visit") for t in texts(exact))
    exact, _ = show("lg(lg(n))", rows)
    assert "name Lev [n]" in texts(exact)
    exact, _ = show("n**lg(3)", rows)
    assert "visit (Lev [n] -> [3])" in texts(exact)
    exact, _ = show("n**lg(n)", rows)
    assert "visit (Lev [n] -> [n])" in texts(exact)
    exact, _ = show("factorial(n)", rows)
    assert "visit Ord [n]" in texts(exact)
    exact, leading = show("n**2", rows)
    assert "visit ([n] x [n])" in texts(exact) and "visit ([2] -> [n])" in texts(exact)
    print(f"{len(rows)} distinct demands in the table")
    print("ALL PASS")


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--selftest":
        selftest()
    elif len(sys.argv) == 2:
        show(sys.argv[1])
    else:
        print(__doc__)
