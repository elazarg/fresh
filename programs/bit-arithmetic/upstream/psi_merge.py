"""Prototype SMT-LIB preprocessing pass: Goubin's affine rule for Psi(x, a) = (x ^ a) - a.

    python -I psi_merge.py IN.smt2 OUT.smt2 [--mode merge|normal]

mode merge  (default; the candidate solver rewrite).  Bottom-up over the term DAG:
    * n-ary bvxor is flattened, equal arguments cancel in pairs, numerals are folded, arguments are
      sorted (so equal xor-sets give the same term);
    * an argument of a bvxor of the form (bvsub L R) with L, R "xor-like" is read as Psi(x, a) with
      x = L ^ R and a = R; (bvadd L R) is read as (bvnot Psi(~L ^ R, R)), since (x ^ a) + a = ~Psi(~x, a);
    * all Psi arguments of one bvxor with the same x (as a canonical xor-set) are replaced by one:
          Psi(x, a_1) ^ ... ^ Psi(x, a_m) = Psi(x, a_1 ^ ... ^ a_m) ^ [m even] x ,   Psi(x, 0) = x.
    Every step is an identity of bit-vectors of every width, so the output is equisatisfiable (in
    fact equivalent) to the input.  Nothing else is changed; the solver's own rewriter does the rest.
mode normal  replaces both sides of every top-level (not (= s t)) by the canonical form of
    lib/xorlin.py (XOR-sets, AND-monomials, Psi merge, polynomial normal form); if they coincide the
    assertion becomes false (the benchmark is unsat).  This is what our all-width checker does.

Input: the QF_BV subset produced by experiments/masking/run_solvers.py (declare-fun, define-fun
without arguments, assert, check-sat; operators bvxor bvand bvor bvnot bvneg bvadd bvsub bvmul,
numerals (_ bvN w)).  This is a prototype, not a general SMT-LIB front end.
"""
import os, re, sys
sys.setrecursionlimit(1000000)


def tokens(s):
    s = re.sub(r";[^\n]*", "", s)
    return re.findall(r"\(|\)|[^\s()]+", s)


def parse(toks):
    out, stack = [], [[]]
    for t in toks:
        if t == "(":
            stack.append([])
        elif t == ")":
            x = stack.pop(); stack[-1].append(x)
        else:
            stack[-1].append(t)
    return stack[0]


class Node:
    """hash-consed term; identity hash/eq (equal structure <=> same object); t[0] = operator,
    t[1:] = arguments, so the code below reads like tuple code"""
    __slots__ = ("op", "args", "id")
    def __getitem__(self, i):
        return ((self.op,) + self.args)[i]
    def __len__(self):
        return 1 + len(self.args)


class Terms:
    def __init__(self, width):
        self.w = width
        self.mask = (1 << width) - 1
        self.tab = {}

    def mk(self, op, *args):
        key = (op,) + tuple(a.id if isinstance(a, Node) else ("lit", a) for a in args)
        n = self.tab.get(key)
        if n is None:
            n = Node(); n.op, n.args, n.id = op, args, len(self.tab)
            self.tab[key] = n
        return n

    def num(self, v):
        return self.mk("num", v & self.mask)


def to_terms(T, sx, env):
    if isinstance(sx, str):
        return env[sx] if sx in env else T.mk("var", sx)
    if sx[0] == "_" and sx[1].startswith("bv"):
        return T.num(int(sx[1][2:]))
    op = sx[0]
    args = tuple(to_terms(T, a, env) for a in sx[1:])
    if op in ("bvxor", "bvadd", "bvand", "bvor", "bvmul") and len(args) > 2:   # left-assoc n-ary
        r = args[0]
        for a in args[1:]: r = T.mk(op, r, a)
        return r
    return T.mk(op, *args)


# ------------------------------------------------------------------ the merge rewrite
class Merge:
    def __init__(self, T):
        self.T = T
        self.memo = {}
        self.merges = 0

    def xorset(self, t):
        """canonical xor-set of a rewritten term: (frozenset of non-xor, non-numeral terms, numeral)"""
        if t[0] == "bvxor":
            S, c = set(), 0
            for a in t[1:]:
                if a[0] == "num": c ^= a[1]
                else: S ^= {a}
            return frozenset(S), c
        if t[0] == "num": return frozenset(), t[1]
        if t[0] == "bvnot":
            S, c = self.xorset(t[1]); return S, c ^ self.T.mask
        return frozenset([t]), 0

    def build(self, S, c):
        args = sorted(S, key=lambda n: n.id) + ([self.T.num(c)] if c else [])
        if not args: return self.T.num(0)
        if len(args) == 1: return args[0]
        return self.T.mk("bvxor", *args)

    def psi(self, X, A):
        """the term (bvsub (bvxor x a) a) for xor-sets X, A"""
        (SX, cx), (SA, ca) = X, A
        if not SA and not ca: return self.build(SX, cx)                  # Psi(x, 0) = x
        return self.T.mk("bvsub", self.build(SX ^ SA, cx ^ ca), self.build(SA, ca))

    def as_psi(self, t):
        """(x, a, comp) if t is (bvsub L R) or (bvadd L R) with L a bvxor, else None"""
        if t[0] not in ("bvsub", "bvadd") or len(t) != 3: return None
        L, R = t[1], t[2]
        if t[0] == "bvadd" and L[0] != "bvxor" and R[0] == "bvxor": L, R = R, L
        if L[0] != "bvxor": return None
        (SL, cl), (SR, cr) = self.xorset(L), self.xorset(R)
        if t[0] == "bvsub":
            return (SL ^ SR, cl ^ cr), (SR, cr), False
        return (SL ^ SR, cl ^ cr ^ self.T.mask), (SR, cr), True

    def rw(self, t):
        if t in self.memo: return self.memo[t]
        if t[0] in ("var", "num"):
            r = t
        else:
            args = [self.rw(a) for a in t[1:]]
            if t[0] == "bvxor":
                S, c = set(), 0
                for a in args:
                    Sa, ca = self.xorset(a); S ^= set(Sa); c ^= ca
                groups = {}
                for e in S:
                    p = self.as_psi(e)
                    if p: groups.setdefault(p[0], []).append((e, p))
                for X, g in groups.items():
                    if len(g) < 2: continue
                    SA, ca, comp = frozenset(), 0, 0
                    for e, (x, (Sa_, ca_), cp) in g:
                        S.discard(e); SA = SA ^ Sa_; ca ^= ca_; comp ^= cp
                    if comp: c ^= self.T.mask
                    if len(g) % 2 == 0:
                        S ^= set(X[0]); c ^= X[1]
                    m = self.psi(X, (SA, ca))
                    Sm, cm = self.xorset(m); S ^= set(Sm); c ^= cm
                    self.merges += 1
                r = self.build(frozenset(S), c)
            else:
                r = self.T.mk(t[0], *args)
        self.memo[t] = r
        return r


