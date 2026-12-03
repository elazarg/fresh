#!/usr/bin/env python3
"""Build calibrated-probe input for the four-site periodic ASEP with two particles."""

import argparse
from fractions import Fraction
from itertools import combinations
import json


def model():
    states = sorted("".join("1" if i in occupied else "0" for i in range(4))
                    for occupied in combinations(range(4), 2))
    edges = []
    for source in states:
        for a in range(4):
            b = (a + 1) % 4
            if source[a] == "1" and source[b] == "0":
                target = list(source)
                target[a], target[b] = "0", "1"
                # The stored direction is the clockwise hop, with rate 2.
                edges.append([source, "".join(target)])
    return states, edges


def check_actual_rates(states, edges, field):
    # On the ASEP ring, each state's number of 10 pairs equals its number
    # of 01 pairs. The stationary law is uniform and each oriented J is 1/6.
    neighbor_colors = {state: {} for state in states}
    for u, v in edges:
        for site, target, sign in ((u, v, 1), (v, u, -1)):
            color = field[target]
            counts = neighbor_colors[site]
            counts[color] = counts.get(color, 0) + sign
    full_sweep_hides_current = all(
        count == 0 for counts in neighbor_colors.values() for count in counts.values()
    )

    # Independently apply physical rate ratios to the published ASEP rates at
    # several amplitudes. Integer field values give exact rational weights.
    checks = []
    for base in map(Fraction, (1, "1/2", 2, "5/3")):
        weights = {state: base ** field[state] for state in states}
        total = sum(weight ** 2 for weight in weights.values())
        probability = {state: weights[state] ** 2 / total for state in states}
        outflow = dict.fromkeys(states, Fraction(0))
        for u, v in edges:
            current = (probability[u] * 2 * weights[v] / weights[u]
                       - probability[v] * weights[u] / weights[v])
            outflow[u] += current
            outflow[v] -= current
        checks.append({"base": str(base), "maximum_defect": str(max(map(abs, outflow.values())))})
    return {"actual_asep_current_hidden": full_sweep_hides_current, "checks": checks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("field", choices=("difference", "single_site"))
    parser.add_argument("--verify-actual", action="store_true",
                        help="check the ASEP rates (clockwise 2, counterclockwise 1)")
    args = parser.parse_args()
    states, edges = model()
    field = {state: int(state[0]) for state in states}
    if args.field == "difference":
        field = {state: field[state] - int(state[2]) for state in states}
    result = (check_actual_rates(states, edges, field) if args.verify_actual else
              {"states": states, "edges": edges, "design": [{"fields": [field]}]})
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
