"""Run the exact decision procedures on public MBA benchmark files (lines `obfuscated,groundtruth`).

    python datasets_run.py FILE [FILE ...]
    python datasets_run.py --legacy FILE ...      # the pipeline before the normaliser (for comparison)

Dataset text is only ever parsed (ast.parse + a whitelist of node types); it is never eval'ed.
For every pair the result is one of
  proved        no opaque atom was needed and the difference is the zero polynomial: equal at
                EVERY width (Theorem A; canonical form of nested.py, which without opaque atoms is
                the minterm form of mbatool in another basis)
  width-only    polynomial MBA, not identically equal, but equal at some of the widths 8/16/32/64
  DIFFERENT     different; a witness input is evaluated with an independent interpreter to confirm
  proved-nested bitwise operators over arithmetic subexpressions; proved at every width by the
                normal form modulo the atom relations (nested.py)
  proved-automaton  same, proved by the carry automaton of bitserial.py run on the remainder
  unknown       neither method decides and no small counterexample exists
  outside       unsupported syntax
  skipped       parse error / too large
Every 'proved*' pair is also cross-checked on random 64-bit inputs with the independent interpreter.
"""
import ast, os, random, re, signal, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # allows running with python -I
from collections import Counter
from mbatool import MBA, NotBitwise, p_add, p_deg, generic_zero, null_mod_universal
from nested import equal as nested_equal, legacy_equal, Nested, TooLarge
from bitserial import check as automaton_check, check_syntax, check_remainder

def interp(node, env, mask):
    """independent reference semantics on machine words"""
    if isinstance(node, ast.Expression): return interp(node.body, env, mask)
    if isinstance(node, ast.Name): return env[node.id] & mask
    if isinstance(node, ast.Constant) and isinstance(node.value, int): return node.value & mask
    if isinstance(node, ast.UnaryOp):
        v = interp(node.operand, env, mask)
        if isinstance(node.op, ast.Invert): return ~v & mask
        if isinstance(node.op, ast.USub): return -v & mask
        if isinstance(node.op, ast.UAdd): return v
    if isinstance(node, ast.BinOp):
        a, b = interp(node.left, env, mask), interp(node.right, env, mask)
        t = type(node.op)
        if t is ast.Add: return (a + b) & mask
        if t is ast.Sub: return (a - b) & mask
        if t is ast.Mult: return (a * b) & mask
        if t is ast.BitAnd: return a & b
        if t is ast.BitOr: return a | b
        if t is ast.BitXor: return a ^ b
        if t is ast.LShift and isinstance(node.right, ast.Constant): return (a << node.right.value) & mask
        if t is ast.Pow and isinstance(node.right, ast.Constant) and 0 <= node.right.value < 64:
            return pow(a, node.right.value, mask + 1)
    raise ValueError("unsupported node " + type(node).__name__)

class Timeout(Exception): pass
def _alarm(*_): raise Timeout()

def classify_legacy(lhs, rhs, rng):
    """the pipeline before the normaliser: minterm form, then the first nested.py, then the syntax automaton"""
    names = sorted(set(re.findall(r"[A-Za-z_]\w*", lhs + " " + rhs)))
    if len(names) > 5: return "skipped", "more than 5 variables"
    try:
        tl, tr = ast.parse(lhs.strip(), mode="eval"), ast.parse(rhs.strip(), mode="eval")
    except SyntaxError:
        return "skipped", "syntax"
    M = MBA(names)
    try:
        p = p_add(M._poly(M._walk(tl)), M._poly(M._walk(tr)), -1)
    except NotBitwise:
        # nested MBA: sound abstraction (nested.py); a failure there is "unknown", not a disproof
        try:
            ok, N = legacy_equal(lhs, rhs, names)
        except ValueError as e:
            ok = False
        if not ok:
            # exact finite-automaton check (bitserial.py); complete when no variable products occur
            verdict, info = check_syntax(lhs, rhs, names)
            if verdict == "equal":
                for _ in range(4):
                    env = {v: rng.getrandbits(64) for v in names}
                    if interp(tl, env, 2**64 - 1) != interp(tr, env, 2**64 - 1):
                        return "BUG", "automaton proof, interpreter disagrees"
                return "proved-automaton", ""
            if verdict == "different":
                wit, width = info
                mask = (1 << width) - 1
                if interp(tl, wit, mask) == interp(tr, wit, mask):
                    return "BUG", "automaton witness does not check"
                return "DIFFERENT", f"at width {width}: {wit}"
            return "unknown", str(info)[:60]
        if ok:
            for _ in range(4):
                env = {v: rng.getrandbits(64) for v in names}
                if interp(tl, env, 2**64 - 1) != interp(tr, env, 2**64 - 1):
                    return "BUG", "nested proof, interpreter disagrees"
            return "proved-nested", ""
        for _ in range(300):
            env = {v: rng.getrandbits(8) for v in names}
            if interp(tl, env, 255) != interp(tr, env, 255):
                return "DIFFERENT", f"nested; e.g. 8-bit {env}"
        return "unknown", "nested MBA, not provable from the linear relations"
    except ValueError as e:
        return "outside", str(e)[:40]
    def rand_env(n): return {v: rng.getrandbits(n) for v in names}
    if generic_zero(p):
        for _ in range(4):
            env = rand_env(64)
            if interp(tl, env, 2**64 - 1) != interp(tr, env, 2**64 - 1):
                return "BUG", "tool says equal, interpreter disagrees"
        return "proved", ""
    d = p_deg(p)
    if M.nv > 7 or d > 6: return "skipped", f"non-zero, degree {d}, {M.nv} minterms (no universal set computed)"
    widths = [n for n in (8, 16, 32, 64) if null_mod_universal(p, n, M.nv)]
    if widths:
        return "width-only", f"equal at widths {widths}, degree {d}"
    # confirm with the interpreter: search a small witness
    for _ in range(2000):
        env = rand_env(8)
        if interp(tl, env, 255) != interp(tr, env, 255):
            return "DIFFERENT", f"e.g. 8-bit {env}"
    return "BUG", "tool says different, no witness found"

