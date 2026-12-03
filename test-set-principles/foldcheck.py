"""foldcheck.py -- decide machine-integer rewrite rules at every bit width (TANGIBLE.md).

Expressions are tuples: ('v', name) | ('c', kind) | (op, arg, ...).  Write them as strings and
parse with P("uadds(umin(x, bnot(y)), y)").  Unknown identifiers become variables.

Operations (LLVM semantics on w-bit words, values 0..2^w-1):
  uadds usubs sadds ssubs           llvm.{u,s}{add,sub}.sat
  umin umax smin smax               llvm.{u,s}{min,max}
  bnot                              xor x, -1
  neg add sub                       wrapping (no flags)
  addnuw addnsw subnuw subnsw negnsw   poison on overflow
  abs  absp                         llvm.abs(x, false) / llvm.abs(x, true) (poison at MIN)
  eq ne ult ule ugt uge slt sle sgt sge   icmp, value i1
  sel(c, a, b)  zext(c)  land lor lnot
Constants: Z (0), ONE (1), M1 (-1 = all ones = UMAX), SMIN, SMAX, SMIN1 (SMIN+1).

Four independent semantics:
  evn   direct evaluation (python ints or numpy int64 arrays), poison tracked
  bv    z3 bit-vectors at a fixed width w
  lia   z3 linear integer arithmetic with the width as a SYMBOL: h = 2^(w-1) is an integer
        variable, a word is an integer in [0, 2h-1], and every operation above is piecewise
        linear in (h, operands).  "valid for every integer h >= 1" implies "valid at every width".
  lra   reals in [0,1] (Theorem W (iii)), for the unsigned saturating fragment, optionally with
        wrapping +/- used only above all saturating operations ("ring-top", Proposition W+).
"""
import itertools
import numpy as np
import z3

# ------------------------------------------------------------------ parsing
UN = {"bnot", "neg", "abs", "absp", "negnsw", "zext", "lnot"}
BIN = {"uadds", "usubs", "sadds", "ssubs", "umin", "umax", "smin", "smax", "add", "sub",
       "addnuw", "addnsw", "subnuw", "subnsw", "land", "lor"}
CMP = {"eq", "ne", "ult", "ule", "ugt", "uge", "slt", "sle", "sgt", "sge"}
CONSTS = {"Z", "ONE", "M1", "SMIN", "SMAX", "SMIN1"}


class _Loc(dict):
    def __missing__(self, k):
        return ("v", k)


def _mk(op):
    return lambda *a: (op,) + a


def P(s):
    loc = _Loc()
    for op in UN | BIN | CMP | {"sel"}:
        loc[op] = _mk(op)
    for c in CONSTS:
        loc[c] = ("c", c)
    return eval(s, {"__builtins__": {}}, loc)


def show(e):
    if e[0] == "v":
        return e[1]
    if e[0] == "c":
        return e[1]
    return f"{e[0]}({', '.join(show(a) for a in e[1:])})"


def variables(*es):
    out = []

    def rec(e):
        if e is None:
            return
        if e[0] == "v":
            if e[1] not in out:
                out.append(e[1])
        elif e[0] != "c":
            for a in e[1:]:
                rec(a)
    for e in es:
        rec(e)
    return out


def occurrences(e):
    if e[0] == "v":
        return 1
    if e[0] == "c":
        return 0
    return sum(occurrences(a) for a in e[1:])


def ops_consts(*es):
    ops, cs = set(), set()

    def rec(e):
        if e is None:
            return
        if e[0] == "c":
            cs.add(e[1])
        elif e[0] != "v":
            ops.add(e[0])
            for a in e[1:]:
                rec(a)
    for e in es:
        rec(e)
    return ops, cs


# ------------------------------------------------------------------ direct evaluation
def _where(c, a, b):
    if isinstance(c, np.ndarray) or isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
        return np.where(c, a, b)
    return a if c else b


def _or(p, q):
    if p is False:
        return q
    if q is False:
        return p
    return p | q


