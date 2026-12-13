"""Eight-state family with a prescribed first persistent binary observation."""
from fractions import Fraction as F
from itertools import product

# The first four states have tag A, the last four tag B.
LETTERS = tuple(product("AB", (-1, 1), (-1, 1)))


def onset(m):
    """Parameter m is a positive integer or a rational strictly between 1 and 3."""
    if not isinstance(m, (int, F)) or m < 1 or (m.denominator > 1 and m >= 3):
        raise ValueError("expected a positive integer or a rational between 1 and 3")
    a, b = m.as_integer_ratio()
    return a if b == 1 else a+3*b-2


def modes(m):
    """Yield name, eigenvalue and an integral orthogonal eigenvector."""
    onset(m)
    a, b = m.as_integer_ratio()
    base = F(2*a+1, 2*a+2) if b == 1 else F(4*b-1, 4*b)
    yield "constant", F(1), (1,)*8
    yield "z", F(1, 17), tuple(1+12*x*y if tag == "A" else -1 for tag, x, y in LETTERS)
    yield "w", F(1, 19), tuple(6-x*y if tag == "A" else -6 for tag, x, y in LETTERS)
    for name, cost in [("Ax", 0), ("Ay", b), ("Bx", -b), ("By", -2*b), ("Bxy", a)]:
        yield name, base**cost / 67, tuple(
            ({"x": x, "y": y, "xy": x*y}[name[1:]] if tag == name[0] else 0)
            for tag, x, y in LETTERS)


def chain(m):
    """The actual 8 by 8 transition matrix, in LETTERS order."""
    return _assemble(modes(m))


def _assemble(basis):
    rows = [[F(0)]*8 for _ in range(8)]
    for _, eigenvalue, v in basis:
        scale = eigenvalue / sum(x*x for x in v)
        for i, a in enumerate(v):
            for j, b in enumerate(v):
                rows[i][j] += scale*a*b
    return tuple(map(tuple, rows))


def assignment(tags, parameter=None):
    """Return one full-support product of local characters for this tag word."""
    m = len(tags)
    if not m or any(tag not in ("A", "B") for tag in tags):
        raise ValueError("need a nonempty tag word")
    r = tags.count("B")
    if parameter is not None:
        if onset(parameter) != m:
            raise ValueError("tag word length must equal the threshold")
        a, b = parameter.as_integer_ratio()
        if b > 1:
            # Start every ordinary B at -2 and every A at zero. Each can
            # increase by one. The special positions have cost a/b.
            blocks = 0 if 2*r <= m else (1 if r < a+2*b else 2)
            special = blocks*b
            increase = 2*r - blocks*(a+2*b)
            ones = min(increase, r-special)
            ay = increase-ones
            left = iter(["Ay"]*ay + ["Ax"]*(m-r-ay))
            right = iter(["Bxy"]*special + ["Bx"]*ones + ["By"]*(r-special-ones))
            return tuple(next(left if t == "A" else right) for t in tags)
    delta = m % 2
    if r <= m//2:
        a = iter(["Ay"]*(r+delta) + ["Ax"]*(m-2*r-delta))
        return tuple(next(a) if t == "A" else "Bx" for t in tags)
    twos = m-delta-(r-1)
    b = iter(["Bxy"] + ["By"]*twos + ["Bx"]*(r-1-twos))
    return tuple("Ax" if t == "A" else next(b) for t in tags)


def readout(word, parameter=None):
    """Binary output on state indices 0 to 7. Default parameter is word length."""
    if not len(word) or any(i not in range(8) for i in word):
        raise ValueError("need a nonempty word in the eight states")
    names = assignment([LETTERS[i][0] for i in word], parameter)
    sign = 1
    for i, name in zip(word, names):
        _, x, y = LETTERS[i]
        sign *= {"x": x, "y": y, "xy": x*y}[name[1:]]
    return (1+sign)//2


def tuned(m, cap, loss):
    """Return (matrix, gap) for a prescribed rational TV cap and relative loss.

    The usual readout still works. All comparisons and parameters are exact.
    See gap.md for why the matrix has threshold m.
    """
    from sympy import nextprime

    cap, loss = F(cap), F(loss)
    if not isinstance(m, int) or m < 1 or not 0 < cap < 1 or not 0 < loss < 1:
        raise ValueError("need a positive integer and cap, loss strictly in (0,1)")
    # Find an odd-over-odd rational strictly between cap*(1-loss/(2m)) and cap.
    denom = 3
    while True:
        num = (cap.numerator*denom - 1)//cap.denominator
        c = F(num if num % 2 else num-1, denom)
        if c > cap*(1-loss/(2*m)):
            break
        denom = 2*denom+1

    # These primes isolate the counts of z and w in every spectral product.
    margin = min((cap-c)/4, (1-c)/16)
    p = int(nextprime(max(denom, int(2/margin))))
    r = int(nextprime(p))
    power = 2
    while True:
        q = F(power-1, power)
        if (q > 1-loss/2 and c*(1-q**m) <= margin
                and c*(q**-2-1) <= margin):
            break
        power *= 2
    rates = {"constant": F(1), "z": c*F(p-2, p), "w": c*F(r-2, r),
             "Ax": c, "Ay": c*q, "Bx": c/q, "By": c/q**2, "Bxy": c*q**m}
    rows = _assemble((name, rates[name], v) for name, _, v in modes(m))
    return rows, c**m * q**(m % 2)