def small_witness(tl, tr, names, rng, tries=300):
    """a genuine counterexample found with the independent interpreter, or None: all inputs at the
    widths where that is at most 4096 evaluations, then random 8-bit and 64-bit inputs"""
    k = len(names)
    for n in range(1, 13):
        if n * k > 12: break
        mask = (1 << n) - 1
        for code in range(1 << (n * k)):
            env = {v: (code >> (n * i)) & mask for i, v in enumerate(names)}
            if interp(tl, env, mask) != interp(tr, env, mask):
                return n, env
    for n in (8, 64):
        mask = (1 << n) - 1
        for _ in range(tries):
            env = {v: rng.getrandbits(n) for v in names}
            if interp(tl, env, mask) != interp(tr, env, mask):
                return n, env
    return None

def classify(lhs, rhs, rng):
    names = sorted(set(re.findall(r"[A-Za-z_]\w*", lhs + " " + rhs)))
    try:
        tl, tr = ast.parse(lhs.strip(), mode="eval"), ast.parse(rhs.strip(), mode="eval")
    except SyntaxError:
        return "skipped", "syntax"
    def confirmed(kind):
        for _ in range(4):
            env = {v: rng.getrandbits(64) for v in names}
            if interp(tl, env, 2**64 - 1) != interp(tr, env, 2**64 - 1):
                return "BUG", kind + ", interpreter disagrees"
        return kind, ""
    N = Nested(names)
    try:
        d = N.difference(tl, tr)
    except TooLarge:
        return classify_legacy(lhs, rhs, rng)
    except ValueError as e:
        return "outside", str(e)[:40]
    if not d:
        return confirmed("proved-nested" if N.opaque else "proved")
    if not N.opaque:
        # polynomial MBA and not identically equal (Theorem A): the fixed-width analysis of mbatool
        return classify_legacy(lhs, rhs, rng)
    verdict, info = check_remainder(N, d)
    if verdict == "unknown":
        v2, i2 = check_syntax(lhs, rhs, names)
        if v2 != "unknown": verdict, info = v2, i2
    if verdict == "equal":
        return confirmed("proved-automaton")
    if verdict == "different":
        wit, width = info
        mask = (1 << width) - 1
        if interp(tl, wit, mask) == interp(tr, wit, mask):
            return "BUG", "automaton witness does not check"
        return "DIFFERENT", f"at width {width}: {wit}"
    w = small_witness(tl, tr, names, rng)
    if w:
        return "DIFFERENT", f"at width {w[0]}: {w[1]}"
    return "unknown", str(info)[:60]

def run(path, limit=None, classify=None):
    classify = classify or globals()["classify"]
    rng = random.Random(0)
    counts = Counter(); notes = Counter(); examples = {}
    signal.signal(signal.SIGALRM, _alarm)
    with open(path, encoding="utf-8", errors="replace") as fh:
        for ln, line in enumerate(fh, 1):
            line = line.strip()
            if not line or line.startswith("#"): continue
            parts = line.split(",")
            if len(parts) < 2: continue
            signal.alarm(10)
            try:
                kind, note = classify(parts[0], parts[1], rng)
            except Timeout:
                kind, note = "skipped", "timeout (expression too large to expand)"
            except RecursionError:
                kind, note = "skipped", "too deep"
            finally:
                signal.alarm(0)
            counts[kind] += 1
            if kind in ("DIFFERENT", "width-only", "BUG", "unknown"):
                examples.setdefault(kind, []).append((ln, note))
            if kind in ("outside", "skipped"): notes[(kind, note)] += 1
            if limit and sum(counts.values()) >= limit: break
    return counts, notes, examples

if __name__ == "__main__":
    args = sys.argv[1:]
    legacy = "--legacy" in args
    for path in [a for a in args if a != "--legacy"]:
        counts, notes, examples = run(path, classify=classify_legacy if legacy else None)
        tot = sum(counts.values())
        print(f"{path.split('/')[-1]}: {tot} pairs  " + "  ".join(f"{k}={v}" for k, v in sorted(counts.items())), flush=True)
        for (kind, note), c in notes.most_common(3):
            print(f"      {kind}: {c} x {note}")
        for kind, ex in examples.items():
            for ln, note in ex[:3]:
                print(f"      {kind} line {ln}: {note}")
