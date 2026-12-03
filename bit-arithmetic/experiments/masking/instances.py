"""Functional-correctness identities of published Boolean<->arithmetic masking conversions,
as expressions over + - * & | ^ ~ and integer constants (shifts by a literal = multiplication).

Every algorithm is executed SYMBOLICALLY: inputs, input shares and every fresh random value are
free variables, each line of the pseudocode builds an expression node (hash-consed DAG), and the
instance is "output expression == specification expression".  Sources and line numbers are in
MASKING.md; the PDFs/C files read are in external/masking/ (data only, nothing executed).

    from instances import all_instances
    for I in all_instances(): I.name, I.lhs, I.rhs, I.vars, I.expect, I.note

expect: "all"      claimed to hold at every width
        "upto:W"   by construction holds exactly at widths <= W (loop count tied to the width)
        "false"    a variant that is expected to fail (printed parity, sanity mutants)

E nodes print to Python syntax (for lib/ and tools/rulecheck.py) and to SMT-LIB with sharing.
"""
import itertools


class E:
    _tab = {}
    __slots__ = ("op", "args", "id")

    def __new__(cls, op, *args):
        key = (op,) + tuple(a.id if isinstance(a, E) else ("lit", a) for a in args)
        n = E._tab.get(key)
        if n is None:
            n = object.__new__(cls)
            n.op, n.args, n.id = op, args, len(E._tab)
            E._tab[key] = n
        return n

    # operators
    def __xor__(a, b): return E("^", a, w(b))
    def __and__(a, b): return E("&", a, w(b))
    def __or__(a, b): return E("|", a, w(b))
    def __add__(a, b): return E("+", a, w(b))
    def __sub__(a, b): return E("-", a, w(b))
    def __mul__(a, b): return E("*", a, w(b))
    def __invert__(a): return E("~", a)
    def __neg__(a): return E("neg", a)
    __rxor__ = __xor__; __rand__ = __and__; __ror__ = __or__; __radd__ = __add__
    def __rmul__(a, b): return E("*", w(b), a)
    def __rsub__(a, b): return E("-", w(b), a)


def V(name): return E("var", name)
def C(c): return E("const", c)
def w(x): return x if isinstance(x, E) else C(x)


def X(*xs):
    """xor of a list (left fold); empty -> 0"""
    xs = [w(x) for x in xs]
    if not xs: return C(0)
    r = xs[0]
    for t in xs[1:]: r = r ^ t
    return r

def S(*xs):
    xs = [w(x) for x in xs]
    if not xs: return C(0)
    r = xs[0]
    for t in xs[1:]: r = r + t
    return r

def Psi(x, a): return (x ^ a) - a          # Goubin / Coron / BCZ:  (x xor a) - a
def Phi(x, a): return (x ^ a) + a          # Hutter-Tunstall:      (x xor a) + a
def Phib(x, a): return (x ^ a) - a         # Hutter-Tunstall Phi-bar (= Psi)
def shl(x, j): return x * (1 << j)


# ----------------------------------------------------------------- printing / evaluation
def to_py(e, memo=None):
    if memo is None: memo = {}
    if e.id in memo: return memo[e.id]
    op, a = e.op, e.args
    if op == "var": s = a[0]
    elif op == "const": s = str(a[0]) if a[0] >= 0 else f"({a[0]})"
    elif op == "~": s = f"(~{to_py(a[0], memo)})"
    elif op == "neg": s = f"(-{to_py(a[0], memo)})"
    else: s = f"({to_py(a[0], memo)} {op} {to_py(a[1], memo)})"
    memo[e.id] = s
    return s


def evaluate(e, env, n, memo=None):
    """reference semantics on n-bit words, written here (independent of lib/)"""
    m = (1 << n) - 1
    if memo is None: memo = {}
    stack = [e]
    while stack:
        t = stack[-1]
        if t.id in memo: stack.pop(); continue
        kids = [k for k in t.args if isinstance(k, E) and k.id not in memo]
        if kids: stack.extend(kids); continue
        stack.pop()
        op, a = t.op, t.args
        if op == "var": v = env[a[0]] & m
        elif op == "const": v = a[0] & m
        elif op == "~": v = memo[a[0].id] ^ m
        elif op == "neg": v = (-memo[a[0].id]) & m
        else:
            x, y = memo[a[0].id], memo[a[1].id]
            v = {"^": x ^ y, "&": x & y, "|": x | y, "+": (x + y) & m, "-": (x - y) & m,
                 "*": (x * y) & m}[op]
        memo[t.id] = v
    return memo[e.id]