def evn(e, env, w):
    """Value and poison of e at width w.  env maps variable -> python int or int64 array."""
    W, H = 1 << w, 1 << (w - 1)
    M = W - 1

    def sv(a):
        return a - W * (a >= H)

    def fs(s):
        return s % W

    cv = {"Z": 0, "ONE": 1 % W, "M1": M, "SMIN": H, "SMAX": H - 1, "SMIN1": (H + 1) % W}

    def r(e):
        k = e[0]
        if k == "v":
            return env[e[1]], False
        if k == "c":
            return cv[e[1]], False
        if k == "sel":
            (c, pc), (a, pa), (b, pb) = r(e[1]), r(e[2]), r(e[3])
            return _where(c, a, b), _or(pc, _where(c, pa, pb) if (pa is not False or pb is not False) else False)
        args = [r(x) for x in e[1:]]
        vals = [a[0] for a in args]
        poi = False
        for a in args:
            poi = _or(poi, a[1])
        a = vals[0]
        b = vals[1] if len(vals) > 1 else None
        own = False
        if k == "uadds":
            v = _where(a + b > M, M, a + b)
        elif k == "usubs":
            v = _where(a >= b, a - b, 0)
        elif k in ("sadds", "ssubs"):
            s = sv(a) + sv(b) if k == "sadds" else sv(a) - sv(b)
            s = _where(s > H - 1, H - 1, _where(s < -H, -H, s))
            v = fs(s)
        elif k == "umin":
            v = _where(a <= b, a, b)
        elif k == "umax":
            v = _where(a >= b, a, b)
        elif k == "smin":
            v = _where(sv(a) <= sv(b), a, b)
        elif k == "smax":
            v = _where(sv(a) >= sv(b), a, b)
        elif k == "bnot":
            v = M - a
        elif k in ("neg", "negnsw"):
            v = fs(-a)
            if k == "negnsw":
                own = (a == H) if w > 1 else (a == H)
        elif k in ("add", "addnuw", "addnsw"):
            v = fs(a + b)
            if k == "addnuw":
                own = a + b > M
            if k == "addnsw":
                s = sv(a) + sv(b)
                own = (s > H - 1) | (s < -H) if isinstance(s, np.ndarray) else (s > H - 1 or s < -H)
        elif k in ("sub", "subnuw", "subnsw"):
            v = fs(a - b)
            if k == "subnuw":
                own = a < b
            if k == "subnsw":
                s = sv(a) - sv(b)
                own = (s > H - 1) | (s < -H) if isinstance(s, np.ndarray) else (s > H - 1 or s < -H)
        elif k in ("abs", "absp"):
            v = _where(sv(a) < 0, fs(-a), a)
            if k == "absp":
                own = a == H
        elif k == "zext":
            v = a * 1
        elif k == "lnot":
            v = ~a if isinstance(a, np.ndarray) else (not a)
        elif k == "land":
            v = a & b
        elif k == "lor":
            v = a | b
        elif k in CMP:
            if k[0] == "s":
                a, b = sv(a), sv(b)
                k = k[1:]
            elif k[0] == "u":
                k = k[1:]
            v = {"eq": a == b, "ne": a != b, "lt": a < b, "le": a <= b, "gt": a > b, "ge": a >= b}[k]
        else:
            raise ValueError(k)
        return v, _or(poi, own)
    return r(e)


def exhaustive(lhs, rhs, pre, w, limit=1 << 28, chunk=1 << 20):
    """Refinement check by enumerating all inputs at width w (numpy, in chunks).  Returns
    (ok, cex), or None if there are more than `limit` inputs."""
    vs = variables(lhs, rhs, pre)
    n = len(vs)
    total = 1 << (w * n)
    if total > limit:
        return None
    for start in range(0, total, chunk):
        idx = np.arange(start, min(total, start + chunk), dtype=np.int64)
        size = len(idx)
        env = {v: (idx >> (w * i)) & ((1 << w) - 1) for i, v in enumerate(vs)}
        a, pa = evn(lhs, env, w)
        b, pb = evn(rhs, env, w)
        a = np.broadcast_to(np.asarray(a), (size,))
        b = np.broadcast_to(np.asarray(b), (size,))
        pa = np.broadcast_to(np.asarray(pa, dtype=bool), (size,))
        pb = np.broadcast_to(np.asarray(pb, dtype=bool), (size,))
        ok = np.ones(size, bool)
        if pre is not None:
            c, pc = evn(pre, env, w)
            ok = np.broadcast_to(np.asarray(c, dtype=bool), (size,)) & \
                ~np.broadcast_to(np.asarray(pc, dtype=bool), (size,))
        bad = ok & ~pa & (pb | (a != b))
        if bad.any():
            i = int(np.flatnonzero(bad)[0])
            return False, {v: int(env[v][i]) for v in vs}
    return True, None


