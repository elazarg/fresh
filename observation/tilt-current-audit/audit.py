#!/usr/bin/env python3
"""Audit hidden stationary currents under calibrated continuous-time rate tilts."""

import argparse
from collections import deque
from dataclasses import dataclass
from fractions import Fraction
import json
from pathlib import Path
import sys


@dataclass(frozen=True)
class Sweep:
    signatures: tuple
    order: int | None


@dataclass(frozen=True)
class Model:
    states: tuple
    edges: tuple
    incident: tuple
    sweeps: tuple
    settings: tuple
    stationary: tuple


def rational(value):
    if isinstance(value, bool) or not isinstance(value, (str, int, Fraction)):
        raise ValueError("expected a rational number")
    return Fraction(value)


def state_values(values, states, name):
    if not isinstance(values, dict) or values.keys() != set(states):
        raise ValueError(f"{name} must map exactly the listed states to values")
    try:
        return tuple(rational(values[state]) for state in states)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"{name} must contain rational numbers") from error


def parse_model(data):
    if not isinstance(data, dict) or data.keys() - {
        "states", "edges", "design", "stationary"
    }:
        raise ValueError("expected an object with states, edges, and optional design and stationary")
    states, edges = data.get("states"), data.get("edges")
    if not isinstance(states, list) or not states or any(
        not isinstance(state, str) or not state for state in states
    ) or len(set(states)) != len(states):
        raise ValueError("states must be a nonempty array of distinct nonempty strings")
    if not isinstance(edges, list):
        raise ValueError("edges must be an array of state pairs")
    state_index = {state: index for index, state in enumerate(states)}
    edge_indices = []
    incident = [[] for _ in states]
    seen_edges = set()
    for pair in edges:
        if not isinstance(pair, list) or len(pair) != 2 or any(
            not isinstance(state, str) or state not in state_index for state in pair
        ):
            raise ValueError("each edge must contain two listed states")
        u, v = (state_index[state] for state in pair)
        if u == v or (min(u, v), max(u, v)) in seen_edges:
            raise ValueError("edges must be distinct unordered pairs without self-loops")
        seen_edges.add((min(u, v), max(u, v)))
        index = len(edge_indices)
        edge_indices.append((u, v))
        incident[u].append((v, index, 1))
        incident[v].append((u, index, -1))

    reached = {0}
    pending = [0]
    while pending:
        for neighbor, _, _ in incident[pending.pop()]:
            if neighbor not in reached:
                reached.add(neighbor)
                pending.append(neighbor)
    if len(reached) != len(states):
        raise ValueError("the bidirectional transition graph must be connected")

    stationary = (Fraction(1, len(states)),) * len(states)
    if "stationary" in data:
        stationary = state_values(data["stationary"], states, "stationary")
        if min(stationary) <= 0 or sum(stationary) != 1:
            raise ValueError("stationary probabilities must be positive and sum to one")
    design = data.get("design", [])
    if not isinstance(design, list):
        raise ValueError("design must be an array")
    sweeps, settings = [], []
    for item in design:
        if not isinstance(item, dict):
            raise ValueError("each design item must be an object")
        if item.keys() == {"weights"}:
            weights = state_values(item["weights"], states, "weights")
            if min(weights) <= 0:
                raise ValueError("tilt weights must be positive")
            settings.append(weights)
        elif item.keys() in ({"fields"}, {"fields", "order"}):
            fields = item["fields"]
            if not isinstance(fields, list) or not fields:
                raise ValueError("fields must be a nonempty array of state maps")
            order = item.get("order")
            if "order" in item and (type(order) is not int or order < 0):
                raise ValueError("order must be a nonnegative integer")
            signatures = tuple(zip(*(state_values(field, states, "field") for field in fields)))
            sweeps.append(Sweep(signatures, order))
        else:
            raise ValueError("a design item must provide weights or fields with optional order")
    return Model(tuple(states), tuple(edge_indices), tuple(incident), tuple(sweeps),
                 tuple(settings), stationary)


def full_sweep(signatures, model):
    # Split each state into one copy per distinct field signature at its neighbors.
    colors = {signature: index for index, signature in enumerate(dict.fromkeys(signatures))}
    color = [colors[signature] for signature in signatures]
    vertices = {}
    parent, size = [], []

    def vertex(key):
        if key not in vertices:
            vertices[key] = len(parent)
            parent.append(len(parent))
            size.append(1)
        return vertices[key]

    def representative(site):
        while parent[site] != site:
            parent[site] = parent[parent[site]]
            site = parent[site]
        return site

    forest = []
    monitors = []
    first_cycle = None
    for i, (u, v) in enumerate(model.edges):
        left, right = vertex((u, color[v])), vertex((v, color[u]))
        root_left, root_right = representative(left), representative(right)
        if root_left == root_right:
            monitors.append(i)
            if first_cycle is None:
                first_cycle = (i, left, right)
        else:
            forest.append((i, left, right))
            if size[root_left] < size[root_right]:
                root_left, root_right = root_right, root_left
            parent[root_right] = root_left
            size[root_left] += size[root_right]
    if first_cycle is None:
        return monitors, {}

    # A single rejected edge and the unique forest path back give one unit current.
    i, left, right = first_cycle
    adjacency = [[] for _ in parent]
    for edge, u, v in forest:
        adjacency[u].append((v, edge, 1))
        adjacency[v].append((u, edge, -1))
    previous = {right: None}
    pending = deque([right])
    while left not in previous:
        u = pending.popleft()
        for v, edge, sign in adjacency[u]:
            if v not in previous:
                previous[v] = (u, edge, sign)
                pending.append(v)
    current = {i: 1}
    v = left
    while v != right:
        v, edge, sign = previous[v]
        current[edge] = sign
    return monitors, current


