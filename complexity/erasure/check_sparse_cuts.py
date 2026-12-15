"""Check the sparse-cut argument on small inputs. Standard library only."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb


def rank(rows):
    basis = {}
    for v in rows:
        while v:
            j = v.bit_length()
            if j not in basis:
                basis[j] = v
                break
            v ^= basis[j]
    return len(basis)


def bits(x):
    return [i for i in range(x.bit_length()) if (x >> i) & 1]


def mask(indices):
    return sum(1 << i for i in indices)


def threshold():
    # With m=3h and 4h visits, at least 2h addresses occur once when none are omitted.
    # Taking a small subgroup, the count ratio approaches 2 per sampled position.
    h = 100000
    for k in (1, 5, 10):
        ratio = comb(4*h, k) / comb(2*h, k)
        assert 2**k <= ratio <= 1.001 * 2**k
    print("ER198: subset ratios at the 4/3 threshold")


def groups(order, selected, gap):
    result = []
    last = -gap-1
    for pos, i in enumerate(order):
        if (selected >> i) & 1:
            if pos - last > gap:
                result.append([])
            result[-1].append(i)
            last = pos
    return result


def run_checks():
    """Runs and incidence kernel. Enumerate all row orders at size five."""
    m = 5
    count = 0
    for perm in permutations(range(m)):
        for X, L in product(range(1, 1 << m), (1, 2)):
            first, second = range(m), perm
            left = groups(first, X, L)
            right = groups(second, X, L)
            vertices = [mask(group) for group in left + right]
            components = []
            for v in vertices:
                rest = []
                for old in components:
                    if v & old:
                        v |= old
                    else:
                        rest.append(old)
                components = rest + [v]
            nullity = X.bit_count() - rank(vertices)
            assert nullity == X.bit_count() - len(vertices) + len(components)
            for c in components:
                assert [g for g in left if mask(g) & c] == groups(first, c, L)
                assert [g for g in right if mask(g) & c] == groups(second, c, L)

            fibers = defaultdict(int)
            z = X
            while True:
                syndrome = tuple((z & g).bit_count() % 2 for g in vertices)
                fibers[syndrome] += 1
                # Recover run parities from 0/full sums and the intervening gaps.
                for side, (order, runs) in enumerate(((first, left), (second, right))):
                    values = [(z & mask(order[:j+1] if not side else order[j:])).bit_count() % 2
                              for j in range(m)]
                    total = z.bit_count() % 2
                    ends = [0 if not side else total]
                    for prev, nxt in zip(runs, runs[1:]):
                        start, stop = order.index(prev[-1]), order.index(nxt[0])
                        gap_values = values[start+side:stop+side]
                        assert len(gap_values) >= L and len(set(gap_values)) == 1
                        ends.append(gap_values[0])
                    ends.append(total if not side else 0)
                    assert [a ^ b for a, b in zip(ends, ends[1:])] == [
                        (z & mask(g)).bit_count() % 2 for g in runs]
                if not z:
                    break
                z = (z-1) & X
            assert set(fibers.values()) == {1 << nullity}
            count += 1
    print(f"ER200: {count} run decompositions and all their parity fibers")


def simulate(x):
    """A deliberately adaptive program on four A and four B bits."""
    state = 0
    trace, boundaries = [], [state]
    for i in range(4):
        queries = [i]
        state ^= (x >> i) & 1
        if state:
            j = 4 + (i*3 + 1) % 4
            queries.append(j)
            state ^= (x >> j) & 1
        if not state:
            j = (i+1) % 4
            queries.append(j)
            state ^= (x >> j) & 1
        boundaries.append(state)
        trace.append(queries)
    return trace, tuple(boundaries)


def rectangles():
    data = [simulate(x) for x in range(256)]
    total = 0
    for F, D in product(range(16), repeat=2):
        grouped = defaultdict(list)
        for value, (path, boundaries) in enumerate(data):
            inside = [v for i, block in enumerate(path) if (F >> i) & 1 for v in block]
            outside = [v for i, block in enumerate(path) if not ((F >> i) & 1) for v in block]
            a, b = mask(set(inside)), mask(set(outside))
            X = (~b) & 15
            Y = (D << 4) & ~a
            counts = tuple(sum((v >= 4) == color for v in block)
                           for block in (inside, outside) for color in range(2))
            # The inside transcript and a correct A count rule identify X on visible bits.
            recovered = mask(i for i in range(4) if inside.count(i) and
                             inside.count(i) == sum(block.count(i) for block in path))
            assert recovered == X & a
            k = min(2, X.bit_count())
            mass = Fraction()
            for labels in combinations(bits(X), k):
                P = mask(labels)
                fixed = value & ~(P | Y)
                key = (P, Y, fixed, X.bit_count(), boundaries, counts, (a & 15).bit_count())
                grouped[key].append(value)
                mass += Fraction(1, comb(X.bit_count(), k))
            assert mass == 1
        for (P, Y, fixed, *unused), words in grouped.items():
            ps, ys = {v & P for v in words}, {v & Y for v in words}
            assert {a | b | fixed for a in ps for b in ys} == set(words)
            total += 1
    print(f"ER198-199: {total} weighted adaptive rectangles and count recovery")


if __name__ == "__main__":
    threshold()
    run_checks()
    rectangles()
