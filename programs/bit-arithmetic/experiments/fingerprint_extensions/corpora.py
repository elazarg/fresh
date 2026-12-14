"""Check the width oracle against saved corpora and guarded Alive rewrites."""
import argparse
import ast
from collections import Counter
from dataclasses import asdict
from itertools import product
import json
from pathlib import Path
import re
import sys
import tempfile
from time import perf_counter

from width_profile import low_mask_profile, profile
TOPIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(TOPIC / "tools"))
from rulecheck import ev, parse, to_z3
from rules_external import alive_operand, read_alive, split_top
import z3


def read(name):
    with (TOPIC / "out" / (name + ".jsonl")).open() as f:
        yield from map(json.loads, f)


def verify_witness(lhs, rhs, p, guards=()):
    if p.first_failure is None:
        return
    env, w = p.witness, p.first_failure
    assert ev(parse(lhs), env, w) != ev(parse(rhs), env, w)
    for guard in guards:
        g = ast.parse(guard, mode="eval").body
        assert ev(g.left, env, w) == ev(g.comparators[0], env, w)


def widths():
    results = {}
    sources = ["synth_v2_s9_w4_andorxormulsubadd", "ruler", "alive_instcombine"]
    for src in sources:
        counts, failures, suffix_failures = Counter(), Counter(), Counter()
        start = perf_counter()
        for r in read(src):
            counts["records"] += 1
            if "lhs" not in r:
                counts["outside_source_translation"] += 1
                continue
            try:
                p = profile(r["lhs"], r["rhs"])
            except ValueError:
                counts["outside_polynomial_or_budget"] += 1
                if src.startswith("synth_"):
                    try:
                        extra = low_mask_profile(r["lhs"], r["rhs"])
                    except ValueError:
                        continue
                    verify_witness(r["lhs"], r["rhs"], extra)
                    assert extra.first_failure == r["smallest_width"]
                    suffix_failures[extra.first_failure] += 1
                continue
            verify_witness(r["lhs"], r["rhs"], p)
            if "smallest_width" in r and r["smallest_width"] is not None:
                assert p.first_failure == r["smallest_width"], r
            if r.get("verdict") == "proved":
                assert p.first_failure is None
            if r.get("verdict") == "different":
                assert p.first_failure is not None
            if p.first_failure:
                failures[p.first_failure] += 1
            else:
                counts["all_widths"] += 1
        results[src] = dict(counts=counts, first_failure_histogram=failures,
                            extra_with_one_suffix_bit=suffix_failures, seconds=perf_counter()-start)
    return results


def translate_guard(line):
    out = []
    for term in line.split("&&"):
        term = term.strip()
        if re.fullmatch(r"hasOneUse\(%\w+\)", term):
            continue
        if term.startswith("MaskedValueIsZero(") and term.endswith(")"):
            a, b = split_top(term[len("MaskedValueIsZero("):-1])
            out.append(f"({alive_operand(a, {})} & {alive_operand(b, {})}) == 0")
        else:
            a, b = term.split("==")
            out.append(f"({alive_operand(a, {})}) == ({alive_operand(b, {})})")
    return out