def variables(*es):
    seen, out, stack = set(), set(), list(es)
    while stack:
        t = stack.pop()
        if t.id in seen: continue
        seen.add(t.id)
        if t.op == "var": out.add(t.args[0])
        stack.extend(k for k in t.args if isinstance(k, E))
    return sorted(out, key=lambda s: (len(s), s))


def dag_size(*es):
    seen, stack = set(), list(es)
    while stack:
        t = stack.pop()
        if t.id in seen: continue
        seen.add(t.id); stack.extend(k for k in t.args if isinstance(k, E))
    return len(seen)


def to_smt2(lhs, rhs, width, name="", comment="", status="unknown"):
    """QF_BV benchmark 'lhs != rhs' (unsat iff the identity holds at this width), DAG kept with
    one define-fun per shared internal node."""
    vs = variables(lhs, rhs)
    uses = {}
    order, seen = [], set()
    def visit(t):
        stack = [(t, False)]
        while stack:
            u, done = stack.pop()
            if done:
                order.append(u); continue
            if u.id in seen: continue
            seen.add(u.id)
            stack.append((u, True))
            for k in u.args:
                if isinstance(k, E):
                    uses[k.id] = uses.get(k.id, 0) + 1
                    stack.append((k, False))
    visit(lhs); visit(rhs)
    names = {}
    bv = lambda c: f"(_ bv{c % (1 << width)} {width})"
    def ref(u):
        if u.id in names: return names[u.id]
        op, a = u.op, u.args
        if op == "var": return a[0]
        if op == "const": return bv(a[0])
        f = {"^": "bvxor", "&": "bvand", "|": "bvor", "+": "bvadd", "-": "bvsub", "*": "bvmul",
             "~": "bvnot", "neg": "bvneg"}[op]
        return f"({f} " + " ".join(ref(k) for k in a) + ")"
    lines = [f"; {name}" if name else "", f"; {comment}" if comment else "",
             "(set-info :smt-lib-version 2.6)", "(set-logic QF_BV)",
             f"(set-info :status {status})"]
    lines = [l for l in lines if l]
    for v in vs:
        lines.append(f"(declare-fun {v} () (_ BitVec {width}))")
    k = 0
    for u in order:
        if u.op in ("var", "const"): continue
        if uses.get(u.id, 0) >= 2:
            s = ref(u)
            nm = f"t{k}"; k += 1
            lines.append(f"(define-fun {nm} () (_ BitVec {width}) {s})")
            names[u.id] = nm
    lines.append(f"(assert (not (= {ref(lhs)} {ref(rhs)})))")
    lines += ["(check-sat)", "(exit)"]
    return "\n".join(lines) + "\n"


class Instance:
    def __init__(self, name, family, lhs, rhs, expect, note, source):
        self.name, self.family, self.lhs_e, self.rhs_e = name, family, lhs, rhs
        self.expect, self.note, self.source = expect, note, source
        self.vars = variables(lhs, rhs)

    @property
    def lhs(self): return to_py(self.lhs_e)
    @property
    def rhs(self): return to_py(self.rhs_e)
    def size(self): return dag_size(self.lhs_e, self.rhs_e)


# ----------------------------------------------------------------- random-variable supply
class Fresh:
    def __init__(self, prefix="r"):
        self.prefix, self.k = prefix, 0
    def __call__(self):
        self.k += 1
        return V(f"{self.prefix}{self.k}")


# ================================================================= core identities
def parity_affine(k, kind="psi", flip=False):
    """Psi(x, a1^...^ak) == Psi(x,a1)^...^Psi(x,ak) ^ [k even]*x   (Phi: same, Phi(x,0) = x too)"""
    x = V("x"); a = [V(f"a{i}") for i in range(1, k + 1)]
    f = Psi if kind == "psi" else Phi
    extra = (k % 2 == 0) != flip
    return f(x, X(*a)), X(*([f(x, ai) for ai in a] + ([x] if extra else [])))


