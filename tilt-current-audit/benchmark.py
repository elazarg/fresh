#!/usr/bin/env python3
"""Compare two implementations of full-sweep current design on periodic ASEP."""

from argparse import ArgumentParser
from collections import defaultdict
import gc
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from platform import python_version
from statistics import median
from time import perf_counter

import networkx as nx

from audit import full_sweep, parse_model


def asep_input(size):
    configs = [sum(1 << i for i in subset)
               for subset in combinations(range(size), size // 2)]
    index = {config: i for i, config in enumerate(configs)}
    states = [format(config, f"0{size}b")[::-1] for config in configs]
    # Each unoriented edge has one clockwise move when size is at least 4.
    edges = []
    for u, config in enumerate(configs):
        for i in range(size):
            next_i = (i + 1) % size
            if config & (1 << i) and not config & (1 << next_i):
                v = index[config ^ (1 << i) ^ (1 << next_i)]
                edges.append([states[u], states[v]])
    field = {state: int(state[0]) - int(state[size // 2]) for state in states}
    return {"states": states, "edges": edges, "design": [{"fields": [field]}]}


def networkx_sweep(signatures, model):
    colors = {signature: i for i, signature in enumerate(dict.fromkeys(signatures))}
    color = [colors[signature] for signature in signatures]
    vertices = {}

    def vertex(u, c):
        return vertices.setdefault((u, c), len(vertices))

    split = [(vertex(u, color[v]), vertex(v, color[u])) for u, v in model.edges]
    graph = nx.Graph()
    graph.add_edges_from((u, v, {"index": i}) for i, (u, v) in enumerate(split))
    forest = {graph[u][v]["index"] for u, v in nx.dfs_edges(graph)}
    monitors = [i for i in range(len(split)) if i not in forest]
    if not monitors:
        return monitors, {}
    first_edge = monitors[0]
    u, v = split[first_edge]
    graph.remove_edge(u, v)
    path = nx.shortest_path(graph, v, u)
    witness = {first_edge: 1}
    for source, target in zip(path, path[1:]):
        i = graph[source][target]["index"]
        witness[i] = 1 if split[i] == (source, target) else -1
    return monitors, witness


def validate(signatures, model, result):
    monitors, witness = result
    graph = nx.Graph()
    split = [((u, signatures[v]), (v, signatures[u])) for u, v in model.edges]
    graph.add_edges_from(split)
    expected = graph.number_of_edges() - graph.number_of_nodes() + nx.number_connected_components(graph)
    assert len(monitors) == expected and bool(witness) == bool(expected)
    graph.remove_edges_from(split[i] for i in monitors)
    assert nx.is_forest(graph)
    sums = defaultdict(int)
    for i, current in witness.items():
        u, v = split[i]
        sums[u] += current
        sums[v] -= current
    assert all(total == 0 for total in sums.values())


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", type=int, nargs="+", default=[8, 12, 16],
                        help="even ASEP ring sizes, at least four")
    parser.add_argument("--runs", type=int, default=7, help="timed runs per method and size")
    args = parser.parse_args()
    if args.runs < 1:
        parser.error("--runs must be positive")
    if any(size < 4 or size % 2 for size in args.sizes):
        parser.error("--sizes must be even integers of at least four")

    audit = Path(__file__).with_name("audit.py")
    print(f"Python {python_version()}, NetworkX {nx.__version__}, "
          f"audit_sha256={sha256(audit.read_bytes()).hexdigest()}")
    print("L,states,edges,nullity,audit_witness_edges,networkx_witness_edges,audit_median_s,networkx_median_s")
    for size in args.sizes:
        model = parse_model(asep_input(size))
        signatures = model.sweeps[0].signatures
        audit_result = full_sweep(signatures, model)
        baseline_result = networkx_sweep(signatures, model)
        validate(signatures, model, audit_result)
        validate(signatures, model, baseline_result)
        assert len(audit_result[0]) == len(baseline_result[0])
        methods = (full_sweep, networkx_sweep)
        times = {method: [] for method in methods}
        for repeat in range(args.runs):
            for method in methods if repeat % 2 == 0 else reversed(methods):
                gc.collect()
                start = perf_counter()
                result = method(signatures, model)
                times[method].append(perf_counter() - start)
                del result
        print(f"{size},{len(model.states)},{len(model.edges)},{len(audit_result[0])},"
              f"{len(audit_result[1])},{len(baseline_result[1])},"
              f"{median(times[full_sweep]):.6f},{median(times[networkx_sweep]):.6f}", flush=True)


if __name__ == "__main__":
    main()
