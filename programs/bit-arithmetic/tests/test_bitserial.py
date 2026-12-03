"""Validation of bitserial.check and nested.equal against an independent interpreter."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import ast, itertools, random
from bitserial import check, check_normal, check_syntax
from nested import equal as nested_equal
from datasets_run import interp

random.seed(5)
V = ["x", "y"]

def rand_expr(depth, mult_free=True):
    if depth == 0 or random.random() < 0.2:
        return random.choice(V + ["1", "2", "3", "-1", "0"]) if random.random() < 0.85 else str(random.randrange(-4, 9))
    op = random.choice(["+", "-", "&", "|", "^", "~", "neg", "c*", "<<"] + ([] if mult_free else ["*"]))
    a = rand_expr(depth - 1, mult_free)
    if op == "~": return f"(~{a})"
    if op == "neg": return f"(-{a})"
    if op == "c*": return f"({random.randrange(-3, 6)}*{a})"
    if op == "<<": return f"({a}<<{random.randrange(0, 3)})"
    return f"({a}{op}{rand_expr(depth - 1, mult_free)})"

def same_up_to(e1, e2, n):
    t1, t2 = ast.parse(e1, mode="eval"), ast.parse(e2, mode="eval")
    mask = (1 << n) - 1
    for x, y in itertools.product(range(1 << n), repeat=2):
        if interp(t1, {"x": x, "y": y}, mask) != interp(t2, {"x": x, "y": y}, mask):
            return False
    return True

def variants(e):
    """rewrites that preserve the value at every width"""
    r = random.random()
    if r < 0.25: return f"(({e}) + (x&y) + (x|y) - x - y)"
    if r < 0.5:  return f"(-(~({e})) - 1)"
    if r < 0.75: return f"((({e})|y) + (({e})&y) - y)"
    return f"((({e})^x) + 2*(({e})&x) - x)"

def test_multiplication_free():
    eq = diff = unk = 0
    for trial in range(1500):
        e1 = rand_expr(3)
        e2 = variants(e1) if trial % 2 else rand_expr(3)
        verdict, info = check(e1, e2, V, max_states=50000)
        truth5 = same_up_to(e1, e2, 5)
        if verdict == "equal":
            assert truth5, (e1, e2); eq += 1
        elif verdict == "different":
            wit, width = info
            mask = (1 << width) - 1
            assert interp(ast.parse(e1, mode="eval"), wit, mask) != interp(ast.parse(e2, mode="eval"), wit, mask), (e1, e2, info)
            diff += 1
        else:
            unk += 1
        if trial % 2:
            assert verdict == "equal", (e1, e2, verdict, info)       # completeness on true identities
    print(f"  multiplication-free: {eq} equal (all confirmed exhaustively to 5 bits), {diff} different (witness confirmed), {unk} unknown")
    assert unk == 0

def test_with_products():
    """soundness when products are present: 'equal' must be true; nested.equal likewise"""
    eq = neq = 0
    for trial in range(600):
        e1 = rand_expr(3, mult_free=False)
        e2 = variants(e1) if trial % 2 else rand_expr(3, mult_free=False)
        truth = same_up_to(e1, e2, 4)
        v, _ = check(e1, e2, V, max_states=20000)
        if v == "equal": assert truth, (e1, e2); eq += 1
        if v == "different":                              # was "assert not truth"; a witness may now be wider than 4 bits
            wit, width = _
            mask = (1 << width) - 1
            assert interp(ast.parse(e1, mode="eval"), wit, mask) != interp(ast.parse(e2, mode="eval"), wit, mask), (e1, e2, _)
        try:
            ok, _ = nested_equal(e1, e2, V)
        except ValueError:
            ok = False
        if ok: assert truth, ("nested", e1, e2); neq += 1
    print(f"  with products: automaton proved {eq}, minterm abstraction proved {neq}; no unsound verdicts")

def test_two_machines_agree():
    """On multiplication-free input both automata are exact: the one compiled from the syntax and
    the one run on nested.py's normal form are independent implementations and must agree."""
    n = 0
    for trial in range(800):
        e1 = rand_expr(3)
        e2 = variants(e1) if trial % 2 else rand_expr(3)
        v1, i1 = check_normal(e1, e2, V, max_states=50000)
        v2, i2 = check_syntax(e1, e2, V, max_states=50000)
        assert v1 == v2 and v1 != "unknown", (e1, e2, v1, v2)
        if v1 == "different":
            assert i1[1] == i2[1], (e1, e2, i1, i2)          # both report the shortest width
        n += 1
    print(f"  normal-form automaton and syntax automaton agree on {n} multiplication-free pairs")

def test_witnesses_with_products():
    """with products a 'different' can only come from exact evaluation of a prefix: check every witness"""
    wit_ok = 0
    for trial in range(500):
        e1 = rand_expr(3, mult_free=False)
        e2 = rand_expr(3, mult_free=False) if trial % 2 else variants(e1).replace("x", "y", 1)
        v, info = check(e1, e2, V, max_states=20000)
        if v == "different":
            wit, width = info
            mask = (1 << width) - 1
            assert interp(ast.parse(e1, mode="eval"), wit, mask) != interp(ast.parse(e2, mode="eval"), wit, mask), (e1, e2, info)
            wit_ok += 1
        elif v == "equal":
            assert same_up_to(e1, e2, 4), (e1, e2)
    print(f"  with products: {wit_ok} counterexamples, all confirmed by the interpreter")

if __name__ == "__main__":
    test_multiplication_free(); test_with_products(); test_two_machines_agree(); test_witnesses_with_products(); print("all ok")
