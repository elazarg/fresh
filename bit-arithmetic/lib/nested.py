"""Beyond polynomial MBA: bitwise operators applied to arithmetic subexpressions ("MBA of MBA").

Sound, incomplete extension of mbatool: a congruence closure over canonical polynomials.

Atoms.  The atoms are the variables plus "opaque" atoms u_1, u_2, ...  An opaque atom is created
for an arithmetic value E that sits under a bitwise operator and is not (recognisably) a bitwise
function of the atoms that already exist; u is DEFINED to be the word E, so the relation
"u, read as a number, equals E" is true at every width.

Coordinates.  For a set W of atoms let a_W be the AND of the atoms in W (a_{} = -1, all ones).
The a_W, W nonempty, are a unitriangular change of basis of the free minterms of mbatool
(a_W = sum of the minterms t_c with c >= W), so Theorem A of NOTES.md holds verbatim: a polynomial
in the a_W vanishes at every width iff it is the zero polynomial.  Two things make this basis the
right one for nesting:

  * a bitwise function f of the atoms is  sum_W alpha_W a_W  with integer alpha (the multilinear
    form of f; AND is multiplication with a_W a_V -> a_{W u V}), and it only mentions sets W
    inside the support of f - no lifting to the 2^k minterms of all atoms is ever needed;
  * the relation of an opaque atom u reads  a_{u} = E  with E a polynomial in the a_W of EARLIER
    atoms, i.e. it eliminates the single variable a_{u}.  So the quotient of Z[a_W] by all
    relations has an obvious normal form: substitute a_{u} := E everywhere.  (This is the
    elimination of the old `difference` docstring - T_c, s_c - written in a basis where it is a
    plain substitution; the a_W with u in W, |W| >= 2, are the free parameters s_c.)

Every value is kept in that normal form ("N-form").  Consequently two subexpressions that are
equal as numbers MODULO THE RELATIONS get the same normal form, however they are written.

Recognition modulo the relations.  When a bitwise operator is applied to a value p, we look for
a bitwise function f of the atoms whose N-form is p (lookup of p and -1-p among the definitions,
then a small search over the coefficients alpha_{u} in {-1,0,1} of the opaque atoms occurring in
p, see _recognise).  Any f that is found is verified (0/1 truth table, N(f) == p) before it is
used: then f and the value are equal numbers at every width, hence equal bit by bit.  Only when
no f is found is a new atom created.  Missing an f is harmless for soundness (one more atom,
one more true relation), it only loses completeness.

  equal(...) == True   is a proof of equality at every width.
  equal(...) == False  only means "the difference is not in the ideal of the relations" (the bits
                       of an opaque atom are otherwise unconstrained).  If no opaque atom was
                       created it is a disproof (Theorem A); see .opaque for which were needed.
"""
import ast, copy
from fractions import Fraction
from mbatool import MBA, NotBitwise, p_add, p_deg


def _fresh_name(used):
    """name for a new opaque atom that cannot collide with a variable of the input
    (Codex's review: `u0_` used to be manufactured inside the user's namespace)"""
    i = 0
    while f"u{i}_" in used:
        i += 1
    return f"u{i}_"

class TooLarge(ValueError):
    """a size cap was hit; the caller must treat the pair as undecided"""


# ---------------------------------------------------------------- sparse polynomials in the a_W
# variable = nonempty bitmask W of atom indices; monomial = sorted tuple of variables (repeats =
# powers), () is the constant monomial; polynomial = dict monomial -> nonzero int.

MAX_TERMS = 150000          # per polynomial
MAX_WORK = 4000000          # term pairs per multiplication

def q_add(p, q, sign=1):
    r = dict(p)
    for m, c in q.items():
        v = r.get(m, 0) + sign * c
        if v: r[m] = v
        else: del r[m]
    return r

def q_scale(p, k):
    return {m: c * k for m, c in p.items()} if k else {}

def q_mul(p, q):
    if len(p) > len(q): p, q = q, p
    if len(p) * len(q) > MAX_WORK:
        raise TooLarge("polynomial product too large")
    r = {}
    for m1, c1 in p.items():
        if not m1:
            for m2, c2 in q.items():
                r[m2] = r.get(m2, 0) + c1 * c2
        else:
            for m2, c2 in q.items():
                m = tuple(sorted(m1 + m2)) if m2 else m1
                r[m] = r.get(m, 0) + c1 * c2
    r = {m: c for m, c in r.items() if c}
    if len(r) > MAX_TERMS:
        raise TooLarge("polynomial too large")
    return r

def q_key(p):
    return frozenset(p.items())

