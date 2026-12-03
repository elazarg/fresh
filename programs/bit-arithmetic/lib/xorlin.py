"""A word-level normal form for XOR-heavy expressions, with Goubin's affine rule built in.

    prove(e1, e2) -> True    e1 == e2 at EVERY width (proof; see "Soundness")
                     False   not proved (says nothing; use nested.py / bitserial.py)

Why this exists.  Boolean<->arithmetic masking conversions are XORs of many shares mixed with
Psi(x, a) = (x ^ a) - a.  In nested.py's basis (integer multilinear forms in the atoms) the XOR of k
independent words has 2^k - 1 terms, and the carry automaton of bitserial.py has one borrow per
Psi term, so both are exponential in the number of shares (MASKING.md, Part B).  Here XOR is kept as
what it is, a symmetric difference, and the one fact these algorithms rest on is applied as a rewrite.

Values.  A bitwise value is an XOR-set: (frozenset of elements, ones) meaning e_1 ^ ... ^ e_m ^ (ones ? -1 : 0).
Elements are
    ('v', name)                      a variable
    ('m', {e, e, ...})               an AND-monomial of two or more elements (AND distributes over XOR)
    ('and', {XS, XS, ...})           an AND kept opaque because distributing it would be too large
    ('psi', x, a)                    Psi(x, a) with x, a XOR-sets
    ('ar', key)                      an arithmetic value under a bitwise operator (no better reading)
An arithmetic value is a polynomial with integer coefficients in "words": the variables, the 'm' and
'and' elements, and ('x', elements) for an XOR of two or more elements.  The two views convert into each
other canonically:
    poly(XS):  ones -> -1 - poly(rest);  {} -> 0;  {e} -> the word e, or for e = Psi(x, a) the
               polynomial poly(x ^ a) - poly(a), or for e = ('ar', p) the polynomial p;  else ('x', elems)
    xs(p):     a single word -> its set;  -1 - word -> its set ^ ones;  two words with coefficients +-1
               and constant 0 or -1 -> sigma ^ Psi(x, a) (six sign patterns, see _as_psi);  else ('ar', p)

Rules (each one replaces a word by an equal word at every width n >= 1):
  * XOR: associative, commutative, v ^ v = 0, ~v = v ^ -1 = -1 - v;
  * AND/OR: the Boolean ring of words: & distributes over ^, a & a = a, a & -1 = a,
    a | b = a ^ b ^ (a & b) (so purely bitwise expressions get their algebraic normal form);
  * ring laws of Z/2^n for + - * (polynomial normal form), x << c = x * 2^c;
  * Psi:  L - R = Psi(L ^ R, R) for bitwise L, R (definition), and L + R = ~Psi(~L ^ R, R);
  * affine merge (Goubin, CHES 2001, Thm 1): for words x, a_1..a_m (m >= 2)
        Psi(x, a_1) ^ ... ^ Psi(x, a_m) = Psi(x, a_1 ^ ... ^ a_m) ^ [m even] x,     Psi(x, 0) = x.
    Proof: the borrow into bit j+1 of (x ^ a) - a is  x_j ? a_j : b_j  (b_j the borrow into bit j), so
    the borrow word is GF(2)-linear in a for fixed x and Psi(x, a) = x ^ borrow.  The 2- and 3-term
    cases are also proved by the automaton of bitserial.py (tests/test_xorlin.py), with this module
    switched off.
Soundness.  If the two normal forms are the same polynomial, the identity holds at every width: each
rule is an identity of words valid for all n, and two equal polynomials over Z agree on any words.
Incomplete: anything that needs more than these rules (e.g. absorption x & (x | y) = x, carries other
than Psi's) is simply "not proved".
"""
import ast, sys

_OK = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Name, ast.Constant, ast.Load, ast.Add, ast.Sub,
       ast.Mult, ast.BitAnd, ast.BitOr, ast.BitXor, ast.Invert, ast.USub, ast.UAdd, ast.LShift)

ZERO = (frozenset(), False)
ONES = (frozenset(), True)


