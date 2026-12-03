"""From exact equality checker to simplifier for mixed Boolean-arithmetic (MBA) expressions.

    python simplify.py [--no-oracle] "EXPR"     # a short expression equal to EXPR at every width

Pipeline (details, measurements and failure cases in SIMPLIFY.md):

  1. polynomial MBA  ->  canonical polynomial P in the free minterms (mbatool, Theorem A of
     NOTES.md), moved to the conjunction basis x, y, x&y, ... (a unimodular change of coordinates).
     Everything below reads only P, never the input syntax, so two polynomial inputs that are equal
     at every width get the same output.
  2. drop the variables P does not depend on and split P into parts on disjoint variable sets
     (both are visible in the conjunction basis).
  3. degree <= 1: P is a signature vector s (one integer per truth-table row).  Search for the
     cheapest  d + sum a_i * B_i  with B_i truth tables: candidates are the value partition, the
     conjunction and disjunction bases, and "subset-sum" coefficient sets {a_i} for which every
     value of s is a sum of some a_i; each truth table is printed by an exact shortest-formula table
     (<= 3 variables) or a cofactor decomposition (more).
  4. degree >= 2: exact factorisation over Z (sympy, behind a cheap irreducibility certificate);
     linear factors go to 3 (so (x+1)*(y+1) prints as ~x*~y); what does not factor is split as
     product + lower-degree remainder, homogeneous components, and finally Horner collection.
  5. exact oracle: a table from canonical polynomial to a shortest expression, built by enumerating
     all small polynomial MBA expressions with one representative per canonical polynomial.
  6. nested MBA (a bitwise operator applied to arithmetic): inside-out.  Children first; then the
     arithmetic arguments under bitwise operators become opaque atoms u, the relations "u = E" are
     eliminated exactly (as in nested.py), and several members of the resulting coset are
     simplified as polynomial MBAs over variables + atoms.  If no atom survives, the expression was
     a polynomial MBA in disguise.  A SiMBA-style guess (the linear MBA with the same values on
     all-zeros/all-ones inputs) is added as a candidate.  Each of these rewrite steps is accepted
     only if nested.equal or bitserial.check proves it.  Before that, a cheap step without
     relations: the outermost arithmetic arguments of bitwise operators become plain variables
     and the node is simplified as a polynomial MBA in them (an identity in those variables,
     checked by canonical forms).

Nothing is reported unverified: `simplify()` re-checks its output against the input, end to end,
with the exact checkers (mbatool canonical form, nested.equal, bitserial.check) and says which one
succeeded.  "stepwise" means that only the individual rewrite steps were proved, "identity" that
the input is returned unchanged.
"""
import ast
import copy
import time
import functools
import math
import itertools
import os
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mbatool import MBA, NotBitwise, p_add, p_mul, p_deg

sys.setrecursionlimit(max(sys.getrecursionlimit(), 20000))

MAX_VARS = 5          # polynomial simplification is attempted up to this many variables (31 minterms)
MAX_ATOMS = 6         # variables + opaque atoms in the nested abstraction


# =============================================================== expression trees, printing, size
# ('v', name) ('c', int) ('~', a) ('neg', a) ('**', a, n) (op, a, b) with op in + - * & | ^

def _const_led(a):
    while a[0] == '*':
        a = a[1]
    return a[0] == 'c'

def tsize(t):
    """number of AST nodes; a negative literal or a negative leading coefficient costs nothing extra"""
    k = t[0]
    if k in ('v', 'c'):
        return 1
    if k == '~':
        return 1 + tsize(t[1])
    if k == 'neg':
        a = t[1]
        return 1 if a[0] == 'c' else tsize(a) if _const_led(a) else 1 + tsize(a)
    if k == '**':
        return 2 + tsize(t[1])
    return 1 + tsize(t[1]) + tsize(t[2])

def _atom(x):
    if x[0] in ('v', '~') or (x[0] == 'c' and x[1] >= 0):
        return show(x)
    return '(' + show(x) + ')'

def _fac(x, left):
    if x[0] in ('v', '~', '**') or (x[0] == 'c' and (x[1] >= 0 or left)) or x[0] == '*':
        return show(x)
    return '(' + show(x) + ')'

def _term(x, left):
    if x[0] in ('&', '|', '^') or (not left and (x[0] == 'neg' or (x[0] == 'c' and x[1] < 0))):
        return '(' + show(x) + ')'
    if not left and x[0] == '*' and _leading_negative(x):
        return '(' + show(x) + ')'
    return show(x)

def _leading_negative(x):
    while x[0] == '*':
        x = x[1]
    return x[0] == 'c' and x[1] < 0

def _rterm(x):
    if x[0] in ('&', '|', '^', '+', '-', 'neg') or (x[0] == 'c' and x[1] < 0) or \
            (x[0] == '*' and _leading_negative(x)):
        return '(' + show(x) + ')'
    return show(x)

def _bit(x, op):
    if x[0] in ('v', '~') or (x[0] == 'c' and x[1] >= 0) or x[0] == op:
        return show(x)
    return '(' + show(x) + ')'

def show(t):
    """tree -> Python-syntax string (bitwise operators are always parenthesised against each other)"""
    k = t[0]
    if k == 'v':
        return str(t[1])
    if k == 'c':
        return str(t[1])
    if k == '~':
        return '~' + _atom(t[1])
    if k == 'neg':
        return '-' + _atom(t[1])
    if k == '**':
        return (show(t[1]) if t[1][0] == 'v' else '(' + show(t[1]) + ')') + '**' + str(t[2])
    a, b = t[1], t[2]
    if k == '*':
        return _fac(a, True) + '*' + _fac(b, False)
    if k == '+':
        return _term(a, True) + ' + ' + _term(b, False)
    if k == '-':
        return _term(a, True) + ' - ' + _rterm(b)
    return _bit(a, k) + k + _bit(b, k)

_BIN = {ast.Add: '+', ast.Sub: '-', ast.Mult: '*', ast.BitAnd: '&', ast.BitOr: '|', ast.BitXor: '^'}

def ast_to_tree(n):
    if isinstance(n, ast.Expression):
        return ast_to_tree(n.body)
    if isinstance(n, ast.Name):
        return ('v', n.id)
    if isinstance(n, ast.Constant) and isinstance(n.value, int) and not isinstance(n.value, bool):
        return ('c', n.value)
    if isinstance(n, ast.UnaryOp):
        a = ast_to_tree(n.operand)
        if isinstance(n.op, ast.Invert):
            return ('~', a)
        if isinstance(n.op, ast.UAdd):
            return a
        if isinstance(n.op, ast.USub):
            return ('c', -a[1]) if a[0] == 'c' else ('neg', a)
    if isinstance(n, ast.BinOp):
        if type(n.op) in _BIN:
            return (_BIN[type(n.op)], ast_to_tree(n.left), ast_to_tree(n.right))
        if isinstance(n.op, ast.Pow) and isinstance(n.right, ast.Constant) and isinstance(n.right.value, int) \
                and n.right.value >= 0:
            return ('**', ast_to_tree(n.left), n.right.value)
        if isinstance(n.op, ast.LShift) and isinstance(n.right, ast.Constant) and isinstance(n.right.value, int) \
                and 0 <= n.right.value < 4096:
            return ('*', ast_to_tree(n.left), ('c', 1 << n.right.value))
    raise ValueError("unsupported syntax: " + type(n).__name__)

def parse(expr):
    return ast.parse(expr.strip(), mode='eval').body

def size(expr):
    """AST node count of an expression string (the measure used in the evaluation)"""
    return tsize(ast_to_tree(parse(expr)))

def substitute(t, env, envc=None):
    """replace ('v', key) by env[key] (a tree) wherever key is in env; ~key by envc[key] if shorter"""
    k = t[0]
    if k == 'v':
        return env.get(t[1], t)
    if k == 'c':
        return t
    if k == '~' and envc and t[1][0] == 'v' and t[1][1] in envc and tsize(envc[t[1][1]]) <= tsize(env[t[1][1]]):
        return envc[t[1][1]]
    if k in ('~', 'neg'):
        return (k, substitute(t[1], env, envc))
    if k == '**':
        return (k, substitute(t[1], env, envc), t[2])
    return (k, substitute(t[1], env, envc), substitute(t[2], env, envc))