def coron_step(n, printed):
    """Coron CHES'17 Sect. 4.3 step 2 (= Alg. 3 line 6) and BCZ TCHES'18 eq. (2) (= Alg. 2 line 5):
       a1^...^a_{n+1} == (a2^...^a_{n+1}) + [ c*a1 ^ Psi(a1,a2) ^ ... ^ Psi(a1,a_{n+1}) ]
       printed: c = (n AND 1);   reference C code (Psi0): c = (~n AND 1)."""
    a = [V(f"a{i}") for i in range(1, n + 2)]
    c = (n & 1) if printed else (~n & 1)
    b1 = Psi(a[0], a[1]) if not c else (a[0] ^ Psi(a[0], a[1]))
    bs = [b1] + [Psi(a[0], a[i]) for i in range(2, n + 1)]
    return X(*a), X(*a[1:]) + X(*bs)


def coron_simple_step(n):
    """Coron CHES'17 Sect. 4.1 (the insecure warm-up, n-1 Psi terms): (n AND 1) is right there"""
    x = [V(f"x{i}") for i in range(1, n + 1)]
    c = n & 1
    z1 = Psi(x[0], x[1]) if not c else (x[0] ^ Psi(x[0], x[1]))
    zs = [z1] + [Psi(x[0], x[i]) for i in range(2, n)]
    return X(*x), X(*x[1:]) + X(*zs)


def coron_attack_eq8(n):
    """Coron CHES'17 eq. (1)/(8) (his rewriting of HT16 eq. (24)):
       ((~n&1) b) ^ Psi(b,d1)^..^Psi(b,d_{n-1}) ^ Psi(b, alpha ^ r_n ^ (d1^r1) ^..^ (d_{n-1}^r_{n-1}))
         == Psi(b, alpha ^ r1 ^ ... ^ r_n)"""
    b, al = V("b"), V("alpha")
    d = [V(f"d{i}") for i in range(1, n)]; r = [V(f"r{i}") for i in range(1, n + 1)]
    terms = ([b] if (~n & 1) else []) + [Psi(b, di) for di in d] + \
            [Psi(b, X(al, r[-1], *[d[i] ^ r[i] for i in range(n - 1)]))]
    return X(*terms), Psi(b, X(al, *r))


def goubin_b2a_corollary():
    xp, g, r = V("xp"), V("g"), V("r")
    return ((xp ^ g) - g) ^ xp ^ ((xp ^ (r ^ g)) - (r ^ g)), (xp ^ r) - r


def ht_eq5():
    """HT16 eq. (5)/(9): x + r = x' ^ Phi(x',g) ^ Phi(x', g^r),  x' = x ^ r"""
    x, r, g = V("x"), V("r"), V("g")
    xp = x ^ r
    return x + r, xp ^ Phi(xp, g) ^ Phi(xp, g ^ r)


def ht_eq8():
    """HT16 eq. (8): x - r = x' ^ Phib(x',g) ^ Phib(x', g^r)"""
    x, r, g = V("x"), V("r"), V("g")
    xp = x ^ r
    return x - r, xp ^ Phib(xp, g) ^ Phib(xp, g ^ r)


def ht_eq14():
    x, r1, r2, g1, g2, al = (V(s) for s in ("x", "r1", "r2", "g1", "g2", "alpha"))
    xp = x ^ r1 ^ r2; y = xp ^ al
    return x + (r1 ^ r2 ^ al), Phi(y, g1) ^ Phi(y, g2) ^ Phi(y, X(g1, g2, r1, r2, al))


def ht_eq19():
    s2, r1, r2, al = V("s2"), V("r1"), V("r2"), V("alpha")
    sp = X(s2, r1, r2, al)
    return s2 - X(r1, r2, al), Phib(sp, r1) ^ Phib(sp, r2) ^ Phib(sp, al)


def ht_eq22(n):
    """x + (r1^..^rn) = ((n AND 1) x') ^ Phi(x',g1)^..^Phi(x',gn) ^ Phi(x', g1^..^gn^r1^..^rn)"""
    x = V("x"); r = [V(f"r{i}") for i in range(1, n + 1)]; g = [V(f"g{i}") for i in range(1, n + 1)]
    xp = X(x, *r)
    terms = ([xp] if n & 1 else []) + [Phi(xp, gi) for gi in g] + [Phi(xp, X(*g, *r))]
    return x + X(*r), X(*terms)