def q_const(p):
    """the integer c if p is the constant c, else None"""
    if not p: return 0
    if len(p) == 1 and () in p: return p[()]
    return None


# ---------------------------------------------------------------- bitwise functions: multilinear forms
# alpha = dict W -> nonzero int, W a bitmask of atoms (0 = the constant bit 1)

MAX_SUPPORT = 16            # atoms a single bitwise function may depend on

def b_not(a):
    r = {W: -c for W, c in a.items()}
    v = r.get(0, 0) + 1
    if v: r[0] = v
    else: r.pop(0, None)
    return r

def b_and(a, b):
    if len(a) * len(b) > (1 << (MAX_SUPPORT + 2)):
        raise TooLarge("bitwise function too large")
    r = {}
    for W, c in a.items():
        for V, d in b.items():
            r[W | V] = r.get(W | V, 0) + c * d
    return {W: c for W, c in r.items() if c}

def b_or(a, b):
    return q_add(q_add(a, b), b_and(a, b), -1)

def b_xor(a, b):
    return q_add(q_add(a, b), b_and(a, b), -2)

def b_valid(a):
    """is the multilinear form a 0/1-valued function of its atoms?  (truth table by subset sums)"""
    if a.get(0, 0) not in (0, 1):
        return False
    sup = 0
    for W in a: sup |= W
    bits = [i for i in range(sup.bit_length()) if (sup >> i) & 1]
    if len(bits) > MAX_SUPPORT:
        return False
    f = [0] * (1 << len(bits))
    for W, c in a.items():
        loc = 0
        for i, bit in enumerate(bits):
            if (W >> bit) & 1: loc |= 1 << i
        f[loc] = c
    for i in range(len(bits)):
        step = 1 << i
        for m in range(len(f)):
            if m & step: f[m] += f[m ^ step]
    return all(v == 0 or v == 1 for v in f)


# ---------------------------------------------------------------- the normaliser

_BIT = {ast.BitAnd: b_and, ast.BitOr: b_or, ast.BitXor: b_xor}

