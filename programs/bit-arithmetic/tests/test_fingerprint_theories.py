"""Differential checks for the exact comparison engines. Run with plain Python."""

from fractions import Fraction
from itertools import combinations_with_replacement, product
from pathlib import Path
from random import Random
import sys

TOPIC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOPIC / "tools"))
from rulecheck import ev, names_of, parse
from word_fingerprints import compare as words
from polynomial_probes import compare as polynomials
from digit_equivalence import compare as digit_compare
from weighted_equivalence import compare as automata


def word_checks():
    exprs = [
        "0",
        "-1",
        "x",
        "~x",
        "x&y",
        "x|y",
        "x^y",
        "x*(x-1)",
        "(x&y)+(x|y)",
        "x+y",
        "4*(x&~y)*(~x&y)",
        "(~(x & ~x))*(x | y)",
        "((~x)&y)*((~y)&x)*((~y)&x)",
    ]
    count = 0
    for a, b in combinations_with_replacement(exprs, 2):
        ta, tb = parse(a), parse(b)
        names = names_of(ta, tb)
        generic = words(a, b)
        for w in range(1, 5):
            expected = all(
                ev(ta, e, w) == ev(tb, e, w)
                for vs in product(range(1 << w), repeat=len(names))
                for e in [dict(zip(names, vs))]
            )
            r = words(a, b, w)
            assert r["equal"] == expected, (a, b, w)
            assert expected == (generic["equal"] or generic["width"] > w)
            if not expected:
                assert ev(ta, r["witness"], w) != ev(tb, r["witness"], w)
            count += 1
    # Inspect the last packed batch and a large source decomposable into small components.
    many = " & ".join(f"a{i}" for i in range(10))
    assert words(many, "0")["witness"] == dict.fromkeys((f"a{i}" for i in range(10)), 1)
    xor = "(" + "^".join(f"x{i}" for i in range(24)) + ")"
    assert words(f"({xor}+y)*y", f"{xor}*y+y*y")["equal"]
    # Partial joint images must never turn an unreachable difference into a counterexample.
    assert words("8*(x&y)*(x&~y)", "0", 4)["equal"]
    assert not words("8*(x&y)*(x&~y)", "0", 5)["equal"]
    return count


def modular_checks():
    exprs = [
        ("0", lambda x, y: 0),
        ("x*y", lambda x, y: x * y),
        ("x*x+x", lambda x, y: x * x + x),
        ("x+y", lambda x, y: x + y),
        ("x*(x-1)*(x-2)", lambda x, y: x * (x - 1) * (x - 2)),
        ("6*x*y", lambda x, y: 6 * x * y),
        ("(x+y)*(x-y)", lambda x, y: x * x - y * y),
    ]
    count = 0
    for (a, f), (b, g) in combinations_with_replacement(exprs, 2):
        for mod in [1, 2, 3, 4, 6, 8, 9, 12]:
            r = polynomials(a, b, mod)
            expected = all(
                (f(x, y) - g(x, y)) % mod == 0 for x, y in product(range(mod), repeat=2)
            )
            assert r["equal"] == expected
            if not expected:
                env = dict(x=0, y=0) | r["witness"]
                assert (f(**env) - g(**env)) % mod
            count += 1
    return count


