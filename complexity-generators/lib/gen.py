"""Generators and demands: a small calculus in which a cost is written as what produces it.

A *generator* is a finite collection of cases, written by how a case is chosen:

    One(n)          [n]          one of n
    A + B                        an A or a B
    A * B           A x B        an A and a B, chosen independently
    A ** k          A^k          k independent A's
    Fun(K, A)       (K -> A)     an A for each element of K
    Sub(A)                       a subset of A
    Sub(A, k)       Sub_k A      k of the elements of A
    Order(A)        Ord A        an order of the elements of A
    Inj(K, A)       (K >-> A)    different A's for the elements of K
    A / G                        an A, with G forgotten (G acts freely)
    Lev(A)                       the yes/no questions of a name for A
    Each(lo, hi, f)              an f(k) for every k from lo to hi, independently
    Any(lo, hi, f)               an f(k) for one k from lo to hi
    Known(label, size, words)    anything else whose number of cases is known

A *demand* says what has to be done with a generator:

    name(A)      tell which case of A is the actual one; measured in yes/no answers: log2 |A|
    visit(A)     do one unit of work for every case of A; measured in steps: |A|

Numbers appear only through `size()` (cases), `bits()` (log2 of cases) and `Demand.measure()`.
Everything is exact (sympy); parameters may be symbols.
"""
import itertools

import sympy as sp

LOG2E = 1 / sp.log(2)


def log2(x):
    return sp.log(x) / sp.log(2)


def lfact(n, stirling=False):
    """log2(n!) exactly, or by Stirling's formula without the 1/(12n) correction."""
    n = sp.sympify(n)
    if stirling:
        return n * log2(n) - n * LOG2E + log2(2 * sp.pi * n) / 2
    return log2(sp.factorial(n))


def h(p):
    """Binary entropy: the bits in one yes/no answer that is 'yes' a fraction p of the time."""
    p = sp.sympify(p)
    return -p * log2(p) - (1 - p) * log2(1 - p)


def gen(x):
    return x if isinstance(x, Gen) else One(x)


class Gen:
    atomic = False

    def __add__(self, other):
        return Either(self, gen(other))

    def __radd__(self, other):
        return Either(gen(other), self)

    def __mul__(self, other):
        return Both(self, gen(other))

    def __rmul__(self, other):
        return Both(gen(other), self)

    def __pow__(self, k):
        return Copies(self, k)

    def __truediv__(self, other):
        return Forget(self, gen(other))

    def size(self):
        raise NotImplementedError

    def bits(self, stirling=False):
        """log2 of the number of cases, computed along the structure (so that a product becomes
        a sum before any number is formed)."""
        return log2(self.size())

    def count(self):
        """Number of cases as a Python int (numeric parameters only)."""
        s = sp.nsimplify(self.size())
        assert s.is_Integer, (self, s)
        return int(s)

    def elements(self):
        raise NotImplementedError(f"no enumeration for {self}")

    def _wrap(self):
        return str(self) if self.atomic else f"({self})"

    def __repr__(self):
        return str(self)


class One(Gen):
    atomic = True

    def __init__(self, n):
        self.n = sp.sympify(n)

    def size(self):
        return self.n

    def elements(self):
        return iter(range(self.count()))

    def __str__(self):
        return f"[{self.n}]"

    def words(self):
        return f"one of {self.n}"


class Either(Gen):
    def __init__(self, a, b):
        self.a, self.b = a, b

    def size(self):
        return self.a.size() + self.b.size()

    def elements(self):
        return itertools.chain(((0, x) for x in self.a.elements()), ((1, y) for y in self.b.elements()))

    def __str__(self):
        return f"{self.a._wrap()} + {self.b._wrap()}"

    def words(self):
        return f"{self.a.words()}, or else {self.b.words()}"


class Both(Gen):
    def __init__(self, a, b):
        self.a, self.b = a, b

    def size(self):
        return self.a.size() * self.b.size()

    def bits(self, stirling=False):
        return self.a.bits(stirling) + self.b.bits(stirling)

    def elements(self):
        return itertools.product(self.a.elements(), self.b.elements())

    def __str__(self):
        return f"{self.a._wrap()} x {self.b._wrap()}"

    def words(self):
        return f"{self.a.words()}, and independently {self.b.words()}"


