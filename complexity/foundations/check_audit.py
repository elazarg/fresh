"""Finite checks for the preparation and exact restoration arguments."""
from collections import Counter
from itertools import combinations, product
from random import Random


def local_scores(gates):
    """All 2^12 inputs to a depth-one, six-site window opened into a line."""
    scores = []
    for a in range(64):
        count = 0
        for d in range(64):
            initial = [(d >> i & 1) + 2*(a >> i & 1) for i in range(6)]
            out = initial.copy()
            for i, perm in gates:
                x, y = initial[i:i+2]
                out[i:i+2] = divmod(perm[4*x+y], 4)
            count += all(out[i] == (initial[i] & 2) + (initial[i-1] & 1)
                         for i in range(1, 5))
        scores.append(count)
    assert sum(scores) <= 32*64
    return scores


def lists():
    rng = Random(173)
    samples = []
    for start in (0, 1):
        for _ in range(3):
            gates = [(i, rng.sample(range(16), 16)) for i in range(start, 5, 2)]
            samples.append(local_scores(gates))
    samples.append(local_scores([]))
    for l, r in zip(samples, reversed(samples)):
        # Arbitrary, correlated, unnormalized prior on a pair of windows.
        mass = [[rng.randrange(20) + 99*(i == j) for j in range(64)] for i in range(64)]
        left = [sum(x*y for x, y in zip(row, r)) for row in mass]
        old = sum(x*y for x, y in zip(l, left))
        selected = sorted(range(64), key=left.__getitem__)[-32:]
        new = 64*sum(left[i] for i in selected)
        right = [sum(mass[i][j] for i in selected) for j in range(64)]
        final = 64**2*sum(sorted(right)[-32:])
        assert old <= new <= final

    for w in range(1, 10):
        for n in range(3*w, 7*w):
            windows = [set(range(i, i+w)) for i in range(0, n-w+1, w)]
            for start in range(n):
                region = {(start+k) % n for k in range(3*w)}
                assert any(s <= region for s in windows)


def flip(controls, target, helper):
    """Compile a positive controlled flip down to at most two controls."""
    assert len(set([*controls, target, helper])) == len(controls)+2
    if len(controls) <= 2:
        return [(sum(1 << i for i in controls), 1 << target)]
    u = flip(controls[:2], helper, target)
    v = flip([helper, *controls[2:]], target, controls[0])
    return (u+v)*2


def edge(a, b, k):
    assert (a ^ b).bit_count() == 1
    target = (a ^ b).bit_length()-1
    controls = [i for i in range(k) if i != target]
    neg = [(0, 1 << i) for i in controls if not (a >> i & 1)]
    return neg + flip(controls, target, k) + neg


def transpose(a, b, k):
    steps = []
    for i in range(k):
        if (a ^ b) >> i & 1:
            steps.append(edge(a, a ^ (1 << i), k))
            a ^= 1 << i
    return [gate for path in steps + steps[:-1][::-1] for gate in path]


def execute(word, gates):
    for mask, bit in gates:
        if word & mask == mask:
            word ^= bit
    return word


def recoding():
    for k in range(1, 7):
        words = range(1 << k)
        # Each swap is tested with both initial values of the helper.
        for a, b in zip(words, reversed(words)):
            gates = transpose(a, b, k)
            for word, helper in product(words, (0, 1)):
                target = {a: b, b: a}.get(word, word)
                assert execute(word | (helper << k), gates) == target | (helper << k)

        rng = Random(k)
        chosen = set(rng.sample(words, 1 << (k-1)))
        zero = {a for a in words if not (a & 1)}
        gates = [gate for a, b in zip(sorted(chosen-zero), sorted(zero-chosen))
                 for gate in transpose(a, b, k)]
        for helper in (0, 1):
            image = {execute(a | (helper << k), gates) for a in chosen}
            assert image == {a | (helper << k) for a in zero}


def support(s, table):
    for x, y in product(range(1 << s), repeat=2):
        z = (y.bit_count() ^ (table >> x)) & 1
        xb = tuple(x >> i & 1 for i in range(s))
        yb = tuple(y >> i & 1 for i in range(s))
        yield (*yb[:-1], *xb, z, yb[-1])


def statistics():
    for s in (2, 3):
        b = 2*s+1
        averaged = Counter()
        for table in range(1 << (1 << s)):
            words = list(support(s, table))
            assert len(set(words)) == 1 << (b-1)
            averaged.update(words)
            # Each proper contiguous subword omits an endpoint.
            assert len({x[1:] for x in words}) == len(words)
            assert len({x[:-1] for x in words}) == len(words)
            for sample in combinations(range(b), s):
                counts = Counter(tuple(x[i] for i in sample) for x in words)
                assert len(counts) == 1 << s and len(set(counts.values())) == 1
            assert any((sum(w[:s-1])+sum(w[-2:])) % 2 for w in words) == bool(table)
            # Flipping a single truth-table entry changes exactly 1/N of draws.
            altered = support(s, table ^ 1)
            assert sum(x != y for x, y in zip(words, altered)) == 1 << s
        assert len(averaged) == 1 << b and len(set(averaged.values())) == 1


if __name__ == "__main__":
    lists()
    recoding()
    statistics()
    print("Preparation audit OK: local scores, lists, reversible encodings, table statistics")
