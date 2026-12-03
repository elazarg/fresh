"""lib/xorlin.py: the affine rule it relies on is proved by the automaton with xorlin switched off,
every "proved" is checked against an independent interpreter, and the masking instances behave as
expected (MASKING.md)."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "lib"))
sys.path.insert(0, str(HERE.parents[1] / "experiments" / "masking"))
import ast, itertools, random
import xorlin
from bitserial import check
from datasets_run import interp


def agree(e1, e2, names, small=(1, 2, 3), wide=(5, 8, 13, 64, 65), tries=150, seed=0, cap=1 << 12):
    t1, t2 = ast.parse(e1, mode="eval"), ast.parse(e2, mode="eval")
    for n in small:
        mask = (1 << n) - 1
        if (1 << (n * len(names))) <= cap:
            pts = itertools.product(range(1 << n), repeat=len(names))
        else:
            rng = random.Random(seed + n); pts = ([rng.getrandbits(n) for _ in names] for _ in range(tries))
        for vals in pts:
            env = dict(zip(names, vals))
            if interp(t1, env, mask) != interp(t2, env, mask):
                return (n, env)
    rng = random.Random(seed)
    for n in wide:
        mask = (1 << n) - 1
        for _ in range(tries):
            env = {v: rng.getrandbits(n) for v in names}
            if interp(t1, env, mask) != interp(t2, env, mask):
                return (n, env)
    return None


def test_affine_rule_proved_by_automaton():
    """the rule xorlin uses, proved independently of xorlin (bitserial automaton, xorlin off)"""
    rules = [("(x ^ (a ^ b)) - (a ^ b)", "((x ^ a) - a) ^ ((x ^ b) - b) ^ x"),
             ("(x ^ (a ^ b ^ c)) - (a ^ b ^ c)", "((x ^ a) - a) ^ ((x ^ b) - b) ^ ((x ^ c) - c)"),
             ("(x ^ 0) - 0", "x"),
             ("(x ^ a) + a", "~((~x ^ a) - a)")]
    for a, b in rules:
        assert check(a, b, ["x", "a", "b", "c"], xor_linear=False)[0] == "equal", (a, b)
        assert xorlin.prove(a, b), (a, b)
    assert not xorlin.prove(rules[0][0], rules[0][1], merge=False)      # the merge is what proves it


def test_known_non_identities_not_proved():
    for a, b in [("(x ^ (a ^ b)) - (a ^ b)", "((x ^ a) - a) ^ ((x ^ b) - b)"),
                 ("(x ^ a) - a", "x"), ("x + y", "x ^ y"), ("(x ^ a) - a", "(x ^ a) + a"),
                 ("x & (x | y)", "x ^ y")]:
        assert not xorlin.prove(a, b), (a, b)


def rand_masked(rng, names, depth):
    """random XOR/Psi-heavy expressions"""
    if depth == 0 or rng.random() < 0.15:
        return rng.choice(names + ["0", "-1", "1"]) if rng.random() < 0.9 else str(rng.randrange(-3, 5))
    op = rng.choice(["^", "^", "psi", "phi", "+", "-", "&", "|", "~", "*2"])
    a = rand_masked(rng, names, depth - 1)
    if op == "~": return f"(~{a})"
    if op == "*2": return f"({a} << 1)"
    b = rand_masked(rng, names, depth - 1)
    if op == "psi": return f"(({a} ^ {b}) - {b})"
    if op == "phi": return f"(({a} ^ {b}) + {b})"
    return f"({a} {op} {b})"


def rewrite(rng, e, names):
    """value-preserving rewrites (true at every width) and mutants (usually false)"""
    a, b = rng.sample(names, 2)
    r = rng.randrange(7)
    if r == 0: return f"((({e}) ^ {a}) ^ {a})", True
    if r == 1: return f"(((({e}) ^ {a}) ^ {b}) - ({a} ^ {b})) ^ (((({e}) ^ {a}) ^ {b}) - {a}) ^ (((({e}) ^ {a}) ^ {b}) - {b}) ^ (0 - 0)", None
    if r == 2: return f"(-(~({e})) - 1)", True
    if r == 3: return f"(((({e}) ^ ({a} ^ {b})) - ({a} ^ {b})))", None
    if r == 4: return f"(((({e}) ^ {a}) - {a}) ^ ((({e}) ^ {b}) - {b}) ^ ({e}))", None
    if r == 5: return f"((({e}) ^ {a}) + 2*(({e}) & {a}) - {a})", True
    return f"((({e}) ^ {a}) - {a})", None


def test_no_false_proofs_random():
    rng = random.Random(11)
    names = ["x", "y", "z", "w"]
    proved = mutated_proved = 0
    for trial in range(1200):
        e = rand_masked(rng, names, rng.randrange(1, 5))
        e2, _ = rewrite(rng, e, names)
        if rng.random() < 0.5:                              # compare against a split-mask form of itself
            a, b = rng.sample(names, 2)
            e  = f"(({e}) ^ ({a} ^ {b})) - ({a} ^ {b})"
            e2 = f"((({e2}) ^ {a}) - {a}) ^ ((({e2}) ^ {b}) - {b}) ^ ({e2})" if rng.random() < 0.7 else \
                 f"((({e2}) ^ {a}) - {a}) ^ ((({e2}) ^ {b}) - {b})"
        try:
            ok = xorlin.prove(e, e2)
        except ValueError:
            continue
        if ok:
            proved += 1
            bad = agree(e, e2, names, seed=trial)
            assert bad is None, ("FALSE PROOF", e, e2, bad)
    assert proved > 100, proved
    print(f"  {proved} random pairs proved, every one confirmed by the independent interpreter")


def test_masking_instances():
    import instances as INS
    proved = 0
    for I in INS.all_instances(max_order=5):
        if I.family in ("width",):
            continue
        ok = xorlin.prove(I.lhs, I.rhs)
        if I.expect == "false":
            assert not ok, I.name
        elif I.family in ("core", "affine", "step", "full"):
            assert ok, I.name
        if ok:
            proved += 1
            bad = agree(I.lhs, I.rhs, I.vars, small=(1, 2), tries=40, seed=proved, cap=1 << 10)
            assert bad is None, (I.name, bad)
    print(f"  {proved} masking identities proved by the xor-linear normal form")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            print(name); fn()
    print("all ok")
