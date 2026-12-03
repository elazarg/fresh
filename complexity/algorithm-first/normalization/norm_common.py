"""Shared helpers for slow_examples.py (written as referee checks of
complexity/algorithm-first/normalization).  Written independently of Codex's check.py.

Everything is exact: tables are tuples of tuples of int / Fraction / QSurd.
Log convention: "divide a row by its k-th smallest entry" = subtract the
k-th order statistic (1-based, with multiplicity) of the row.
"""
from fractions import Fraction
from functools import total_ordering
from math import comb, gcd, lcm


# ---------------------------------------------------------------- order stats
def kth_count(values, k):
    """k-th smallest (1-based, ties counted with multiplicity), found by the
    counting definition  #{x<v} <= k-1  and  #{x<=v} >= k  rather than by
    indexing a sorted list.  Reference implementation (slow)."""
    for v in values:
        lt = 0
        le = 0
        for x in values:
            if x < v:
                lt += 1
                le += 1
            elif x == v:
                le += 1
        if lt <= k - 1 and le >= k:
            return v
    raise AssertionError("no order statistic found")


def kth(values, k):
    """k-th smallest, 1-based, ties with multiplicity.  Fast version; it is
    asserted equal to kth_count on random data by self_test() below (run by
    a review script since deleted)."""
    return sorted(values)[k - 1]


def self_test(trials=20000, seed=1):
    import random
    rng = random.Random(seed)
    for _ in range(trials):
        n = rng.randint(1, 8)
        vals = [Fraction(rng.randint(-4, 4), rng.choice((1, 1, 2, 3))) for _ in range(n)]
        k = rng.randint(1, n)
        assert kth(vals, k) == kth_count(vals, k)
    for _ in range(trials // 20):
        n = rng.randint(1, 6)
        vals = [QSurd((rng.randint(-2, 2), rng.randint(-2, 2), rng.randint(-1, 1))) for _ in range(n)]
        k = rng.randint(1, n)
        assert kth(vals, k) == kth_count(vals, k)
    return True


def row_pass(tab, k):
    out = []
    for row in tab:
        p = kth(row, k)
        out.append(tuple(x - p for x in row))
    return tuple(out)


def col_pass(tab, ell):
    m, n = len(tab), len(tab[0])
    piv = [kth([tab[i][j] for i in range(m)], ell) for j in range(n)]
    return tuple(tuple(tab[i][j] - piv[j] for j in range(n)) for i in range(m))


def full_pass(tab, k, ell):
    return col_pass(row_pass(tab, k), ell)


def is_row_normalised(tab, k):
    return all(kth(row, k) == 0 for row in tab)


def is_col_normalised(tab, ell):
    m, n = len(tab), len(tab[0])
    return all(kth([tab[i][j] for i in range(m)], ell) == 0 for j in range(n))


def is_simul(tab, k, ell):
    return is_row_normalised(tab, k) and is_col_normalised(tab, ell)


# ------------------------------------------------- the offset map T of NOTES
def r_of(a, z, k):
    return [kth([a[i][j] + z[j] for j in range(len(z))], k) for i in range(len(a))]


def T_of(a, z, k, ell):
    """T_j(z) = - (ell-th smallest over i of a_ij - r_i(z))."""
    m, n = len(a), len(z)
    r = r_of(a, z, k)
    return tuple(-kth([a[i][j] - r[i] for i in range(m)], ell) for j in range(n))


# ------------------------------------------------------------ cycle detection
def orbit_cycle(tab, k, ell, max_passes=100000):
    """Iterate full passes from tab.  Returns (preperiod, period, cycle_tables)
    where preperiod = number of full passes before the orbit first enters its
    cycle, or None if no repeat within max_passes.  Exact (dict of states)."""
    seen = {}
    hist = []
    cur = tab
    for t in range(max_passes + 1):
        if cur in seen:
            s = seen[cur]
            return s, t - s, hist[s:t]
        seen[cur] = t
        hist.append(cur)
        cur = full_pass(cur, k, ell)
    return None


def passes_to_fixed(tab, k, ell, max_passes=100000):
    """Number of full passes until a full pass changes nothing; None if cap."""
    cur = tab
    for t in range(max_passes + 1):
        nxt = full_pass(cur, k, ell)
        if nxt == cur:
            return t, cur
        cur = nxt
    return None, cur


# ---------------------------------------------------------- rank compatibility
def intervals_meet(m, n, k, ell):
    """open intervals ((k-1)/n, k/n) and ((ell-1)/m, ell/m) intersect."""
    lo = max(Fraction(k - 1, n), Fraction(ell - 1, m))
    hi = min(Fraction(k, n), Fraction(ell, m))
    return lo < hi


def landau(s):
    """Landau's function g(s): max order of a permutation of s letters."""
    best = 1

    def rec(rem, start, cur):
        nonlocal best
        best = max(best, cur)
        for c in range(start, rem + 1):
            rec(rem - c, c, lcm(cur, c))

    rec(s, 2, 1)
    return best


def perm_order(perm):
    seen = [False] * len(perm)
    o = 1
    for i in range(len(perm)):
        if not seen[i]:
            c = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                c += 1
            o = lcm(o, c)
    return o


# ----------------------------------------------------------- irrational logs
_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61,
           67, 71, 73, 79, 83, 89, 97)
