"""DT42–44, DT51. Direct decisions, credit loops and rounded timing profiles."""
from fractions import Fraction as F
from math import prod
from itertools import combinations, product

from check_calls import depths, mask_of, solve


def scalar():
    fast, slow = 1, 1
    for j in range(2, 9):
        bits = list(product(range(2), repeat=j))
        labels = [x[0]+1 if sum(x) % 2 else 0 for x in bits]
        raw = tuple(mask_of(col) for col in zip(*bits))
        encoded = (mask_of(sum(x) % 2 for x in bits),) + raw[1:]
        for menu in (raw, encoded):
            assert solve(labels, menu) == j
        fast = solve(labels, encoded, tails=(fast, 0, 0))
        slow = solve(labels, raw, tails=(slow, 0, 0))
        assert fast == j and slow == j*(j+1)//2
        for r in range(1, 6):
            assert solve(labels, encoded, tails=(j+r-1, 0, 0)) == j+r
            assert solve(labels, raw, tails=(j*r, 0, 0)) == j*(r+1)
    for t in range(1, 101):
        assert max(d*(t+1-d) for d in range(1, t+1)) == (t+1)**2//4
    print("Scalar bounds, binary menus through 8 bits and repetition through T=100.")


def minimize(rows):
    return frozenset(v for v in rows if not any(
        v != w and all(i <= j for i, j in zip(w, v)) for w in rows))


def small_profiles():
    # All distinct binary questions on four rows, up to complement.
    labels = (0, 0, 1, 2)
    profiles = set()
    for m in range(1, 8):
        for menu in combinations(range(1, 8), m):
            vectors = {(max(a, b), c, d) for a, b, c, d in depths(labels, menu)}
            if vectors:
                profiles.add(minimize(vectors))
    return profiles


def call(profile, tails):
    return min(max(x+y for x, y in zip(v, tails)) for v in profile)


def loop(profile, charges, horizon):
    value = [0]*max(charges)
    for credit in range(max(charges), horizon+1):
        value.append(call(profile, [value[credit-x] for x in charges]))
    return value


def ratios(profiles):
    for a, b in product(profiles, repeat=2):
        def match(v):
            return min(max(F(x, y) for x, y in zip(w, v)) for w in b)
        witness = max(a, key=match)
        gamma = match(witness)
        av = loop(a, witness, 128)
        bv = loop(b, witness, 128)
        for i in range(max(witness), len(av)):
            assert av[i] <= i
            assert gamma*(i-max(witness)+1) <= bv[i] <= gamma*av[i]
    print(len(profiles)**2, "ordered profile pairs checked on credit loops through 128.")


def round_up(x, s):
    p = F(1)
    while p < x:
        p *= s
    return p


def summaries(profiles):
    # Larger profiles from replacing one question by an expensive test.
    # Keep only actual attainable profiles here, via additive parity blocks
    # with the third label as default and two variable prices.
    for i, j in product((1, 3, 10, 50), repeat=2):
        profiles.add(frozenset(((i, i+j, i+j), (i+j, j, i+j))))
    for profile in profiles:
        m = tuple(map(min, zip(*profile)))
        assert 2*max(m) <= sum(m)
        for l in (3, 6, 12):
            s = 1+F(3, l)
            kept = [v for v in profile if all(x <= (l+3)*y for x, y in zip(v, m))]
            for a in profile:
                # Probe i of the main tree, or the m_j-th turn of specialist j.
                schedule = [min(x+3*((x-1)//l), (l+3)*y)
                            for x, y in zip(a, m)]
                assert any(all(x <= y for x, y in zip(v, schedule)) for v in kept)
                assert any(all(round_up(x, s) <= s*s*y for x, y in zip(v, a))
                           for v in kept)
    print(len(profiles), "profiles with three schedule granularities passed.")


def reference(profiles):
    # In addition to small menus, vary q using all binary identification
    # trees on q answers with arbitrary subset questions via Kraft equality.
    for q in range(2, 7):
        profiles.add(frozenset(v for v in product(range(1, q), repeat=q)
                               if sum(2**(q-x) for x in v) == 2**q))
    comparisons = 0
    for profile in profiles:
        b = min(profile, key=prod)
        q = len(b)
        assert b.count(max(b)) >= 2
        for a in profile:
            assert prod(b) <= 2**q * prod(map(min, a, b))
        for batch in (1, 2, 4):
            s = 1 + F(1, batch)

            def exponent(x):
                i = 0
                while s**i < x:
                    i += 1
                return i

            cap = exponent(batch+1)
            base = tuple(map(exponent, b))
            marked = set()
            for v in profile:
                if all(x <= (batch+1)*y for x, y in zip(v, b)):
                    offsets = tuple(exponent(x)-j for x, j in zip(v, base))
                    assert max(offsets) <= cap
                    loss = sum(max(0, -x) for x in offsets)
                    assert s**loss <= (2*s)**q
                    marked.add(offsets)
            decoded = [tuple(s**(i+j) for i, j in zip(base, v)) for v in marked]
            for a in profile:
                assert any(all(x <= s*s*y for x, y in zip(v, a)) for v in decoded)
                comparisons += 1
    print(comparisons, "reference schedule comparisons through six answers.")


if __name__ == "__main__":
    scalar()
    examples = small_profiles()
    ratios(examples)
    summaries(examples)
    reference(examples)
