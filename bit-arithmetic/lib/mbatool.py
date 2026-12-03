"""Exact decision procedures for polynomial mixed Boolean-arithmetic (MBA) identities.

Dictionary (see NOTES.md):
  k variables x_1..x_k, each bit position carries one of M = 2^k "colours" (the bit pattern of the
  k variables at that position).  The minterm m_c is the number whose bits are the positions of
  colour c.  The minterms are pairwise AND-disjoint and sum to -1 (all ones).  Every bitwise
  expression is a sum of minterms, so a polynomial MBA expression is a polynomial P in the
  minterms; eliminating the all-false minterm m_0 = -1 - sum(others) leaves a polynomial in
  M-1 free, pairwise-disjoint variables.

  * width-generic:   P == 0 for every bit width   <=>   P is the zero polynomial.
  * width n:         P == 0 mod 2^n on all n-bit inputs  <=>  P == 0 mod 2^n on the LIGHT inputs:
                     those whose set J of non-background positions has |J| <= deg P and
                     sum(J) < n.

Expressions are ordinary Python syntax over + - * & | ^ ~, ** with a nonnegative integer constant
exponent, and integer constants (constants are not allowed inside bitwise operators, except 0
and -1).  An arithmetic subexpression may appear under a bitwise operator when it is itself
equal to a bitwise function at every width, e.g. ((x^y) + 2*(x&y) - y) | y.
"""
import ast
import itertools
from collections import defaultdict


# ---------------------------------------------------------------- polynomials (dict: monomial -> coeff)
# monomial = tuple of exponents over the M-1 free minterms (colours 1..M-1)

def p_const(c, nv):
    return {(0,) * nv: c} if c else {}

def p_add(p, q, sign=1):
    r = defaultdict(int)
    for m, c in p.items():
        r[m] += c
    for m, c in q.items():
        r[m] += sign * c
    return {m: c for m, c in r.items() if c}

def p_mul(p, q):
    r = defaultdict(int)
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            r[tuple(a + b for a, b in zip(m1, m2))] += c1 * c2
    return {m: c for m, c in r.items() if c}

def p_deg(p):
    return max((sum(m) for m in p), default=-1)

def p_eval(p, vals, mod=None):
    tot = 0
    for m, c in p.items():
        t = c
        for v, e in zip(vals, m):
            if e:
                t *= pow(v, e, mod) if mod else v ** e
        tot += t
    return tot % mod if mod else tot


# ---------------------------------------------------------------- parsing

class NotBitwise(ValueError):
    """a bitwise operator was applied to an arithmetic subexpression that is not a bitwise
    function of the variables; .node is that subexpression (used by nested.py)"""
    def __init__(self, node):
        super().__init__("bitwise operator applied to an arithmetic subexpression "
                         "that is not a bitwise function (not a polynomial MBA)")
        self.node = node