def direct_check(lhs, rhs, pre, w, cex):
    """Evaluate one input with python ints: True if it is a genuine counterexample."""
    if pre is not None:
        c, pc = evn(pre, cex, w)
        if not c or pc:
            return False
    a, pa = evn(lhs, cex, w)
    b, pb = evn(rhs, cex, w)
    return (not pa) and (pb or a != b)


# ------------------------------------------------------------------ z3 encodings
def _enc(e, env, ops):
    def r(e):
        k = e[0]
        if k == "v":
            return env[e[1]], z3.BoolVal(False)
        if k == "c":
            return ops["const"](e[1]), z3.BoolVal(False)
        if k == "sel":
            (c, pc), (a, pa), (b, pb) = r(e[1]), r(e[2]), r(e[3])
            return z3.If(c, a, b), z3.Or(pc, z3.If(c, pa, pb))
        args = [r(x) for x in e[1:]]
        poi = z3.Or([p for _, p in args]) if args else z3.BoolVal(False)
        v, own = ops["op"](k, *[a for a, _ in args])
        return v, z3.Or(poi, own)
    return r(e)


def bv_ops(w):
    W = 1 << w

    def const(c):
        return z3.BitVecVal({"Z": 0, "ONE": 1 % W, "M1": W - 1, "SMIN": W >> 1, "SMAX": (W >> 1) - 1,
                             "SMIN1": ((W >> 1) + 1) % W}[c], w)

    F = z3.BoolVal(False)
    MAXU, MAXS, MINS = z3.BitVecVal(W - 1, w), z3.BitVecVal((W >> 1) - 1, w), z3.BitVecVal(W >> 1, w)
    Zw = z3.BitVecVal(0, w)

    def ext(a):
        return z3.SignExt(1, a)

    def zx(a):
        return z3.ZeroExt(1, a)

    def op(k, a, b=None):
        if k == "uadds":
            s = zx(a) + zx(b)
            return z3.If(z3.UGT(s, zx(MAXU)), MAXU, a + b), F
        if k == "usubs":
            return z3.If(z3.UGE(a, b), a - b, Zw), F
        if k in ("sadds", "ssubs"):
            s = ext(a) + ext(b) if k == "sadds" else ext(a) - ext(b)
            return z3.If(s > ext(MAXS), MAXS, z3.If(s < ext(MINS), MINS, z3.Extract(w - 1, 0, s))), F
        if k == "umin":
            return z3.If(z3.ULE(a, b), a, b), F
        if k == "umax":
            return z3.If(z3.UGE(a, b), a, b), F
        if k == "smin":
            return z3.If(a <= b, a, b), F
        if k == "smax":
            return z3.If(a >= b, a, b), F
        if k == "bnot":
            return ~a, F
        if k == "neg":
            return -a, F
        if k == "negnsw":
            return -a, a == MINS
        if k == "add":
            return a + b, F
        if k == "addnuw":
            return a + b, z3.UGT(zx(a) + zx(b), zx(MAXU))
        if k == "addnsw":
            s = ext(a) + ext(b)
            return a + b, z3.Or(s > ext(MAXS), s < ext(MINS))
        if k == "sub":
            return a - b, F
        if k == "subnuw":
            return a - b, z3.ULT(a, b)
        if k == "subnsw":
            s = ext(a) - ext(b)
            return a - b, z3.Or(s > ext(MAXS), s < ext(MINS))
        if k in ("abs", "absp"):
            return z3.If(a < 0, -a, a), (a == MINS) if k == "absp" else F
        if k == "zext":
            return z3.If(a, z3.BitVecVal(1, w), Zw), F
        if k == "lnot":
            return z3.Not(a), F
        if k == "land":
            return z3.And(a, b), F
        if k == "lor":
            return z3.Or(a, b), F
        cmp = {"eq": lambda: a == b, "ne": lambda: a != b, "ult": lambda: z3.ULT(a, b),
               "ule": lambda: z3.ULE(a, b), "ugt": lambda: z3.UGT(a, b), "uge": lambda: z3.UGE(a, b),
               "slt": lambda: a < b, "sle": lambda: a <= b, "sgt": lambda: a > b, "sge": lambda: a >= b}
        return cmp[k](), F
    return {"const": const, "op": op}


