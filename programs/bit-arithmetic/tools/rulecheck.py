"""Decide one rewrite rule lhs == rhs at every bit width, and cross-check independently.

    from rulecheck import decide, z3_check, ev
    decide(lhs, rhs, names)  -> dict(verdict=..., method=..., width=..., inputs=...)

Expressions are strings in Python syntax over + - * & | ^ ~, integer literals and variable
names (shift by a literal is accepted and treated as multiplication by a power of two).
They are only ever parsed with ast (whitelisted node types), never eval'ed.

verdict
  proved     equal at every width n >= 1 by an exact fingerprint, normal form or automaton
  different  the tool gives a width and inputs where the sides differ; the failure is
             re-evaluated with `ev` (written here, independent of lib/) and with z3 constant
             folding. The fingerprint gives the first failing width directly. Other methods
             search smaller widths by enumeration or Z3 and record any solver timeout.
  unknown    the tool does not decide

`ev` is an independent reference interpreter (machine words of width n).
"""
import ast, itertools, os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "lib"))
import nested, bitserial

OK = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Name, ast.Constant, ast.Load,
      ast.Add, ast.Sub, ast.Mult, ast.BitAnd, ast.BitOr, ast.BitXor, ast.Invert, ast.USub,
      ast.UAdd, ast.LShift)


def parse(s):
    t = ast.parse(s.strip(), mode="eval")
    for n in ast.walk(t):
        if not isinstance(n, OK):
            raise ValueError("outside fragment: " + type(n).__name__)
        if isinstance(n, ast.Constant) and not isinstance(n.value, int):
            raise ValueError("non-integer constant")
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.LShift) and not isinstance(n.right, ast.Constant):
            raise ValueError("shift by a non-literal")
    return t


def ev(node, env, n):
    """reference semantics on n-bit words (independent of lib/)"""
    m = (1 << n) - 1
    if isinstance(node, ast.Expression): return ev(node.body, env, n)
    if isinstance(node, ast.Name): return env[node.id] & m
    if isinstance(node, ast.Constant): return node.value & m
    if isinstance(node, ast.UnaryOp):
        a = ev(node.operand, env, n)
        if isinstance(node.op, ast.Invert): return a ^ m
        if isinstance(node.op, ast.USub): return (-a) & m
        return a
    a, b = ev(node.left, env, n), ev(node.right, env, n)
    o = node.op
    if isinstance(o, ast.Add): return (a + b) & m
    if isinstance(o, ast.Sub): return (a - b) & m
    if isinstance(o, ast.Mult): return (a * b) & m
    if isinstance(o, ast.BitAnd): return a & b
    if isinstance(o, ast.BitOr): return a | b
    if isinstance(o, ast.BitXor): return a ^ b
    if isinstance(o, ast.LShift): return (a << node.right.value) & m
    raise ValueError(o)


def names_of(*trees):
    return sorted({n.id for t in trees for n in ast.walk(t) if isinstance(n, ast.Name)})


def to_z3(node, env, w):
    import z3
    if isinstance(node, ast.Expression): return to_z3(node.body, env, w)
    if isinstance(node, ast.Name): return env[node.id]
    if isinstance(node, ast.Constant): return z3.BitVecVal(node.value % (1 << w), w)
    if isinstance(node, ast.UnaryOp):
        a = to_z3(node.operand, env, w)
        return ~a if isinstance(node.op, ast.Invert) else (-a if isinstance(node.op, ast.USub) else a)
    a, b = to_z3(node.left, env, w), to_z3(node.right, env, w)
    o = node.op
    if isinstance(o, ast.LShift): return a << b
    return {ast.Add: a + b, ast.Sub: a - b, ast.Mult: a * b, ast.BitAnd: a & b,
            ast.BitOr: a | b, ast.BitXor: a ^ b}[type(o)] if not isinstance(o, ast.Mult) else a * b


def z3_check(tl, tr, names, w, timeout=10.0):
    """('unsat'|'sat'|'unknown', seconds) for lhs != rhs at width w"""
    import z3
    env = {v: z3.BitVec(v, w) for v in names}
    s = z3.Solver(); s.set("timeout", int(timeout * 1000))
    s.add(to_z3(tl, env, w) != to_z3(tr, env, w))
    t0 = time.perf_counter(); r = s.check(); dt = time.perf_counter() - t0
    return str(r), dt


def z3_eval_differs(tl, tr, env, w):
    """second independent evaluator: z3 constant folding at width w"""
    import z3
    e = {v: z3.BitVecVal(env.get(v, 0) % (1 << w), w) for v in names_of(tl, tr)}
    a = z3.simplify(to_z3(tl, e, w)).as_long(); b = z3.simplify(to_z3(tr, e, w)).as_long()
    return a != b


def exhaustive_differs(tl, tr, names, n, cap=1 << 18):
    """first failing input at width n by exhaustive search, None if equal, 'skip' if too big"""
    if (1 << (n * len(names))) > cap:
        return "skip"
    for vals in itertools.product(range(1 << n), repeat=len(names)):
        env = dict(zip(names, vals))
        if ev(tl, env, n) != ev(tr, env, n):
            return env
    return None