_ROOTS = (1.0,) + tuple(p ** 0.5 for p in _PRIMES)


@total_ordering
class QSurd:
    """Element c0 + c1*sqrt(2) + c2*sqrt(3) + c3*sqrt(5) + ... with integer
    (or Fraction) coefficients c_i.  1 and the square roots of distinct primes
    are linearly independent over Q, so the element is zero iff all c_i are
    zero.  Otherwise its sign is decided by a float fast path with a generous
    error margin and, when that is inconclusive, rigorously by flint ball
    arithmetic at increasing precision.  Only +, -, comparison are needed."""
    __slots__ = ("c", "_h", "f", "mag")
    DIM = 1 + len(_PRIMES)

    def __init__(self, coeffs):
        c = tuple(coeffs)
        if len(c) < self.DIM:
            c = c + (0,) * (self.DIM - len(c))
        self.c = c
        self._h = hash(c)
        self.f = sum(float(ci) * r for ci, r in zip(c, _ROOTS) if ci)
        self.mag = sum(abs(float(ci)) * r for ci, r in zip(c, _ROOTS) if ci)

    @staticmethod
    def _coerce(o):
        if isinstance(o, QSurd):
            return o
        return QSurd((o,))

    def __add__(self, o):
        o = self._coerce(o)
        return QSurd(tuple(x + y for x, y in zip(self.c, o.c)))

    __radd__ = __add__

    def __sub__(self, o):
        o = self._coerce(o)
        return QSurd(tuple(x - y for x, y in zip(self.c, o.c)))

    def __rsub__(self, o):
        return self._coerce(o) - self

    def __neg__(self):
        return QSurd(tuple(-x for x in self.c))

    def __mul__(self, o):
        if isinstance(o, QSurd):
            raise TypeError("QSurd supports only rational scalar multiples")
        return QSurd(tuple(x * o for x in self.c))

    __rmul__ = __mul__

    def sign(self):
        if not any(self.c):
            return 0
        if abs(self.f) > 1e-9 * (self.mag + 1.0):
            return 1 if self.f > 0 else -1
        import flint
        prec = 256
        while True:
            flint.ctx.prec = prec
            tot = flint.arb(0)
            for i, ci in enumerate(self.c):
                if ci:
                    fr = Fraction(ci)
                    q = flint.arb(flint.fmpq(fr.numerator, fr.denominator))
                    tot += q if i == 0 else q * flint.arb(_PRIMES[i - 1]).sqrt()
            if tot > 0:
                return 1
            if tot < 0:
                return -1
            prec *= 4
            if prec > 1 << 20:
                raise ArithmeticError("sign undecided")

    def __eq__(self, o):
        o = self._coerce(o)
        return self.c == o.c

    def __lt__(self, o):
        o = self._coerce(o)
        if self.c == o.c:
            return False
        d = self.f - o.f
        if abs(d) > 1e-9 * (self.mag + o.mag + 1.0):
            return d < 0
        return (self - o).sign() < 0

    def __hash__(self):
        return self._h

    def __float__(self):
        return self.f

    def __repr__(self):
        parts = []
        for i, ci in enumerate(self.c):
            if ci:
                parts.append(f"{ci}" if i == 0 else f"{ci}*sqrt({_PRIMES[i-1]})")
        return "(" + " + ".join(parts) + ")" if parts else "0"


# ------------------------------------------------ exact accelerated iteration
def _hold(delta, rate):
    """Largest integer N >= 0 such that delta + M*rate has the same sign as
    delta for every integer 0 <= M <= N (None = for ever).  Uses comparisons
    and integer multiples only, so it works for int, Fraction and QSurd."""
    if rate == 0:
        return None
    if delta == 0:
        return 0
    pos = delta > 0
    if (rate > 0) == pos:
        return None
    same = (lambda N: (delta + rate * N) > 0) if pos else (lambda N: (delta + rate * N) < 0)
    hi = 1
    while same(hi):
        hi *= 2
        if hi > 1 << 4000:
            raise ArithmeticError("horizon overflow")
    lo = hi // 2          # same(lo) holds (lo = 0 trivially)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if same(mid):
            lo = mid
        else:
            hi = mid
    return lo


