"""Compare word expressions, modular polynomials, digit-table specifications, or weighted automata."""

import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
import digit_equivalence
import polynomial_probes
import weighted_equivalence
import word_fingerprints


def load(path):
    with path.open() as f:
        return json.load(f)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    for name in ("word", "polynomial"):
        p = modes.add_parser(name)
        p.add_argument("lhs")
        p.add_argument("rhs")
        if name == "word":
            p.add_argument("--width", type=int, help="omit for all widths")
        else:
            p.add_argument("--modulus", type=int, required=True)
    modes.add_parser("digits").add_argument("spec", type=Path)
    p = modes.add_parser("automata")
    p.add_argument("pair", type=Path)
    p.add_argument("--prime", type=int, help="omit for rational weights")
    args = parser.parse_args()
    try:
        if args.mode == "word":
            result = word_fingerprints.compare(args.lhs, args.rhs, args.width)
        elif args.mode == "polynomial":
            result = polynomial_probes.compare(args.lhs, args.rhs, args.modulus)
        elif args.mode == "digits":
            result = digit_equivalence.compare(load(args.spec))
        else:
            pair = load(args.pair)
            result = weighted_equivalence.compare(
                pair["left"], pair["right"], args.prime
            )
    except polynomial_probes.OutsideFragment as e:
        result = dict(equal=None, reason=str(e))
    except (
        ValueError,
        KeyError,
        SyntaxError,
        TypeError,
        OSError,
        ZeroDivisionError,
    ) as e:
        parser.error(str(e))
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
