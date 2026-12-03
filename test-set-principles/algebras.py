"""algebras.py -- the finite algebras studied in NOTES.md, as operation tables for ta.py."""
import itertools
import numpy as np
from ta import Algebra

LATTICE = "lattice operations are terms (lattice-based => congruence distributive)"
MAJ = "has a majority term (=> congruence distributive)"


def _bin(n, f):
    return np.array([[f(x, y) for y in range(n)] for x in range(n)], dtype=np.uint8)


def _un(n, f):
    return np.array([f(x) for x in range(n)], dtype=np.uint8)


def chain(m, consts=()):
    ops = [("min", _bin(m, min)), ("max", _bin(m, max))]
    ops += [(f"c{c}", np.array(c, dtype=np.uint8)) for c in consts]
    return Algebra(f"chain{m}(min,max)" + (f"+consts{list(consts)}" if consts else ""), m, ops, cd=LATTICE)


def kleene(m):
    """m-element chain with min, max and x -> m-1-x."""
    return Algebra(f"Kleene{m}", m, [("min", _bin(m, min)), ("max", _bin(m, max)),
                                     ("neg", _un(m, lambda x: m - 1 - x))], cd=LATTICE)


def lukasiewicz(m):
    """MV-chain with m+1 elements {0..m}: x (+) y = min(m, x+y), not x = m - x.
    = unsigned saturating arithmetic with cap m (uadd.sat, bitwise not)."""
    return Algebra(f"Luk{m + 1} (MV-chain, cap {m})", m + 1,
                   [("oplus", _bin(m + 1, lambda x, y: min(m, x + y))),
                    ("not", _un(m + 1, lambda x: m - x))], cd=LATTICE)


def sat(m, sub=False):
    """{0..m} with saturating addition, min, max (and optionally saturating subtraction)."""
    ops = [("oplus", _bin(m + 1, lambda x, y: min(m, x + y))),
           ("min", _bin(m + 1, min)), ("max", _bin(m + 1, max))]
    if sub:
        ops.append(("ominus", _bin(m + 1, lambda x, y: max(0, x - y))))
    return Algebra(f"sat{m}(+sat,min,max{',-sat' if sub else ''})", m + 1, ops, cd=LATTICE)


def minplus(m):
    """Truncated tropical semiring {0..m}: min and addition capped at m (m plays infinity)."""
    return Algebra(f"minplus{m}(min,+sat)", m + 1,
                   [("min", _bin(m + 1, min)), ("plus", _bin(m + 1, lambda x, y: min(m, x + y)))])


def majority2():
    t = np.zeros((2, 2, 2), dtype=np.uint8)
    for x, y, z in itertools.product(range(2), repeat=3):
        t[x, y, z] = 1 if x + y + z >= 2 else 0
    return Algebra("2-element majority", 2, [("maj", t)], cd=MAJ)


def median3():
    t = np.zeros((3, 3, 3), dtype=np.uint8)
    for x, y, z in itertools.product(range(3), repeat=3):
        t[x, y, z] = sorted((x, y, z))[1]
    return Algebra("3-chain median", 3, [("med", t)], cd=MAJ)


def dual_discriminator3():
    t = np.zeros((3, 3, 3), dtype=np.uint8)
    for x, y, z in itertools.product(range(3), repeat=3):
        t[x, y, z] = x if x == y else z
    return Algebra("3-element dual discriminator", 3, [("d", t)], cd=MAJ)


def majority3_first():
    """A third majority operation on 3 elements: majority value if two arguments agree, else the
    first argument."""
    t = np.zeros((3, 3, 3), dtype=np.uint8)
    for x, y, z in itertools.product(range(3), repeat=3):
        t[x, y, z] = y if y == z else x
    return Algebra("3-element majority (else first)", 3, [("m", t)], cd=MAJ)


# ---- nonempty-subset algebras ----------------------------------------------------------

def _subset_labels(K):
    names = "abcdefgh"
    return ["".join(names[i] for i in range(K) if (mask >> i) & 1) for mask in range(1, 2**K)]