class Copies(Gen):
    def __init__(self, a, k):
        self.a, self.k = a, sp.sympify(k)

    def size(self):
        return self.a.size() ** self.k

    def bits(self, stirling=False):
        return self.k * self.a.bits(stirling)

    def elements(self):
        return itertools.product(list(self.a.elements()), repeat=int(self.k))

    def __str__(self):
        return f"{self.a._wrap()}^{self.k}"

    def words(self):
        return f"{self.k} independent copies of: {self.a.words()}"


class Fun(Gen):
    atomic = True

    def __init__(self, k, a):
        self.k, self.a = gen(k), gen(a)

    def size(self):
        return self.a.size() ** self.k.size()

    def bits(self, stirling=False):
        return self.k.size() * self.a.bits(stirling)

    def elements(self):
        return itertools.product(list(self.a.elements()), repeat=self.k.count())

    def __str__(self):
        return f"({self.k._wrap()} -> {self.a._wrap()})"

    def words(self):
        return f"for each of ({self.k.words()}): {self.a.words()}"


class Sub(Gen):
    atomic = True

    def __init__(self, a, k=None):
        self.a, self.k = gen(a), (None if k is None else sp.sympify(k))

    def size(self):
        n = self.a.size()
        return 2 ** n if self.k is None else sp.binomial(n, self.k)

    def bits(self, stirling=False):
        n = self.a.size()
        if self.k is None:
            return n
        return lfact(n, stirling) - lfact(self.k, stirling) - lfact(n - self.k, stirling)

    def elements(self):
        items = list(self.a.elements())
        if self.k is not None:
            return (frozenset(c) for c in itertools.combinations(items, int(self.k)))
        return (frozenset(x for i, x in enumerate(items) if m >> i & 1) for m in range(1 << len(items)))

    def __str__(self):
        return f"Sub {self.a._wrap()}" if self.k is None else f"Sub_{self.k} {self.a._wrap()}"

    def words(self):
        if self.k is None:
            return f"a subset of ({self.a.words()})"
        return f"{self.k} of ({self.a.words()})"


class Order(Gen):
    atomic = True

    def __init__(self, a):
        self.a = gen(a)

    def size(self):
        return sp.factorial(self.a.size())

    def bits(self, stirling=False):
        return lfact(self.a.size(), stirling)

    def elements(self):
        return itertools.permutations(list(self.a.elements()))

    def __str__(self):
        return f"Ord {self.a._wrap()}"

    def words(self):
        return f"an order of ({self.a.words()})"


class Inj(Gen):
    atomic = True

    def __init__(self, k, a):
        self.k, self.a = gen(k), gen(a)

    def size(self):
        return sp.ff(self.a.size(), self.k.size())

    def bits(self, stirling=False):
        n, k = self.a.size(), self.k.size()
        return lfact(n, stirling) - lfact(n - k, stirling)

    def elements(self):
        return itertools.permutations(list(self.a.elements()), self.k.count())

    def __str__(self):
        return f"({self.k._wrap()} >-> {self.a._wrap()})"

    def words(self):
        return f"for each of ({self.k.words()}), a different one of ({self.a.words()})"


class Forget(Gen):
    def __init__(self, a, g):
        self.a, self.g = a, g

    def size(self):
        return self.a.size() / self.g.size()

    def bits(self, stirling=False):
        return self.a.bits(stirling) - self.g.bits(stirling)

    def __str__(self):
        return f"{self.a._wrap()} / {self.g._wrap()}"

    def words(self):
        return f"{self.a.words()}; forgetting {self.g.words()}"


