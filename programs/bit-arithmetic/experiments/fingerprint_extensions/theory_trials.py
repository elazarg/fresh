"""Replay external workloads and retain the useful decisions and coverage counts."""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import sys

TOPIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(TOPIC / "tools"))
from rulecheck import names_of, parse
from rules_external import ruler_expr, sexp
from word_fingerprints import compare as word_compare
from polynomial_probes import compare as poly_compare, OutsideFragment
import weighted_equivalence
import digit_equivalence


def expression(s):
    return ruler_expr(sexp(s.replace("(", " ( ").replace(")", " ) ").split()))


def replay(cache, width):
    data = json.loads((cache / f"stock{width}.json").read_text())
    tally, methods = Counter(), Counter()
    examples = {}
    total_ns = covered_ns = 0
    for lhs, rhs, z3, nanos in data["queries"]:
        total_ns += int(nanos)
        try:
            a, b = expression(lhs), expression(rhs)
        except ValueError:
            tally["outside_translation"] += 1
            continue
        try:
            result = word_compare(a, b, width)
        except OutsideFragment:
            tally["outside_checker"] += 1
            continue
        assert z3 == "Unknown" or result["equal"] == (z3 == "Unsat"), (
            lhs,
            rhs,
            z3,
            result,
        )
        covered_ns += int(nanos)
        tally[z3] += 1
        name = result["method"]
        methods[name] += 1
        examples.setdefault(name, [lhs, rhs, result])
        ta, tb = parse(a), parse(b)
        if result.get("atoms", 1000) < len(names_of(ta, tb)):
            tally["fewer_atoms_than_source_words"] += 1
    tally.setdefault("fewer_atoms_than_source_words", 0)
    return dict(
        rules=data["count"],
        solver_queries=len(data["queries"]),
        outcomes=tally,
        methods=methods,
        examples=examples,
        all_z3_check_ns=total_ns,
        covered_z3_check_ns=covered_ns,
    )


def carry_pair(mutate=False):
    left = dict(initial=[1, 0], final=[0, 1], transitions={})
    right = dict(initial=[1, 0], final=[0, 1], transitions={})
    for a, b in product(range(2), repeat=2):
        symbol = f"{a}{b}"
        left["transitions"][symbol] = [
            [int((a + b + c) // 2 == j) for j in range(2)] for c in range(2)
        ]
        right["transitions"][symbol] = [[1, 0 if mutate else a * b], [0, a ^ b]]
    return dict(left=left, right=right)


def debiaser_pair(mark_kept_bits):
    """Probability of each sequence of observations from disjoint pairs of a stationary binary source."""

    def observer(a, b):
        transition = ((1 - a, a), (b, 1 - b))
        matrices = {}
        for previous, x, y in product(range(2), repeat=3):
            label = "discard" if x == y else f"keep{x}" if mark_kept_bits else "keep"
            matrix = matrices.setdefault(label, [[0, 0], [0, 0]])
            matrix[previous][y] += transition[previous][x] * transition[x][y]
        return dict(
            initial=[b / (a + b), a / (a + b)], final=[1, 1], transitions=matrices
        )

    return dict(
        left=observer(Fraction(1, 4), Fraction(3, 4)),
        right=observer(Fraction(3, 8), Fraction(3, 8)),
    )


def trials(cache):
    ruler = {w: replay(cache, w) for w in [4, 32]}
    covered = Counter()
    for row in map(
        json.loads, (TOPIC / "out/cvc5_rare_bv.jsonl").read_text().splitlines()
    ):
        result = word_compare(row["lhs"], row["rhs"])
        assert result["equal"]
        covered[result["method"]] += 1
    corpus = map(json.loads, (TOPIC / "out/masking.jsonl").read_text().splitlines())
    sharing = next(r for r in corpus if r["name"] == "Arith-mul-shares")
    mods = [2, 9, 12, 257, 2**64]
    poly = {m: poly_compare(sharing["lhs"], sharing["rhs"], m) for m in mods}
    assert all(r["equal"] and r["probes"] == 4 for r in poly.values())
    # 32 input words in four independent components; each component is an XOR of eight words.
    a, b, c, d = [
        "(" + "^".join(f"x{i}" for i in range(start, start + 8)) + ")"
        for start in range(0, 32, 8)
    ]
    lhs = f"({a}+{b})*({c}+{d})"
    rhs = f"{a}*{c}+{a}*{d}+{b}*{c}+{b}*{d}"
    many = word_compare(lhs, rhs, 64)
    mutant = word_compare(lhs, f"{rhs}-{b}*{d}", 64)
    assert many["equal"] and many["probes"] == 4 and not mutant["equal"]
    digits = {}
    for base in (2, 3, 4, 6, 10):
        width = 4
        spec = dict(
            base=base,
            arity=2,
            width=width,
            tables={
                "a": [int(i == 1) for i in range(base**2)],
                "b": [int(i == base) for i in range(base**2)],
            },
            lhs=f"{base ** (width - 1)}*a*b",
            rhs="0",
        )
        ok = digit_equivalence.compare(spec)
        bad = digit_equivalence.compare(dict(spec, lhs=f"{base ** (width - 2)}*a*b"))
        assert ok["equal"] and not bad["equal"]
        digits[base] = dict(accepted=ok, mutant=bad)
    automata = {}
    for field in (None, 2, 3, 7):

        def check(pair):
            return weighted_equivalence.compare(pair["left"], pair["right"], field)

        same, diff = check(carry_pair()), check(carry_pair(True))
        assert same["equal"] and not diff["equal"] and diff["witness"] == ["11"]
        automata[str(field or "Q")] = dict(accepted=same, mutant=diff)
    observers = {}
    for tagged in (False, True):
        pair = debiaser_pair(tagged)
        verdict = weighted_equivalence.compare(pair["left"], pair["right"])
        assert verdict["equal"] == (not tagged)
        observers["marked_keeps" if tagged else "timing_only"] = verdict
    return dict(
        stock_ruler=ruler,
        cvc5=covered,
        multiplication_of_shares=poly,
        many_word_case=many,
        many_word_mutant=mutant,
        digits=digits,
        carry_automata=automata,
        debiaser=observers,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=TOPIC / "external/theory-trials")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.write_text(json.dumps(trials(args.cache), indent=2) + "\n")