def ht_eq23(n):
    x, al = V("x"), V("alpha")
    r = [V(f"r{i}") for i in range(1, n + 1)]; g = [V(f"g{i}") for i in range(1, n + 1)]
    y = X(x, *r) ^ al
    terms = ([y] if n & 1 else []) + [Phi(y, gi) for gi in g] + [Phi(y, X(al, *g, *r))]
    return x + X(al, *r), X(*terms)


def ht_eq26(n):
    """(x + (alpha ^ R)) + M = (((n-1) AND 1) z) ^ Phi(z,d1)^..^Phi(z,d_{n-1}) ^ Phi(z, d1^..^d_{n-1}^M),
       z = (x + (alpha^R)) ^ M,  M = mu1^..^mu_{n-1}"""
    x, al = V("x"), V("alpha")
    r = [V(f"r{i}") for i in range(1, n + 1)]
    mu = [V(f"mu{i}") for i in range(1, n)]; d = [V(f"d{i}") for i in range(1, n)]
    M = X(*mu); base = x + X(al, *r); z = base ^ M
    terms = ([z] if (n - 1) & 1 else []) + [Phi(z, di) for di in d] + [Phi(z, X(*d) ^ M)]
    return base + M, X(*terms)


# ================================================================= full algorithms
def goubin_b2a_alg1():
    """Goubin CHES'01 Algorithm 1 BooleanToArithmetic: (x', r) -> A with x = A + r"""
    xp, r, G = V("xp"), V("r"), V("g")
    T = xp ^ G; T = T - G; T = T ^ xp; G = G ^ r
    A = xp ^ G; A = A - G; A = A ^ T
    return A, (xp ^ r) - r


def goubin_a2b_alg2(loops):
    """Goubin CHES'01 Algorithm 2 ArithmeticToBoolean with `loops` iterations (paper: K-1):
       (A, r) -> x' with x' = (A + r) ^ r"""
    A, r, G = V("A"), V("r"), V("g")
    T = shl(G, 1); xp = G ^ r; O = G & xp; xp = T ^ A; G = G ^ xp; G = G & r; O = O ^ G
    G = T & A; O = O ^ G
    for _ in range(loops):
        G = T & r; G = G ^ O; T = T & A; G = G ^ T; T = shl(G, 1)
    xp = xp ^ T
    return xp, (A + r) ^ r


def goubin_thm2(loops):
    """Goubin Theorem 2 / CGV14 Sect. 3.2: x + y = x ^ y ^ u_m, u_{i+1} = 2[u_i & (x^y) ^ (x&y)]"""
    x, y = V("x"), V("y")
    u = C(0)
    for _ in range(loops):
        u = shl((u & (x ^ y)) ^ (x & y), 1)
    return x ^ y ^ u, x + y


def ht_alg1():
    """HT16 Algorithm 1 (Goubin with Phi): x' = x ^ r -> z = x + r"""
    xp, r, g = V("xp"), V("r"), V("g")
    t = xp ^ g; t = t + g; t = t ^ xp; g = g ^ r; z = xp ^ g; z = z + g; z = z ^ t
    return z, (xp ^ r) + r


def ht_alg2():
    """HT16 Algorithm 2 (second order, 31 instructions), transcribed line by line"""
    xp, r1, r2, g1, g2, al, s1, s2 = (V(s) for s in ("xp", "r1", "r2", "g1", "g2", "alpha", "s1", "s2"))
    z = g1 ^ r1; z = z ^ g2; z = z ^ r2; u = xp ^ z; z = z ^ al; u = u + z            # 1-6
    v = xp ^ g1; v = v ^ al; v = v + g1                                                # 7-9
    w = xp ^ g2; w = w ^ al; w = w + g2                                                # 10-12
    z = r2 ^ s1; u = u ^ r2; u = u ^ v; u = u ^ w; v = u ^ s1; v = v + r2              # 13-18
    w = u ^ z; v = v ^ w; w = u + z; z = v ^ w                                         # 19-22
    w = al ^ r2; u = s2 ^ r1; u = u - w; w = w ^ s2; v = w ^ r1; w = w - r1           # 23-28
    u = u ^ v; u = u ^ w; z = z + u                                                    # 29-31
    return z, S(X(xp, r1, r2), s1, s2)