class RowSpace:
    """Sparse exact row echelon form with a normalized leading coefficient."""

    def __init__(self):
        self.pivots = {}

    def add(self, row):
        row = {index: Fraction(value) for index, value in row.items() if value}
        while row:
            pivot = min(row)
            scale = row[pivot]
            if pivot not in self.pivots:
                normalized = {k: value / scale for k, value in row.items()}
                self.pivots[pivot] = normalized
                return normalized
            for k, value in self.pivots[pivot].items():
                updated = row.get(k, 0) - scale * value
                if updated:
                    row[k] = updated
                else:
                    row.pop(k, None)
        return None

    def null_vector(self, free_column):
        values = {free_column: Fraction(1)}
        for pivot in sorted(self.pivots, reverse=True):
            value = -sum(weight * values.get(k, 0) for k, weight in self.pivots[pivot].items()
                         if k != pivot)
            if value:
                values[pivot] = value
        scale = max(map(abs, values.values()))
        return {k: value / scale for k, value in values.items()}


def sweep_rows(neighbors, sweep):
    # For a fixed state, identical neighbor signatures have identical coefficients.
    groups = {}
    for neighbor, edge, sign in neighbors:
        groups.setdefault(sweep.signatures[neighbor], []).append((edge, sign))
    entries = list(groups.values())
    if sweep.order is None or sweep.order >= len(groups) - 1:
        for group in entries:
            yield dict(group)
        return
    # Span evaluations of all monomials through the requested degree. At each step,
    # only new basis vectors need multiplication by the coordinate functions.
    local = RowSpace()
    previous = [local.add(dict.fromkeys(range(len(entries)), 1))]
    coordinates = tuple(zip(*groups))
    for _ in range(sweep.order):
        added = []
        for vector in previous:
            for column in coordinates:
                basis_vector = local.add({i: value * column[i] for i, value in vector.items()})
                if basis_vector is not None:
                    added.append(basis_vector)
            if len(local.pivots) == len(entries):
                break
        if not added or len(local.pivots) == len(entries):
            break
        previous = added
    for row in local.pivots.values():
        yield {edge: weight * sign for group, weight in row.items()
               for edge, sign in entries[group]}


def audited_current_space(model):
    full_sweeps = [sweep for sweep in model.sweeps if sweep.order is None]
    if not model.settings and not model.sweeps:
        monitors, witness = full_sweep(((),) * len(model.states), model)
        return monitors, witness, "cycle_space"
    if not model.settings and len(model.sweeps) == 1 and full_sweeps:
        monitors, witness = full_sweep(full_sweeps[0].signatures, model)
        return monitors, witness, "split_graph"

    constraints = RowSpace()
    for neighbors in model.incident:
        constraints.add({edge: sign for _, edge, sign in neighbors})
        for setting in model.settings:
            constraints.add({edge: sign * setting[neighbor] for neighbor, edge, sign in neighbors})
        for sweep in model.sweeps:
            for row in sweep_rows(neighbors, sweep):
                constraints.add(row)

    monitors = [i for i in range(len(model.edges)) if i not in constraints.pivots]
    witness = constraints.null_vector(monitors[0]) if monitors else {}
    return monitors, witness, "exact_elimination"


def named_edge(model, i):
    return [model.states[site] for site in model.edges[i]]


def audit(model, include_rates=False):
    monitors, current, method = audited_current_space(model)
    result = {
        "identifiable": not monitors,
        "blind_dimension": len(monitors),
        "minimum_monitored_edges": [named_edge(model, i) for i in monitors],
        "witness": [{"edge": named_edge(model, i), "current": str(current[i])}
                    for i in sorted(current)] or None,
        "method": method,
    }
    if include_rates and current:
        rates = []
        for i, (u, v) in enumerate(model.edges):
            half_current = Fraction(current.get(i, 0), 2)
            p_u, p_v = model.stationary[u], model.stationary[v]
            rates.append({
                "edge": named_edge(model, i),
                "reversible_rates": [str(1 / p_u), str(1 / p_v)],
                "witness_rates": [str((1 + half_current) / p_u),
                                  str((1 - half_current) / p_v)],
            })
        result["rates"] = rates
    return result


def distinct_keys(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError(f"repeated JSON key {key!r}")
        data[key] = value
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="model JSON file, or - to read standard input")
    parser.add_argument("--rates", action="store_true",
                        help="include exact reversible and circulating rates when a witness exists")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")
        data = json.loads(raw, parse_float=Fraction, object_pairs_hook=distinct_keys)
        result = audit(parse_model(data), include_rates=args.rates)
    except (ValueError, OSError) as error:
        parser.exit(2, f"error: {error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