def kfol(K, perms=False, consts=False):
    """Owned choice on nonempty subsets of K players: S (+)_r T = {r} if S = {r} or T = {r},
    else S u T.  Element index = bitmask - 1."""
    n = 2**K - 1

    def owned(r):
        def f(x, y):
            S, T = x + 1, y + 1
            if S == 1 << r or T == 1 << r:
                return (1 << r) - 1
            return (S | T) - 1
        return f

    ops = [(f"ch{r}", _bin(n, owned(r))) for r in range(K)]
    if perms:
        def act(perm):
            def f(x):
                S = x + 1
                T = 0
                for i in range(K):
                    if (S >> i) & 1:
                        T |= 1 << perm[i]
                return T - 1
            return f
        swap = list(range(K)); swap[0], swap[1] = 1, 0
        cyc = [(i + 1) % K for i in range(K)]
        ops += [("swap01", _un(n, act(swap))), ("cycle", _un(n, act(cyc)))]
    if consts:
        ops += [(f"at{r}", np.array((1 << r) - 1, dtype=np.uint8)) for r in range(K)]
    name = f"KFOL K={K}" + (" +perms" if perms else "") + (" +consts" if consts else "")
    return Algebra(name, n, ops, labels=_subset_labels(K))


def fitch(K):
    """Fitch parsimony: S * T = S n T if nonempty else S u T, on nonempty subsets of K states."""
    n = 2**K - 1

    def f(x, y):
        S, T = x + 1, y + 1
        return ((S & T) or (S | T)) - 1
    return Algebra(f"Fitch K={K}", n, [("fitch", _bin(n, f))], labels=_subset_labels(K))


# ---- signed machine chains --------------------------------------------------------------

def signed(w, neg="sat", absop=False, consts=(), sgn=False, both=False):
    """Two's-complement w-bit integers lo..hi (lo = -2^(w-1)) as a chain, element index = x - lo.
    neg = 'sat' : -lo = hi (saturating negation);  neg = 'wrap' : -lo = lo (machine negation)."""
    H = 1 << (w - 1)
    n = 2 * H
    lo = -H

    def ng(i):
        x = i + lo
        if x == lo:
            return (n - 1) if neg == "sat" else 0
        return -x - lo

    ops = [("min", _bin(n, min)), ("max", _bin(n, max)), ("neg", _un(n, ng))]
    if absop:
        ops.append(("abs", _un(n, lambda i: i if i + lo >= 0 else ng(i))))
    if sgn:     # signum, values -1, 0, 1
        ops.append(("sgn", _un(n, lambda i: (0 if i + lo == 0 else (1 if i + lo > 0 else -1)) - lo)))
    if both:    # the other negation as well (saturating if neg == 'wrap', and conversely)
        ops.append(("neg2", _un(n, lambda i: -(i + lo) - lo if i else (0 if neg == "sat" else n - 1))))
    for c in consts:
        ops.append((f"c{c}", np.array(c - lo, dtype=np.uint8)))
    labels = [str(i + lo) for i in range(n)]
    return Algebra(f"int{w}(min,max,neg[{neg}]{',abs' if absop else ''}{',sgn' if sgn else ''}{',neg2' if both else ''}"
                   + (f",consts{list(consts)}" if consts else "") + ")", n, ops, labels=labels, cd=LATTICE)


def boolean2():
    return Algebra("2-element Boolean algebra", 2,
                   [("and", _bin(2, min)), ("or", _bin(2, max)), ("not", _un(2, lambda x: 1 - x))],
                   cd=LATTICE)


def intervals(k, hull=True):
    """Closed intervals [a,b] with -k <= a <= b <= k: min and max endpoint-wise, negation
    -[a,b] = [-b,-a], and (optionally) the interval hull (join of the abstract domain)."""
    els = [(a, b) for a in range(-k, k + 1) for b in range(a, k + 1)]
    ix = {e: i for i, e in enumerate(els)}
    n = len(els)
    ops = [("min", _bin(n, lambda i, j: ix[(min(els[i][0], els[j][0]), min(els[i][1], els[j][1]))])),
           ("max", _bin(n, lambda i, j: ix[(max(els[i][0], els[j][0]), max(els[i][1], els[j][1]))])),
           ("neg", _un(n, lambda i: ix[(-els[i][1], -els[i][0])]))]
    if hull:
        ops.append(("hull", _bin(n, lambda i, j: ix[(min(els[i][0], els[j][0]), max(els[i][1], els[j][1]))])))
    return Algebra(f"intervals[-{k},{k}](min,max,neg{',hull' if hull else ''})", n, ops,
                   labels=[f"[{a},{b}]" for a, b in els], cd=LATTICE)
