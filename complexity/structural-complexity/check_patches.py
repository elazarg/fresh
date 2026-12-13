"""Checks for DT69 and DT70 on small promises, weighted covers and binary forms."""
from itertools import combinations, combinations_with_replacement, product
from math import comb
from collections import Counter

ANY = -1


def fits(word, pattern):
    return all(y == ANY or x == y for x, y in zip(word, pattern))


def overwrite(word, pattern):
    return tuple(x if y == ANY else y for x, y in zip(word, pattern))


def closure(words):
    return tuple(col[0] if len(set(col)) == 1 else ANY for col in zip(*words))


def majority(a, b, c):
    return tuple(int(x+y+z >= 2) for x, y, z in zip(a, b, c))


def bijunctive():
    cube = list(product((0, 1), repeat=3))
    domains = overwrites = unions = 0
    for mask in range(1, 1 << len(cube)):
        z = {x for i, x in enumerate(cube) if mask >> i & 1}
        if not all(majority(*triple) in z for triple in combinations(z, 3)):
            continue
        domains += 1
        for p in product((ANY, 0, 1), repeat=3):
            legal = [x for x in z if fits(x, p)]
            if not legal:
                continue
            patch = closure(legal)
            for base in z:
                assert overwrite(base, patch) in legal
                overwrites += 1
        # All collections of heavy literals are partial assignments.
        for p in product((ANY, 0, 1), repeat=3):
            atoms = [(i, bit) for i, bit in enumerate(p) if bit != ANY]
            if all(any(all(x[i] == bit for i, bit in part) for x in z)
                   for r in (1, 2) for part in combinations(atoms, r)):
                assert any(fits(x, p) for x in z)
                unions += 1
    return domains, overwrites, unions


def blocks():
    # An array with one marked site. Majority is illegal, yet no set of 2t
    # coordinates detects this. A patch replaces the entire selected block.
    t = 2
    width = 7
    z = [tuple(int(i == j) for i in range(width)) for j in range(width)]
    base = (0,)*width
    assert base not in z
    for indices in combinations(range(width), 2*t):
        assert any(all(x[i] == base[i] for i in indices) for x in z)
    # Source label names an array and position. The logical helper
    # consists of an independent marked word in each of three arrays.
    samples = [(i, j) for i in range(3) for j in range(width)]
    probes = 0
    for label in samples:
        predictions = []
        for sample in samples:
            words = [base]*3
            words[sample[0]] = z[sample[1]]
            predictions.append(words[label[0]][label[1]])
        assert sum(predictions) == 1 and predictions[samples.index(label)] == 1
        probes += len(predictions)
    # An explicit no-split distribution for alpha=1/(4mt^2).
    m = 1024
    large = 4*m*t*t+1
    assert 1/large < 1/(4*m*t*t) and large > 2*t
    return probes


def sample_vectors():
    # Exhaust all surviving label sets and possible transcripts (subsets
    # on which the vector is constant) for a small colored rectangle cover.
    words = list(product((0, 1), repeat=3))
    records = [(j, c) for j in range(3) for c in range(2)]
    checked = 0
    for base in words:
        for sample in combinations_with_replacement(records, 4):
            if max(Counter(j for j, c in sample if base[j] != c).values(), default=0) > 2:
                continue
            groups = {}
            for label in range(3):
                vector = (base[label],)+tuple(c if j == label else base[label]
                                             for j, c in sample)
                groups.setdefault(vector, set()).add(label)
            for vector, labels in groups.items():
                opposite = [i for i, (j, c) in enumerate(sample)
                            if c != vector[0] and j in labels]
                assert all(vector[i+1] != vector[0] for i in opposite)
                assert len(opposite) <= 2
                checked += 1
    return checked


def pairs():
    count = 0
    for sizes in combinations_with_replacement(range(1, 8), 5):
        n = sum(sizes)
        total = comb(n, 2)-sum(comb(s, 2) for s in sizes)
        left = sizes[-1] if 2*sizes[-1] > n else 0
        if not left:
            for s in sizes:
                left += s
                if 4*left >= n:
                    break
        assert 8*left*(n-left) >= 3*total
        count += 1
    return count


def span(forms):
    space = {0}
    for f in forms:
        space |= {x ^ f for x in space}
    return space


def parity(x, f):
    return (x & f).bit_count() % 2


def linear():
    # Construct the basis from multiple leaves, then test *all* choices of
    # fictitious base, marked set and leaf replies against actual feasibility.
    cases = successes = 0
    for family in (((3, 6), (5, 12), (9, 10)), ((7, 14), (12, 11), (3, 15, 6)),
                   ((1, 3, 7), (2, 4), (5, 10, 15))):
        for h in range(16):
            basis = []
            measured = set()
            for leaf in family:
                for f in sorted(span(leaf)):
                    if f & ~h == 0 and f not in span(basis):
                        basis.append(f)
                        measured.update(leaf)
            assert len(basis) <= h.bit_count()
            # Use linearity to take the real input to be 0. A possible
            # leaf may still disagree with the actual word on unasked forms.
            actual = [x for x in range(16) if not any(parity(x, f) for f in measured)]
            for base in range(16):
                if any(parity(base, f) for f in basis):
                    continue
                for leaf in family:
                    used = 0
                    for f in leaf:
                        used |= f
                    for values in product((0, 1), repeat=len(leaf)):
                        def valid(x):
                            return tuple(parity(x, f) for f in leaf) == values
                        cases += 1
                        if any(valid(x) for x in actual):
                            assert any(valid(base ^ change) for change in range(16)
                                       if not (change & ~(used & ~h)))
                            successes += 1
    return cases, successes


if __name__ == "__main__":
    print("DT70: affine cases and surviving alternatives", linear())
    print("DT69: domains, overwrites, consistent unions", bijunctive())
    print("DT69:", blocks(), "block entries,", sample_vectors(), "vectors,", pairs(), "splits")