def lia_ops(h):
    """Width as a symbol: words are integers in [0, 2h-1], h = 2^(w-1)."""
    W, M = 2 * h, 2 * h - 1
    F = z3.BoolVal(False)

    def const(c):
        return {"Z": z3.IntVal(0), "ONE": z3.If(h == 1, M, 1), "M1": M, "SMIN": h, "SMAX": h - 1,
                "SMIN1": z3.If(h == 1, 0, h + 1)}[c]

    def sv(a):
        return z3.If(a >= h, a - W, a)

    def fs(s):  # s in [-W, 2W)
        return z3.If(s < 0, s + W, z3.If(s >= W, s - W, s))

    def op(k, a, b=None):
        if k == "uadds":
            return z3.If(a + b > M, M, a + b), F
        if k == "usubs":
            return z3.If(a >= b, a - b, 0), F
        if k in ("sadds", "ssubs"):
            s = sv(a) + sv(b) if k == "sadds" else sv(a) - sv(b)
            return fs(z3.If(s > h - 1, h - 1, z3.If(s < -h, -h, s))), F
        if k == "umin":
            return z3.If(a <= b, a, b), F
        if k == "umax":
            return z3.If(a >= b, a, b), F
        if k == "smin":
            return z3.If(sv(a) <= sv(b), a, b), F
        if k == "smax":
            return z3.If(sv(a) >= sv(b), a, b), F
        if k == "bnot":
            return M - a, F
        if k in ("neg", "negnsw"):
            return fs(-a), (a == h) if k == "negnsw" else F
        if k in ("add", "addnuw", "addnsw"):
            s = sv(a) + sv(b)
            own = {"add": F, "addnuw": a + b > M, "addnsw": z3.Or(s > h - 1, s < -h)}[k]
            return fs(a + b), own
        if k in ("sub", "subnuw", "subnsw"):
            s = sv(a) - sv(b)
            own = {"sub": F, "subnuw": a < b, "subnsw": z3.Or(s > h - 1, s < -h)}[k]
            return fs(a - b), own
        if k in ("abs", "absp"):
            return z3.If(sv(a) < 0, fs(-a), a), (a == h) if k == "absp" else F
        if k == "zext":
            return z3.If(a, 1, 0), F
        if k == "lnot":
            return z3.Not(a), F
        if k == "land":
            return z3.And(a, b), F
        if k == "lor":
            return z3.Or(a, b), F
        if k[0] == "s" and k in CMP:
            a, b, k = sv(a), sv(b), k[1:]
        elif k[0] == "u" and k in CMP:
            k = k[1:]
        return {"eq": a == b, "ne": a != b, "lt": a < b, "le": a <= b, "gt": a > b, "ge": a >= b}[k], F
    return {"const": const, "op": op}


def lra_ops():
    """[0,1] semantics of the unsigned saturating fragment (cap 1), wrapping +/- read as exact."""
    F = z3.BoolVal(False)

    def const(c):
        return {"Z": z3.RealVal(0), "M1": z3.RealVal(1)}[c]

    def op(k, a, b=None):
        if k == "uadds":
            return z3.If(a + b > 1, z3.RealVal(1), a + b), F
        if k == "usubs":
            return z3.If(a >= b, a - b, z3.RealVal(0)), F
        if k == "umin":
            return z3.If(a <= b, a, b), F
        if k == "umax":
            return z3.If(a >= b, a, b), F
        if k == "bnot":
            return 1 - a, F
        if k == "add":
            return a + b, F
        if k == "sub":
            return a - b, F
        if k == "neg":
            return -a, F
        raise ValueError(k)
    return {"const": const, "op": op}


def _refute(s, lhs, rhs, pre, env, ops):
    a, pa = _enc(lhs, env, ops)
    b, pb = _enc(rhs, env, ops)
    if pre is not None:
        c, pc = _enc(pre, env, ops)
        s.add(c, z3.Not(pc))
    s.add(z3.Not(pa), z3.Or(pb, a != b))


def bv_check(lhs, rhs, pre, w, timeout=60000):
    vs = variables(lhs, rhs, pre)
    env = {v: z3.BitVec(v, w) for v in vs}
    s = z3.Solver()
    s.set("timeout", timeout)
    _refute(s, lhs, rhs, pre, env, bv_ops(w))
    r = s.check()
    if r == z3.unsat:
        return True, None
    if r == z3.sat:
        m = s.model()
        return False, {v: m.eval(env[v], model_completion=True).as_long() for v in vs}
    return None, None