def _line_horizon(x, e, k):
    """x: one row/column now (N=0); e: its per-period increment.  Find a cell c
    that is a k-th order statistic both at N=0 (x) and at N=-1 (x-e) and return
    how many further periods N the strict order pattern relative to c is
    certain to persist.  0 if no such cell."""
    best = 0
    xm = [a - b for a, b in zip(x, e)]
    p0 = kth(x, k)
    pm = kth(xm, k)
    for c in range(len(x)):
        if x[c] != p0 or xm[c] != pm:
            continue
        h = None
        for j in range(len(x)):
            if j == c:
                continue
            hj = _hold(x[j] - x[c], e[j] - e[c])
            if hj is not None and (h is None or hj < h):
                h = hj
        if h is None:
            return None
        best = max(best, h)
    return best


def fast_orbit(tab, k, ell, max_steps=200000, pmax=64, accel=True):
    """Exact iteration of full passes with exact 'linear regime' skipping.

    If for some p the last two blocks of p full passes changed the table by the
    same matrix E (tab_t - tab_{t-p} == tab_{t-p} - tab_{t-2p} != 0) and every
    pivot cell used in the last block is also a pivot cell one block earlier,
    then each pass is the same linear map on the next block as long as the
    order pattern around every pivot persists; _line_horizon bounds that from
    below, and that many blocks are skipped at once (minus a safety margin).
    Returns dict(status, preperiod, period, cycle, passes, jumped_passes)."""
    full = [tab]
    half = []
    time_last = 0
    steps = 0
    jumped = 0
    m, n = len(tab), len(tab[0])
    while steps < max_steps:
        h = row_pass(full[-1], k)
        nxt = col_pass(h, ell)
        half.append(h)
        full.append(nxt)
        steps += 1
        time_last += 1
        L = len(full)
        for p in range(1, min(pmax, L - 1) + 1):
            if full[L - 1 - p] == nxt:
                return dict(status="cycle", preperiod=time_last - p, period=p,
                            cycle=full[L - 1 - p:L - 1], passes=time_last, jumped_passes=jumped)
        if accel and steps % 4 == 0:
            for p in range(1, min(pmax, (L - 1) // 2) + 1):
                A0, A1, A2 = full[L - 1], full[L - 1 - p], full[L - 1 - 2 * p]
                if all(A0[i][j] - A1[i][j] == A1[i][j] - A2[i][j] for i in range(m) for j in range(n)):
                    horizon = None
                    Efull, Ehalf = [], []
                    for s in range(p + 1):
                        X0, Xm = full[L - 1 - p + s], full[L - 1 - 2 * p + s]
                        Efull.append(tuple(tuple(X0[i][j] - Xm[i][j] for j in range(n)) for i in range(m)))
                    for s in range(p):
                        Y0, Ym = half[L - 1 - p + s], half[L - 1 - 2 * p + s]
                        Ehalf.append(tuple(tuple(Y0[i][j] - Ym[i][j] for j in range(n)) for i in range(m)))
                    for s in range(p):
                        X0 = full[L - 1 - p + s]
                        for i in range(m):
                            hz = _line_horizon(X0[i], Efull[s][i], k)
                            if hz is not None and (horizon is None or hz < horizon):
                                horizon = hz
                        Y0 = half[L - 1 - p + s]
                        for j in range(n):
                            hz = _line_horizon([Y0[i][j] for i in range(m)],
                                               [Ehalf[s][i][j] for i in range(m)], ell)
                            if hz is not None and (horizon is None or hz < horizon):
                                horizon = hz
                        if horizon == 0:
                            break
                    if horizon is None:
                        raise ArithmeticError("unbounded linear regime with nonzero increment")
                    Nj = horizon - pmax - 2
                    if Nj > 0:
                        add = lambda X, E: tuple(tuple(X[i][j] + E[i][j] * Nj for j in range(n)) for i in range(m))
                        new_full = [add(full[L - 1 - 2 * p + s], Efull[s]) for s in range(p)] + \
                                   [add(full[L - 1 - p + s], Efull[s]) for s in range(p + 1)]
                        new_half = [add(half[L - 1 - 2 * p + s], Ehalf[s]) for s in range(p)] + \
                                   [add(half[L - 1 - p + s], Ehalf[s]) for s in range(p)]
                        full, half = new_full, new_half
                        time_last += Nj * p
                        jumped += Nj * p
                    break
        if len(full) > 4 * pmax + 8:
            cut = len(full) - (2 * pmax + 2)
            full = full[cut:]
            half = half[cut:]
    return dict(status="cap", preperiod=None, period=None, cycle=None, passes=time_last, jumped_passes=jumped)


def report(ok, label, detail=""):
    print(("PASS" if ok else "FAIL") + "  " + label + (("  | " + detail) if detail else ""))
    return ok