# =============================================================== shortest bitwise formulas

@functools.lru_cache(None)
def var_tt(i, k):
    return sum(1 << c for c in range(1 << k) if (c >> i) & 1)

@functools.lru_cache(None)
def bit_table(k):
    """k <= 3: for every truth table a formula over ~ & | ^ with the fewest AST nodes (exact)"""
    M = 1 << k
    full = (1 << M) - 1
    best = {0: (1, ('c', 0)), full: (1, ('c', -1))}
    levels = defaultdict(list)
    for i in range(k):
        best[var_tt(i, k)] = (1, ('v', i))
        levels[1].append(var_tt(i, k))
    c = 1
    while len(best) < (1 << M):
        c += 1
        new = {}
        for tt in levels[c - 1]:                    # ties: prefer the complement outermost
            r = full & ~tt
            if r not in best and r not in new:
                new[r] = ('~', best[tt][1])
        for ca in range(1, c - 1):
            cb = c - 1 - ca
            if ca > cb:
                break
            for a in levels[ca]:
                ta = best[a][1]
                for b in levels[cb]:
                    if ca == cb and b <= a:
                        continue
                    tb = best[b][1]
                    for op, r in (('&', a & b), ('|', a | b), ('^', a ^ b)):
                        if r not in best and r not in new:
                            new[r] = (op, ta, tb)
        for r, t in new.items():
            best[r] = (c, t)
            levels[c].append(r)
        if c > 40:
            raise RuntimeError("bit_table did not close")
    return best

def _cofactors(tt, i, k):
    vt = var_tt(i, k)
    sh = 1 << i
    lo = tt & ~vt
    hi = (tt & vt) >> sh
    return lo | (lo << sh), hi | (hi << sh)

def _reindex(t, names):
    k = t[0]
    if k == 'v':
        return ('v', names[t[1]])
    if k == 'c':
        return t
    if k in ('~', 'neg'):
        return (k, _reindex(t[1], names))
    if k == '**':
        return (k, _reindex(t[1], names), t[2])
    return (k, _reindex(t[1], names), _reindex(t[2], names))

@functools.lru_cache(maxsize=400000)
def bit_expr(tt, k):
    """(cost, tree over ('v', index)) for a truth table over k variables.  Exact when the table
    depends on at most 3 variables, otherwise the best of a few cofactor decompositions of the
    table and of its complement."""
    a = _bit_decomp(tt, k)
    if a[0] <= 4:
        return a
    b = _bit_decomp(((1 << (1 << k)) - 1) & ~tt, k)
    return a if a[0] <= b[0] + 1 else (b[0] + 1, ('~', b[1]))

@functools.lru_cache(maxsize=400000)
def _bit_decomp(tt, k):
    M = 1 << k
    full = (1 << M) - 1
    cof = [_cofactors(tt, i, k) for i in range(k)]
    sup = [i for i in range(k) if cof[i][0] != cof[i][1]]
    if len(sup) <= 3:
        small = 0
        for sc in range(1 << len(sup)):
            c = sum(((sc >> j) & 1) << i for j, i in enumerate(sup))
            if (tt >> c) & 1:
                small |= 1 << sc
        cost, tree = bit_table(len(sup))[small]
        return cost, _reindex(tree, sup)
    best = None
    def offer(cost, tree):
        nonlocal best
        if best is None or cost < best[0]:
            best = (cost, tree)
    def E(x):
        return bit_expr(x, k)
    for i in sup:
        f0, f1 = cof[i]
        v, nv = ('v', i), ('~', ('v', i))
        if f0 == 0:
            c, t = E(f1); offer(c + 2, ('&', v, t))
        elif f1 == 0:
            c, t = E(f0); offer(c + 3, ('&', nv, t))
        elif f0 == full:
            c, t = E(f1); offer(c + 3, ('|', nv, t))
        elif f1 == full:
            c, t = E(f0); offer(c + 2, ('|', v, t))
        elif f0 == full & ~f1:
            c, t = E(f0); offer(c + 2, ('^', v, t))
            c, t = E(f1); offer(c + 3, ('^', nv, t))
        else:
            if f0 & ~f1 == 0:                       # monotone increasing in v
                c0, t0 = E(f0)
                for g in {f1, f1 & ~f0}:
                    c, t = E(g); offer(c0 + c + 3, ('|', t0, ('&', v, t)))
                c1, t1 = E(f1)
                offer(c0 + c1 + 3, ('&', t1, ('|', v, t0)))
            elif f1 & ~f0 == 0:                     # monotone decreasing in v
                c1, t1 = E(f1)
                for g in {f0, f0 & ~f1}:
                    c, t = E(g); offer(c1 + c + 4, ('|', t1, ('&', nv, t)))
                c0, t0 = E(f0)
                offer(c0 + c1 + 4, ('&', t0, ('|', nv, t1)))
            c0, t0 = E(f0)
            cx, tx = E(f0 ^ f1)
            offer(c0 + cx + 3, ('^', t0, ('&', v, tx)))
            c1, t1 = E(f1)
            offer(c0 + c1 + 6, ('|', ('&', v, t1), ('&', nv, t0)))
    return best


# =============================================================== polynomials in the free minterms

class TooHard(Exception):
    pass

_deadline = [None]

def _check_deadline():
    if _deadline[0] is not None and time.time() > _deadline[0]:
        raise TooHard("time budget exhausted")

def _key(P):
    return frozenset(P.items())

def _neg(P):
    return {m: -c for m, c in P.items()}

def _sparse(P):
    """dense exponent tuples -> sorted tuples of variable indices (with repetition)"""
    return {tuple(i for i, e in enumerate(m) for _ in range(e)): c for m, c in P.items()}

def _dense(Q, nv):
    out = {}
    for m, c in Q.items():
        if c:
            e = [0] * nv
            for i in m:
                e[i] += 1
            out[tuple(e)] = c
    return out

def _smul(p, q):
    r = defaultdict(int)
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            r[tuple(sorted(m1 + m2))] += c1 * c2
    return r

def _subst_sparse(Ps, sforms):
    """sparse polynomial, variable v -> sforms[v] (sparse polynomial); variables not in sforms stay"""
    cache = {}
    def power(v, e):
        if (v, e) not in cache:
            cache[(v, e)] = sforms[v] if e == 1 else _smul(power(v, e - 1), sforms[v])
        return cache[(v, e)]
    out = defaultdict(int)
    for n_done, (m, c) in enumerate(Ps.items()):
        if n_done % 256 == 0:
            _check_deadline()
        keep = tuple(v for v in m if v not in sforms)
        if len(keep) == len(m):
            out[m] += c
            continue
        term = {keep: c}
        for v, e in Counter(v for v in m if v in sforms).items():
            term = _smul(term, power(v, e))
        for mm, cc in term.items():
            out[mm] += cc
    return {m: c for m, c in out.items() if c}

def subst(P, forms, nv_out):
    """variable i -> forms[i] (a polynomial in nv_out variables); dense in, dense out"""
    return _dense(_subst_sparse(_sparse(P), {i: _sparse(f) for i, f in forms.items()} if isinstance(forms, dict)
                                else {i: _sparse(f) for i, f in enumerate(forms)}), nv_out)

def _step_sparse(Ps, bit, sign, below_only=False):
    """every variable whose colour c = index+1 lacks `bit` (and, with below_only, is < bit):
    x_c -> x_c + sign * x_(c|bit).  Two-term forms, expanded monomial by monomial."""
    out = defaultdict(int)
    for n_done, (m, c) in enumerate(Ps.items()):
        if n_done % 256 == 0:
            _check_deadline()
        if below_only:
            moving = [v for v in m if v + 1 < bit]
        else:
            moving = [v for v in m if not (v + 1) & bit]
        r = len(moving)
        if not r:
            out[m] += c
            continue
        fixed = [v for v in m if v + 1 >= bit] if below_only else [v for v in m if (v + 1) & bit]
        for mask in range(1 << r):
            idx = list(fixed)
            cc = c
            for jj in range(r):
                if (mask >> jj) & 1:
                    idx.append(moving[jj] + bit)
                    cc *= sign
                else:
                    idx.append(moving[jj])
            idx.sort()
            out[tuple(idx)] += cc
    return {m: c for m, c in out.items() if c}