class MBA:
    """Parse an MBA expression into a polynomial in the free minterms."""

    def __init__(self, variables):
        self.vars = list(variables)
        if len(set(self.vars)) != len(self.vars):
            raise ValueError(f"duplicate variable names: {self.vars}")
        self.k = len(self.vars)
        self.M = 1 << self.k
        self.nv = self.M - 1
        self.full = (1 << self.M) - 1          # truth-table mask over the M colours
        # truth table of variable i: colours c (0..M-1) whose i-th bit is set
        self.tt = {v: sum(1 << c for c in range(self.M) if (c >> i) & 1)
                   for i, v in enumerate(self.vars)}

    # a node is either ('B', truthtable) or ('P', polynomial)
    def _tt_to_poly(self, tt):
        nv = self.nv
        p = {}
        for c in range(1, self.M):
            if (tt >> c) & 1:
                e = [0] * nv; e[c - 1] = 1
                p = p_add(p, {tuple(e): 1})
        if tt & 1:                              # colour 0 = -1 - sum of the others
            p = p_add(p, p_const(-1, nv))
            for c in range(1, self.M):
                e = [0] * nv; e[c - 1] = 1
                p = p_add(p, {tuple(e): 1}, -1)
        return p

    def _poly(self, node):
        kind, val = node
        return val if kind == 'P' else self._tt_to_poly(val)

    def _as_bitwise(self, node):
        """If an arithmetic subexpression equals a bitwise function at every width, return it as
        a truth table.  By Theorem A this happens iff its minterm polynomial is literally the
        polynomial of a truth table: sum of t_c over a set S of nonzero colours, or
        -1 - (sum of t_c over the complement), the second form when colour 0 belongs to S.
        Complete for width-generic recognition; an argument like x+y is genuinely not bitwise."""
        kind, val = node
        if kind == 'B':
            return node
        nv = self.nv
        zero = (0,) * nv
        if any(sum(m) > 1 for m in val):
            return None
        const = val.get(zero, 0)
        coef = [val.get(tuple(int(i == c) for i in range(nv)), 0) for c in range(nv)]
        if const == 0 and all(x in (0, 1) for x in coef):
            return ('B', sum(1 << (c + 1) for c in range(nv) if coef[c] == 1))
        if const == -1 and all(x in (0, -1) for x in coef):
            return ('B', 1 | sum(1 << (c + 1) for c in range(nv) if coef[c] == 0))
        return None

    def _walk(self, n):
        if isinstance(n, ast.Expression):
            return self._walk(n.body)
        if isinstance(n, ast.Name):
            return ('B', self.tt[n.id])
        if isinstance(n, ast.Constant) and isinstance(n.value, int):
            if n.value == 0:
                return ('B', 0)
            if n.value == -1:
                return ('B', self.full)
            return ('P', p_const(n.value, self.nv))
        if isinstance(n, ast.UnaryOp):
            a = self._walk(n.operand)
            if isinstance(n.op, ast.Invert):
                if a[0] == 'B':
                    return ('B', self.full & ~a[1])
                return ('P', p_add(p_const(-1, self.nv), a[1], -1))   # ~e = -1 - e always
            if isinstance(n.op, ast.USub):
                if a == ('P', p_const(1, self.nv)):
                    return ('B', self.full)
                return ('P', p_add({}, self._poly(a), -1))
            if isinstance(n.op, ast.UAdd):
                return a
        if isinstance(n, ast.BinOp):
            a, b = self._walk(n.left), self._walk(n.right)
            if isinstance(n.op, (ast.BitAnd, ast.BitOr, ast.BitXor)):
                a2, b2 = self._as_bitwise(a), self._as_bitwise(b)
                if a2 is None:
                    raise NotBitwise(n.left)
                if b2 is None:
                    raise NotBitwise(n.right)
                a, b = a2, b2
                f = {ast.BitAnd: lambda x, y: x & y, ast.BitOr: lambda x, y: x | y,
                     ast.BitXor: lambda x, y: x ^ y}[type(n.op)]
                return ('B', f(a[1], b[1]))
            pa, pb = self._poly(a), self._poly(b)
            if isinstance(n.op, ast.Add):
                return ('P', p_add(pa, pb))
            if isinstance(n.op, ast.Sub):
                return ('P', p_add(pa, pb, -1))
            if isinstance(n.op, ast.Mult):
                return ('P', p_mul(pa, pb))
            if isinstance(n.op, ast.LShift):
                zero = (0,) * self.nv
                if any(m != zero for m in pb) or pb.get(zero, 0) < 0:
                    raise ValueError("shift amount must be a nonnegative integer constant")
                return ('P', p_mul(pa, p_const(1 << pb.get(zero, 0), self.nv)))
            if isinstance(n.op, ast.Pow):
                # exponent must be a nonnegative integer constant (0 and -1 parse as bitwise atoms)
                zero = (0,) * self.nv
                if any(m != zero for m in pb) or pb.get(zero, 0) < 0:
                    raise ValueError("exponent must be a nonnegative integer constant")
                r = p_const(1, self.nv)
                for _ in range(pb.get(zero, 0)):
                    r = p_mul(r, pa)
                return ('P', r)
        raise ValueError(f"unsupported syntax: {ast.dump(n)}")

    def poly(self, expr):
        return self._poly(self._walk(ast.parse(expr, mode='eval')))

    # ------------------------------------------------------------ evaluation helpers
    def minterms(self, xs, n):
        """free minterm values (colours 1..M-1) of the n-bit inputs xs"""
        out = [0] * self.nv
        for j in range(n):
            c = sum(((x >> j) & 1) << i for i, x in enumerate(xs))
            if c:
                out[c - 1] |= 1 << j
        return out

    def inputs_from_colouring(self, col):
        """col: dict position -> colour (1..M-1); returns the k inputs"""
        xs = [0] * self.k
        for j, c in col.items():
            for i in range(self.k):
                if (c >> i) & 1:
                    xs[i] |= 1 << j
        return xs