class Lev(Gen):
    atomic = True

    def __init__(self, a, base=2):
        self.a, self.base = gen(a), sp.sympify(base)

    def size(self):
        return self.a.bits() / log2(self.base)

    def bits(self, stirling=False):
        return log2(self.a.bits(stirling) / log2(self.base))

    def elements(self):
        return iter(range(self.count()))

    def __str__(self):
        return f"Lev {self.a._wrap()}" if self.base == 2 else f"Lev_{self.base} {self.a._wrap()}"

    def words(self):
        kind = "yes/no" if self.base == 2 else f"{self.base}-way"
        return f"one of the {kind} questions that name ({self.a.words()})"


class Each(Gen):
    """An f(k) for every k = lo..hi, chosen independently (a product over a range)."""

    def __init__(self, lo, hi, f, var="k"):
        self.lo, self.hi, self.f, self.var = sp.sympify(lo), sp.sympify(hi), f, var

    def _numeric(self):
        return self.lo.is_Integer and self.hi.is_Integer

    def _parts(self):
        return [gen(self.f(k)) for k in range(int(self.lo), int(self.hi) + 1)]

    def size(self):
        if self._numeric():
            return sp.Mul(*[p.size() for p in self._parts()])
        k = sp.Symbol(self.var, integer=True, positive=True)
        return sp.Product(gen(self.f(k)).size(), (k, self.lo, self.hi))

    def bits(self, stirling=False):
        if self._numeric():
            return sp.Add(*[p.bits(stirling) for p in self._parts()])
        k = sp.Symbol(self.var, integer=True, positive=True)
        return sp.Sum(gen(self.f(k)).bits(stirling), (k, self.lo, self.hi))

    def elements(self):
        return itertools.product(*[list(p.elements()) for p in self._parts()])

    def __str__(self):
        k = sp.Symbol(self.var)
        return f"Each_{{{self.var}={self.lo}..{self.hi}}} {gen(self.f(k))._wrap()}"

    def words(self):
        k = sp.Symbol(self.var)
        return f"for every {self.var} from {self.lo} to {self.hi}: {gen(self.f(k)).words()}"


class Any(Gen):
    """An f(k) for one k = lo..hi (a sum over a range)."""

    def __init__(self, lo, hi, f, var="k"):
        self.lo, self.hi, self.f, self.var = sp.sympify(lo), sp.sympify(hi), f, var

    def _parts(self):
        return [gen(self.f(k)) for k in range(int(self.lo), int(self.hi) + 1)]

    def size(self):
        if self.lo.is_Integer and self.hi.is_Integer:
            return sp.Add(*[p.size() for p in self._parts()])
        k = sp.Symbol(self.var, integer=True, positive=True)
        return sp.Sum(gen(self.f(k)).size(), (k, self.lo, self.hi))

    def elements(self):
        return ((i, x) for i, p in enumerate(self._parts()) for x in p.elements())

    def __str__(self):
        k = sp.Symbol(self.var)
        return f"Any_{{{self.var}={self.lo}..{self.hi}}} {gen(self.f(k))._wrap()}"

    def words(self):
        k = sp.Symbol(self.var)
        return f"for one {self.var} from {self.lo} to {self.hi}: {gen(self.f(k)).words()}"


class Known(Gen):
    atomic = True

    def __init__(self, label, size, words=None):
        self.label, self._size, self._words = label, sp.sympify(size), words or label

    def size(self):
        return self._size

    def __str__(self):
        return self.label

    def words(self):
        return self._words