def _unit(i, nv):
    return tuple(int(j == i) for j in range(nv))

@functools.lru_cache(None)
def _conj_forms(k):
    """(minterm t_c as a form in the conjunctions b_S,  b_S as a form in the minterms);
    both indexed by nonempty masks 1..2^k-1 at index mask-1"""
    nv = (1 << k) - 1
    t_of_b, b_of_t = [], []
    for c in range(1, 1 << k):
        f, g = {}, {}
        for S in range(1, 1 << k):
            if S & c == c:
                f[_unit(S - 1, nv)] = -1 if bin(S ^ c).count('1') & 1 else 1    # t_c = sum_{S>=c} +-b_S
                g[_unit(S - 1, nv)] = 1                                        # b_c = sum_{S>=c} t_S
        t_of_b.append(f)
        b_of_t.append(g)
    return t_of_b, b_of_t

def _linear_transform(P, k, inverse):
    """the two changes of basis on polynomials of degree <= 1: Moebius / zeta transform"""
    nv = (1 << k) - 1
    zero = (0,) * nv
    v = [0] * (1 << k)
    for m, c in P.items():
        if m != zero:
            v[m.index(1) + 1] = c
    if inverse:                                   # coefficient of t_c = sum of q_S over S inside c
        for i in range(k):
            for c in range(1 << k):
                if (c >> i) & 1:
                    v[c] += v[c ^ (1 << i)]
    else:
        v = _mobius(v, k)
    out = {_unit(c - 1, nv): v[c] for c in range(1, 1 << k) if v[c]}
    if P.get(zero):
        out[zero] = P[zero]
    return out

def to_conj(P, k):
    """minterm coordinates -> conjunction coordinates (index S-1 holds the AND of the variables in
    the mask S).  One variable at a time: with y_c = t_c + t_(c|i) for the colours c without bit i,
    doing this for every i turns minterms into conjunctions, and each step only substitutes
    two-term forms (the 2^k-term forms of _conj_forms cost 32^3 products per cubic monomial)."""
    if all(sum(m) <= 1 for m in P):
        return _linear_transform(P, k, False)
    Ps = _sparse(P)
    for i in range(k):
        Ps = _step_sparse(Ps, 1 << i, -1)
    return _dense(Ps, (1 << k) - 1)

def from_conj(Q, k):
    if all(sum(m) <= 1 for m in Q):
        return _linear_transform(Q, k, True)
    Qs = _sparse(Q)
    for i in range(k):
        Qs = _step_sparse(Qs, 1 << i, 1)
    return _dense(Qs, (1 << k) - 1)

def tt_poly(tt, k):
    """polynomial of the bitwise function with truth table tt (colour 0 = -1 - sum of the others)"""
    nv = (1 << k) - 1
    P = defaultdict(int)
    for c in range(1, 1 << k):
        if (tt >> c) & 1:
            P[_unit(c - 1, nv)] += 1
    if tt & 1:
        P[(0,) * nv] -= 1
        for c in range(1, 1 << k):
            P[_unit(c - 1, nv)] -= 1
    return {m: c for m, c in P.items() if c}

_factor_memo = {}

def factor_poly(P, nv):
    """exact factorisation over Z: (content, [(irreducible factor, exponent)]), memoised"""
    key = (nv, _key(P))
    if key not in _factor_memo:
        if len(_factor_memo) > 50000:
            _factor_memo.clear()
        _factor_memo[key] = _factor_raw(P, nv)
    return _factor_memo[key]

FACTOR_MAX_TERMS = 200
FACTOR_MAX_VARS = 9

def _line_irreducible(P, used, seeds=(1, 2)):
    """Certificate of irreducibility over Q: restrict P to a line x = a + b*t with integer a, b.
    If the univariate g(t) has the full degree of P and is irreducible, P is irreducible (a
    factorisation P = A*B restricts to one of g with both degrees positive, because the top form
    of P does not vanish at b).  A failure proves nothing; an irreducible P passes for most lines."""
    import random
    import sympy
    d = p_deg(P)
    t = sympy.Symbol('t')
    for seed in seeds:
        rng = random.Random(seed)
        a = {i: rng.randint(-7, 7) for i in used}
        b = {i: rng.choice([-5, -3, -2, -1, 1, 2, 3, 5]) for i in used}
        g = defaultdict(int)
        powers = {}
        for m, c in P.items():
            term = [c]
            for i in used:
                for _ in range(m[i]):
                    nt = [0] * (len(term) + 1)
                    for j, x in enumerate(term):
                        nt[j] += x * a[i]
                        nt[j + 1] += x * b[i]
                    term = nt
            for j, x in enumerate(term):
                g[j] += x
        if g.get(d, 0) == 0:
            continue
        poly = sympy.Poly.from_dict({(j,): x for j, x in g.items() if x}, gens=(t,), domain='ZZ')
        _, facs = poly.factor_list()
        if len(facs) == 1 and facs[0][1] == 1:
            return True
    return False