class Normaliser:
    def __init__(self, merge=True):
        self.merge = merge
        self.merges = 0
        self.ar = {}                     # key -> polynomial, for ('ar', key) elements

    # ---------------- polynomials: dict monomial -> int, monomial = sorted tuple of words
    @staticmethod
    def padd(p, q, s=1):
        r = dict(p)
        for m, c in q.items():
            v = r.get(m, 0) + s * c
            if v: r[m] = v
            else: r.pop(m, None)
        return r

    @staticmethod
    def pmul(p, q):
        r = {}
        for m1, c1 in p.items():
            for m2, c2 in q.items():
                m = tuple(sorted(m1 + m2, key=repr)) if m1 and m2 else (m1 or m2)
                r[m] = r.get(m, 0) + c1 * c2
        return {m: c for m, c in r.items() if c}

    @staticmethod
    def pkey(p):
        return frozenset(p.items())

    # ---------------- XOR-sets
    def xor(self, A, B):
        S = A[0] ^ B[0]
        ones = A[1] ^ B[1]
        return self._merge((S, ones)) if self.merge else (S, ones)

    def _merge(self, X):
        S, ones = X
        groups = {}
        for e in S:
            if e[0] == 'psi':
                groups.setdefault(e[1], []).append(e)
        if all(len(g) < 2 for g in groups.values()):
            return X
        S = set(S)
        for x, g in groups.items():
            if len(g) < 2: continue
            for e in g: S.discard(e)
            A = ZERO
            for e in g: A = self.xor(A, e[2])
            extra = ZERO
            if len(g) % 2 == 0: extra = x
            if A == ZERO: extra = self.xor(extra, x)              # Psi(x, 0) = x
            else: extra = self.xor(extra, (frozenset([('psi', x, A)]), False))
            S ^= set(extra[0]); ones ^= extra[1]
            self.merges += 1
        return self._merge((frozenset(S), ones))

    def single(self, e):
        return (frozenset([e]), False)

    # ---------------- conversions
    def poly(self, X):
        S, ones = X
        if ones:
            return self.padd({(): -1}, self.poly((S, False)), -1)
        if not S:
            return {}
        if len(S) == 1:
            (e,) = S
            if e[0] == 'psi':
                return self.padd(self.poly(self.xor(e[1], e[2])), self.poly(e[2]), -1)
            if e[0] == 'ar':
                return dict(self.ar[e[1]])
            return {(e,): 1}
        return {(('x', S),): 1}

    @staticmethod
    def _word_xs(w):
        if w[0] == 'x':
            return (w[1], False)
        return (frozenset([w]), False)

    def xs(self, p):
        if not p:
            return ZERO
        c = p.get((), 0)
        lin = {m: k for m, k in p.items() if m}
        if all(len(m) == 1 for m in lin):
            if len(lin) == 0 and c == -1:
                return ONES
            if len(lin) == 1:
                (m, k), = lin.items()
                if (c, k) == (0, 1):
                    return self._word_xs(m[0])
                if (c, k) == (-1, -1):
                    W = self._word_xs(m[0]); return (W[0], not W[1])
            if len(lin) == 2 and c in (0, -1) and all(k in (1, -1) for k in lin.values()):
                r = self._as_psi(c, lin)
                if r is not None:
                    return r
        key = self.pkey(p)
        self.ar.setdefault(key, p)
        return self.single(('ar', key))

    def _as_psi(self, c, lin):
        (m1, k1), (m2, k2) = sorted(lin.items(), key=lambda t: repr(t[0]))
        A, B = self._word_xs(m1[0]), self._word_xs(m2[0])
        flip = lambda X: (X[0], not X[1])
        # value = c + k1 [A] + k2 [B];  [~A] = -1 - [A]
        if (c, k1, k2) == (0, 1, -1):  x, a, sig = self.xor(A, B), B, False       # [A] - [B]
        elif (c, k1, k2) == (0, -1, 1): x, a, sig = self.xor(A, B), A, False      # [B] - [A]
        elif (c, k1, k2) == (-1, -1, -1): x, a, sig = flip(self.xor(A, B)), B, False   # [~A] - [B]
        elif (c, k1, k2) == (0, 1, 1): x, a, sig = flip(self.xor(A, B)), B, True       # ~([~A] - [B])
        elif (c, k1, k2) == (-1, 1, -1): x, a, sig = self.xor(A, B), A, True      # ~([B] - [A])
        elif (c, k1, k2) == (-1, -1, 1): x, a, sig = self.xor(A, B), B, True      # ~([A] - [B])
        else:
            return None
        if a == ZERO:
            return x if not sig else flip(x)
        return (frozenset([('psi', x, a)]), sig)

    # ---------------- AND / OR
    MAX_PRODUCT = 20000

    @staticmethod
    def _mono(e):
        return e[1] if e[0] == 'm' else frozenset([e])

    def band(self, A, B, op):
        """AND distributes over XOR (GF(2) ring of words, a & a = a): the result is the algebraic
        normal form with AND-monomials ('m', {elements}).  OR = A ^ B ^ (A & B).  Above MAX_PRODUCT
        monomial pairs the AND is kept as an opaque commutative element instead."""
        if op == 'or':
            return self.xor(self.xor(A, B), self.band(A, B, 'and'))
        if (len(A[0]) + 1) * (len(B[0]) + 1) > self.MAX_PRODUCT:
            return self._opaque(A, B, 'and')
        ta = [frozenset()] * A[1] + [self._mono(e) for e in A[0]]          # empty monomial = all ones
        tb = [frozenset()] * B[1] + [self._mono(e) for e in B[0]]
        acc = set()
        for m1 in ta:
            for m2 in tb:
                acc ^= {m1 | m2}
        S, ones = set(), False
        for m in acc:
            if not m: ones = True
            elif len(m) == 1: S ^= {next(iter(m))}
            else: S ^= {('m', m)}
        return self._merge((frozenset(S), ones)) if self.merge else (frozenset(S), ones)

    def _opaque(self, A, B, op):
        absorb, ident = ZERO, ONES
        if A == absorb or B == absorb: return absorb
        if A == ident: return B
        if B == ident: return A
        if A == B: return A
        kids = set()
        for X in (A, B):
            if not X[1] and len(X[0]) == 1 and next(iter(X[0]))[0] == op:
                kids |= next(iter(X[0]))[1]
            else:
                kids.add(X)
        if len(kids) == 1:
            return next(iter(kids))
        return self.single((op, frozenset(kids)))

    # ---------------- expressions
    def value(self, node, memo):
        """('B', XS) or ('P', poly) of an AST node"""
        if id(node) in memo:
            return memo[id(node)][1]
        if isinstance(node, ast.Expression):
            v = self.value(node.body, memo)
        elif isinstance(node, ast.Name):
            v = ('B', self.single(('v', node.id)))
        elif isinstance(node, ast.Constant):
            if type(node.value) is not int: raise ValueError("non-integer constant")
            v = ('P', {(): node.value} if node.value else {})
        elif isinstance(node, ast.UnaryOp):
            a = self.value(node.operand, memo)
            if isinstance(node.op, ast.UAdd): v = a
            elif isinstance(node.op, ast.Invert):
                v = ('B', (a[1][0], not a[1][1])) if a[0] == 'B' else ('P', self.padd({(): -1}, a[1], -1))
            else:
                v = ('P', {m: -k for m, k in self.P(a).items()})
        elif isinstance(node, ast.BinOp):
            a, b = self.value(node.left, memo), self.value(node.right, memo)
            o = node.op
            if isinstance(o, ast.BitXor): v = ('B', self.xor(self.B(a), self.B(b)))
            elif isinstance(o, ast.BitAnd): v = ('B', self.band(self.B(a), self.B(b), 'and'))
            elif isinstance(o, ast.BitOr): v = ('B', self.band(self.B(a), self.B(b), 'or'))
            elif isinstance(o, ast.Add): v = ('P', self.padd(self.P(a), self.P(b)))
            elif isinstance(o, ast.Sub): v = ('P', self.padd(self.P(a), self.P(b), -1))
            elif isinstance(o, ast.Mult): v = ('P', self.pmul(self.P(a), self.P(b)))
            elif isinstance(o, ast.LShift):
                if not isinstance(node.right, ast.Constant) or type(node.right.value) is not int or node.right.value < 0:
                    raise ValueError("shift by a non-literal")
                v = ('P', {m: k << node.right.value for m, k in self.P(a).items()})
            else:
                raise ValueError("operator")
        else:
            raise ValueError("outside fragment: " + type(node).__name__)
        memo[id(node)] = (node, v)          # keep node alive so id() is not reused
        return v

    def P(self, v):
        return v[1] if v[0] == 'P' else self.poly(v[1])

    def B(self, v):
        return v[1] if v[0] == 'B' else self.xs(v[1])

    def normal_form(self, e):
        tree = ast.parse(e.strip(), mode="eval") if isinstance(e, str) else e
        for n in ast.walk(tree):
            if not isinstance(n, _OK):
                raise ValueError("outside fragment: " + type(n).__name__)
        return self.P(self.value(tree, {}))


def prove(e1, e2, merge=True):
    """True iff the normal forms of e1 and e2 coincide (then e1 == e2 at every width)."""
    old = sys.getrecursionlimit()
    sys.setrecursionlimit(max(old, 100000))
    try:
        N = Normaliser(merge)
        return N.normal_form(e1) == N.normal_form(e2)
    finally:
        sys.setrecursionlimit(old)


if __name__ == "__main__":
    for a, b in [("(x^(a^b^c)) - (a^b^c)", "((x^a)-a) ^ ((x^b)-b) ^ ((x^c)-c)"),
                 ("(x^(a^b)) - (a^b)", "((x^a)-a) ^ ((x^b)-b) ^ x"),
                 ("(x^(a^b)) - (a^b)", "((x^a)-a) ^ ((x^b)-b)"),
                 ("((xp^g)-g) ^ xp ^ ((xp^(r^g))-(r^g))", "(xp^r)-r"),
                 ("(x+y)&z", "(y+x)&z"), ("x*y", "(x&y)*(x|y)+(x&~y)*(~x&y)")]:
        print(prove(a, b), "|", a, "==", b)