def ht_alg3():
    """HT16 Algorithm 3 (third order, 74 instructions), transcribed line by line"""
    names = ("xp r1 r2 r3 g1 g2 g3 b1 b2 d1 d2 k1 k2 alpha mu1 mu2 s1 s2 s3").split()
    xp, r1, r2, r3, g1, g2, g3, b1, b2, d1, d2, k1, k2, al, mu1, mu2, s1, s2, s3 = (V(s) for s in names)
    z = k1 ^ r1; z = z ^ k2; z = z ^ r2; z = z ^ r3; z = z ^ al                        # 1-5
    w = z ^ b1; u = w + b1; u = u ^ mu1; v = z ^ b2; v = v + b2; u = u ^ v              # 6-11
    v = w ^ k1; v = v ^ b2; v = v ^ k2; w = v ^ z; v = v + w; v = v ^ mu2               # 12-17
    w = u ^ v; z = r3 ^ mu1; z = z ^ mu2; u = w ^ r3; u = u + r3; v = w ^ z; v = v + z  # 18-24
    u = u ^ w; w = u ^ v                                                                # 25-26
    u = xp ^ g1; u = u ^ al; u = u + g1; u = u ^ g1; u = u ^ mu1                        # 27-31
    v = xp ^ g2; v = v ^ al; v = v + g2; u = u ^ v                                      # 32-35
    v = xp ^ g3; v = v ^ al; v = v + g3; u = u ^ al; u = u ^ v                          # 36-40
    z = g1 ^ r1; z = z ^ g2; z = z ^ r2; z = z ^ g3; z = z ^ r3                         # 41-45
    v = z ^ al; z = xp ^ z; z = z + v; z = z ^ u; z = z ^ mu2                           # 46-50
    z = z ^ g1; z = z ^ xp; u = z ^ d1; u = u + d1; v = z ^ d2; v = v + d2; u = u ^ v   # 51-57
    v = d1 ^ mu2; v = v ^ d2; v = v ^ mu1; z = z ^ v; z = z + v; z = z ^ u              # 58-63
    v = k1 ^ s1; u = v + k2; u = u ^ v; u = u ^ k2; v = k2 ^ s1; v = v + k1; u = u ^ v  # 64-70
    u = u + s2; u = u + s3; z = z + u; z = z - w                                        # 71-74
    return z, S(X(xp, r1, r2, r3), s1, s2, s3)


def refresh_last(xs, fresh):
    """Coron CHES'17 Alg. 2 / reference C refresh(): randoms accumulated on the LAST share"""
    xs = list(xs)
    for i in range(len(xs) - 1):
        t = fresh(); xs[i] = xs[i] ^ t; xs[-1] = xs[-1] ^ t
    return xs

def refresh_first(xs, fresh):
    """BCZ TCHES'18 Alg. 3: randoms accumulated on the FIRST share"""
    xs = list(xs)
    for i in range(1, len(xs)):
        t = fresh(); xs[i] = xs[i] ^ t; xs[0] = xs[0] ^ t
    return xs


def goubin_sni(x1, x2, fresh):
    s = fresh(); a1 = x1 ^ s; a2 = x2 ^ s; r = fresh()
    u = a1 ^ Psi(a1, r ^ a2); A1 = u ^ Psi(a1, r)
    return [A1, a2]


def coron17(xs, fresh, printed):
    """Coron CHES'17 Algorithm 3 C_n (n = len(xs) >= 2)"""
    n = len(xs)
    if n == 2:
        return goubin_sni(xs[0], xs[1], fresh)
    a = refresh_last(list(xs) + [C(0)], fresh)
    c = (n & 1) if printed else (~n & 1)
    b = [(a[0] ^ Psi(a[0], a[1])) if c else Psi(a[0], a[1])] + [Psi(a[0], a[i + 1]) for i in range(1, n)]
    cc = refresh_last(a[1:], fresh); d = refresh_last(b, fresh)
    e = cc[:n - 2] + [cc[n - 2] ^ cc[n - 1]]; f = d[:n - 2] + [d[n - 2] ^ d[n - 1]]
    A = coron17(e, fresh, printed); B = coron17(f, fresh, printed)
    return [A[i] + B[i] for i in range(n - 2)] + [A[n - 2], B[n - 2]]