def random_differs(tl, tr, names, n, tries=2000, seed=1):
    rng = random.Random(seed)
    for _ in range(tries):
        env = {v: rng.getrandbits(n) for v in names}
        if ev(tl, env, n) != ev(tr, env, n):
            return env
    return None


def holds_at(tl, tr, names, n):
    """True/False exactly when feasible by enumeration, else z3 (timeout 30 s)"""
    r = exhaustive_differs(tl, tr, names, n, cap=1 << 20)
    if r != "skip":
        return r is None
    res, _ = z3_check(tl, tr, names, n, 30)
    return {"unsat": True, "sat": False}.get(res, None)


def decide(lhs, rhs, names=None, xor_linear=True):
    tl, tr = parse(lhs), parse(rhs)
    names = names or names_of(tl, tr)
    names = sorted(set(names) | set(names_of(tl, tr)))
    if not names:                         # closed terms: the tool needs at least one variable
        names = ["_dummy"]
    out = {"lhs": lhs, "rhs": rhs, "names": names}
    t0 = time.perf_counter()
    ok, N = False, None
    from word_fingerprints import compare as compare_words, OutsideFragment
    try:
        fingerprint = compare_words(lhs, rhs)
    except OutsideFragment:
        fingerprint = None
    if fingerprint is not None:
        out.update(method=fingerprint["method"] + " fingerprint", probes=fingerprint["probes"])
        if fingerprint["equal"]:
            out["verdict"] = "proved"
        else:
            out.update(verdict="different", width=fingerprint["width"], inputs=fingerprint["witness"])
    if xor_linear and "verdict" not in out:
        try:
            import xorlin
            if xorlin.prove(lhs, rhs):
                out.update(verdict="proved", method="xor-linear normal form")
        except (ValueError, RecursionError):
            pass
    if "verdict" not in out:
        try:
            ok, N = nested.equal(lhs, rhs, names)
        except Exception as e:                # size caps / unsupported
            ok, N = False, None
    if "verdict" in out:
        pass                                  # already decided
    elif ok:
        out.update(verdict="proved", method="normal form" + (" (nested)" if N.opaque else ""))
    else:
        try:
            v, info = bitserial.check(lhs, rhs, names, xor_linear=xor_linear)
        except Exception as e:
            v, info = "unknown", repr(e)
        if v == "equal":
            out.update(verdict="proved", method="automaton")
        elif v == "different":
            wit, width = info
            out.update(verdict="different", method="automaton", width=width, inputs=dict(wit))
        else:
            out.update(verdict="unknown", method=str(info)[:80])
    out["tool_seconds"] = time.perf_counter() - t0
    # ---- independent cross-checks
    if out["verdict"] == "proved":
        for n in (1, 2, 3, 4, 5, 8, 13, 32, 64):
            r = exhaustive_differs(tl, tr, names, n, cap=1 << 12)
            if r == "skip":
                r = random_differs(tl, tr, names, n, tries=200)
            if r:
                out["verdict"] = "BUG"; out["bug"] = (n, r)
                break
    elif out["verdict"] == "different":
        n, env = out["width"], {v: out["inputs"].get(v, 0) for v in names}
        ok1 = ev(tl, env, n) != ev(tr, env, n)
        ok2 = z3_eval_differs(tl, tr, env, n)
        out["confirmed"] = ok1 and ok2
        # The integer fingerprint gives the first failing width. Other methods give an upper bound.
        smallest = n; smallest_env = env
        smaller_widths = range(1, n) if fingerprint is None else ()
        for m in smaller_widths:
            r = exhaustive_differs(tl, tr, names, m)
            if r == "skip":
                res, _ = z3_check(tl, tr, names, m, 30)
                if res == "sat":
                    import z3  # get a model
                    zenv = {v: z3.BitVec(v, m) for v in names}
                    s = z3.Solver(); s.add(to_z3(tl, zenv, m) != to_z3(tr, zenv, m)); s.check()
                    mod = s.model(); r = {v: (mod[zenv[v]].as_long() if mod[zenv[v]] is not None else 0) for v in names}
                elif res == "unsat":
                    r = None
                else:
                    out["smallest_note"] = f"width {m} undecided by z3"; r = None
            if r:
                smallest, smallest_env = m, r
                break
        out["smallest_width"] = smallest; out["smallest_inputs"] = smallest_env
        out["smallest_confirmed"] = (ev(tl, smallest_env, smallest) != ev(tr, smallest_env, smallest)
                                     and z3_eval_differs(tl, tr, smallest_env, smallest))
    return out


if __name__ == "__main__":
    for a, b in [("x*y", "(x&y)*(x|y)+(x&~y)*(~x&y)"), ("4*(x&y)*(x&~y)*(~x&y)*(~x&~y)", "0"),
                 ("x & 255", "x"), ("((x^r^s)-(r^s))", "((x^r)-r) ^ ((x^s)-s) ^ x")]:
        print(decide(a, b))