class Nested:
    def __init__(self, variables):
        self.base = list(variables)
        self.k0 = len(self.base)
        self.index = {v: i for i, v in enumerate(self.base)}
        self.defs = []              # N-form of opaque atom j (atom index k0 + j)
        self.opaque = []            # list of (name, AST of the subexpression that created it)
        self.lookup = {}            # q_key(p) -> multilinear form, for p = E_j and p = -1 - E_j
        self._ids = {}              # structural key -> node id
        self._vals = []             # node id -> ('B', alpha) | ('P', poly)
        self._num = {}              # cache: q_key(alpha) -> N-form
        self.searches = 0

    # ---- values
    def number(self, alpha):
        """N-form of a bitwise function: sum_W alpha_W a_W with a_{} = -1 and a_{u} = E_u"""
        key = q_key(alpha)
        p = self._num.get(key)
        if p is None:
            p = {}
            for W, c in alpha.items():
                if W == 0:
                    p[()] = p.get((), 0) - c
                elif W >> self.k0 and not W & (W - 1):                 # an opaque atom on its own
                    for m, cc in self.defs[W.bit_length() - 1 - self.k0].items():
                        p[m] = p.get(m, 0) + c * cc
                else:
                    p[(W,)] = p.get((W,), 0) + c
            p = self._num[key] = {m: c for m, c in p.items() if c}
        return p

    def _poly(self, val):
        return val[1] if val[0] == 'P' else self.number(val[1])

    def _bool(self, val, node):
        if val[0] == 'B':
            return val[1]
        p = val[1]
        f = self._recognise(p)
        if f is None:                                               # new atom u := p
            bit = 1 << (self.k0 + len(self.defs))
            self.opaque.append((_fresh_name(set(self.base) | {o[0] for o in self.opaque}), copy.deepcopy(node)))
            self.defs.append(p)
            f = {bit: 1}
            self.lookup[q_key(p)] = f
            self.lookup[q_key(q_add({(): -1}, p, -1))] = {0: 1, bit: -1}
        return f

    def _recognise(self, p):
        """A bitwise function f of the atoms with N(f) == p, or None.

        Write f = sum_W alpha_W a_W.  N only touches the coefficients lam_u = alpha_{u} of the
        opaque singletons:  N(f) = (linear form in the other a_W) + sum_u lam_u E_u.  So we need
        lam_u in {-1,0,1} (= f(u) - f(nothing)) such that q = p - sum lam_u E_u is linear, and then
        alpha is read off q.  Which u can have lam_u != 0?  Either f is u or ~u itself (found by
        lookup), or f also depends on something else, and then some a_W with u in W, |W| >= 2, has
        alpha_W != 0.  E_v only mentions atoms earlier than v, so once lam is fixed for the atoms
        after u, the coefficients of those a_W in q are final: u occurs in the linear part of q.
        Hence: scan the opaque atoms occurring in the linear part of q from the latest down and
        branch on lam_u in {0, 1, -1}.  The result is verified independently of this argument."""
        key = q_key(p)
        hit = self.lookup.get(key)
        if hit is not None:
            return hit
        k0 = self.k0
        budget = [400]
        self.searches += 1
        def top(q, bound):
            best = -1
            mask = (1 << bound) - 1
            for m in q:
                if len(m) == 1:
                    o = (m[0] >> k0) & mask
                    if o and o.bit_length() - 1 > best: best = o.bit_length() - 1
            return best
        def rec(q, bound, lam):
            budget[0] -= 1
            if budget[0] < 0:
                return None
            j = top(q, bound)
            if j < 0:
                if any(len(m) > 1 for m in q):
                    return None
                f = dict(lam)
                for m, c in q.items():
                    if m: f[m[0]] = f.get(m[0], 0) + c
                    else: f[0] = f.get(0, 0) - c
                f = {W: c for W, c in f.items() if c}
                if b_valid(f) and self.number(f) == p:
                    return f
                return None
            # a nonlinear monomial mentioning an opaque atom >= j can no longer be cancelled
            for m in q:
                if len(m) > 1:
                    for W in m:
                        if W >> (k0 + j):
                            return None
            for l in (0, 1, -1):
                if l:
                    lam2 = dict(lam); lam2[1 << (k0 + j)] = l
                    r = rec(q_add(q, self.defs[j], -l), j, lam2)
                else:
                    r = rec(q, j, lam)
                if r is not None:
                    return r
            return None
        f = rec(p, len(self.defs), {})
        if f is not None:
            self.lookup[key] = f
        return f

    # ---- expressions
    def _node(self, n):
        """value id of an AST node (structural hash-consing: a repeated subtree costs nothing)"""
        if isinstance(n, ast.Expression):
            return self._node(n.body)
        if isinstance(n, ast.Name):
            if n.id not in self.index:
                raise ValueError(f"unknown variable {n.id}")
            key = ('v', n.id)
        elif isinstance(n, ast.Constant) and type(n.value) is int:
            key = ('c', n.value)
        elif isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.Invert, ast.USub, ast.UAdd)):
            a = self._node(n.operand)
            if isinstance(n.op, ast.UAdd):
                return a
            key = (type(n.op).__name__, a)
        elif isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub, ast.Mult, ast.BitAnd, ast.BitOr,
                                                            ast.BitXor, ast.LShift, ast.Pow)):
            key = (type(n.op).__name__, self._node(n.left), self._node(n.right))
        else:
            raise ValueError("unsupported syntax: " + type(n).__name__)
        i = self._ids.get(key)
        if i is None:
            val = self._compute(key, n)
            i = self._ids[key] = len(self._vals)
            self._vals.append(val)
        return i

    def _compute(self, key, n):
        op = key[0]
        if op == 'v':
            return ('B', {1 << self.index[key[1]]: 1})
        if op == 'c':
            c = key[1]
            if c == 0: return ('B', {})
            if c == -1: return ('B', {0: 1})
            return ('P', {(): c})
        a = self._vals[key[1]]
        if op == 'Invert':
            if a[0] == 'B':
                return ('B', b_not(a[1]))
            return ('P', q_add({(): -1}, a[1], -1))                 # ~e = -1 - e always
        if op == 'USub':
            return ('P', q_scale(self._poly(a), -1))
        b = self._vals[key[2]]
        if op in ('BitAnd', 'BitOr', 'BitXor'):
            fa = self._bool(a, n.left)
            fb = self._bool(b, n.right)
            return ('B', _BIT[type(n.op)](fa, fb))
        pa, pb = self._poly(a), self._poly(b)
        if op == 'Add':
            return ('P', q_add(pa, pb))
        if op == 'Sub':
            return ('P', q_add(pa, pb, -1))
        if op == 'Mult':
            return ('P', q_mul(pa, pb))
        c = q_const(pb)
        if op == 'LShift':
            if c is None or c < 0:
                raise ValueError("shift amount must be a nonnegative integer constant")
            if c > 4096:
                raise TooLarge("shift too large")
            return ('P', q_scale(pa, 1 << c))
        if op == 'Pow':
            if c is None or c < 0:
                raise ValueError("exponent must be a nonnegative integer constant")
            if c > 64:
                raise TooLarge("exponent too large")
            r = {(): 1}
            for _ in range(c):
                r = q_mul(r, pa)
            return ('P', r)
        raise ValueError("unsupported syntax: " + op)

    def normal_form(self, expr):
        """N-form of an expression (string or AST)"""
        tree = ast.parse(expr.strip(), mode="eval") if isinstance(expr, str) else expr
        return self._poly(self._vals[self._node(tree)])

    def difference(self, e1, e2):
        """N-form of e1 - e2; {} means proved equal at every width.  Raises ValueError on
        unsupported syntax and TooLarge (a ValueError) when a size cap is hit."""
        return q_add(self.normal_form(e1), self.normal_form(e2), -1)

    def evaluate(self, p, env, n):
        """Value mod 2^n of the N-form p at the inputs env (dict variable -> int); the opaque atoms
        are computed from their definitions.  Reference semantics of the normal form: for every
        expression e, evaluate(normal_form(e), env, n) is the value of e on n-bit words."""
        mask = (1 << n) - 1
        val = [env[v] & mask for v in self.base]
        def ev(q):
            tot = 0
            for m, c in q.items():
                t = c
                for W in m:
                    x = mask
                    for a in range(W.bit_length()):
                        if (W >> a) & 1: x &= val[a]
                    t = t * x & mask
                tot += t
            return tot & mask
        for E in self.defs:
            val.append(ev(E))
        return ev(p)

    def exact(self, env):
        """Evaluation over Z.  env maps the variables to arbitrary Python integers, read as infinite
        two's-complement words; every operation, and hence every atom, has an exact integer value
        there, and that value reduces mod 2^n to the n-bit value at the inputs reduced mod 2^n.
        Returns (value of a_W, value of an N-form) as two functions."""
        val = [env[v] for v in self.base]
        def a_of(W):
            x = -1
            for a in range(W.bit_length()):
                if (W >> a) & 1: x &= val[a]
            return x
        def ev(q):
            tot = 0
            for m, c in q.items():
                t = c
                for W in m: t *= a_of(W)
                tot += t
            return tot
        for E in self.defs:
            val.append(ev(E))
        return a_of, ev

    def atom_name(self, i):
        return self.base[i] if i < self.k0 else self.opaque[i - self.k0][0]

    def show(self, p):
        """readable form of a polynomial in the a_W"""
        def var(W):
            return "&".join(self.atom_name(i) for i in range(W.bit_length()) if (W >> i) & 1)
        def mono(m):
            return "*".join(f"({var(W)})" if W & (W - 1) else var(W) for W in m)
        return " + ".join((f"{c}*{mono(m)}" if m else str(c)) for m, c in sorted(p.items())) or "0"


