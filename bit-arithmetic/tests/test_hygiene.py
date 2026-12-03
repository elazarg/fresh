"""Regressions for the two soundness bugs found by Codex's review (2026-11-26):
placeholder names colliding with input variables, and unverified 'stepwise' outputs."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import ast, random
import simplify, nested
from mbatool import MBA
from datasets_run import interp

def differs_somewhere(e1, e2, names, widths=(1, 2, 3, 65), tries=400, seed=0):
    rng = random.Random(seed)
    t1, t2 = ast.parse(e1, mode="eval"), ast.parse(e2, mode="eval")
    for w in widths:
        mask = (1 << w) - 1
        for _ in range(tries):
            env = {v: rng.getrandbits(w) for v in names}
            if interp(t1, env, mask) != interp(t2, env, mask):
                return True
    return False

def test_codex_counterexamples():
    e = "18446744073709551616*((x+y)&g0_)"
    for oracle in (True, False):
        simplify.USE_ORACLE = oracle
        r = simplify.simplify(e, 2)
        assert r["verified"] != "stepwise"
        assert not differs_somewhere(e, r["output"], ["x", "y", "g0_"]), r      # was wrong at width 65
    simplify.USE_ORACLE = True
    assert differs_somewhere(e, "18446744073709551616*(x + y)", ["x", "y", "g0_"])   # the old wrong output
    assert nested.legacy_equal("(x+y)&u0_", "x+y", ["u0_", "x", "y"])[0] is False
    assert nested.equal("(x+y)&u0_", "x+y", ["u0_", "x", "y"])[0] is False

def test_placeholder_named_variables():
    """inputs whose variables are called like the internal placeholders"""
    rng = random.Random(3)
    names = ["g0_", "u0_", "g1_", "u1_"]
    shapes = ["(({a}+{b})&{c})*(({a}+{b})|{c}) + (({a}+{b})&~{c})*(~({a}+{b})&{c})",
              "(({a}*{b})^{c}) + 2*(({a}*{b})&{c})",
              "(({a}+{b})&{c}) + (({a}+{b})|{c}) - {c}",
              "4*(({a}+3*{b})&{c}) - (({a}+3*{b})&{d})",
              "(({a}-{b})|{c}) - (~({a}-{b})&{c})"]
    n = 0
    for sh in shapes:
        for _ in range(8):
            a, b, c, d = rng.sample(names, 4)
            e = sh.format(a=a, b=b, c=c, d=d)
            r = simplify.simplify(e, 5)
            assert r["verified"] in ("identity", "minterm", "nested", "automaton"), r
            assert not differs_somewhere(e, r["output"], names, seed=n), (e, r)
            n += 1
    print(f"  {n} expressions over placeholder-named variables: outputs agree with inputs at widths 1, 2, 3, 65")

def test_duplicate_variables_rejected():
    try:
        MBA(["x", "x"])
    except ValueError:
        return
    raise AssertionError("duplicate variable names must be rejected")

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            print(name); fn()
    print("all ok")
