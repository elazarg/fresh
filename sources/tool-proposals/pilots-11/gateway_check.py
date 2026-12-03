"""Exact enumeration for the three-gateway optimization example."""

from itertools import product


def numerator(loads, threshold):
    """Count working-edge patterns with denominator 3**(gateways+clients)."""
    edge_count = len(loads) + sum(loads)
    total = 0
    for edges in product((0, 1), repeat=edge_count):
        index = 0
        reachable = 0
        for load in loads:
            if edges[index]:
                reachable += 1 + sum(edges[index + 1:index + load + 1])
            index += load + 1
        if reachable >= threshold:
            total += 2 ** sum(edges)
    return total


def main():
    loads = [(a, b, c) for a in range(9) for b in range(a + 1)
             for c in range(b + 1) if a + b + c == 8]
    values = {allocation: numerator(allocation, 5) for allocation in loads}
    best = max(values.values())
    assert [allocation for allocation in loads if values[allocation] == best] == [(4, 2, 2)]
    balanced = [value for allocation, value in values.items()
                if allocation[0] - min(load for load in allocation if load) <= 1]
    assert (len(loads), best, max(balanced)) == (10, 117728, 117440)
    for allocation, value in sorted(values.items()):
        print(f"{allocation} {value}/{3**11}")


if __name__ == "__main__":
    main()
