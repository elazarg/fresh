"""Enumerate binary subspaces, invert their marks, and verify reference costs."""
from collections import defaultdict, deque
from fractions import Fraction
from itertools import product


def spaces(d):
    group = range(2**d)
    found = {frozenset([0])}
    layer = found.copy()
    while layer:
        layer = {h | {x ^ v for x in h} for h in layer for v in group if v not in h} - found
        found |= layer
    return sorted(found, key=len, reverse=True)


def inverted_changes(d, subs, chosen):
    """Recover primitive integral orbit differences by triangular elimination."""
    changes = {}
    denominator = 1
    for h in subs:
        mark = Fraction(h == chosen)
        for over, count in changes.items():
            if h < over:
                mark -= count * (2**d // len(over))
        mult = mark / (2**d // len(h))
        if mult:
            changes[h] = mult
            denominator = max(denominator, mult.denominator)  # all are powers of two
    changes = {h: int(denominator * v) for h, v in changes.items()}
    for u in subs:
        mark = sum(c * (2**d // len(h)) for h, c in changes.items() if u <= h)
        assert mark == (denominator if u == chosen else 0)
    return denominator, changes


def cut_value(d, family, subs):
    k = len(family[0]).bit_length() - 1
    q = 2**(d-k+1)
    cap = defaultdict(dict)

    def arc(a, b, val):
        cap[a][b] = val
        cap[b][a] = 0

    source, sink = "source", "sink"
    relevant = [h for h in subs if any(h <= plane for plane in family)]
    weights = {}
    for h in relevant:
        j = k - (len(h).bit_length() - 1)
        weights[h] = q * 2**(j*(j-1)//2)
    large = 1 + sum(weights.values())
    for h, weight in weights.items():
        even = (k - (len(h).bit_length()-1)) % 2 == 0
        helper = ("subspace", h)
        if even:
            arc(helper, sink, weight)
        else:
            arc(source, helper, weight)
        for n, plane in enumerate(family):
            if h <= plane:
                if even:
                    arc(n, helper, large)
                else:
                    arc(helper, n, large)
    # Integral augmenting paths until the source is separated from the sink.
    total = 0
    while True:
        previous = {source: None}
        queue = deque([source])
        while queue and sink not in previous:
            a = queue.popleft()
            for b, value in cap[a].items():
                if value and b not in previous:
                    previous[b] = a
                    queue.append(b)
        if sink not in previous:
            return total
        path = []
        b = sink
        while b != source:
            a = previous[b]
            path.append((a, b))
            b = a
        flow = min(cap[a][b] for a, b in path)
        for a, b in path:
            cap[a][b] -= flow
            cap[b][a] += flow
        total += flow


def main():
    for d in (2, 3, 4):
        subs = spaces(d)
        for k in range(1, d+1):
            family = [p for p in subs if len(p) == 2**k]
            costs = []
            for plane in family:
                multiplier, delta = inverted_changes(d, subs, plane)
                assert multiplier == 2**(d-k+1)
                costs.append({h: v * (2**d // len(h)) for h, v in delta.items()})
            def price(signs):
                return sum(max([0] + [sign*c.get(h, 0) for sign, c in zip(signs, costs)])
                           for h in subs)
            odd, even = [price([sign]*len(family)) for sign in (-1, 1)]
            assert (odd < even) if k < d else (odd == even)
            uniform = odd
            assert uniform == cut_value(d, family, subs)
            if len(family) <= 7:
                assert uniform == min(price(s) for s in product((-1, 1), repeat=len(family)))
            print(f"binary d={d}, k={k}: common minimum {uniform}")
    core = spaces(4)
    family = [h for h in core if len(h) == 4]
    extra = [frozenset((0, a, b, a ^ b)) for a, b in ((16, 32), (64, 128))]
    subs = core + extra + [frozenset((0, x)) for h in extra for x in h if x]
    assert cut_value(8, family + extra, subs) == 2432
    print("37-plane mixed family: minimum 2432")


if __name__ == "__main__":
    main()
