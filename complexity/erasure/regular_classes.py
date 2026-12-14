"""Classify clocked one-pass reversible monitoring of a regular language.

JSON on stdin: rows = states starting at 0, columns = letters, entries = targets.
Example (first nonblank is 1, columns blank/0/1):
echo '{"delta":[[0,1,2],[1,1,1],[2,2,2]],"accept":[2]}' | python3 regular_classes.py
"""
import json
import sys
from collections import deque
from math import inf

from group_layers import closing_fork, delay_analysis, group_height


def reachable(start, edges):
    seen = {start: 0}
    todo = deque([start])
    rows = []
    while todo:
        row = []
        for q in edges(todo.popleft()):
            if q not in seen:
                seen[q] = len(seen)
                todo.append(q)
            row.append(seen[q])
        rows.append(tuple(row))
    return tuple(rows), list(seen)


def minimize(delta, accept):
    n = len(delta)
    if (not n or not delta[0] or any(len(row) != len(delta[0]) for row in delta)
            or any(type(q) is not int or not 0 <= q < n
                   for row in [*delta, accept] for q in row)):
        raise ValueError("expected rectangular complete DFA, state indices 0..n-1")
    rows, states = reachable(0, delta.__getitem__)
    final = [q in accept for q in states]
    blocks = final
    while True:
        signatures = {}
        new = []
        for i, row in enumerate(rows):
            sig = (blocks[i], tuple(blocks[t] for t in row))
            new.append(signatures.setdefault(sig, len(signatures)))
        if len(signatures) == len(set(blocks)):
            break
        blocks = new
    reps = [new.index(i) for i in range(len(signatures))]
    return (tuple(tuple(new[t] for t in rows[i]) for i in reps),
            frozenset(new[i] for i in reps if final[i]))


def graph(rows):
    """Return strict positive-length reachability, SCC labels, and an internal merge."""
    reach = [set(row) for row in rows]
    for k, targets in enumerate(reach):
        for r in reach:
            if k in r:
                r.update(targets)
    component = [min([i] + [j for j in r if i in reach[j]]) for i, r in enumerate(reach)]
    pred = {}
    for i, row in enumerate(rows):
        for a, t in enumerate(row):
            if component[t] == component[i]:
                if (a, t) in pred:
                    return reach, component, (pred[a, t], i, a, t)
                pred[a, t] = i
    return reach, component, None


def level(rows, component, vertices, weight):
    # Relax in topological order on the condensation graph.
    edges = {component[i]: set() for i in vertices}
    for p in vertices:
        for a, q in enumerate(rows[p]):
            if component[p] != component[q]:
                edges[component[p]].add((component[q], weight(p, a, q)))
    incoming = dict.fromkeys(edges, 0)
    for outgoing in edges.values():
        for t, _ in outgoing:
            incoming[t] += 1
    pending = [s for s in incoming if incoming[s] == 0]
    value = dict.fromkeys(edges, 0)
    while pending:
        s = pending.pop()
        for t, w in edges[s]:
            value[t] = max(value[t], value[s]+w)
            incoming[t] -= 1
            if not incoming[t]:
                pending.append(t)
    assert not any(incoming.values())
    return max(value.values())


def reuse_profile(rows, final, reach):
    """ER137. Return (visible, silent) terms of max T^visible B^silent.

    Work on the minimal DFA. Keep the longest length at each visible count,
    then prune terms dominated for T >= B >= 1.
    """
    letters = list(zip(*rows))
    states = range(len(rows))
    if tuple(states) not in letters:
        return None
    if any(i != j and i in reach[j] for i in states for j in reach[i]):
        return None
    for f in letters:
        if any(f[f[i]] != f[i] or any(f[j] not in reach[f[i]] for j in reach[i])
               for i in states):
            return None
    costs = [{} for _ in states]
    costs[0][0] = 0
    best = {}
    for i in sorted(states, key=lambda i: -len(reach[i])):
        for v, length in costs[i].items():
            best[v] = max(best.get(v, 0), length)
            for j in set(rows[i]) - {i}:
                w = v + ((i in final) != (j in final))
                costs[j][w] = max(costs[j].get(w, 0), length+1)
    profile = []
    for v, length in sorted(best.items(), reverse=True):
        if not profile or length > sum(profile[-1]):
            profile.append((v, length-v))
    return profile


def classify(delta, accept):
    rows, final = minimize(delta, accept)
    states = range(len(rows))
    reach, component, collision = graph(rows)
    live = set().union(*(r for q, r in enumerate(reach) if q in r))
    letters = range(len(rows[0]))
    inside = {(a, q) for p, row in enumerate(rows) for a, q in enumerate(row)
              if component[p] == component[q]}

    def degree(vertices):
        if collision:
            return inf
        return level(rows, component, vertices, lambda p, a, q: int((a, q) in inside))

    d = degree(live)
    result = {"minimal_states": len(rows), "live_states": len(live),
              "exact_degree": "infinite" if collision else d,
              "fixed_guess_bound": "infinite" if collision else degree(states),
              "forward_merge": collision,
              "simultaneous_bits": "linear" if collision else "logarithmic" if d else "bounded"}
    if collision:
        return dict(result, individual_bits="linear")
    profile = reuse_profile(rows, final, reach)
    if profile is not None:
        result["reuse_visible_silent"] = profile
    reverse, subsets = reachable(final & live, lambda subset: (
        frozenset(i for i in live if rows[i][a] in subset) for a in letters))
    back = graph(reverse)[2]
    result["individual_bits"] = "logarithmic" if back else "bounded"
    if back:
        i, j, a, q = back
        result["backward_merge"] = (sorted(subsets[i]), sorted(subsets[j]), a, sorted(subsets[q]))
    marked, project = delay_analysis(rows, final, live, reach, component)
    result["delay_height"] = marked
    lower = max(marked, int(d > 0))  # ER105 guarantees at least one power up to o(1)
    upper = d
    if not back:
        layers = group_height(rows, final, live, reach, component)
        result["group_height"] = layers
        refined = (group_height(rows, final, live, reach, component, project)
                   if layers > marked else layers)
        result["annotated_height"] = refined
        upper = min(upper, layers, refined)
        if all((i in final) == (component[i] in final) for i in live):
            upper = marked  # ER112, even if no group separator fits
    if lower < 2 <= upper:
        witness = closing_fork(rows, final, live)
        if witness is not None:
            result["closing_fork"] = witness
            lower = 2

    assert lower <= upper
    if lower == upper:
        # If d=1 and there is a backward collision, the permutation lower
        # bound is n/log n. Report a leading coefficient, not a Theta claim.
        result["simultaneous_degree"] = lower
    else:
        result["simultaneous_degree_bounds"] = [lower, upper]
    return result


if __name__ == "__main__":
    print(json.dumps(classify(**json.load(sys.stdin)), indent=2))
