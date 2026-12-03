"""Check frozen forecasts and test bracket histograms against literal-word rows."""
from collections import defaultdict
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

from replay import terminal_test

DIRECTORY = Path(__file__).resolve().parent
FORECAST_DIGEST = "aade102bb5b0ff5543422f727e2a6fea4698de23c5ccaa10dd1910f3d02c5b0f"


def hist_witness(case):
    alphabet, accept = terminal_test(case)
    suffixes = list(product(alphabet, repeat=case["h"]))
    seen = {}
    for prefix in product(alphabet, repeat=case["t"]):
        histogram = tuple(prefix.count(letter) for letter in alphabet)
        row = bytes(accept(prefix + suffix) for suffix in suffixes)
        if histogram in seen:
            other, others_row = seen[histogram]
            if row != others_row:
                i = next(i for i, pair in enumerate(zip(row, others_row)) if pair[0] != pair[1])
                return {"x": "".join(other), "xp": "".join(prefix),
                        "y": "".join(suffixes[i]), "f_xy": bool(others_row[i]),
                        "f_xpy": bool(row[i])}
        else:
            seen[histogram] = (prefix, row)
    return None


def main():
    lock = (DIRECTORY.parent / "numeric-lock.json").read_bytes()
    if sha256(lock).hexdigest() != FORECAST_DIGEST:
        raise ValueError("Numeric lock has changed")
    forecasts = {row["id"]: row for row in json.loads(lock)}
    targets = {row["id"]: row for row in json.loads((DIRECTORY / "targets.json").read_text())}
    cases = json.loads((DIRECTORY / "fixtures.json").read_text())
    assert {x["id"] for x in cases} == targets.keys() == forecasts.keys()
    by_family = defaultdict(list)
    for case in cases:
        name = case["id"]
        f, obs = forecasts[name], targets[name]
        exact = ((f["nonempty"], f["empty"], f["width"])
                 == (obs["live"], obs["dead"], obs["width"]))
        result = {"id": name, "locks_match": exact}
        if "convex_width" in f:
            result["baseline_match"] = f["convex_width"] == obs["width"]
        else:
            witness = hist_witness(case)
            result.update(histogram_suffices=witness is None, witness=witness,
                          baseline_match=f["histogram_suffices"] == (witness is None))
        by_family[case["family"]].append(result)
    stats = {}
    for family, scores in by_family.items():
        s = {"triple_matches":sum(x["locks_match"] for x in scores),
             "baseline_forecast_matches":sum(x["baseline_match"] for x in scores)}
        if family == "brackets":
            s["histogram_suffices"] = sum(x["histogram_suffices"] for x in scores)
        stats[family] = s
    print(json.dumps({"summary":stats,"cases":by_family}, indent=2))


if __name__ == "__main__":
    main()