def bcz18_rec(xs, fresh, printed):
    """BCZ TCHES'18 Algorithm 2 C_n: n+1 shares in, n arithmetic shares out"""
    n = len(xs) - 1
    if n == 1:
        return [xs[0] ^ xs[1]]
    y = refresh_first(xs, fresh)
    c = (n & 1) if printed else (~n & 1)
    z = [(y[0] ^ Psi(y[0], y[1])) if c else Psi(y[0], y[1])] + [Psi(y[0], y[i + 1]) for i in range(1, n)]
    A = bcz18_rec(y[1:], fresh, printed); B = bcz18_rec(z, fresh, printed)
    return [A[i] + B[i] for i in range(n - 2)] + [A[n - 2], B[n - 2]]


def b2a_full(alg, n, printed=False):
    fresh = Fresh("r")
    xs = [V(f"x{i}") for i in range(1, n + 1)]
    D = coron17(xs, fresh, printed) if alg == "coron17" else bcz18_rec(xs + [C(0)], fresh, printed)
    return S(*D), X(*xs)


# ---- CGV14 (any order, ISW) and CGTV15 (Kogge-Stone, first order)
def isw_and(xs, ys, fresh):
    """CGV14 Algorithm 1 SecAnd (ISW), word-level"""
    n = len(xs)
    r = {}
    for i in range(n):
        for j in range(i + 1, n):
            r[(i, j)] = fresh()
            r[(j, i)] = (r[(i, j)] ^ (xs[i] & ys[j])) ^ (xs[j] & ys[i])
    z = []
    for i in range(n):
        zi = xs[i] & ys[i]
        for j in range(n):
            if i != j: zi = zi ^ r[(i, j)]
        z.append(zi)
    return z


def cgv_secadd_goubin(xs, ys, loops, fresh):
    """CGV14 Algorithm 3 SecAddGoubin with `loops` iterations (paper: k-1)"""
    wv = isw_and(xs, ys, fresh)
    u = [C(0)] * len(xs)
    a = [xi ^ yi for xi, yi in zip(xs, ys)]
    for _ in range(loops):
        ua = isw_and(u, a, fresh)
        u = [shl(uai ^ wi, 1) for uai, wi in zip(ua, wv)]
    return [xi ^ yi ^ ui for xi, yi, ui in zip(xs, ys, u)]


def cgv_secand_instance(n):
    fresh = Fresh("r")
    xs = [V(f"x{i}") for i in range(1, n + 1)]; ys = [V(f"y{i}") for i in range(1, n + 1)]
    return X(*isw_and(xs, ys, fresh)), X(*xs) & X(*ys)


def cgv_secadd_instance(n, loops):
    fresh = Fresh("r")
    xs = [V(f"x{i}") for i in range(1, n + 1)]; ys = [V(f"y{i}") for i in range(1, n + 1)]
    return X(*cgv_secadd_goubin(xs, ys, loops, fresh)), X(*xs) + X(*ys)


def expand(xs, fresh):
    out = []
    for xi in xs:
        r = fresh(); out += [xi ^ r, r]
    return out