def guarded():
    found = []
    for r in read("alive_instcombine"):
        if "outside" not in r: continue
        lines = r["text"].splitlines()
        pre = [s[4:].strip() for s in lines if s.startswith("Pre:")]
        if len(pre) != 1: continue
        try:
            guards = translate_guard(pre[0])
            if not guards: continue
            with tempfile.NamedTemporaryFile(mode="w+", suffix=".opt") as f:
                f.write("\n".join(s for s in lines if not s.startswith("Pre:")) + "\n")
                f.flush()
                body, = read_alive(f.name)
            if "lhs" not in body: continue
            lhs, rhs = body["lhs"], body["rhs"]
            p = profile(lhs, rhs, guards)
        except (ValueError, KeyError, SyntaxError):
            continue
        unguarded = profile(lhs, rhs)
        verify_witness(lhs, rhs, unguarded)
        verify_witness(lhs, rhs, p, guards)
        # Independent symbolic word check for the exact same preconditions.
        trees = [ast.parse(g, mode="eval").body for g in guards]
        names = {n.id for t in [parse(lhs), parse(rhs), *trees] for n in ast.walk(t) if isinstance(n, ast.Name)}
        env = {v: z3.BitVec(v, 64) for v in names}
        solver = z3.Solver()
        solver.set(timeout=3000)
        for g in trees:
            solver.add(to_z3(g.left, env, 64) == to_z3(g.comparators[0], env, 64))
        solver.add(to_z3(parse(lhs), env, 64) != to_z3(parse(rhs), env, 64))
        verdict = str(solver.check())
        assert p.first_failure is None and verdict == "unsat" and p.allowed_patterns > 0
        found.append(dict(name=r["name"], lhs=lhs, rhs=rhs, guards=guards, **asdict(p),
                          unguarded_first_failure=unguarded.first_failure, z3_64=verdict))
    return found


def checks():
    # Exhaust every nonempty permitted subset of the four bit patterns, including
    # restrictions with no all-zero background. Verify every constructed witness.
    body = ["x*y", "(x|y)*(x^y)", "x+y", "x^y", "4*(x&y)*(x&~y)*(~x&y)*(~x&~y)", "0"]
    atoms = ["(~x & ~y)", "(x & ~y)", "(~x & y)", "(x & y)"]
    nchecks = 0
    for flags in range(1, 16):
        guards = [f"{a} == 0" for i, a in enumerate(atoms) if not flags & (1<<i)]
        domain = {}
        for w in range(1, 5):
            domain[w] = [dict(x=x,y=y) for x,y in product(range(1<<w), repeat=2)
                         if all(flags & (1 << (((x>>j)&1) + 2*((y>>j)&1))) for j in range(w))]
        for i, lhs in enumerate(body):
            for rhs in body[i:]:
                p = profile(lhs, rhs, guards)
                verify_witness(lhs, rhs, p, guards)
                a,b = parse(lhs),parse(rhs)
                for w, values in domain.items():
                    differs = any(ev(a,e,w) != ev(b,e,w) for e in values)
                    assert differs == (p.first_failure is not None and w >= p.first_failure)
                    nchecks += 1
    quartic = profile(body[4], "0")
    assert quartic.first_failure == 9
    verify_witness(body[4], "0", quartic)
    disjoint = profile("8*x*y", "0", ["x & y == 0"])
    assert disjoint.first_failure == 5
    verify_witness("8*x*y", "0", disjoint, ["x & y == 0"])
    assert profile("x", "1", ["x == ~x"]).allowed_patterns == 0
    assert profile("256", "0").first_failure == 9
    suffix_checks = 0
    for expr in ["(x*x)&3", "((x*y)^3) + (y|2)", "(x|2)*((y&1)^1)", "((x+y)&3)^1", "(x&1) | (y&2)"]:
        for other in ["x+y", "0", expr]:
            p = low_mask_profile(expr, other, 2)
            verify_witness(expr, other, p)
            a, b = parse(expr), parse(other)
            for w in range(1,6):
                mismatch = any(ev(a, dict(x=x,y=y), w) != ev(b, dict(x=x,y=y), w)
                               for x,y in product(range(1<<w), repeat=2))
                assert mismatch == (p.first_failure is not None and w >= p.first_failure)
                suffix_checks += 1
    fourth = low_mask_profile("x*x*x*x", "x&1")
    assert fourth.first_failure == 5
    return dict(exhaustive_verdicts=nchecks, quartic=asdict(quartic), guarded_product=asdict(disjoint),
                suffix_checks=suffix_checks, fourth_power=asdict(fourth))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = dict(cross_checks=checks(), width_corpora=widths(), recovered_alive=guarded(), z3=z3.get_version_string())
    args.output.write_text(json.dumps(result, indent=2) + "\n")

