"""RU27. Check the stopped-path partition with exact rational arithmetic."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product


def circuit(n):
    """Walsh butterfly, conditional means, and deliberately canceling paths."""
    N = 1 << n
    dag = [[] for _ in range(N)]

    def gate(*edges):
        dag.append(edges)
        return len(dag) - 1

    rows = list(range(N))
    for bit in range(n):
        step = 1 << bit
        rows = [gate((rows[i & ~step], F(1, 2)),
                     (rows[i | step], F(-1 if i & step else 1, 2)))
                for i in range(N)]
    outputs = {(0, 0): rows[0]}
    for a, b in product(range(1, N), range(2)):
        v = gate((rows[0], 1), (rows[a], (-1) ** b))
        # These extra paths cancel. They include short paths and reuse inputs.
        if (a + b) % 3:
            x = a % 3
            w = gate((v, 1), (x, F(3, 2)))
            v = gate((w, 1), (x, F(-3, 2)))
        outputs[a, b] = v
    return dag, outputs


def dyadic_upper(value):
    assert value > 0
    u = F(1)
    while u < value:
        u *= 2
    while u / 2 >= value:
        u /= 2
    return u


def paths(dag, node, N, weight=F(1), prefix=()):
    prefix += (node,)
    if node < N:
        yield prefix, weight
    for child, c in dag[node]:
        yield from paths(dag, child, N, weight * c, prefix)


def check(n, subset, B, h, seen):
    N = 1 << n
    dag, outputs = circuit(n)
    m = len(subset)
    s = len(dag) - N
    W = {(o, x): (-1) ** (((o[0] & x).bit_count() + o[1]) % 2)
         for o in subset for x in range(N)}
    target = {k: F(1 if k[0] == (0, 0) else 1 + w, N) for k, w in W.items()}
    d = [F(1)] * N
    for edges in dag[N:]:
        d.append(sum(abs(c) * d[u] for u, c in edges))

    # Build the stops by propagation, independent of direct path enumeration.
    f = [defaultdict(F) for _ in dag]
    alpha = [defaultdict(F) for _ in dag]
    for o in subset:
        v = outputs[o]
        f[v][o] = alpha[v][o] = d[v]
    R = sum(d[outputs[o]] for o in subset)
    stops = {}
    for v in reversed(range(len(dag))):
        t = sum(f[v].values())
        if t >= h:
            stops[v] = t
            continue
        for u, c in dag[v]:
            for o in f[v]:
                f[u][o] += f[v][o] * abs(c) * d[u] / d[v]
                alpha[u][o] += alpha[v][o] * c * d[u] / d[v]
    assert sum(stops.values()) <= R

    signed, q = defaultdict(F), defaultdict(F)
    direct, raw = defaultdict(F), defaultdict(F)
    short, long_mass = defaultdict(F), F(0)
    for o in subset:
        for path, weight in paths(dag, outputs[o], N):
            k = o, path[-1]
            signed[k] += weight
            q[k] += abs(weight)
            v = next((u for u in path if u in stops), None)
            if v is not None:
                direct[v, k] += weight
                raw[v, k] += abs(weight)
            elif 2 * (len(path) - 1) >= n:
                long_mass += abs(weight)
            else:
                short[k] += weight
    assert all(signed[k] == target[k] for k in W)
    assert sum(q.values()) == R
    assert long_mass <= F(2 * h * s, n)
    E = {k for k in W if q[k] * N > B}
    T = sum(q[k] for k in E)
    assert sum(abs(target[k]) for k in E) <= 2 * R / B
    A = defaultdict(F)
    light_short = F(0)
    for k, value in short.items():
        if k in E:
            A[k] += value
        else:
            light_short += abs(value)
    assert light_short ** 2 * N <= (m * B) ** 2
    if short:
        seen.add("short")
    if long_mass:
        seen.add("long")

    light_correlation = F(0)
    for v, t in stops.items():
        g, beta = defaultdict(F), defaultdict(F)
        for path, weight in paths(dag, v, N):
            g[path[-1]] += abs(weight) / d[v]
            beta[path[-1]] += weight / d[v]
        assert sum(g.values()) == 1
        rectangles = defaultdict(F)
        for k in product(tuple(f[v]), tuple(g)):
            o, x = k
            assert raw[v, k] == f[v][o] * g[x]
            assert direct[v, k] == alpha[v][o] * beta[x]
            if raw[v, k]:
                i, j = dyadic_upper(f[v][o]), dyadic_upper(g[x])
                if i * j * N > 4 * B:
                    seen.add("heavy")
                    assert k in E
                    A[k] += direct[v, k]
                else:
                    seen.add("light")
                    rectangles[i, j] += W[k] * direct[v, k]
        corr = sum(map(abs, rectangles.values()))
        assert corr ** 2 <= 100 * B * t
        light_correlation += corr
    assert light_correlation ** 2 * h <= 100 * B * R ** 2
    assert set(A) <= E
    assert sum(W[k] * value for k, value in A.items()) >= (
        m - light_correlation - long_mass - light_short)
    assert T >= sum(abs(A[k]) + abs(target[k] - A[k]) for k in E)
    # A rational version of (1), using the actual three error terms.
    assert m - T / 2 <= R / B + light_correlation + long_mass + light_short


def main():
    seen, count = set(), 0
    for n in range(2, 6):
        _, outputs = circuit(n)
        for subset in (list(outputs), list(outputs)[1::3]):
            for B, h in product((1, 3, 9), (1, 3, 7, 1000)):
                check(n, subset, B, h, seen)
                count += 1
    assert seen == {"heavy", "light", "short", "long"}
    print(f"RU27: {count} rational circuit, subset and threshold checks passed")


if __name__ == "__main__":
    main()