def cgv_a2b(As, loops, fresh):
    """CGV14 Algorithm 4 ConvertA->B (n a power of two) with SecAddGoubin(`loops`)"""
    n = len(As)
    if n == 1: return [As[0]]
    x = expand(cgv_a2b(As[:n // 2], loops, fresh), fresh)
    y = expand(cgv_a2b(As[n // 2:], loops, fresh), fresh)
    return cgv_secadd_goubin(x, y, loops, fresh)


def cgv_a2b_instance(n, loops):
    fresh = Fresh("r")
    As = [V(f"A{i}") for i in range(1, n + 1)]
    return X(*cgv_a2b(As, loops, fresh)), S(*As)


def cgv_b2a_instance(n, loops):
    """CGV14 Algorithm 6: outputs (A_1..A_{n-1}) random and A_n = FullXor(SecAdd(x, ConvertA->B(-A_1,..,-A_{n-1},0)));
       FullXor's refreshes do not change the xor, so A_n is taken as the plain xor of the z_i."""
    fresh = Fresh("r")
    xs = [V(f"x{i}") for i in range(1, n + 1)]
    A = [V(f"A{i}") for i in range(1, n)]
    y = cgv_a2b([-a for a in A] + [C(0)], loops, fresh)
    z = cgv_secadd_goubin(xs, y, loops, fresh)
    return S(*A, X(*z)), X(*xs)


def ks_adder(x, y, rounds):
    """CGTV15 Algorithm 1 Kogge-Stone adder with n = rounds (paper: max(ceil(log2(k-1)), 1))"""
    P = x ^ y; G = x & y
    for i in range(1, rounds):
        G = (P & shl(G, 1 << (i - 1))) ^ G
        P = P & shl(P, 1 << (i - 1))
    G = (P & shl(G, 1 << (rounds - 1))) ^ G
    return x ^ y ^ shl(G, 1)


def ks_instance(rounds):
    x, y = V("x"), V("y")
    return ks_adder(x, y, rounds), x + y


def cgtv_alg5(rounds):
    """CGTV15 Algorithm 5 (first-order Kogge-Stone A2B) with SecAnd/SecXor/SecShift (Alg. 2-4)"""
    A, r, s, t, u = (V(q) for q in ("A", "r", "s", "t", "u"))
    def secand(xp, yp, s_, t_, u_):
        z = u_ ^ (xp & yp); z = z ^ (xp & t_); z = z ^ (s_ & yp); return z ^ (s_ & t_)
    def secxor(xp, yp, u_): return (xp ^ yp) ^ u_
    def secshift(xp, s_, t_, j): return (t_ ^ shl(xp, j)) ^ shl(s_, j)
    P = A ^ s; P = P ^ r
    G = s ^ ((A ^ t) & r); G = G ^ (t & r)
    for i in range(1, rounds):
        H = secshift(G, s, t, 1 << (i - 1)); U = secand(P, H, s, t, u); G = secxor(G, U, u)
        H = secshift(P, s, t, 1 << (i - 1)); P = secand(P, H, s, t, u); P = P ^ s; P = P ^ u
    H = secshift(G, s, t, 1 << (rounds - 1)); U = secand(P, H, s, t, u); G = secxor(G, U, u)
    xp = A ^ shl(G, 1); xp = xp ^ shl(s, 1)
    return xp, (A + r) ^ r


# ================================================================= the catalogue
def all_instances(max_order=6, max_affine=13):
    I = []
    add = lambda name, fam, pair, expect, note, src: I.append(Instance(name, fam, pair[0], pair[1], expect, note, src))
    add("goubin01-b2a-cor1.2", "core", goubin_b2a_corollary(), "all", "Goubin Cor. 1.2", "Goubin CHES'01 Sect. 3.2")
    add("ht16-eq5", "core", ht_eq5(), "all", "Goubin with Phi=(x^a)+a", "HT16 eq. (5)/(9)")
    add("ht16-eq8", "core", ht_eq8(), "all", "Goubin with Phi-bar", "HT16 eq. (8)")
    add("ht16-eq14", "core", ht_eq14(), "all", "", "HT16 eq. (14)")
    add("ht16-eq19", "core", ht_eq19(), "all", "", "HT16 eq. (19)")
    for k in range(2, max_affine + 1):
        add(f"psi-affine-{k}", "affine", parity_affine(k, "psi"), "all",
            f"Psi(x, a1^..^a{k}) split into {k} terms", "Goubin Thm 1 / CGV14 Thm 1, k-term form")
    for k in range(2, 10):
        add(f"phi-affine-{k}", "affine", parity_affine(k, "phi"), "all", "", "HT16 Sect. 3.1 (Phi affine)")
    for k in (2, 3):
        add(f"psi-affine-{k}-flipped", "affine", parity_affine(k, "psi", flip=True), "false",
            "sanity mutant: parity term flipped", "-")
    for n in range(2, max_order + 2):
        add(f"coron17-step-printed-n{n}", "step", coron_step(n, True), "false",
            "(n AND 1)*a1 as printed", "Coron CHES'17 Sect. 4.3 step 2, Alg. 3 l. 6; BCZ'18 eq. (2), Alg. 2 l. 5")
        add(f"coron17-step-code-n{n}", "step", coron_step(n, False), "all",
            "(~n AND 1)*a1 as in the C code Psi0()", "pastebin CSn67PxQ / WKnNyEU8, Psi0")
        add(f"coron17-simple-n{n}", "step", coron_simple_step(n), "all",
            "n-1 Psi terms, (n AND 1)", "Coron CHES'17 Sect. 4.1")
        add(f"coron17-eq8-n{n}", "step", coron_attack_eq8(n), "all", "(~n AND 1)", "Coron CHES'17 eq. (1)/(8)")
        add(f"ht16-eq22-n{n}", "step", ht_eq22(n), "all", "(n AND 1)", "HT16 eq. (22)")
        add(f"ht16-eq23-n{n}", "step", ht_eq23(n), "all", "(n AND 1)", "HT16 eq. (23)")
        add(f"ht16-eq26-n{n}", "step", ht_eq26(n), "all", "((n-1) AND 1)", "HT16 eq. (26)")
    add("goubin01-alg1", "full", goubin_b2a_alg1(), "all", "BooleanToArithmetic", "Goubin CHES'01 Alg. 1")
    add("ht16-alg1", "full", ht_alg1(), "all", "", "HT16 Alg. 1")
    add("ht16-alg2", "full", ht_alg2(), "all", "31 instructions", "HT16 Alg. 2")
    add("ht16-alg3", "full", ht_alg3(), "all", "74 instructions", "HT16 Alg. 3")
    for n in range(2, max_order + 1):
        add(f"coron17-C{n}", "full", b2a_full("coron17", n), "all", "reference-code parity", "Coron CHES'17 Alg. 3 + Alg. 1, 2")
        add(f"bcz18-C{n}", "full", b2a_full("bcz18", n), "all", "reference-code parity", "BCZ TCHES'18 Alg. 1-3")
    for n in range(3, max_order + 1):
        add(f"coron17-C{n}-printed", "full", b2a_full("coron17", n, True), "false", "parity as printed", "Coron CHES'17 Alg. 3")
    for n in range(2, max_order + 1):
        add(f"bcz18-C{n}-printed", "full", b2a_full("bcz18", n, True), "false", "parity as printed", "BCZ TCHES'18 Alg. 2")
    for m in (1, 2, 3, 4, 7):
        add(f"goubin01-thm2-m{m}", "width", goubin_thm2(m), f"upto:{m + 1}", f"{m} iterations", "Goubin CHES'01 Thm 2")
        add(f"goubin01-alg2-m{m}", "width", goubin_a2b_alg2(m), f"upto:{m + 1}", f"{m} loop iterations", "Goubin CHES'01 Alg. 2")
    for n in range(2, 7):
        add(f"cgv14-secand-n{n}", "isw", cgv_secand_instance(n), "all", "", "CGV14 Alg. 1")
    for n, m in ((1, 3), (2, 1), (2, 3), (3, 2)):
        add(f"cgv14-secaddgoubin-n{n}-m{m}", "width", cgv_secadd_instance(n, m), f"upto:{m + 1}", "", "CGV14 Alg. 3")
    for n, m in ((2, 2), (4, 1)):
        add(f"cgv14-a2b-n{n}-m{m}", "width", cgv_a2b_instance(n, m), f"upto:{m + 1}", "", "CGV14 Alg. 4, 5")
    add("cgv14-b2a-n2-m2", "width", cgv_b2a_instance(2, 2), "upto:3", "", "CGV14 Alg. 6")
    for L in (1, 2, 3):
        add(f"cgtv15-ks-L{L}", "width", ks_instance(L), f"upto:{(1 << L) + 1}", f"{L} rounds", "CGTV15 Alg. 1, Thm 3")
        add(f"cgtv15-alg5-L{L}", "width", cgtv_alg5(L), f"upto:{(1 << L) + 1}", f"{L} rounds", "CGTV15 Alg. 5")
    return I


def paper_parameter_instances(width):
    """the width-bounded algorithms with the loop count the papers prescribe for `width`"""
    import math
    m = width - 1
    L = max(math.ceil(math.log2(width - 1)), 1)
    out = []
    for name, pair in ((f"goubin01-alg2-k{width}", goubin_a2b_alg2(m)), (f"goubin01-thm2-k{width}", goubin_thm2(m)),
                       (f"cgtv15-ks-k{width}", ks_instance(L)), (f"cgtv15-alg5-k{width}", cgtv_alg5(L))):
        out.append(Instance(name, "paper-width", pair[0], pair[1], f"at:{width}", "", ""))
    return out


if __name__ == "__main__":
    for I in all_instances():
        print(f"{I.name:34} {I.family:7} vars={len(I.vars):3} dag={I.size():5} expect={I.expect}")
