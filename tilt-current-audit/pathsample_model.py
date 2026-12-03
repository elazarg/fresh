#!/usr/bin/env python3
"""Convert PATHSAMPLE minima and saddle tables to an audit model with an energy field."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


def read_rows(file):
    return [line.split() for line in file.read_text(encoding="utf-8").splitlines() if line.strip()]


def model(minima_file, saddles_file, bin_width=None):
    energies = {i: Fraction(row[0].lower().replace("d", "e"))
                for i, row in enumerate(read_rows(minima_file), 1)}
    edges = set()
    adjacency = {i: set() for i in energies}
    for row in read_rows(saddles_file):
        u, v = map(int, row[3:5])
        if u not in energies or v not in energies:
            raise ValueError(f"saddle references unknown minimum {u} or {v}")
        if u != v:
            edges.add(tuple(sorted((u, v))))
            adjacency[u].add(v)
            adjacency[v].add(u)
    if not energies:
        raise ValueError("empty minima file")

    largest = set()
    unseen = set(energies)
    for i in energies:
        if i not in unseen:
            continue
        connected = {i}
        stack = [i]
        unseen.remove(i)
        while stack:
            for v in adjacency[stack.pop()]:
                if v in unseen:
                    unseen.remove(v)
                    connected.add(v)
                    stack.append(v)
        if len(connected) > len(largest):
            largest = connected
    states = sorted(largest)
    if bin_width is None:
        field = {str(i): str(energies[i]) for i in states}
    else:
        lowest = min(energies[i] for i in states)
        field = {str(i): (energies[i] - lowest) // bin_width for i in states}
    return {
        "states": list(map(str, states)),
        "edges": [[str(u), str(v)] for u, v in sorted(edges) if u in largest],
        "design": [{"fields": [field]}],
    }, len(energies) - len(states)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("minima", type=Path)
    parser.add_argument("saddles", type=Path)
    parser.add_argument("--bin-width",
                        help="group energies into bins of this positive width from the lowest minimum")
    args = parser.parse_args()
    try:
        bin_width = Fraction(args.bin_width) if args.bin_width is not None else None
        if bin_width is not None and bin_width <= 0:
            raise ValueError("bin width must be positive")
        result, omitted = model(args.minima, args.saddles, bin_width)
    except (ValueError, OSError, ZeroDivisionError) as error:
        parser.exit(2, f"error: {error}\n")
    if omitted:
        print(f"Selected the largest connected component, omitting {omitted} minima.", file=sys.stderr)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