def equal(e1, e2, variables):
    N = Nested(variables)
    return not N.difference(e1, e2), N


# ================================================================ reference implementation

def _mul(a, b):
    r = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(x + y for x, y in zip(m1, m2)); r[m] = r.get(m, 0) + c1 * c2
    return {m: c for m, c in r.items() if c}

def _subst_many(p, images, nv):
    """simultaneous substitution: variable i -> images[i] (a polynomial) for i in images"""
    cache = {}
    def power(i, e):
        if (i, e) not in cache:
            cache[(i, e)] = images[i] if e == 1 else _mul(power(i, e - 1), images[i])
        return cache[(i, e)]
    out = {}
    for m, c in p.items():
        rest = tuple(0 if i in images else x for i, x in enumerate(m))
        term = {rest: Fraction(c)}
        for i, x in enumerate(m):
            if x and i in images:
                term = _mul(term, power(i, x))
        for mm, cc in term.items():
            out[mm] = out.get(mm, 0) + cc
    return {m: c for m, c in out.items() if c}

class _Replace(ast.NodeTransformer):
    def __init__(self, target, new): self.target, self.new = target, new
    def visit(self, node):
        if node is self.target: return self.new
        return self.generic_visit(node)

class LegacyNested:
    """The first implementation (minterm coordinates, atoms shared only when their canonical
    polynomials are literally equal).  Kept as a reference: test_nested.py checks that the
    normaliser above proves everything this one proves."""
    def __init__(self, variables):
        self.base = list(variables)
        self.opaque = []            # list of (name, defining AST over base + earlier opaque names)

    def _mba(self):
        return MBA(self.base + [n for n, _ in self.opaque])

    def _abstract(self, trees):
        """rewrite trees until all are polynomial MBA over base + opaque variables"""
        trees = [copy.deepcopy(t) for t in trees]
        while True:
            if len(self.base) + len(self.opaque) > 6:
                raise ValueError("too many opaque subexpressions")
            M = self._mba()
            try:
                polys = [M._poly(M._walk(t)) for t in trees]
                defs = [M._poly(M._walk(d)) for _, d in self.opaque]
                return M, trees, polys, defs
            except NotBitwise as err:
                node = err.node
                p = M._poly(M._walk(node))                     # the inner part is already fine
                new = None
                comp = p_add({(0,) * M.nv: -1}, p, -1)             # -1 - p, i.e. ~node
                for (nm, d) in self.opaque:
                    dp = M._poly(M._walk(d))
                    if dp == p:
                        new = ast.Name(id=nm, ctx=ast.Load()); break
                    if dp == comp:
                        new = ast.UnaryOp(op=ast.Invert(), operand=ast.Name(id=nm, ctx=ast.Load())); break
                if new is None:
                    used = set(self.base) | {o[0] for o in self.opaque}
                    for t in trees:
                        used |= {x.id for x in ast.walk(t) if isinstance(x, ast.Name)}
                    name = _fresh_name(used)
                    self.opaque.append((name, copy.deepcopy(node)))
                    new = ast.Name(id=name, ctx=ast.Load())
                rep = _Replace(node, new)
                trees = [rep.visit(t) for t in trees]
                self.opaque = [(nm, rep.visit(d)) for nm, d in self.opaque]

    def difference(self, e1, e2):
        """canonical remainder of e1 - e2 after abstraction and elimination; {} means proved equal.

        Elimination of the last atom u (bit q), with definition E over the earlier atoms A.  Index the
        minterms of A + [u] by (c, b), c an A-colour, b the u-bit.  In the coordinates
              T_c = t_(c,0) + t_(c,1)   (the minterms of A),      s_c = t_(c,1),
        the relation "u as a number equals E" reads  sum_c s_c = E(T),  and E does not involve the
        s_c.  So s_0 := E(T) - sum_{c>0} s_c eliminates it exactly, whatever the degree of E.  The
        T_c are again minterms, of one atom fewer, and the remaining s_c are free parameters."""
        t1, t2 = ast.parse(e1.strip(), mode="eval"), ast.parse(e2.strip(), mode="eval")
        M, trees, polys, defs = self._abstract([t1, t2])
        p = {m: Fraction(c) for m, c in p_add(polys[0], polys[1], -1).items()}
        nv = M.nv
        k0 = len(self.base)
        for j in range(len(self.opaque) - 1, -1, -1):
            if not p:
                break
            q = k0 + j                                   # bit of this atom
            A = MBA(self.base + [n for n, _ in self.opaque[:j]])
            E = A._poly(A._walk(self.opaque[j][1]))      # over the 2^q - 1 minterms of the earlier atoms
            pad = lambda m: tuple(m) + (0,) * (nv - len(m))
            var = lambda i: {tuple(int(t == i) for t in range(nv)): Fraction(1)}
            half = 1 << q
            images = {}
            for e in range(1, 2 * half):
                if e < half:                              # t_(c,0) = T_c - s_c
                    images[e - 1] = p_add(var(e - 1), var(e + half - 1), -1)
                elif e == half:                           # t_(0,1) = s_0 = E(T) - sum_{c>0} s_c
                    img = {pad(m): Fraction(c) for m, c in E.items()}
                    for c in range(1, half):
                        img = p_add(img, var(c + half - 1), -1)
                    images[e - 1] = img
                # e > half: t_(c,1) = s_c, unchanged
            p = _subst_many(p, images, nv)
        return p


def legacy_equal(e1, e2, variables):
    N = LegacyNested(variables)
    return not N.difference(e1, e2), N


if __name__ == "__main__":
    for a, b in [("4*((3*x)&(1*~x))+5*((3*x)&~(1*~x))-2*~((3*x)&~(3*x))+4*~((3*x)|(1*~x))+3*~((3*x)|~(1*~x))-2*~(1*~x)-2*(x&~y)", "3*(x&y)+1*~(x&y)"),
                 ("((x+y)&z) + ((x+y)|z)", "x+y+z"), ("(x+y)&z", "(y+x)&z"), ("(x+y)&z", "x&z"), ("(x&1)+(x|1)", "x+1"),
                 ("(~c & ~((c & (b+c))*(c | (b+c)) + (c & ~(b+c))*(~c & (b+c)))) + ((c & (b+c))*(c | (b+c)) + (c & ~(b+c))*(~c & (b+c)))", "~c | (c*(b+c))")]:
        V = ["x", "y", "z"] if "x" in a else ["b", "c"]
        N = Nested(V)
        d = N.difference(a, b)
        print(not d, [ast.unparse(d_) for _, d_ in N.opaque], "|", a[:50], "==", b, "" if not d else "   rest: " + N.show(d)[:80])