def lia_check(lhs, rhs, pre, hset=None, timeout=120000, hmin=1):
    """Symbolic width.  hset=None: all integers h >= 1 (all 'odd caps' 2h-1, a superset of the
    machine widths); hset=list: h restricted to those values.  Returns (valid, cex)."""
    vs = variables(lhs, rhs, pre)
    h = z3.Int("h__")
    env = {v: z3.Int(v) for v in vs}
    s = z3.Solver()
    s.set("timeout", timeout)
    s.add(h >= hmin)
    if hset is not None:
        s.add(z3.Or([h == k for k in hset]))
    for v in vs:
        s.add(env[v] >= 0, env[v] <= 2 * h - 1)
    _refute(s, lhs, rhs, pre, env, lia_ops(h))
    r = s.check()
    if r == z3.unsat:
        return True, None
    if r == z3.sat:
        m = s.model()
        cex = {v: m.eval(env[v], model_completion=True).as_long() for v in vs}
        cex["h__"] = m.eval(h).as_long()
        return False, cex
    return None, None


def lra_check(lhs, rhs, timeout=60000):
    """Theorem W (iii) / Proposition W+: is lhs - rhs identically 0 on [0,1]^n?"""
    vs = variables(lhs, rhs)
    env = {v: z3.Real(v) for v in vs}
    s = z3.Solver()
    s.set("timeout", timeout)
    for v in vs:
        s.add(env[v] >= 0, env[v] <= 1)
    ops = lra_ops()
    a, _ = _enc(lhs, env, ops)
    b, _ = _enc(rhs, env, ops)
    s.add(a != b)
    r = s.check()
    if r == z3.unsat:
        return True, None
    if r == z3.sat:
        m = s.model()
        return False, {v: str(m.eval(env[v], model_completion=True)) for v in vs}
    return None, None


# ------------------------------------------------------------------ fragments
U_OPS = {"uadds", "usubs", "umin", "umax", "bnot"}
U_CONSTS = {"Z", "M1"}
S_OPS = {"smin", "smax", "neg", "abs"}           # Theorem O.3, wrapping negation
S_CONSTS = {"SMIN", "SMIN1", "Z", "SMAX"}
K_OPS = {"smin", "smax", "bnot"}                  # Theorem O.3, signed complement (Kleene) fragment
K_CONSTS = set()
RING = {"add", "sub", "neg"}


def ring_top(e):
    """e is a +/- combination of U-fragment terms (wrapping ops only above saturating ones)."""
    if e[0] in RING:
        return all(ring_top(a) for a in e[1:])
    ops, cs = ops_consts(e)
    return ops <= U_OPS and cs <= U_CONSTS


def classify(lhs, rhs, pre):
    ops, cs = ops_consts(lhs, rhs)
    if pre is None:
        if ops <= U_OPS and cs <= U_CONSTS:
            return "U"
        if ops <= S_OPS and cs <= S_CONSTS:
            return "S"
        if ops <= K_OPS and cs <= K_CONSTS:
            return "K"
        if ring_top(lhs) and ring_top(rhs) and cs <= U_CONSTS:
            return "U+ring"
    return "out"


def out_reasons(lhs, rhs, pre):
    ops, cs = ops_consts(lhs, rhs)
    r = []
    if pre is not None:
        r.append("precondition")
    uns = ops & (U_OPS - {"bnot"})
    sig = ops & ({"smin", "smax", "sadds", "ssubs", "abs", "absp"} | {c for c in CMP if c[0] == "s"})
    if uns and sig:
        r.append("mixed signed/unsigned")
    if ops & {"sadds", "ssubs"}:
        r.append("signed saturation")
    if ops & {"add", "sub", "neg", "addnuw", "addnsw", "subnuw", "subnsw", "negnsw"}:
        r.append("wrapping +/-")
    if ops & {"addnuw", "addnsw", "subnuw", "subnsw", "negnsw", "absp"}:
        r.append("poison flags")
    if ops & (CMP | {"sel", "zext", "land", "lor", "lnot"}):
        r.append("icmp/select")
    if "bnot" in ops and ops & {"neg", "abs"}:
        r.append("neg with bitwise not")
    if cs - U_CONSTS - S_CONSTS:
        r.append("constant " + ",".join(sorted(cs - U_CONSTS - S_CONSTS)))
    elif uns and cs & {"SMIN", "SMAX", "SMIN1"}:
        r.append("signed constant in unsigned term")
    return r


def theorem_w_bound(lhs, rhs):
    """n, L, q and the least width w with 2^w - 1 > q^n L / 2 (Theorem W.4)."""
    n = len(variables(lhs, rhs))
    ql, qr = occurrences(lhs), occurrences(rhs)
    L, q = ql + qr, max(ql, qr)
    bound = (q ** n) * L / 2
    w = 1
    while (1 << w) - 1 <= bound:
        w += 1
    return n, L, q, w