# ------------------------------------------------------------------ printing
def emit(T, roots, decls, width):
    uses, order, seen = {}, [], set()
    def visit(t):
        stack = [(t, False)]
        while stack:
            u, done = stack.pop()
            if done: order.append(u); continue
            if u in seen: continue
            seen.add(u); stack.append((u, True))
            if u[0] not in ("var", "num", "false", "true"):
                for a in u[1:]:
                    uses[a] = uses.get(a, 0) + 1; stack.append((a, False))
    for r in roots: visit(r)
    names = {}
    def ref(u):
        if u in names: return names[u]
        if u[0] == "var": return u[1]
        if u[0] == "num": return f"(_ bv{u[1]} {width})"
        if u[0] == "false": return "false"
        if u[0] == "true": return "true"
        return "(" + u[0] + " " + " ".join(ref(a) for a in u[1:]) + ")"
    lines = ["(set-logic QF_BV)"] + [f"(declare-fun {v} () (_ BitVec {width}))" for v in decls]
    k = 0
    for u in order:
        if u[0] in ("var", "num", "not", "=", "true", "false"): continue
        if uses.get(u, 0) >= 2:
            s = ref(u); nm = f"m{k}"; k += 1
            lines.append(f"(define-fun {nm} () (_ BitVec {width}) {s})"); names[u] = nm
    return lines, ref


def process(src, mode):
    sx = parse(tokens(src))
    width, decls, env, asserts = None, [], {}, []
    T = None
    for c in sx:
        if c[0] == "declare-fun":
            width = int(c[3][2]); decls.append(c[1])
            T = T or Terms(width)
        elif c[0] == "define-fun":
            env[c[1]] = to_terms(T, c[4], env)
        elif c[0] == "assert":
            asserts.append(c[1])
    out_roots, stats = [], {}
    if mode == "merge":
        M = Merge(T)
        for a in asserts:
            assert a[0] == "not" and a[1][0] == "=", "prototype: expects (assert (not (= s t)))"
            s, t = M.rw(to_terms(T, a[1][1], env)), M.rw(to_terms(T, a[1][2], env))
            out_roots.append(T.mk("false") if s is t else T.mk("not", T.mk("=", s, t)))
        stats["merges"] = M.merges
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        sys.path.insert(0, os.path.join(here, "..", "lib"))
        import xorlin
        N = xorlin.Normaliser()
        for a in asserts:
            s, t = (N.normal_form(smt_to_py(to_terms(T, x, env))) for x in a[1][1:])
            out_roots.append(T.mk("false") if s == t else T.mk("not", T.mk("=", to_terms(T, a[1][1], env), to_terms(T, a[1][2], env))))
        stats["merges"] = N.merges
    lines, ref = emit(T, [r for r in out_roots], decls, width)
    for r in out_roots:
        lines.append(f"(assert {ref(r)})")
    lines += ["(check-sat)", "(exit)"]
    return "\n".join(lines) + "\n", stats


def smt_to_py(t, memo=None):
    """a term as a Python-syntax AST for xorlin (DAG shared through the memo)"""
    import ast
    if memo is None: memo = {}
    if t in memo: return memo[t]
    op = t[0]
    if op == "var": r = ast.Name(id=t[1], ctx=ast.Load())
    elif op == "num": r = ast.Constant(value=t[1])
    elif op == "bvnot": r = ast.UnaryOp(op=ast.Invert(), operand=smt_to_py(t[1], memo))
    elif op == "bvneg": r = ast.UnaryOp(op=ast.USub(), operand=smt_to_py(t[1], memo))
    else:
        o = {"bvxor": ast.BitXor, "bvand": ast.BitAnd, "bvor": ast.BitOr, "bvadd": ast.Add,
             "bvsub": ast.Sub, "bvmul": ast.Mult}[op]()
        r = ast.BinOp(left=smt_to_py(t[1], memo), op=o, right=smt_to_py(t[2], memo))
    memo[t] = r
    return r


if __name__ == "__main__":
    mode = "normal" if "--mode" in sys.argv and sys.argv[sys.argv.index("--mode") + 1] == "normal" else "merge"
    src = open(sys.argv[1]).read()
    out, st = process(src, mode)
    open(sys.argv[2], "w").write(out)
    print(sys.argv[1], mode, st)