# ------------------------------------------------------------------ demands
class Demand:
    """A formal sum of terms  coefficient * atom,  where an atom is `name A`, `visit A`,
    `h(p)` (one yes/no answer that is 'yes' a fraction p of the time) or a product of a visit
    and another demand.  `measure()` is the only place where a number is formed."""

    def __init__(self, terms=()):
        self.terms = []          # list of (coefficient, key, measure, unit)
        for t in terms:
            self._add(*t)

    def _add(self, coef, key, measure, unit):
        coef = sp.nsimplify(sp.sympify(coef))
        for i, (c, k, m, u) in enumerate(self.terms):
            if k == key:
                self.terms[i] = (sp.simplify(c + coef), k, m, u)
                break
        else:
            self.terms.append((coef, key, measure, unit))
        self.terms = [t for t in self.terms if t[0] != 0]

    def __add__(self, other):
        return Demand(self.terms + other.terms)

    def __sub__(self, other):
        return self + (-1) * other

    def __rmul__(self, c):
        return Demand([(sp.sympify(c) * k, key, m, u) for k, key, m, u in self.terms])

    __mul__ = __rmul__

    def __truediv__(self, other):
        return Rate(self, other)

    def measure(self):
        return sp.Add(*[c * m for c, _, m, _ in self.terms])

    def value(self, **subs):
        syms = {sp.Symbol(k): v for k, v in subs.items()}
        return float(sp.N(self.measure().subs(syms), 30))

    def units(self):
        return sorted({u for *_, u in self.terms})

    def __str__(self):
        if not self.terms:
            return "0"
        out = []
        for c, key, _, _ in self.terms:
            neg = c.could_extract_minus_sign()
            mag = -c if neg else c
            body = key if mag == 1 else (f"{mag} {key}" if mag.is_Atom else f"({mag}) {key}")
            out.append(("- " if neg else "+ ") + body)
        s = " ".join(out)
        return s[2:] if s.startswith("+ ") else s

    __repr__ = __str__


class Rate:
    """How many copies of what one step supplies are needed for what the problem asks."""

    def __init__(self, target, step):
        self.target, self.step = target, step

    def measure(self):
        return self.target.measure() / self.step.measure()

    def value(self, **subs):
        return self.target.value(**subs) / self.step.value(**subs)

    def __str__(self):
        return f"({self.target}) / ({self.step})"


def name(a):
    a = gen(a)
    return Demand([(1, f"name {a._wrap()}", a.bits(), "answers")])


def visit(a):
    a = gen(a)
    return Demand([(1, f"visit {a._wrap()}", a.size(), "steps")])


def answer(p):
    """One yes/no answer that is 'yes' a fraction p of the time."""
    p = sp.sympify(p)
    return Demand([(1, f"h({p})", h(p), "answers")])


def per(a, d):
    """The demand d once for every case of a."""
    a = gen(a)
    return Demand([(c, f"visit {a._wrap()} * {key}", a.size() * m, u) for c, key, m, u in d.terms])


def expand(a, factorials=True):
    """Rewrite `name a` by the laws of the calculus into names of simpler generators.
    The result has the same measure as name(a); tests/test_laws.py checks this."""
    a = gen(a)
    if isinstance(a, Both):
        return expand(a.a, factorials) + expand(a.b, factorials)                       # N1
    if isinstance(a, Copies):
        return a.k * expand(a.a, factorials)                                           # N2
    if isinstance(a, Fun):
        return a.k.size() * expand(a.a, factorials)                                    # N2
    if isinstance(a, Sub) and a.k is None:
        return visit(a.a)                                                              # N3
    if isinstance(a, Sub) and factorials:                                              # N6
        n = a.a.size()
        return name(Order(One(n))) - name(Order(One(a.k))) - name(Order(One(n - a.k)))
    if isinstance(a, Inj) and factorials:
        n, k = a.a.size(), a.k.size()
        return name(Order(One(n))) - name(Order(One(n - k)))
    if isinstance(a, Order) and not isinstance(a.a, One):
        return name(Order(One(a.a.size())))
    if isinstance(a, Forget):
        return expand(a.a, factorials) - expand(a.g, factorials)                       # N4
    if isinstance(a, Either):                                                          # N5
        p = sp.nsimplify(a.a.size() / (a.a.size() + a.b.size()))
        return answer(p) + p * expand(a.a, factorials) + (1 - p) * expand(a.b, factorials)
    if isinstance(a, Each) and a._numeric():
        out = Demand()
        for part in a._parts():
            out = out + expand(part, factorials)
        return out
    if isinstance(a, Lev) and a.base == 2:
        return name(a)
    return name(a)


def approx(a):
    """Bits of a generator with every factorial replaced by Stirling's formula
    n log2 n - n log2 e + (1/2) log2(2 pi n); the error is below 0.13/n bits per factorial."""
    return sp.simplify(sp.expand_log(gen(a).bits(stirling=True), force=True))
