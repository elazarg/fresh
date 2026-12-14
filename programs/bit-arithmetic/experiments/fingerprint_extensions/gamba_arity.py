"""Check every >=4-variable row in the six main GAMBA benchmark files at the pinned commit."""

import argparse
import ast
from collections import Counter
import hashlib
import json
from pathlib import Path
from random import Random
import sys
from urllib.request import urlopen

TOPIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(TOPIC / "tools"))
from rulecheck import names_of
from word_fingerprints import compare
from datasets_run import interp

REV = "96691c0f1c7fd1be66bd11a6f2b60ce6865ce68c"
BLOBS = {
    "mba_flatten": "9a569192acb6978ea15db88ff69376da4514cc2e",
    "mba_obf_linear": "008e0fe17f421ab6e4c0517bc5675416315d73ab",
    "mba_obf_nonlinear": "d6ce895fcb253de701ebf46784559837b418d200",
    "neureduce": "8ac17268c785fdf6583f9d2bbc7292b8f93b1af5",
    "qsynth_ea": "5fd66ab68e761128873ff270f1484a12497dcf7a",
    "syntia": "cd63703000d80b005314908f39afcb9ab97f911b",
}


def run(cache):
    cache.mkdir(parents=True, exist_ok=True)
    result = {}
    rng = Random(20261203)
    for name, blob in BLOBS.items():
        filename = name + ".txt"
        path = cache / filename
        if not path.exists():
            with urlopen(
                f"https://raw.githubusercontent.com/DenuvoSoftwareSolutions/GAMBA/{REV}/experiments/datasets/{filename}",
                timeout=45,
            ) as response:
                data = response.read()
            if hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() != blob:
                raise ValueError(f"downloaded blob mismatch in {filename}")
            path.write_bytes(data)
        data = path.read_bytes()
        if hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() != blob:
            raise ValueError(f"cached blob mismatch in {filename}")
        counts = Counter()
        arities = Counter()
        for line in data.decode().splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            lhs, rhs, *_ = line.split(",")
            a, b = [ast.parse(t.strip(), mode="eval") for t in (lhs, rhs)]
            names = names_of(a, b)
            arities[len(names)] += 1
            if len(names) < 4:
                continue
            try:
                r = compare(lhs, rhs, 64)
            except (ValueError, RecursionError):
                counts["unsupported"] += 1
                continue
            assert r["equal"], (filename, lhs, rhs, r)
            counts[r["method"]] += 1
            if r.get("atoms", len(names)) < len(names):
                counts["fewer_atoms_than_source_words"] += 1
            for _ in range(8):
                env = {n: rng.getrandbits(64) for n in names}
                assert interp(a, env, 2**64 - 1) == interp(b, env, 2**64 - 1)
        result[name] = dict(source_arities=arities, high_arity=counts)
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, default=TOPIC / "external/theory-trials/gamba")
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    args.output.write_text(json.dumps(run(args.cache), indent=2) + "\n")
