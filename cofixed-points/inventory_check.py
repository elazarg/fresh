#!/usr/bin/env python3
"""List reproducible local fixed-point candidates and counts."""
import argparse
from bisect import bisect_right
from itertools import product
from math import comb
import re
import subprocess
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parents[2]
PROJECTS = (
    "fresh", "GameTheory", "KFOL", "UniformEquilibrium", "VegasCore", "kraft",
    "matheconlib", "multitubes", "prevail", "prevail-rust", "rank-r", "vegas",
)
TEXT = set("""
.lean .md .rst .tex .ltx .org .py .ipynb .rs .cpp .c .cc .h .hpp .kt .kts
.v .agda .hs .ml .mli .scala .java .js .ts .lean4 .smt2 .sh .txt .typ
""".split())
EXCLUDED = {
    ".git", ".lake", ".venv", ".lake-shared", "__pycache__", "node_modules",
    "target", "build", "out", "outputs", "generated", "vendor", "third_party",
    "dist", "cofixed-points", ".gradle", "codex-review-scripts",
}
TERM = re.compile(r"fixed[\W_]*points?|fix[\W_]*points?|co[\W_]*fix(?:ed)?(?:[\W_]*points?)?|\b(?:l|g)fp\b", re.I)
VARIANT = re.compile(r"\b(?:coinduction|coinductive|post[\W_]+fixed|pre[\W_]+fixed|post[\W_]*fixpoint|pre[\W_]*fixpoint|greatestFixedPoint|leastFixedPoint|IsFixedPt|fixedBy|fixedPoints?|isFixedPoint|fixed_pt|lfp|gfp)\b", re.I)
LEAN_CASE = re.compile(r"\b(?:preFixed|postFixed|IsPreFixed|IsPostFixed)\b")
CONTEXT = re.compile(r"\b(?:Knaster|Brouwer|Tarski|Schauder|Kakutani|Caristi|Markov.Kakutani|Banach contraction|Kleene star|Kleene theorem)\b", re.I)
IDENTIFIER = re.compile(r"\b(?:isFixedPt|fixedPt|fixedPts|fixedPoint|fixedPoints|IsGfp|IsLfp|[a-zA-Z0-9_]*(?:lfp|gfp)_[a-zA-Z0-9_]*)\b", re.I)

def list_files(root):
    if root.name == "fresh":
        command = ["rg", "--files", "-0", "--hidden"]
    else:
        command = ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"]
    paths = subprocess.check_output(command, cwd=root).decode().split("\0")
    for path in sorted(set(paths) - {""}):
        relative = Path(path)
        parts = set(relative.parts)
        if parts & EXCLUDED or path.startswith(("tests/upstream/", "GameTheory/.lake/")):
            continue
        if relative.suffix.lower() not in TEXT and relative.name not in {"README", "Makefile"}:
            continue
        file = root / relative
        if file.is_file() and not file.is_symlink():
            yield relative, file

def check_examples():
    def maximal_safe(n, alarm):
        return [
            seed for seed in range(1 << n)
            if not alarm(seed) and all(
                alarm(seed | (1 << bit))
                for bit in range(n) if not seed & (1 << bit)
            )
        ]

    for n in range(1, 13):
        maximal = maximal_safe(n, lambda seed: seed.bit_count() > n // 2)
        assert len(maximal) == comb(n, n // 2)
    for m in range(1, 7):
        pairs = [3 << (2 * i) for i in range(m)]
        maximal = maximal_safe(2 * m, lambda seed: any(seed & pair == pair for pair in pairs))
        assert len(maximal) == 2 ** m

    states = list(product((0, 1), repeat=3))

    def le(left, right):
        return all(a <= b for a, b in zip(left, right))

    def run(state, word, backward=False):
        for source, target in word:
            updated = list(state)
            if backward:
                updated[source] &= updated[target]
            else:
                updated[target] |= updated[source]
            state = tuple(updated)
        return state

    edges = ((0, 1), (1, 2), (2, 0))
    for length in range(5):
        for word in product(edges, repeat=length):
            for seed, cap in product(states, repeat=2):
                assert le(run(seed, word), cap) == le(seed, run(cap, word[::-1], True))
    print("Passed threshold, disjoint-pair and reverse-schedule checks.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--list", action="store_true", help="include matching paths and first line")
    output.add_argument("--uses", action="store_true", help="include each distinct matching source line")
    parser.add_argument("--check", action="store_true", help="check the finite examples and exit")
    args = parser.parse_args()
    if args.check:
        check_examples()
        return
    print("| Project | Text files | Direct filename or content | Direct filename subset | Alias only | Context only |")
    print("| --- | ---: | ---: | ---: | ---: | ---: |")
    matches = []
    groups = ((TERM,), (VARIANT, IDENTIFIER, LEAN_CASE), (CONTEXT,))
    for project in PROJECTS:
        counts = [0, 0, 0, 0]
        filename_count = 0
        for relative, file in list_files(WORKSPACE / project):
            try:
                source = file.read_text()
            except UnicodeDecodeError:
                continue
            counts[0] += 1
            for index, patterns in enumerate(groups, 1):
                path_match = any(pattern.search(relative.name) for pattern in patterns)
                first = min((match.start() for pattern in patterns if (match := pattern.search(source))), default=None)
                if not path_match and first is None:
                    continue
                counts[index] += 1
                filename_count += int(index == 1 and path_match)
                line = source.count("\n", 0, first) + 1 if first is not None else "-"
                if args.list:
                    matches.append((project, index, relative, line))
                if args.uses:
                    for kind, terms in enumerate(groups, 1):
                        if any(term.search(relative.name) for term in terms):
                            matches.append((project, kind, relative, "-"))
                            break
                    newline_offsets = [match.start() for match in re.finditer("\n", source)]
                    locations = {}
                    for kind, terms in enumerate(groups, 1):
                        for term in terms:
                            for match in term.finditer(source):
                                number = bisect_right(newline_offsets, match.start()) + 1
                                locations.setdefault(number, kind)
                    matches.extend((project, kind, relative, number)
                                   for number, kind in sorted(locations.items()))
                break
        print(f"| {project} | " + " | ".join(map(str, (*counts[:2], filename_count, *counts[2:]))) + " |")
    if args.list or args.uses:
        for project, index, relative, line in matches:
            print(f"{index}\t{project}/{relative}:{line}")

if __name__ == "__main__":
    main()
