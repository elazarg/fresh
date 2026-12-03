"""Regenerate the held-out fixtures and their exhaustive continuation rows."""
import argparse
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import random

FAMILIES = ("balance", "threshold", "brackets")


def encode(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode("ascii")


def fixtures(seed):
    cases = []
    for family in FAMILIES:
        family_seed = sha256(seed + b"/" + family.encode("ascii")).digest()
        rng = random.Random(int.from_bytes(family_seed, "big"))
        for index in range(1, 13):
            case = {"id": f"{family}-{index:02d}", "family": family,
                    "t": rng.randint(1, 4), "h": rng.randint(1, 4)}
            if family == "balance":
                case["increments"] = [[rng.randint(-2, 2), rng.randint(-2, 2)] for _ in range(5)]
            elif family == "threshold":
                case["increments"] = [rng.randint(-3, 3) for _ in range(4)]
                case["q"] = rng.randint(-6, 6)
            cases.append(case)
    return cases


def terminal_test(case):
    family = case["family"]
    if family == "balance":
        increments = case["increments"]

        def test(word):
            x = y = 0
            for letter in word:
                a, b = increments[letter]
                x += a
                y += b
            return x == y == 0

        return range(5), test

    if family == "threshold":
        increments = case["increments"]
        return range(4), lambda word: sum(increments[i] for i in word) >= case["q"]

    def brackets(word):
        stack = []
        for symbol in word:
            if symbol in "([":
                stack.append(symbol)
            elif symbol in ")]":
                if not stack or ("(" if symbol == ")" else "[") != stack.pop():
                    return False
        return not stack

    return "()[].", brackets


def observe(case):
    alphabet, accept = terminal_test(case)
    suffixes = tuple(product(alphabet, repeat=case["h"]))
    rows = set()
    for prefix in product(alphabet, repeat=case["t"]):
        row = bytes(accept(prefix + suffix) for suffix in suffixes)
        rows.add(row)
    empty = int(bytes(len(suffixes)) in rows)
    return {"id": case["id"], "live": len(rows) - empty,
            "dead": empty, "width": len(rows)}


def artifact_bytes(seed):
    cases = fixtures(seed)
    targets = [observe(case) for case in cases]
    return {"fixtures.json": encode(cases), "targets.json": encode(targets)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--generate", action="store_true", help="create outputs instead of verifying them")
    opts = parser.parse_args()
    seed = bytes.fromhex((opts.directory / "seed.hex").read_text().strip())
    if len(seed) != 32:
        raise ValueError("Expected a 32-byte seed")
    data = artifact_bytes(seed)
    for filename, raw in data.items():
        path = opts.directory / filename
        if opts.generate:
            with path.open("xb") as handle:
                handle.write(raw)
        elif raw != path.read_bytes():
            raise ValueError(f"{filename} differs from replay")
    digests = {"seed (raw bytes)": sha256(seed).hexdigest()}
    digests.update({filename: sha256(raw).hexdigest() for filename, raw in data.items()})
    digests["replay.py"] = sha256(Path(__file__).read_bytes()).hexdigest()
    if opts.generate:
        with (opts.directory / "commitment.json").open("xb") as handle:
            handle.write(encode(digests))
    else:
        recorded = json.loads((opts.directory / "commitment.json").read_text())
        if digests != recorded:
            raise ValueError("Digests differ from the original commitment")
    print(json.dumps(digests, indent=2))


if __name__ == "__main__":
    main()
