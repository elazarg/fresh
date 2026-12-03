"""Validation of the normaliser of nested.py and of the automaton built on it (bitserial.NormalMachine).

    python test_nested.py                 # self-contained, about 80 s of CPU
    python -I test_nested.py FILE ...     # additionally: mutation test on benchmark files (parsed, never eval'ed)

What is checked, always against the independent interpreter datasets_run.interp:
  * semantics:    the normal form of a random expression evaluates to the value of the expression;
  * soundness:    "equal" is never returned for a pair that differs on some small word
                  (random pairs, rewritten pairs, and NEAR MISSES: a true identity with one node changed);
  * witnesses:    every "different" comes with inputs on which the two sides really differ;
  * completeness where it is claimed: polynomial MBA (agreement with mbatool, Theorem A),
                  node-by-node obfuscations (every operator replaced by an MBA identity of its
                  arguments), everything the first implementation (LegacyNested) proved.
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import ast, os, random, re, sys
from mbatool import equivalent
from nested import Nested, equal, legacy_equal, b_valid, TooLarge
from bitserial import check, saturated_basis
from datasets_run import interp

R = random.Random(11)

# ---------------------------------------------------------------- generators

def rand_tree(depth, V, consts=True, ops="+-*&|^~n"):
    """random expression; n = unary minus"""
    if depth == 0 or R.random() < 0.15:
        if consts and R.random() < 0.12:
            return str(R.choice([1, 2, 3, -1, 0, 5, -2]))
        return R.choice(V)
    op = R.choice(ops)
    a = rand_tree(depth - 1, V, consts, ops)
    if op == "~": return f"(~{a})"
    if op == "n": return f"(-{a})"
    return f"({a}{op}{rand_tree(depth - 1, V, consts, ops)})"

# identities of the kind obfuscators apply to one operator; A, B stand for the (rewritten) arguments
RULES = {
    ast.Add:    ["(A^B)+2*(A&B)", "(A|B)+(A&B)", "2*(A|B)-(A^B)", "A-~B-1", "(A^~B)+2*(A|B)+1", "(A-~B)-1"],
    ast.Sub:    ["A+~B+1", "(A^-B)+2*(A&-B)", "(A&~B)-(~A&B)", "2*(A&~B)-(A^B)", "(A^B)-2*(~A&B)", "A+(-B)"],
    ast.Mult:   ["(A&B)*(A|B)+(A&~B)*(~A&B)", "(A|B)*(A&B)+(~A&B)*(A&~B)"],
    ast.BitXor: ["(A|B)-(A&B)", "A+B-2*(A&B)", "(A&~B)|(~A&B)", "(A|B)&~(A&B)", "2*(A|B)-A-B"],
    ast.BitAnd: ["(A|B)-(A^B)", "(~A|B)-~A", "A+B-(A|B)", "~(~A|~B)", "(A+B-(A^B))-(A&B)"],
    ast.BitOr:  ["(A&~B)+B", "(A^B)+(A&B)", "A+B-(A&B)", "~(~A&~B)", "(A^B)|(A&B)"],
    ast.Invert: ["-A-1", "(-A)-1", "~A"],
    ast.USub:   ["~A+1", "~(A-1)", "0-A"],
}

def obfuscate(node, p=0.8):
    """rewrite every operator node (with probability p) by an identity applied to its rewritten arguments"""
    if isinstance(node, ast.Expression): return obfuscate(node.body, p)
    if isinstance(node, (ast.Name, ast.Constant)): return ast.unparse(node)
    if isinstance(node, ast.UnaryOp):
        a = obfuscate(node.operand, p)
        rule = R.choice(RULES[type(node.op)]) if R.random() < p else {ast.Invert: "~A", ast.USub: "-A"}[type(node.op)]
        return "(" + rule.replace("A", f"({a})") + ")"
    a, b = obfuscate(node.left, p), obfuscate(node.right, p)
    plain = {ast.Add: "A+B", ast.Sub: "A-B", ast.Mult: "A*B", ast.BitXor: "A^B", ast.BitAnd: "A&B", ast.BitOr: "A|B"}
    rule = R.choice(RULES[type(node.op)]) if R.random() < p else plain[type(node.op)]
    return "(" + re.sub("[AB]", lambda m: f"({a})" if m.group() == "A" else f"({b})", rule) + ")"

BINOPS = [ast.Add, ast.Sub, ast.Mult, ast.BitAnd, ast.BitOr, ast.BitXor]

def mutate(expr, V):
    """change exactly one node of the expression: an operator, a variable, a constant, or drop a unary"""
    tree = ast.parse(expr, mode="eval")
    nodes = [n for n in ast.walk(tree) if isinstance(n, (ast.BinOp, ast.Name, ast.Constant, ast.UnaryOp))]
    for _ in range(20):
        n = R.choice(nodes)
        if isinstance(n, ast.BinOp) and type(n.op) in BINOPS:
            n.op = R.choice([o for o in BINOPS if o is not type(n.op)])()
        elif isinstance(n, ast.Name) and len(V) > 1:
            n.id = R.choice([v for v in V if v != n.id])
        elif isinstance(n, ast.Constant):
            n.value = n.value + R.choice([-1, 1])
        elif isinstance(n, ast.UnaryOp):
            n.op = ast.USub() if isinstance(n.op, ast.Invert) else ast.Invert()
        else:
            continue
        return ast.unparse(tree)
    return ast.unparse(tree)

def find_difference(e1, e2, V, budget=4096, samples=40):
    """(width, env) on which the two expressions differ, searching all inputs at small widths and
    random inputs at widths 5, 8, 16, 64; None if none is found"""
    t1, t2 = ast.parse(e1, mode="eval"), ast.parse(e2, mode="eval")
    k = len(V)
    for n in range(1, 13):
        if 1 << (n * k) > budget: break
        mask = (1 << n) - 1
        for code in range(1 << (n * k)):
            env = {v: (code >> (n * i)) & mask for i, v in enumerate(V)}
            if interp(t1, env, mask) != interp(t2, env, mask):
                return n, env
    for n in (5, 8, 16, 64):
        mask = (1 << n) - 1
        for _ in range(samples):
            env = {v: R.getrandbits(n) for v in V}
            if interp(t1, env, mask) != interp(t2, env, mask):
                return n, env
    return None

def verdicts(e1, e2, V, max_states=20000):
    """(normal form says equal, automaton verdict, info); size caps count as 'unknown'"""
    try:
        ok, _ = equal(e1, e2, V)
    except ValueError:
        ok = False
    v, info = check(e1, e2, V, max_states=max_states)
    if ok: assert v == "equal", (e1, e2)
    return ok, v, info

def assert_sound(e1, e2, V, ok, v, info, **kw):
    """the two soundness obligations: no false 'equal', no false witness"""
    if ok or v == "equal":
        bad = find_difference(e1, e2, V, **kw)
        assert bad is None, ("UNSOUND equal", e1, e2, bad)
    if v == "different":
        wit, width = info
        mask = (1 << width) - 1
        assert interp(ast.parse(e1, mode="eval"), wit, mask) != interp(ast.parse(e2, mode="eval"), wit, mask), ("bad witness", e1, e2, info)


# ---------------------------------------------------------------- tests

def test_examples():
    V = ["a", "b", "c", "d"]
    # NOTES.md, open point 5 / line 3 of qsynth_ea: (u|a) + E' with E' = -u written out
    u = "(~((a ^ ~d) + 2*(a|d) + 1))"
    assert equal(f"({u} | a) + ((a ^ ~d) + 2*(a|d) + 1) + 1", f"~{u} & a", V)[0]
    ok, N = equal(f"({u} | a) + ((a ^ ~d) + 2*(a|d) + 1) + 1", "(a+d) & a", V)
    assert ok and len(N.opaque) == 1                       # a+d and ~(a+d) are one atom
    # the same number written as a polynomial of another atom is the same atom
    e = "(c & (b+c))*(c | (b+c)) + (c & ~(b+c))*(~c & (b+c))"
    ok, N = equal(f"(~c & ~({e})) + ({e})", "~c | (c*(b+c))", V)
    assert ok and len(N.opaque) == 2
    # recognition needs the coefficient search: (u|a) - E + (u&c) is the bitwise function (~u&a) + (u&c)
    assert equal("(((a+b)|a) - (a+b) + ((a+b)&c)) ^ d", "((~(a+b)&a) | ((a+b)&c)) ^ d", V)[0]
    assert len(equal("(((a+b)|a) - (a+b) + ((a+b)&c)) ^ d", "0", V)[1].opaque) == 1
    # two opaque atoms in one recognition, one of them defined through the other
    f = "((a+b)&c) + d*d"
    ok, N = equal(f"((({f})|a) - ({f}) + ((a+b) & ~a)) & b", f"((a & ~({f})) | ((a+b) & ~a)) & b", V)
    assert ok and len(N.opaque) == 2 and N.searches >= 1
    # not provable and not true
    for bad in [("(a+b)&c", "a&c"), ("(a*b)&c", "(a&b)&c"), ("(a+b)|c", "(a|c)+(b|c)"), ("(a*a)&b", "a&b")]:
        ok, v, info = verdicts(*bad, V)
        assert not ok and v != "equal", bad
        assert find_difference(*bad, V)
    print("  examples ok")

def test_normal_form_semantics():
    """N(e), evaluated with the atoms computed from their definitions, is the value of e"""
    n_atoms = 0
    for trial in range(1500):
        V = ["x", "y", "z"][:R.choice([2, 3])]
        e = rand_tree(R.choice([3, 4, 5]), V)
        N = Nested(V)
        try:
            p = N.normal_form(e)
        except TooLarge:
            continue
        n_atoms += len(N.opaque)
        t = ast.parse(e, mode="eval")
        for n in (1, 2, 3, 7, 64):
            for _ in range(6):
                env = {v: R.getrandbits(n) for v in V}
                assert N.evaluate(p, env, n) == interp(t, env, (1 << n) - 1), (e, env, n)
    print(f"  normal form = value on 1500 random expressions ({n_atoms} opaque atoms created)")

def test_polynomial_fragment_exact():
    """without bitwise-over-arithmetic nesting the normal form is a decision procedure (Theorem A):
    it must agree with mbatool in both directions"""
    V = ["x", "y"]
    agree = eq = 0
    for trial in range(1500):
        def poly_mba(d):
            if d == 0 or R.random() < 0.2:
                return rand_tree(2, V, consts=False, ops="&|^~")
            op = R.choice("+-*")
            return f"({poly_mba(d-1)}{op}{poly_mba(d-1)})"
        e1 = poly_mba(2)
        e2 = obfuscate(ast.parse(e1, mode="eval"), 0.5) if trial % 2 else poly_mba(2)
        try:
            truth = equivalent(e1, e2, V)
        except ValueError:
            continue                                         # obfuscation left the polynomial fragment
        ok, N = equal(e1, e2, V)
        assert ok == truth, (e1, e2)
        assert not N.opaque
        agree += 1; eq += ok
    print(f"  polynomial MBA: agrees with mbatool on {agree} pairs ({eq} equal)")

def test_dominates_legacy():
    """everything the first implementation proved is still proved"""
    V = ["x", "y"]
    both = new_only = 0
    for trial in range(700):
        e1 = rand_tree(3, V)
        e2 = obfuscate(ast.parse(e1, mode="eval"), 0.6) if trial % 3 else rand_tree(3, V)
        try:
            old, _ = legacy_equal(e1, e2, V)
        except ValueError:
            old = False
        try:
            new, _ = equal(e1, e2, V)
        except ValueError:
            new = False
        assert new or not old, (e1, e2)
        both += old; new_only += new and not old
    print(f"  legacy proved {both}, the normaliser proves those and {new_only} more")

def test_obfuscation_and_near_misses():
    """node-by-node obfuscation is always proved; one changed node is never called equal unless it is"""
    proved = mut_equal = mut_diff = mut_unknown = 0
    for trial in range(600):
        V = ["a", "b", "c"][:R.choice([2, 2, 3])]
        gt = rand_tree(R.choice([2, 3, 4]), V)
        obf = obfuscate(ast.parse(gt, mode="eval"))
        try:
            ok, N = equal(obf, gt, V)
        except TooLarge:
            continue
        assert ok, ("obfuscation not proved", gt, obf)
        proved += 1
        if trial < 40:
            assert find_difference(obf, gt, V) is None
        for _ in range(2):
            m = mutate(obf, V)
            ok, v, info = verdicts(m, gt, V, max_states=5000)
            assert_sound(m, gt, V, ok, v, info, budget=512 if len(V) == 3 else 256, samples=8)   # all inputs up to 3 resp. 4 bits
            mut_equal += v == "equal"; mut_diff += v == "different"; mut_unknown += v == "unknown"
    print(f"  {proved} obfuscated pairs all proved; near misses: {mut_equal} still equal (confirmed), "
          f"{mut_diff} refuted with a checked witness, {mut_unknown} unknown")

def test_random_pairs_sound():
    """arbitrary nesting with products and constants: no false 'equal', no false witness"""
    eq = diff = unk = 0
    for trial in range(900):
        V = ["x", "y"]
        e1 = rand_tree(R.choice([2, 3, 4]), V)
        r = trial % 3
        e2 = rand_tree(R.choice([2, 3]), V) if r == 0 else mutate(e1, V) if r == 1 else mutate(obfuscate(ast.parse(e1, mode="eval"), 0.4), V)
        ok, v, info = verdicts(e1, e2, V, max_states=5000)
        assert_sound(e1, e2, V, ok, v, info, budget=1024, samples=15)
        eq += v == "equal"; diff += v == "different"; unk += v == "unknown"
    print(f"  random and mutated pairs: {eq} equal (confirmed), {diff} different (witness checked), {unk} unknown")

def test_recognition_verified():
    """every bitwise function returned by the recognition is a truth table whose N-form is the value"""
    seen = 0
    for trial in range(400):
        V = ["x", "y", "z"]
        N = Nested(V)
        try:
            for _ in range(3):
                N.normal_form(rand_tree(4, V))
        except TooLarge:
            continue
        for key, f in N.lookup.items():
            assert b_valid(f) and frozenset(N.number(f).items()) == key
            seen += 1
    print(f"  {seen} recognised values re-verified")

def test_saturated_basis():
    for trial in range(300):
        cols = list(range(R.choice([2, 3, 5, 8])))
        vecs = [{c: R.randrange(-6, 7) for c in cols if R.random() < 0.7} for _ in range(R.choice([1, 2, 3, 5]))]
        vecs = [{c: x for c, x in v.items() if x} for v in vecs]
        basis, co = saturated_basis(vecs)
        for v, cf in zip(vecs, co):
            rec = {}
            for j, c in cf.items():
                for m, x in basis[j].items(): rec[m] = rec.get(m, 0) + c * x
            assert {m: x for m, x in rec.items() if x} == v
        # saturated: the basis is unimodular-extendable, so its reduction mod 2 has full rank
        rows = [sum((b.get(c, 0) & 1) << c for c in cols) for b in basis]
        rank = 0
        for c in cols:
            piv = next((r for r in rows if (r >> c) & 1), None)
            if piv is None: continue
            rows = [r ^ piv if (r >> c) & 1 and r is not piv else r for r in rows]
            rows.remove(piv); rank += 1
        assert rank == len(basis), (vecs, basis)
    basis, co = saturated_basis([{"m": 6}, {"m": 4}])
    assert len(basis) == 1 and abs(basis[0]["m"]) == 1
    print("  saturated lattice bases ok")

def test_automaton_on_products():
    """what the automaton adds once products are present, and what it must not claim"""
    V = ["x", "y", "z"]
    # equal numbers under different bitwise contexts: normal form alone
    assert check("((x*y + z) & x) ^ (x*y)", "(((x&y)*(x|y)+(x&~y)*(~x&y) + z) & x) ^ (y*x)", V)[0] == "equal"
    # carry reasoning around an opaque product: exact in the linear part, product = one stream
    assert check("((x*y) + z) ^ z", "(((x*y) ^ z) + 2*((x*y) & z)) ^ z", V)[0] == "equal"
    assert check("(2*x*y + (z|1)) & 1", "1", V)[0] == "equal"
    assert check("(2*x*y + 1) & 1", "1", V)[0] == "equal"
    assert check("((x*y)+(x*y)) & (z&~z)", "0", V)[0] == "equal"
    # linear dependencies between different products are kept (saturated lattice of the nonlinear parts)
    assert check("((x*y + x*z) & z) + ((x*(y+z)) | z)", "x*y + x*z + z", V)[0] == "equal"
    assert check("(x*y + x*z + y*z) ^ (x*y)", "((x*z + y*z) + (x*y)) ^ (x*y)", V)[0] == "equal"
    assert check("(3*x*y) & (x*y)", "((x*y) + 2*(x*y)) & (y*x)", V)[0] == "equal"
    # exact low bits of products (prefix): parity and squares
    assert check("(x*y) & 1", "x & y & 1", V)[0] == "equal"
    assert check("(x*x + x) & 1", "0", V)[0] == "equal"
    assert check("(x*x) & 2", "0", V)[0] == "equal"
    assert check("((x&~y)*(y&~x)) & 1", "0", V)[0] == "equal"
    assert check("(x*(x+1)*(x+2)) & 1", "0", V)[0] == "equal"
    # false statements about products: refuted exactly by the prefix, never 'equal'
    for a, b in [("(x*y) & 1", "x & 1"), ("(x*x) & 4", "0"), ("(x*y) & 2", "(x&y) & 2"), ("(x*x) & 1", "0")]:
        v, info = check(a, b, V)
        assert v == "different", (a, b, v)
        wit, width = info
        assert interp(ast.parse(a, mode="eval"), wit, (1 << width) - 1) != interp(ast.parse(b, mode="eval"), wit, (1 << width) - 1)
    # exact evaluation over Z refutes without any enumeration, at the smallest width it finds
    for a, b in [("(x*y*z + (x&y)) ^ z", "(x*y*z + (x|y)) ^ z"), ("((x*y) | z) + 3*x", "((y*x) | z) + 3*x + 64*(x&y&z)")]:
        v, info = check(a, b, V)
        assert v == "different", (a, b, v)
        wit, width = info
        assert interp(ast.parse(a, mode="eval"), wit, (1 << width) - 1) != interp(ast.parse(b, mode="eval"), wit, (1 << width) - 1)
    # a factor of a product that vanishes, or two factors that agree, only by a carry argument:
    # found as a linear relation between AND-monomials, verified by the automaton, then used as a rewrite rule
    assert not equal("x * ((y & (y+y) & -y) + z)", "x*z", V)[0]                       # not in the ideal of the definitions
    assert check("x * ((y & (y+y) & -y) + z)", "x*z", V)[0] == "equal"
    assert check("((y & (y+y) & -y) * x) & z", "0", V)[0] == "equal"                  # the relation sits inside an atom definition
    assert check("(x*(y & (y+y)) + z) ^ (x*((y+y) & -(-y)))", "(x*((y+y)&y) + z) ^ (x*(y & (y+y)))", V)[0] == "equal"
    assert check("(((x+y)&~(x+y+1)) * (x+z)) | y", "((x+y) & ~(x+y+1)) * (z+x) | y", V)[0] == "equal"
    # TRUE at every width (as far as exhaustive search to 12 input bits can tell), but the reason is a
    # property of product bits at unbounded positions: the answer must be 'unknown', never 'different'
    # (see GAP.md, "what remains undecided": valuation of a product, masked factors, zero divisors)
    for a, b in [("(x*x) & ((x & -x) - 1)", "0"),                # x*x is 0 below the lowest set bit of x
                 ("(x*y) & ((x & -x) - 1)", "0"),
                 ("((x*y) & -(x*y)) & ((x & -x) - 1)", "0"),
                 ("(x&1)*(x&1)", "x&1"),                         # a factor confined by a constant mask
                 ("(x&2)*(x&2)", "2*(x&2)"),
                 ("(x & ~(x+1)) * (1 + (x & (x+1)) - (x & (x+2)))", "0"),   # for every x one of the two factors is 0
                 ("(x*y) | (x & -x)", "((x*y) ^ (x & -x)) + ((x*y) & (x & -x))")]:   # control: plain polynomial, equal
        v, info = check(a, b, V)
        assert find_difference(a, b, V, budget=1 << 12) is None
        if "^" in a + b: assert v == "equal", (a, v)
        else: assert v == "unknown", (a, b, v, info)
    print("  automaton with products ok")

def test_mutated_benchmark(path, every=1, per_line=2):
    """near misses of real benchmark lines (text is parsed only): change one node of the obfuscated side"""
    eq = diff = unk = lines = 0
    with open(path, encoding="utf-8", errors="replace") as fh:
        for ln, line in enumerate(fh, 1):
            line = line.strip()
            if not line or line.startswith("#") or ln % every: continue
            parts = line.split(",")
            if len(parts) < 2: continue
            V = sorted(set(re.findall(r"[A-Za-z_]\w*", parts[0] + " " + parts[1])))
            try:
                assert equal(parts[0], parts[1], V)[0], ln
            except TooLarge:
                continue
            lines += 1
            for _ in range(per_line):
                m = mutate(parts[0], V)
                ok, v, info = verdicts(m, parts[1], V, max_states=3000)
                assert_sound(m, parts[1], V, ok, v, info, budget=1 << 10, samples=6)
                eq += v == "equal"; diff += v == "different"; unk += v == "unknown"
    print(f"  {os.path.basename(path)}: {lines} lines proved; {per_line} near misses each: {eq} equal (confirmed), "
          f"{diff} refuted (witness checked), {unk} unknown")

if __name__ == "__main__":
    files = sys.argv[1:]
    for name, fn in list(globals().items()):
        if name.startswith("test_") and name != "test_mutated_benchmark":
            print(name); fn()
    for f in files:
        print("test_mutated_benchmark"); test_mutated_benchmark(f)
    print("all ok")