def _factor_raw(P, nv):
    _check_deadline()
    import sympy
    used = sorted({i for m in P for i, e in enumerate(m) if e})
    if not used:
        res = (P.get((0,) * nv, 0), [])
    elif len(P) > 4 * FACTOR_MAX_TERMS:
        res = (1, [(dict(P), 1)])                 # too large to factor: treated as irreducible
    elif _line_irreducible(P, used):
        g = 0
        for c in P.values():
            g = math.gcd(g, c)
        if P[max(P)] < 0:
            g = -g
        res = (g, [({m: c // g for m, c in P.items()}, 1)])
    elif len(P) > FACTOR_MAX_TERMS or len(used) > FACTOR_MAX_VARS:
        res = (1, [(dict(P), 1)])                 # too large to factor: treated as irreducible
    else:
        gens = sympy.symbols(f"t0:{len(used)}")
        if len(used) == 1:
            gens = (gens[0],) if isinstance(gens, tuple) else (gens,)
        poly = sympy.Poly.from_dict({tuple(m[i] for i in used): c for m, c in P.items()}, gens=gens, domain='ZZ')
        cont, facs = poly.factor_list()
        out = []
        for f, e in facs:
            fd = {}
            for mono, coef in f.terms():
                m = [0] * nv
                for j, ex in zip(used, mono):
                    m[j] = ex
                fd[tuple(m)] = int(coef)
            out.append((fd, int(e)))
        res = (int(cont), out)
    return res


# =============================================================== sums: (terms, const) -> tree

def lin_tree(terms, const=0):
    """terms: list of (integer coefficient, tree).  Positive terms first so that no leading minus
    is needed; coefficient 1 is not written."""
    terms = [(a, t) for a, t in terms if a]
    if not terms:
        return ('c', const)
    def scaled(a, t):
        return t if a == 1 else ('*', ('c', a), t)
    pos = [(a, t) for a, t in terms if a > 0]
    neg = [(a, t) for a, t in terms if a < 0]
    acc = None
    if pos:
        acc = scaled(*pos[0]); pos = pos[1:]
    elif const > 0:
        acc = ('c', const); const = 0
    else:
        neg.sort(key=lambda at: at[0] == -1)          # lead with a coefficient that absorbs the sign
        a, t = neg[0]; neg = neg[1:]
        if a != -1:
            acc = ('*', ('c', a), t)
        elif t[0] == 'c':
            acc = ('c', -t[1])
        elif _const_led(t):
            acc = _negate_lead(t)
        else:
            acc = ('neg', t)
    for a, t in pos:
        acc = ('+', acc, scaled(a, t))
    for a, t in neg:
        acc = ('-', acc, scaled(-a, t))
    if const > 0:
        acc = ('+', acc, ('c', const))
    elif const < 0:
        acc = ('-', acc, ('c', -const))
    return acc

def _negate_lead(t):
    if t[0] == '*':
        return ('*', _negate_lead(t[1]), t[2])
    return ('c', -t[1])

def _sum_cost(parts, const):
    """exact node count of lin_tree for terms given as (coef, cost-of-tree) pairs"""
    if not parts:
        return 1
    cost = sum(c + (0 if abs(a) == 1 else 2) for a, c in parts) + len(parts) - 1
    if const:
        cost += 2
    if all(a < 0 for a, _ in parts) and const <= 0 and all(a == -1 for a, _ in parts):
        cost += 1
    return cost


# =============================================================== degree <= 1

def _mobius(vals, k):
    q = list(vals)
    for i in range(k):
        for c in range(1 << k):
            if (c >> i) & 1:
                q[c] -= q[c ^ (1 << i)]
    return q

def _coef_sets(V, nmax, extra=False):
    """multisets A (|A| <= nmax) such that every value in V is a subset sum of A.  Each new element
    is  v - (subset sum of the earlier ones)  for an uncovered v: a heuristic search, not all A."""
    results = set()
    def rec(A, sums):
        unc = [v for v in V if v not in sums]
        if not unc:
            results.add(tuple(sorted(A)))
            if extra and len(A) < nmax:              # one redundant coefficient: x + y for {1, 2}
                for a in set(A) | set(V):
                    results.add(tuple(sorted(A + [a])))
            return
        rem = nmax - len(A)
        if rem == 0 or len(unc) > len(sums) * ((1 << rem) - 1):
            return
        for v in unc if len(A) < 2 else unc[:2]:
            for s in list(sums):
                a = v - s
                if a:
                    rec(A + [a], sums | {x + a for x in sums})
    rec([], frozenset([0]))
    return results

ASSIGN_CAP = {4: 3000, 8: 2000}          # assignments tried per coefficient set, by number of rows

@functools.lru_cache(maxsize=200000)
def linear_terms(sig):
    """sig: tuple of 2^k integers, the value on each truth-table row (P = sum_c sig[c] * minterm_c).
    Returns (cost, ((coef, truth table), ...), const) with  P = const + sum coef * table."""
    M = len(sig)
    k = M.bit_length() - 1
    full = (1 << M) - 1
    best = [None]
    def offer(pairs, const):
        merged = defaultdict(int)
        for a, tt in pairs:
            if tt == full:                          # a * (-1) is a constant
                const -= a
            elif a and tt:
                merged[tt] += a
        pairs = sorted((a, tt) for tt, a in merged.items() if a)
        cost = _sum_cost([(a, bit_expr(tt, k)[0]) for a, tt in pairs], const)
        cand = (cost, len(pairs), sum(a < 0 for a, _ in pairs), tuple(pairs), const)
        if best[0] is None or cand[:3] < best[0][:3]:      # ties: fewer terms, fewer minus signs
            best[0] = cand
    counts = Counter(sig)
    shifts = {0, -sig[0], -sig[-1]}
    for v, _ in counts.most_common(8 if M <= 8 else 3):
        shifts.add(-v)
    for d in sorted(shifts, key=lambda d: (abs(d), d)):
        s2 = [x + d for x in sig]
        V = sorted(set(s2) - {0})
        if not V:
            offer([], d)
            continue
        # value partition
        offer([(v, sum(1 << c for c in range(M) if s2[c] == v)) for v in V], d)
        if s2[0] == 0:
            # conjunction basis
            q = _mobius(s2, k)
            offer([(q[S], sum(1 << c for c in range(M) if c & S == S)) for S in range(1, M)], d)
            # disjunction basis: s2(c) = R - sum_{S inside ~c} r_S
            R = s2[M - 1]
            g = [R - s2[(M - 1) ^ c] for c in range(M)]
            r = _mobius(g, k)
            if g[0] == 0:
                offer([(r[S], sum(1 << c for c in range(M) if c & S)) for S in range(1, M)], d)
        # subset-sum coefficient sets
        if len(V) <= 15:
            # one coefficient more than there are values can pay off: -2*~y - x - (x&y)
            nmax = min(len(V) + (M <= 8), 3 if len(V) <= 7 else 4)
            cap = ASSIGN_CAP.get(M, 3000 if M < 4 else 150)
            sets = sorted(_coef_sets(V, nmax, M <= 8), key=lambda A: (len(A), sum(map(abs, A)), A))
            for A in sets if M <= 8 else sets[:12]:
                n = len(A)
                by_sum = defaultdict(list)
                for mask in range(1, 1 << n):
                    by_sum[sum(A[i] for i in range(n) if (mask >> i) & 1)].append(mask)
                opts = [by_sum[s2[c]] if s2[c] else [0] + by_sum.get(0, []) for c in range(M)]
                total = 1
                for o in opts:
                    total *= len(o)
                    if total > cap:
                        break
                if total > cap:
                    continue
                for choice in itertools.product(*opts):
                    tts = [0] * n
                    for c, mask in enumerate(choice):
                        i = 0
                        while mask:
                            if mask & 1:
                                tts[i] |= 1 << c
                            mask >>= 1; i += 1
                    if all(tts):
                        offer(list(zip(A, tts)), d)
    cost, _, _, pairs, const = best[0]
    return cost, pairs, const

def signature(P, k):
    """value of a degree <= 1 polynomial on each truth-table row"""
    nv = (1 << k) - 1
    c0 = P.get((0,) * nv, 0)
    return tuple([-c0] + [P.get(_unit(c - 1, nv), 0) - c0 for c in range(1, 1 << k)])

def linear_sum(Q, k):
    """degree <= 1, given in the conjunction basis"""
    sig = signature(_linear_transform(Q, k, True), k)
    cost, pairs, const = linear_terms(sig)
    return [(a, bit_expr(tt, k)[1]) for a, tt in pairs], const


# =============================================================== degree >= 2
# From here on polynomials are in the CONJUNCTION basis: variable index S-1 is the AND of the
# variables in the mask S.  It is a unimodular change of coordinates from the free minterms, so it
# is just as canonical, and the polynomials met in practice are far sparser in it (x*y is one
# monomial instead of four; with 6 atoms a product of three variables has 32^3 minterm monomials).

_sum_memo = {}

def _sum_tree(S):
    return lin_tree(S[0], S[1])

def _best(cands):
    def key(S):
        text = show(_sum_tree(S))
        return tsize(_sum_tree(S)), len(S[0]), text.count('-') + text.count('~'), text
    return min(cands, key=key)

def as_factor(F, k):
    """(sign, tree) with F = sign * tree, whichever sign prints shorter (x+1 -> -(~x))"""
    t1 = _sum_tree(poly_sum(F, k))
    t2 = _sum_tree(poly_sum(_neg(F), k))
    return (-1, t2) if tsize(t2) < tsize(t1) else (1, t1)

def product_term(c, factors, k):
    """c * prod F^e  ->  one (coefficient, tree) term"""
    trees = []
    for F, e in factors:
        s, t = as_factor(F, k)
        if e % 2:
            c *= s
        if e == 1:
            trees.append(t)
        elif e == 2 and tsize(t) == 1:
            trees += [t, t]
        else:
            trees.append(('**', t, e))
    trees.sort(key=lambda t: (tsize(t), show(t)))
    acc = trees[0]
    for t in trees[1:]:
        acc = ('*', acc, t)
    return (c, acc)

def _expand(c, factors, nv):
    P = {(): c}
    for F, e in factors:
        Fs = _sparse(F)
        for _ in range(e):
            P = _smul(P, Fs)
    return _dense(P, nv)

def _conj_atom(i, k):
    return bit_expr(sum(1 << c for c in range(1 << k) if c & (i + 1) == i + 1), k)[1]

def _horner(Q, k):
    """Horner collection of an irreducible form: Q = b * Q1 + Q0 for the conjunction b that
    occurs in most monomials, recursively; or just the list of monomials"""
    occ = Counter(i for m in Q for i, e in enumerate(m) if e)
    def monomials(Q):
        terms, const = [], 0
        for m, c in sorted(Q.items(), key=lambda mc: (-sum(mc[0]), mc[0])):
            fs = []
            for i, e in enumerate(m):
                fs += [_conj_atom(i, k)] * e if e <= 2 else [('**', _conj_atom(i, k), e)]
            if not fs:
                const += c
                continue
            acc = fs[0]
            for f in fs[1:]:
                acc = ('*', acc, f)
            terms.append((c, acc))
        return terms, const
    cands = [monomials(Q)]
    if occ and len(Q) <= 60:
        top = max(occ.values())
        if top >= 2:
            i = min((j for j in occ if occ[j] == top), key=lambda j: (bin(j + 1).count('1'), j))
            Q1 = {tuple(e - (j == i) for j, e in enumerate(m)): c for m, c in Q.items() if m[i]}
            Q0 = {m: c for m, c in Q.items() if not m[i]}
            S1 = poly_sum(Q1, k)
            S0 = poly_sum(Q0, k)
            if not S1[0]:
                lead = (S1[1], _conj_atom(i, k))
            elif len(S1[0]) == 1 and S1[1] == 0:
                a, t = S1[0][0]
                lead = (a, ('*', _conj_atom(i, k), t))
            else:
                lead = (1, ('*', _conj_atom(i, k), _sum_tree(S1)))
            cands.append(([lead] + S0[0], S0[1]))
    return _best(cands)

def _additive(Q, k):
    nv = (1 << k) - 1
    L = {m: c for m, c in Q.items() if sum(m) <= 1}
    N = {m: c for m, c in Q.items() if sum(m) >= 2}
    SL = poly_sum(L, k) if L else ([], 0)
    cont, facs = factor_poly(N, nv)
    cands = []
    if len(facs) > 1 or (facs and facs[0][1] > 1):
        cands.append(([product_term(cont, facs, k)] + SL[0], SL[1]))
        # complete the product: replace a homogeneous linear factor F by F+1 (prints as ~F) and
        # simplify what is left; (x+1)*(y+1) + z  is  ~x*~y + z, not x*y + x + y + z + 1
        homlin = [j for j, (F, e) in enumerate(facs) if e == 1 and all(sum(m) == 1 for m in F)][:3]
        one = {(0,) * nv: 1}
        for r in (1, 2):
            for sub in itertools.combinations(homlin, r):
                facs2 = [(p_add(F, one) if j in sub else F, e) for j, (F, e) in enumerate(facs)]
                R = p_add(Q, _expand(cont, facs2, nv), -1)
                if p_deg(R) < p_deg(Q):
                    SR = poly_sum(R, k)
                    cands.append(([product_term(cont, facs2, k)] + SR[0], SR[1]))
    else:
        degs = sorted({sum(m) for m in N})
        if len(degs) > 1:
            terms, const = list(SL[0]), SL[1]
            for d in degs:
                S = poly_sum({m: c for m, c in N.items() if sum(m) == d}, k)
                terms += S[0]; const += S[1]
            cands.append((terms, const))
        H = _horner(N, k)
        cands.append((H[0] + SL[0], H[1] + SL[1]))
    return _best(cands)

def poly_sum(Q, k):
    """polynomial over k variables in the conjunction basis -> (terms, const), trees over ('v', index)"""
    nv = (1 << k) - 1
    zero = (0,) * nv
    if not Q:
        return [], 0
    d = p_deg(Q)
    if d <= 0:
        return [], Q[zero]
    key = (k, _key(Q))
    if key in _sum_memo:
        return _sum_memo[key]
    _check_deadline()
    # A variable the function does not depend on is absent from Q, and the function is a sum over
    # the connected components of the relation "occur in one monomial".
    comp = list(range(k))
    def find(i):
        while comp[i] != i:
            i = comp[i]
        return i
    masks = {}
    used = 0
    for m in Q:
        mask = 0
        for i, e in enumerate(m):
            if e:
                mask |= i + 1
        masks[m] = mask
        used |= mask
        vs = [i for i in range(k) if (mask >> i) & 1]
        for v in vs[1:]:
            comp[find(v)] = find(vs[0])
    groups = defaultdict(list)
    for i in range(k):
        if (used >> i) & 1:
            groups[find(i)].append(i)
    groups = sorted(groups.values())
    if len(groups) > 1 or used != (1 << k) - 1:
        def part(sup, const):
            k2 = len(sup)
            smask = sum(1 << v for v in sup)
            Q2 = {(0,) * ((1 << k2) - 1): const} if const else {}
            for m, c in Q.items():
                if masks[m] and masks[m] & smask == masks[m]:
                    m2 = [0] * ((1 << k2) - 1)
                    for i, e in enumerate(m):
                        if e:
                            S2 = sum(1 << j for j, v in enumerate(sup) if ((i + 1) >> v) & 1)
                            m2[S2 - 1] = e
                    Q2[tuple(m2)] = c
            terms, const = poly_sum(Q2, k2)
            return [(a, _reindex(t, sup)) for a, t in terms], const
        c0 = Q.get(zero, 0)
        if used != (1 << k) - 1:
            # reduce to the support first, so that the output is a function of the canonical
            # polynomial on its own variables, whatever else the input mentioned
            res = part([i for i in range(k) if (used >> i) & 1], c0)
            _sum_memo[key] = res
            return res
        plain = [part(sup, 0) for sup in groups]
        cands = []
        for g in range(-1, len(groups) if c0 else 0):         # which part takes the constant
            terms, const = [], (c0 if g < 0 else 0)
            for j, sup in enumerate(groups):
                T, c = part(sup, c0) if j == g else plain[j]
                terms += T; const += c
            cands.append((terms, const))
        if d == 1 and len(groups) > 1 and k <= 3:
            cands.append(linear_sum(Q, k))
        res = _best(cands)
    elif d == 1:
        res = linear_sum(Q, k)
    else:
        cands = []
        cont, facs = factor_poly(Q, nv)
        if len(facs) > 1 or facs[0][1] > 1:
            cands.append(([product_term(cont, facs, k)], 0))
        elif abs(cont) != 1:
            inner = _sum_tree(_additive(facs[0][0], k))
            cands.append(([(cont, inner)], 0))
        cands.append(_additive(Q, k))
        res = _best(cands)
    g = 0
    for c in Q.values():
        g = math.gcd(g, c)
    if g > 1 and len(res[0]) + (res[1] != 0) > 1:            # common integer factor: g * (...)
        inner = poly_sum({m: c // g for m, c in Q.items()}, k)
        res = _best([res, ([(g, _sum_tree(inner))], 0)])
    if len(_sum_memo) > 100000:
        _sum_memo.clear()
    _sum_memo[key] = res
    return res

def conj_tree(Q, names):
    """polynomial in the conjunction basis over the variables `names` -> short expression tree"""
    return oracle_improve(_reindex(_sum_tree(poly_sum(Q, len(names))), names))


# =============================================================== exact fingerprint oracle
# Enumerative synthesis with EXACT equivalence classes: all polynomial MBA expressions are generated
# by increasing node count, and one representative is kept per canonical polynomial (Theorem A makes
# the canonical polynomial a complete invariant, so nothing is merged wrongly and nothing equivalent
# is kept twice).  The table maps canonical polynomial -> a shortest expression in the grammar:
#     leaves: variables, 0 and the constants ORACLE_CONSTS;  ~ - + - * & | ^
#     bitwise operators only on arguments that are bitwise functions (the polynomial fragment);
#     every subexpression of degree <= ORACLE_MAX_DEG with coefficients <= ORACLE_MAX_COEF.

USE_ORACLE = True
ORACLE_CONSTS = (1, 2, -1, -2)
ORACLE_SIZE = {1: 9, 2: 9, 3: 7}          # maximal node count enumerated, per number of variables
ORACLE_MAX_DEG, ORACLE_MAX_COEF = 4, 1024

@functools.lru_cache(None)
def oracle(k):
    """{frozenset(canonical minterm polynomial items): (node count, tree over ('v', index))}"""
    M = MBA([f"v{i}" for i in range(k)])
    nv, full = M.nv, M.full
    zero = (0,) * nv
    table = {}
    def bw(p):
        if p_deg(p) > 1:
            return None
        r = M._as_bitwise(('P', p))
        return r[1] if r else None
    def add(sz, p, tt, tree, out):
        if p_deg(p) > ORACLE_MAX_DEG or any(abs(c) > ORACLE_MAX_COEF for c in p.values()):
            return
        key = frozenset(p.items())
        if key not in table:
            table[key] = (sz, tree)
            out.append((p, tt, tree))
    levels = {1: []}
    for i in range(k):
        tt = var_tt(i, k)
        add(1, M._tt_to_poly(tt), tt, ('v', i), levels[1])
    add(1, {}, 0, ('c', 0), levels[1])
    for c in ORACLE_CONSTS:
        add(1, {zero: c}, full if c == -1 else None, ('c', c), levels[1])
    for sz in range(2, ORACLE_SIZE[k] + 1):
        lvl = []
        for p, tt, t in levels[sz - 1]:
            add(sz, p_add({zero: -1}, p, -1), (full & ~tt) if tt is not None else None, ('~', t), lvl)
            if t[0] != 'c' and not _const_led(t):
                p2 = _neg(p)
                add(sz, p2, bw(p2), ('neg', t), lvl)
        for sa in range(1, sz - 1):
            sb = sz - 1 - sa
            for pa, ta, a in levels[sa]:
                for pb, tb, b in levels[sb]:
                    if sa <= sb:
                        p = p_add(pa, pb)
                        add(sz, p, bw(p), ('+', a, b), lvl)
                        p = p_mul(pa, pb)
                        add(sz, p, bw(p), ('*', a, b), lvl)
                        if ta is not None and tb is not None:
                            for op, r in (('&', ta & tb), ('|', ta | tb), ('^', ta ^ tb)):
                                add(sz, M._tt_to_poly(r), r, (op, a, b), lvl)
                    p = p_add(pa, pb, -1)
                    add(sz, p, bw(p), ('-', a, b), lvl)
        levels[sz] = lvl
    return table

def _tree_names(t, acc):
    if t[0] == 'v':
        acc.add(t[1])
    elif t[0] != 'c':
        for x in t[1:]:
            if isinstance(x, tuple):
                _tree_names(x, acc)
    return acc

def oracle_lookup(expr):
    """(node count, expression string) of a shortest equivalent in the oracle grammar, or None if
    the canonical polynomial of expr is not in the table (more than 3 variables, not a polynomial
    MBA, larger than the table, or needing other constants)"""
    tree = ast_to_tree(parse(expr)) if isinstance(expr, str) else expr
    used = sorted(_tree_names(tree, set()), key=str)
    if not 1 <= len(used) <= 3:
        return None
    try:
        P = MBA(used).poly(show(tree))
    except (NotBitwise, ValueError):
        return None
    hit = oracle(len(used)).get(frozenset(P.items()))
    return (hit[0], _reindex(hit[1], used)) if hit else None

def oracle_improve(tree):
    if not USE_ORACLE or tsize(tree) < 4:
        return tree
    hit = oracle_lookup(tree)
    return hit[1] if hit and hit[0] < tsize(tree) else tree

def poly_tree(P, names):
    """canonical polynomial (free minterms, as mbatool gives it) -> short expression tree"""
    return conj_tree(to_conj(P, len(names)), names)


# =============================================================== nested MBA: abstraction + elimination

class _Replace(ast.NodeTransformer):
    def __init__(self, target, new):
        self.target, self.new = target, new
    def visit(self, node):
        if node is self.target:
            return self.new
        return self.generic_visit(node)

def _fresh(prefix, used):
    """a placeholder name that is not a variable of the input (Codex's review: `g0_` / `u0_`
    used to collide with a user variable of the same name, which identified unrelated arguments)"""
    i = 0
    while f"{prefix}{i}_" in used:
        i += 1
    return f"{prefix}{i}_"

def _abstract(tree, base, simp_fn=None):
    """Replace every arithmetic argument of a bitwise operator that is not a bitwise function by an
    opaque atom (shared when the canonical polynomials agree, complemented when they are
    complements).  The atom stands for E or for ~E, whichever prints shorter.
    Returns (MBA over base + atoms, polynomial, [(atom name, defining AST, (tree, tree of ~))])."""
    tree = ast.Expression(body=copy.deepcopy(tree))
    opaque = []
    while True:
        if len(base) + len(opaque) > MAX_ATOMS:
            raise TooHard("too many opaque subexpressions")
        _check_deadline()
        M = MBA(base + [o[0] for o in opaque])
        try:
            return M, M._poly(M._walk(tree)), opaque
        except NotBitwise as err:
            node = err.node
            p = M._poly(M._walk(node))
            comp = p_add({(0,) * M.nv: -1}, p, -1)
            new = None
            for nm, d, _ in opaque:
                dp = M._poly(M._walk(d))
                if dp == p:
                    new = ast.Name(id=nm, ctx=ast.Load()); break
                if dp == comp:
                    new = ast.UnaryOp(op=ast.Invert(), operand=ast.Name(id=nm, ctx=ast.Load())); break
            if new is None:
                name = _fresh("u", set(base) | {o[0] for o in opaque} | set(_names(tree)))
                new = ast.Name(id=name, ctx=ast.Load())
                d, trees = copy.deepcopy(node), None
                env, envc = _atom_env(opaque)
                orig = _to_ast(substitute(ast_to_tree(node), env, envc))      # over the variables only
                try:
                    try:
                        Mb = MBA(base)
                        pb = Mb._poly(Mb._walk(orig))
                        t1 = poly_tree(pb, base)
                        t2 = poly_tree(p_add({(0,) * Mb.nv: -1}, pb, -1), base)
                    except NotBitwise:
                        if simp_fn is None:
                            raise
                        t1 = ast_to_tree(orig)
                        t2 = simp_fn(ast.UnaryOp(op=ast.Invert(), operand=orig))
                    ugly = lambda t: (tsize(t), show(t).count('-') + show(t).count('~'))
                    if ugly(t2) < ugly(t1):
                        d = ast.UnaryOp(op=ast.Invert(), operand=d)
                        new = ast.UnaryOp(op=ast.Invert(), operand=new)
                        t1, t2 = t2, t1
                    trees = (t1, t2)
                except (NotBitwise, TooHard):
                    trees = (ast_to_tree(orig), ('~', ast_to_tree(orig)))
                opaque.append((name, d, trees))
            tree = _Replace(node, new).visit(tree)

def _to_ast(tree):
    return parse(show(tree))

def _atom_env(opaque):
    env, envc = {}, {}
    for nm, d, trees in opaque:
        env[nm], envc[nm] = trees
    return env, envc

def _eliminate(p, base, opaque):
    """Use the relations "atom j, as a number, equals its definition E_j" exactly (same substitution
    as nested.Nested.difference), from the last atom to the first.  Yields (stop, q): q is p with
    the relations of the atoms j >= stop used, as a SPARSE polynomial in T_c (index c-1, c a colour
    of the variables and the atoms < stop) and parameters s_c^(j) (index c + 2^b - 1, b the bit of
    atom j >= stop, c a colour of the variables and the atoms < j): the part of atom j on colour c."""
    k0 = len(base)
    ps = _sparse(p)
    for j in range(len(opaque) - 1, -1, -1):
        half = 1 << (k0 + j)
        A = MBA(base + [o[0] for o in opaque[:j]])
        E = A._poly(A._walk(opaque[j][1]))
        sforms = {}
        for e in range(1, half):                               # t_(c,0) = T_c - s_c
            sforms[e - 1] = {(e - 1,): 1, (e + half - 1,): -1}
        img = dict(_sparse(E))                                 # t_(0,1) = E(T) - sum_{c>0} s_c
        for c in range(1, half):
            img[(c + half - 1,)] = -1
        sforms[half - 1] = img
        ps = _subst_sparse(ps, sforms)
        yield j, ps

def _lift(qs, kT, n):
    """read a (partially) eliminated sparse polynomial again as a polynomial MBA over variables +
    atoms; kT = number of variables and atoms whose relations were not used.  Undoing the
    elimination steps in reverse: T_c = t_(c,0) + t_(c,1), one atom at a time."""
    for b in range(kT, n):
        qs = _step_sparse(qs, 1 << b, 1, below_only=True)
    return _dense(qs, (1 << n) - 1)

def _nested_rewrites(node, base, simp_fn=None, polish=False, info=None):
    """Candidate rewrites of a nested expression (trees over variable names), cheapest to compute
    first.  All candidates are members of one coset: the abstracted polynomial p modulo the
    relations r_j = u_j - E_j.  A time-budget overrun returns the candidates found so far."""
    if len(base) > MAX_ATOMS - 1:
        raise TooHard("too many variables")
    _check_deadline()
    M, p, opaque = _abstract(node, base, simp_fn)
    if not opaque:
        if info is not None:
            info['pure'] = True
        return [poly_tree(p, base)]
    k0, J = len(base), len(opaque)
    n = k0 + J
    names = base + [o[0] for o in opaque]
    env, envc = _atom_env(opaque)
    out, seen = [], set()
    def offer(cand):
        key = _key(cand)
        if key not in seen:
            seen.add(key)
            out.append(substitute(conj_tree(cand, names), env, envc))
    try:
        offer(to_conj(p, n))
        if polish:                                   # only the normal form over variables + atoms
            return out
        stages = {}
        for stop, q in _eliminate(p, base, opaque):
            stages[stop] = q
        q = stages[0]
        nb = (1 << k0) - 1
        if all(v < nb for m in q for v in m):
            # no atom survives: the expression is a polynomial MBA in disguise
            if info is not None:
                info['pure'] = True
            return [poly_tree(_dense(q, nb), base)]
        lifted = to_conj(_lift(q, k0, n), n)
        offer(lifted)
        for stop in range(J - 1, 0, -1):             # relations of the outer atoms only
            offer(to_conj(_lift(stages[stop], k0 + stop, n), n))
        # more members of the coset: lifted + sum lam_j * r_j
        rels = [to_conj(p_add(tt_poly(var_tt(k0 + j, n), n), M._poly(M._walk(d)), -1), n)
                for j, (nm, d, _) in enumerate(opaque)]
        def shift(r, j, lam):
            return p_add(r, {m: lam * c for m, c in rels[j].items()})
        def nonlin(r):
            return sum(1 for m in r if sum(m) >= 2)
        base0 = lifted
        for j in range(J - 1, -1, -1):               # undo a nonlinear definition if that cancels terms
            top = [m for m in rels[j] if sum(m) >= 2]
            if top:
                m = max(top, key=lambda m: (sum(m), m))
                lam, rem = divmod(-base0.get(m, 0), rels[j][m])
                if lam and not rem:
                    cand = shift(base0, j, lam)
                    if nonlin(cand) < nonlin(base0):
                        base0 = cand
        offer(base0)
        lin_atoms = [j for j in range(J) if p_deg(rels[j]) <= 1]
        for j in (lin_atoms if p_deg(base0) > 1 else range(J)):
            for lam in ((1, -1, 2, -2) if p_deg(base0) <= 1 else (1, -1)):
                offer(shift(base0, j, lam))
        if len(lin_atoms) >= 2 and p_deg(base0) <= 1:
            for j1, j2 in itertools.combinations(lin_atoms[:3], 2):
                for l1 in (1, -1):
                    for l2 in (1, -1):
                        offer(shift(shift(base0, j1, l1), j2, l2))
    except TooHard:
        pass
    return out


# =============================================================== driver

def _eval_int(n, env):
    """exact integer semantics (two's complement of unbounded width); no eval()"""
    if isinstance(n, ast.Name):
        return env[n.id]
    if isinstance(n, ast.Constant):
        return n.value
    if isinstance(n, ast.UnaryOp):
        v = _eval_int(n.operand, env)
        return ~v if isinstance(n.op, ast.Invert) else -v if isinstance(n.op, ast.USub) else v
    a, b = _eval_int(n.left, env), _eval_int(n.right, env)
    t = type(n.op)
    if t is ast.Add: return a + b
    if t is ast.Sub: return a - b
    if t is ast.Mult: return a * b
    if t is ast.BitAnd: return a & b
    if t is ast.BitOr: return a | b
    if t is ast.BitXor: return a ^ b
    if t is ast.Pow and isinstance(b, int) and 0 <= b < 64: return a ** b
    if t is ast.LShift and isinstance(b, int) and 0 <= b < 4096: return a << b
    raise ValueError("unsupported syntax: " + t.__name__)

def _linear_guess(node, names):
    """SiMBA's observation, used only to PROPOSE: if the expression is a linear MBA it is determined
    by its values on the 2^k inputs whose variables are all-zeros or all-ones.  The caller must
    prove the proposal with an exact checker."""
    k = len(names)
    nv = (1 << k) - 1
    sig = [-_eval_int(node, {v: -((c >> i) & 1) for i, v in enumerate(names)}) for c in range(1 << k)]
    P = {(0,) * nv: -sig[0]} if sig[0] else {}
    for c in range(1, 1 << k):
        if sig[c] != sig[0]:
            P[_unit(c - 1, nv)] = sig[c] - sig[0]
    return poly_tree(P, names)

def _agree_numerically(a, b, names, trials=6):
    import random
    rng = random.Random(12345)
    ta, tb = parse(a), parse(b)
    mask = (1 << 64) - 1
    for _ in range(trials):
        env = {v: rng.getrandbits(64) for v in names}
        if (_eval_int(ta, env) - _eval_int(tb, env)) & mask:
            return False
    return True

def _names(node):
    return sorted({n.id for n in ast.walk(node) if isinstance(n, ast.Name)})

def _step_equal(a, b, names):
    """is a == b at every width, by the existing exact checkers?"""
    try:
        from nested import equal as nested_equal
        if nested_equal(a, b, names)[0]:
            return True
    except Exception:
        pass
    try:
        from bitserial import check
        return check(a, b, names)[0] == "equal"
    except Exception:
        return False

_FP_MASK = (1 << 64) - 1

def _fingerprint(tree, names):
    """values on a few fixed pseudo-random 64-bit inputs: a lookup key that PROPOSES equal or
    complementary subexpressions; every proposal is then proved by an exact checker"""
    import random
    rng = random.Random(987654321)
    node = _to_ast(tree)
    out = []
    for _ in range(4):
        env = {v: rng.getrandbits(64) for v in names}
        out.append(_eval_int(node, env) & _FP_MASK)
    return tuple(out)

def _generalise(node):
    """Shallow abstraction, no relations: every OUTERMOST arithmetic argument of a bitwise operator
    becomes a fresh variable.  Arguments that are the same expression share a variable; an argument
    whose fingerprint equals (or is the complement of) that of an earlier one shares its variable
    (complemented) once nested.equal / bitserial.check has proved that relation.  The result is a
    polynomial MBA over few variables whatever is nested inside the arguments; it is simplified
    exactly, and the rewrite is an identity in the fresh variables (checked by canonical forms),
    hence valid for the arguments substituted back.  This is what recognises
    (A&B)*(A|B) + (A&~B)*(~A&B) = A*B  for arbitrary nested A, B, where the deep abstraction runs
    out of atoms."""
    all_names = _names(node)
    atoms = {}                                     # printed argument -> AST that replaces it
    reps = []                                      # (variable name, tree, fingerprint)
    def atom(n):
        t = ast_to_tree(n)
        key = show(t)
        if key in atoms:
            return atoms[key]
        fp = _fingerprint(t, all_names)
        neg = tuple(~x & _FP_MASK for x in fp)
        new = None
        for nm, t0, fp0 in reps:
            if fp0 == fp and _step_equal(key, show(t0), all_names):
                new = ast.Name(id=nm, ctx=ast.Load())
            elif fp0 == neg and _step_equal(key, show(('~', t0)), all_names):
                new = ast.UnaryOp(op=ast.Invert(), operand=ast.Name(id=nm, ctx=ast.Load()))
            if new is not None:
                break
        if new is None:
            nm = _fresh("g", set(all_names) | {r[0] for r in reps})
            reps.append((nm, t, fp))
            new = ast.Name(id=nm, ctx=ast.Load())
        atoms[key] = new
        return new
    def go(n, under):
        if isinstance(n, ast.BinOp) and type(n.op) in (ast.BitAnd, ast.BitOr, ast.BitXor):
            return ast.BinOp(left=go(n.left, True), op=n.op, right=go(n.right, True))
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.Invert):
            return ast.UnaryOp(op=n.op, operand=go(n.operand, under))
        if isinstance(n, ast.Name):
            return n
        if under:
            return n if ast_to_tree(n) in (('c', 0), ('c', -1)) else atom(n)
        if isinstance(n, ast.BinOp):
            return ast.BinOp(left=go(n.left, False), op=n.op, right=go(n.right, False))
        if isinstance(n, ast.UnaryOp):
            return ast.UnaryOp(op=n.op, operand=go(n.operand, False))
        return n
    g = go(node, False)
    names = _names(g)
    if not reps or len(names) > MAX_VARS:
        return None
    M = MBA(names)
    P = M._poly(M._walk(g))
    t = poly_tree(P, names)
    if M.poly(show(t)) != P:                      # exact check of the generalised identity
        return None
    return substitute(t, {nm: tr for nm, tr, _ in reps})

class _Ctx:
    def __init__(self):
        self.memo = {}
        self.rejected = 0          # rewrites dropped because a checker did not confirm them
        self.grace = 5.0           # seconds the cheap generalisation step may use past the budget

def _simp(node, ctx):
    key = ast.dump(node)
    if key in ctx.memo:
        return ctx.memo[key]
    names = _names(node)
    res = None
    if len(names) <= MAX_VARS:
        try:
            M = MBA(names)
            res = poly_tree(M._poly(M._walk(node)), names)
        except (NotBitwise, TooHard):
            pass
    if res is None:
        # inside-out: children first, then this node on top of the simplified children
        if isinstance(node, ast.BinOp):
            l, r = _simp(node.left, ctx), _simp(node.right, ctx)
            node2 = ast.BinOp(left=parse(show(l)), op=node.op, right=parse(show(r)))
        elif isinstance(node, ast.UnaryOp):
            node2 = ast.UnaryOp(op=node.op, operand=parse(show(_simp(node.operand, ctx))))
        else:
            node2 = node
        res = ast_to_tree(node2)
        names = _names(node2)                       # simplifying the children may have removed some
        # cheap first: the identity in generalised variables.  If it shortens the node, the
        # relation-aware search below starts from the shorter form.
        gen, dl, t0 = None, _deadline[0], time.time()
        if dl is None or t0 < dl or ctx.grace > 0:
            if dl is not None and t0 > dl - 1.0:    # it is cheap: allowed a little past the budget
                _deadline[0] = t0 + min(1.0, max(ctx.grace, 0.05))
            try:
                gen = _generalise(node2)
            except (ValueError, TooHard, NotBitwise):
                gen = None
            finally:
                if dl is not None and t0 > dl - 1.0:
                    ctx.grace -= time.time() - t0
                _deadline[0] = dl
        if gen is not None and tsize(gen) < tsize(res) and _agree_numerically(show(res), show(gen), names):
            res = gen                               # proved: canonical forms of the generalisation
            node2 = _to_ast(gen)
            names = _names(node2)
        cands, info = [], {}
        if len(names) <= MAX_ATOMS - 1:
            try:
                cands = _nested_rewrites(node2, names, lambda sub: _simp(sub, ctx), info=info)
            except (TooHard, ValueError):
                cands = []
        pure = cands[0] if info.get('pure') and cands else None        # canonical form of a disguised polynomial
        if len(names) <= MAX_VARS:
            try:
                cands.append(_linear_guess(node2, names))
            except (ValueError, TooHard):
                pass
        cands.sort(key=tsize)
        # Substituting the definitions back for the atoms can expose cancellations between an atom
        # used as a number and the rest (u + (..|..) - c - e with u = c + e).  Normalise the best
        # few once more, with the atoms that occur arithmetically expanded.
        for cand in cands[:4]:
            try:
                cn = _to_ast(cand)
                pol = _nested_rewrites(cn, _names(cn), None, polish=True)
                cands += [c for c in pol if tsize(c) < tsize(cand)]
            except (TooHard, ValueError):
                pass
        src = show(res)
        for cand in sorted(cands, key=lambda c: (tsize(c), c is not pure)):
            # strictly shorter, except that the canonical polynomial form also replaces a
            # different expression of the same size (so that the output does not depend on the route)
            if not (tsize(cand) < tsize(res) or (cand is pure and tsize(cand) == tsize(res) and cand != res)) \
                    or (_deadline[0] and time.time() > _deadline[0]):
                break
            if _agree_numerically(src, show(cand), names) and _step_equal(src, show(cand), names):
                res = cand
                break
            ctx.rejected += 1
    ctx.memo[key] = res
    return res

def verify(a, b, names=None):
    """Which exact checker proves a == b at every width: 'minterm', 'nested', 'automaton' or None."""
    ta, tb = parse(a), parse(b)
    names = names or sorted(set(_names(ta)) | set(_names(tb)))
    if len(names) <= MAX_VARS:
        try:
            M = MBA(names)
            return 'minterm' if M._poly(M._walk(ta)) == M._poly(M._walk(tb)) else None
        except NotBitwise:
            pass
        except ValueError:
            return None
    try:
        from nested import equal as nested_equal
        if nested_equal(a, b, names)[0]:
            return 'nested'
    except Exception:
        pass
    try:
        from bitserial import check
        if check(a, b, names)[0] == "equal":
            return 'automaton'
    except Exception:
        pass
    return None

def rewrite(expr, budget=None):
    """The simplifier proper: returns (output string, size_in, size_out).  Every rewrite step it
    makes on a nested expression has been proved by nested.equal or bitserial.check; polynomial
    steps are equalities of canonical forms.  `budget` (seconds) stops the search early: what has
    been simplified so far is kept."""
    expr = expr.strip()
    node = parse(expr)
    ctx = _Ctx()
    _deadline[0] = time.time() + budget if budget else None
    try:
        tree = _simp(node, ctx)
    finally:
        _deadline[0] = None
    n_in, n_out = size(expr), tsize(tree)
    if n_out > n_in or tree == ast_to_tree(node):
        return expr, n_in, n_in                    # nothing found: the input is returned as it is
    return show(tree), n_in, n_out

def simplify(expr, budget=None):
    """Returns a dict: output (string), verified ('minterm' | 'nested' | 'automaton': the checker
    that proved output == input end to end; 'identity': output is the input), size_in, size_out.
    A candidate that the end-to-end check cannot prove is never returned as output; it is
    reported under the key 'unproved_candidate' and the output is the input."""
    expr = expr.strip()
    out, n_in, n_out = rewrite(expr, budget)
    if out == expr:
        how = 'identity'
    else:
        how = verify(expr, out)
        if how is None:
            # The candidate was not proved equal to the input end to end.  It is NOT returned:
            # "every step was proved" is not a proof unless the chain of substitutions is hygienic,
            # and it was not (Codex's review found a wrong output through this path).
            return dict(output=expr, verified='identity', size_in=n_in, size_out=n_in, unproved_candidate=out)
    return dict(output=out, verified=how, size_in=n_in, size_out=n_out)


if __name__ == "__main__":
    if "--no-oracle" in sys.argv:
        USE_ORACLE = False
        sys.argv.remove("--no-oracle")
    for e in sys.argv[1:]:
        r = simplify(e)
        print(f"{r['output']}    [{r['size_in']} -> {r['size_out']} nodes, verified: {r['verified']}]")