def digit_checks(rng):
    count = 0
    for base in [2, 3, 4, 6]:
        for width in [1, 2]:
            m = base**width
            digits = list(product(range(base), repeat=2))

            def lift(table, x, y):
                return sum(
                    base**j
                    * table[(x // base**j) % base + base * ((y // base**j) % base)]
                    for j in range(width)
                )

            for _ in range(8):
                a = [rng.randrange(base) for _ in digits]
                b = [rng.randrange(base) for _ in digits]
                scale = rng.randrange(m) + 1
                spec = dict(
                    base=base,
                    arity=2,
                    width=width,
                    tables=dict(a=a, b=b),
                    lhs=f"{scale}*(a*a-b)",
                    rhs="0",
                )
                r = digit_compare(spec)

                def different(x, y):
                    return (scale * (lift(a, x, y) ** 2 - lift(b, x, y))) % m != 0

                assert r["equal"] == all(
                    not different(x, y) for x, y in product(range(m), repeat=2)
                )
                if not r["equal"]:
                    assert different(*r["witness"])
                count += 1
            tables = dict(
                x=[i % base for i in range(base**2)],
                y=[i // base for i in range(base**2)],
            )
            tables.update(
                lo=list(map(min, zip(tables["x"], tables["y"]))),
                hi=list(map(max, zip(tables["x"], tables["y"]))),
            )
            assert digit_compare(
                dict(
                    base=base,
                    arity=2,
                    width=width,
                    tables=tables,
                    lhs="lo+hi",
                    rhs="x+y",
                )
            )["equal"]
    return count


def path_sum(machine, word, p):
    # Independent semantics: sum every individual path, including accepting the empty string.
    total = 0
    for path in product(range(len(machine["initial"])), repeat=len(word) + 1):
        val = Fraction(machine["initial"][path[0]]) * Fraction(
            machine["final"][path[-1]]
        )
        for i, sym in enumerate(word):
            matrix = machine["transitions"].get(sym)
            if matrix is None:
                val = 0
                break
            val *= Fraction(matrix[path[i]][path[i + 1]])
        total += val
    return total if p is None else total.numerator * pow(total.denominator, -1, p) % p


def machine_checks(rng):
    count = 0
    for p in [None, 2, 3]:
        for trial in range(16):

            def machine(n):
                return dict(
                    initial=[1] + [0] * (n - 1),
                    final=[rng.randrange(-2, 3) for _ in range(n)],
                    transitions={
                        s: [[rng.randrange(-1, 2) for _ in range(n)] for _ in range(n)]
                        for s in "ab"
                    },
                )

            a = machine(2)
            b = a if trial % 3 == 0 else machine(2)
            r = automata(a, b, p)
            # Dimension of the difference representation is four: lengths through 3 suffice.
            witness = next(
                (
                    w
                    for n in range(4)
                    for w in product("ab", repeat=n)
                    if path_sum(a, w, p) != path_sum(b, w, p)
                ),
                None,
            )
            assert r["equal"] == (witness is None)
            if witness is not None:
                assert len(r["witness"]) == len(witness)
                assert path_sum(a, r["witness"], p) != path_sum(b, r["witness"], p)
            count += 1
    half = dict(initial=["1/2"], final=[2], transitions={"a": [["1/2"]]})
    same = dict(initial=[1], final=[1], transitions={"a": [["1/2"]], "b": [[0]]})
    assert automata(half, same)["equal"]
    assert automata(half, same, 3)["equal"]
    n = 24
    chain = dict(
        initial=[1] + [0] * (n - 1),
        final=[0] * (n - 1) + [1],
        transitions={"tick": [[int(j == i + 1) for j in range(n)] for i in range(n)]},
    )
    zero = dict(initial=[0], final=[0], transitions={})
    assert automata(chain, zero)["witness"] == ["tick"] * (n - 1)
    return count


def rejection_checks():
    for call in (
        lambda: words("x&3", "x"),
        lambda: polynomials("x", "0", 0),
        lambda: digit_compare(
            dict(
                base=3, arity=1, width=2, tables={"x": [0, 1, 2]}, lhs="x*x*x", rhs="x"
            )
        ),
        lambda: digit_compare(
            dict(base=3, arity=1, width=2, tables={"x": [0, 1, 3]}, lhs="x", rhs="0")
        ),
        lambda: automata({}, {}, 4),
        lambda: automata({"initial": [0], "final": [], "transitions": {}}, {}),
    ):
        try:
            call()
        except ValueError:
            continue
        raise AssertionError("invalid theorem hypothesis or data accepted")


if __name__ == "__main__":
    rejection_checks()
    rng = Random(20261203)
    print("word-width verdicts", word_checks())
    print("integer-modulus verdicts", modular_checks())
    print("digit rules versus exhaustive search", digit_checks(rng))
    print("weighted-machine pairs versus explicit path sums", machine_checks(rng))
