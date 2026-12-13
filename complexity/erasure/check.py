"""Deterministic finite checks for the erasure project. Standard library only."""
from collections import Counter, defaultdict
from functools import cache
from itertools import product, combinations
from math import ceil, comb, exp, floor, log, log2
from fractions import Fraction as F


def split(row):
    return row[:len(row) // 2], row[len(row) // 2:]


def residuals(table):
    layers = [{table}]
    while len(next(iter(layers[-1]))) > 1:
        layers.append({child for row in layers[-1] for child in split(row)})
    return layers


def advance(counts, d=1):
    incoming = [Counter(), Counter()]
    for row, n in counts.items():
        for a, child in enumerate(split(row)):
            incoming[a][child] += n
    return {r: (size + d - 1) // d for r, size in (incoming[0] | incoming[1]).items()}


def profile(table, caps):
    counts = {table: 1}
    widths = []
    for d in caps:
        counts = advance(counts, d)
        widths.append(sum(counts.values()))
    return tuple(widths)


def partitions(length, prefix=()):
    # Canonical renamings of all state assignments to the transitions.
    if len(prefix) == length:
        yield prefix
        return
    for name in range(max(prefix, default=-1) + 2):
        yield from partitions(length, prefix + (name,))


@cache
def assignments(width, d):
    return [p for p in partitions(2 * width)
            if all(max(Counter(p[a::2]).values()) <= d for a in (0, 1))]


@cache
def brute(rows, caps):
    # Enumerate physical machines, including nonminimal intermediate layers.
    if not caps:
        return ()
    targets = tuple(child for row in rows for child in split(row))
    best = [float("inf")] * len(caps)
    for names in assignments(len(rows), caps[0]):
        image = dict(zip(names, targets))
        if all(image[i] == r for i, r in zip(names, targets)):
            sizes = (len(image),) + brute(tuple(sorted(image.values())), caps[1:])
            best = list(map(min, best, sizes))
    return tuple(best)


def ent(values):
    counts = Counter(values)
    total = sum(counts.values())
    return sum(c * log2(total / c) for c in counts.values()) / total


def witness(layers, i, j):
    # Enumerate the prefix paths selected by the backward policy.
    paths = {row: [(row,)] for row in layers[i]}
    v = dict.fromkeys(layers[i], 1)
    for _ in range(i, j):
        arrivals = defaultdict(lambda: [[], []])
        for r, group in paths.items():
            for a, dest in enumerate(split(r)):
                arrivals[dest][a].extend(path + (a, dest) for path in group)
        paths = {r: max(g, key=len) for r, g in arrivals.items()}
        v = advance(v)
    full = [path for group in paths.values() for path in group]
    assert len(set(full)) == len(full) == sum(v.values())
    cost = ent(path[-1] for path in full)
    for t in range(0, 2 * (j - i), 2):
        cost += ent(p[t:t+3] for p in full) - ent(p[t+1:t+3] for p in full)
    assert abs(cost - log2(len(full))) < 1e-10
    return len(full)


def joint(table, caps, windows):
    # No factorization assumed for the two-copy implementation.
    counts = {(table, table): 1}
    for j, d in enumerate(caps, 1):
        sources = defaultdict(Counter)
        for pair, size in counts.items():
            for letters in product(range(2), repeat=2):
                child = tuple(split(row)[a] for row, a in zip(pair, letters))
                sources[child][letters] += size
        counts = {key: (max(c.values()) + d - 1) // d for key, c in sources.items()}
        terms = [windows[j, j] ** 2]
        denominator = 1
        for i in reversed(range(j)):
            denominator *= caps[i]
            terms.append(F(windows[i, j] ** 2, denominator))
        assert max(terms) <= sum(counts.values()) <= sum(terms)
        if max(caps[:j]) == 1:
            assert sum(counts.values()) == windows[0, j] ** 2


def check_small():
    for table in product((0, 1), repeat=8):
        layers = residuals(table)
        windows = {(i, j): witness(layers, i, j)
                   for j in range(4) for i in range(j + 1)}
        for caps in product((1, 2, 3, 4), repeat=2):
            schedule = (1,) + caps
            assert brute((table,), schedule) == profile(table, schedule)
            joint(table, schedule, windows)
    print("ER1–3: 256 truth tables × 16 schedules, brute transitions and joint widths;"
          " 2560 interval witnesses")


def check_rounding():
    for i in range(51):
        a, b = (1, 1) if i else (0, 1)
        for j in range(i, 51):
            assert (2*a + b) < (4 if i else 2) * 2**(j-i)
            a = 2*a + b
    state = [0, 0, 1]
    for j in range(1, 51):
        state = [(sum(state) + 1) // 2] * 2 + [(state[2] + 1) // 2]
        assert sum(state) == 2*j + 1
    print("ER3: all windows through 50 ticks of the two-reset example")


def check_slots():
    # ER4. Nonuniform binary rows, changing erasure caps. Check the actual
    # integer capacities with grid and reference rounding, at sample layers.
    n = 64
    reference = (0.625, 0.375)
    rows = [(0.875, 0.125), (0.25, 0.75)]
    costs = [sum(p*log2(p/q) for p, q in zip(row, reference)) for row in rows]
    c = 0
    for t, d in enumerate((1, 1, 2, 1, 4, 1, 1, 8) * 8, 1):
        old, c = c, max(0, c + max(costs) - log2(d))
        for row, cost in zip(rows, costs):
            occupied = set()
            for z in range(-3*n, 3*n+1):
                source = ceil(2 ** (24 + old + (t - 1 + z) / n))
                for a, (p, q) in enumerate(zip(row, reference)):
                    dest = z + ceil(n * (log2(p/q) - cost))
                    size = ceil(2 ** (24 + c + (t + dest) / n))
                    assert (dest, a) not in occupied
                    occupied.add((dest, a))
                    assert d * floor(size*q) >= ceil(source*p)
    pairs = list(combinations(range(6), 2))
    law = [{a: F(3, 20) if x in a else F(1, 40) for a in pairs} for x in range(6)]
    for x, row in enumerate(law):
        assert sum(row.values()) == 1
        for q in range(6):
            assert sum(row[a] for a in pairs if (x == q) != (q in a)) == F(1, 4)
    assert all(sum(row[a] for row in law) / 6 == F(1, 15) for a in pairs)
    print("ER4: integer routing under varying caps and the six-letter channel")


def check_register(n, m):
    # ER5. Compare exact integer slot counts, exit mass bound and total size.
    total = comb(n, m)
    loss = F(0)
    scale = F(n**8)
    for t in range(n+1):
        width = 0
        for r in range(max(0, m+t-n), min(t, m)+1):
            ways = comb(n-t, m-r)
            v = scale * ways / total
            if v < n**4:
                loss += F(comb(t, r)*ways, total)
                continue
            slots = 2 * ceil(v / 2)
            width += slots
            if t == n:
                continue
            for good in (m-r, n-t-m+r):
                alpha = F(good, n-t)
                nxt = 2 * (1+F(1, n)) * v * alpha
                if nxt >= n**4:
                    assert ceil(slots * alpha) <= ceil(nxt / 2)
        assert width <= scale * 2**(n-t) / total + 2*(t+1)
        scale *= 2 * (1+F(1, n))
    assert loss <= F(n+1, n**4)
    return loss


def check_feedback():
    # Units of log2(6)/4 give increments +1, -3 in the equality example.
    # A second test row with increments +2, -2 exercises a different variance.
    rows = [((1, F(3, 4)), (-3, F(1, 4))), ((2, F(1, 2)), (-2, F(1, 2)))]
    for word in product(range(2), repeat=8):
        law = {0: F(1)}
        for t, x in enumerate(word):
            row = rows[x]
            v = sum(p * u**2 for u, p in row)
            r = len(word) - t + 48
            next_law = defaultdict(F)
            marginal = defaultdict(F)
            for z, mass in law.items():
                tilt = {u: p * (1 - F(z*u, r*v)) for u, p in row}
                assert sum(tilt.values()) == 1 and min(tilt.values()) > 0
                assert sum(u*q for u, q in tilt.items()) == -F(z, r)
                for u, q in tilt.items():
                    next_law[z+u] += mass * q
                    marginal[u] += mass * q
            assert marginal == dict(row)
            assert sum(z*p for z, p in next_law.items()) == 0
            law = next_law
    print("ER10: exact conditional drift and unchanged marginals on 256 row sequences")


def check_flat():
    # Synthetic flat rows on two disjoint pairs in a four-sheet reference
    # support. Sheets 4 and 5 need new slots. Check the phase mechanism
    # independently of the question table and the asymptotic choice of h.
    reference = [F(1, 4)] * 4 + [F(0)] * 2
    T = [F(1, 6)] * 6
    events = 0
    seen = set()
    for r, y, x in product(range(3, 19), range(1, 9), range(2)):
        support = {2*x, 2*x+1}
        q = F(y, r)
        # A rational mixing schedule lets us test switching and exact
        # inversion. The proof only uses the power exponents in the bounds.
        mix = q if q < F(1, 2) else F(0)
        for a, ref in enumerate(reference):
            base = 2*ref if a in support else F(0)
            target = (1-mix)*base + mix*T[a]
            law = []
            for phase in (0, 1):
                event = a not in support
                prob = target if not event else (2*target if phase == (a >= 4) else F(0))
                law.append(prob)
                if not prob:
                    continue
                events += event
                dest = (r, x, y+event, (phase+event) % 2, a)
                assert dest not in seen
                seen.add(dest)
                # Uniform mixture with capped square in place of exponent b.
                lo, hi = [min(F(1, 2), F(v, r))**2 for v in (y, y+1)]
                eta = hi if event else lo
                assert 0 < (1-hi)*ref + lo/6 <= (1-eta)*ref + eta/6
            assert sum(law)/2 == target
    assert events > 0
    # Test the weighted event inequality and the harmonic event estimate
    # for all histories, including those with long gaps and either phase.
    for bits in product(range(2), repeat=12):
        y = 2
        weights = []
        harmonic = 0
        for t, event in enumerate(bits):
            r = 14-t
            if y/r >= 0.5:
                break
            if event:
                weights.append(log2(r/y))
                harmonic += 1/(r*(y/r)**0.875)
                y += 1
        assert harmonic <= sum(j**(-0.875) for j in range(2, y))/(r-1)**0.125 + 1e-10
        for phase in range(2):
            assert sum(weights[phase::2]) >= sum(weights)/2 - max(weights, default=0)
    print("ER8: flat-row phase laws, reversible routing and 4096 event histories")


def check_volume():
    # Six-letter score. Enumerate all sheets and compare the tilted laws.
    def score(a, x):
        return log(6)*(a[x] - 0.75) - 5/16*(sum(a)-2)

    c = 0.75*log(9/4) + 0.25*log(3/8)
    for a in product(range(2), repeat=6):
        weights = [exp(score(a, x)) for x in range(6)]
        z = sum(weights)/6
        if sum(a) == 2:
            assert abs(log(z)+c) < 1e-12
            assert abs(sum(w*b for w, b in zip(weights, a))/sum(weights)-0.75) < 1e-12
        else:
            assert log(z) < -c
    # Compare the original six-way tree to the backward coupling that
    # consumes pre-sampled scores only at maximizing sheets.
    pair, singleton = (1, 1, 0, 0, 0, 0), (1, 0, 0, 0, 0, 0)
    direct = 0
    for word in product(range(6), repeat=5):
        total = 0
        for x in word:
            total += score(singleton if total > 0 else pair, x)
        direct += max(1+total, 0)/6**5
    z = sum(exp(score(singleton, x)) for x in range(6))/6
    strict = [(score(singleton, i), multiplicity*exp(score(singleton, i))/(6*z))
              for i, multiplicity in [(0, 1), (1, 5)]]

    def coupled(draws, depth=0, used=0, total=0):
        if depth == len(draws):
            j = depth-used
            assert abs(sum(draws)-total) <= 4*j + 1e-12
            return max(1+total, 0)*exp(-total-c*used)*z**j
        if total > 0:
            return sum(p*coupled(draws, depth+1, used, total+s) for s, p in strict)
        return coupled(draws, depth+1, used+1, total+draws[used])

    estimate = 0
    for indicators in product(range(2), repeat=5):
        draws = [score(pair, 0 if b else 2) for b in indicators]
        estimate += 3**sum(indicators)/4**5 * coupled(draws)
    assert abs(estimate-direct) < 1e-11
    print("ER11: all 64 sheet scores and a five-step adaptive backward tree")


def check_three():
    z = 2 + 7**0.5
    lam, mu = log(z), log((2*z+1)/(z+2))
    def score(k, included):
        return lam*(included-0.75)-mu*(k-1.25)

    norm = [(k*exp(score(k, 1))+(3-k)*exp(score(k, 0)))/3 for k in range(4)]
    assert max(norm[0], norm[3]) < norm[1] and abs(norm[1]-norm[2]) < 1e-14
    rate = -log2(norm[1])
    assert 0.356726 < rate < 0.356727
    p = {k: k*z/(k*z+3-k) for k in (1, 2)}
    drift = {k: score(k, p[k]) for k in p}
    assert abs(3*p[1]+p[2]-3) < 1e-14
    assert drift[1] > 0 and abs(3*drift[1]+drift[2]) < 1e-14
    # Compute both sides of the tree identity by summing the same leaves
    # with the original and tilted probabilities, for three target values.
    for target in (0, 1, 3):
        original = tilted = 0
        for path in product((0, 1), repeat=10):
            total, mass, changed = 0, 1, 1
            for included in path:
                k = 1 if total < target else 2
                total += score(k, included)
                mass *= k/3 if included else 1-k/3
                changed *= p[k] if included else 1-p[k]
            original += mass*max(0, 1+total)
            tilted += changed*max(0, 1+total)*exp(-total)
        assert abs(original*2**(10*rate)-tilted) < 1e-11
    print("ER13: three-letter rate, opposite drifts and three backward trees")


def extrema(k, n):
    v = [1] + [0] * (k-1)
    for _ in range(n-1):
        v = [sum(v)] + v[:-1]
    return sum(v) + v[0]


def check_binary():
    best = {2: 0, 3: 0}
    for table in product((0, 1), repeat=16):
        width = max(map(len, residuals(table)))
        for cap in best:
            if width <= cap:
                best[cap] = max(best[cap], profile(table, (1,)*4)[-1])
    assert best == {k: extrema(k, 4) for k in best}
    for n in range(1, 13):
        for k in (2, 3, 4):
            table = []
            for word in product((0, 1), repeat=n):
                if k == 4:
                    a = b = 0
                    for x in word:
                        a, b = x, b if x else a
                    table.append(b)
                else:
                    state = 0
                    for x in word[:-1]:
                        state = (state + 1) % k if x else 0
                    table.append(((0, 1), (0, 0), (1, 1))[state][word[-1]])
            assert max(map(len, residuals(tuple(table)))) <= k
            widths = profile(tuple(table), (1,)*n)
            if k == 4:
                assert widths[:-1] == tuple(2**i for i in range(1, n))
            else:
                assert widths[-1] == extrema(k, n)
    assert [extrema(k, 10) for k in (2, 3)] == [144, 423]
    print("ER6: all 65536 four-bit Boolean functions, maxima", best,
          "and three families through n=12")


if __name__ == "__main__":
    check_small()
    check_rounding()
    check_slots()
    losses = [check_register(n, n//d-1) for n in (32, 96, 200) for d in (3, 5, 10)]
    assert any(losses)
    print("ER5: exact slot and exit bounds at nine parameter pairs, including dropped layers")
    check_binary()
    check_feedback()
    check_flat()
    check_volume()
    check_three()