# ---------------------------------------------------------------- the two decision procedures

def generic_zero(p):
    """identity for every bit width  <=>  zero polynomial in the free minterms"""
    return not p

def light_sets(n, d):
    """all sets J of distinct positions in [0,n) with |J| <= d and sum(J) < n"""
    out = [()]
    def rec(start, left, budget, cur):
        for j in range(start, n):
            if j > budget:
                break
            new = cur + (j,)
            out.append(new)
            if left > 1:
                rec(j + 1, left - 1, budget - j, new)
    if d >= 1:
        rec(0, d, n - 1, ())
    return out

def null_mod(p, n, nv=None, witness=False):
    """Is p == 0 mod 2^n for all n-bit inputs?  Exact, via the light test set."""
    if not p:
        return (True, None) if witness else True
    nv = nv or len(next(iter(p)))
    mod = 1 << n
    d = p_deg(p)
    for J in light_sets(n, d):
        for cols in itertools.product(range(nv), repeat=len(J)):
            vals = [0] * nv
            for j, c in zip(J, cols):
                vals[c] |= 1 << j
            if p_eval(p, vals, mod):
                return (False, dict(zip(J, (c + 1 for c in cols)))) if witness else False
    return (True, None) if witness else True

def null_mod_bruteforce(p, n, nv):
    """reference implementation: all (nv+1)^n colourings"""
    mod = 1 << n
    for col in itertools.product(range(nv + 1), repeat=n):
        vals = [0] * nv
        for j, c in enumerate(col):
            if c:
                vals[c - 1] |= 1 << j
        if p_eval(p, vals, mod):
            return False
    return True


def null_mod_universal(p, n=None, nv=None):
    """Same decision as null_mod, using the width-independent minimal test set of universal.py:
    C(nv+deg, deg) evaluations, the same points for every n.  n=None asks for all widths at once
    (equivalent to p == 0, by Theorem A)."""
    if not p:
        return True
    if n is None:
        return False
    from universal import universal_points
    nv = nv or len(next(iter(p)))
    pts, _, _ = universal_points(nv, p_deg(p))
    mod = 1 << n
    return all(p_eval(p, [t % mod for t in pt], mod) == 0 for pt in pts)


def fingerprint(p, n, nv, d):
    """Canonical invariant of the function computed by p on n-bit inputs, among polynomials of
    degree <= d: its values mod 2^n at the universal points for (nv, d)."""
    from universal import universal_points
    pts, _, _ = universal_points(nv, d)
    mod = 1 << n
    return tuple(p_eval(p, [t % mod for t in pt], mod) for pt in pts)


def equivalent(e1, e2, variables, n=None):
    """Are two polynomial MBA expressions equal (for all widths if n is None, else on n bits)?"""
    M = MBA(variables)
    p = p_add(M.poly(e1), M.poly(e2), -1)
    return generic_zero(p) if n is None else null_mod(p, n, M.nv)


if __name__ == "__main__":
    import sys
    vs = sys.argv[1].split(',')
    e1, e2 = sys.argv[2], sys.argv[3]
    n = int(sys.argv[4]) if len(sys.argv) > 4 else None
    print(equivalent(e1, e2, vs, n))
