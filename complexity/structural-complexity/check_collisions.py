"""Exact finite checks for the weighted subset product and its marker gadgets."""

from fractions import Fraction
from itertools import combinations, product
from random import Random


def mask(elements):
    return sum(1 << element for element in elements)


def weight(mask_value, weights):
    return sum(w for i, w in enumerate(weights) if mask_value & (1 << i))


def overlap_families(left, right, targets):
    by_output = {w: set() for w in targets}
    for u in left:
        for v in right:
            w = u ^ v
            if w in by_output:
                by_output[w].add(u & v)
    return by_output


def sample_degrees(families, weights):
    return {
        w: {weight(c, weights) for c in overlaps}
        for w, overlaps in families.items()
        if 0 in overlaps
    }


def transform(values, weights, root, inverse=False):
    values = list(map(Fraction, values))
    for i, a in enumerate(weights):
        bit = 1 << i
        scale = root**a
        for start in range(0, len(values), 2 * bit):
            for lo in range(start, start + bit):
                hi = lo + bit
                p, q = values[lo], values[hi]
                if inverse:
                    values[lo] = (p + q) / 2
                    values[hi] = (p - q) / (2 * scale)
                else:
                    values[lo] = p + scale * q
                    values[hi] = p - scale * q
    return values


def sampled_product(left, right, weights, root):
    size = 1 << len(weights)
    f = transform([left.get(u, 0) for u in range(size)], weights, root)
    g = transform([right.get(v, 0) for v in range(size)], weights, root)
    return transform([a * b for a, b in zip(f, g)], weights, root, inverse=True)


def decoder(degrees):
    coefficients = [Fraction(1)]
    for d in sorted(degrees - {0}):
        pole = 4**d
        previous = coefficients
        coefficients = [Fraction(0)] * (len(previous) + 1)
        for j, value in enumerate(previous):
            coefficients[j] -= value * pole / (1 - pole)
            coefficients[j + 1] += value / (1 - pole)
    return coefficients


def compare_with_direct(left, right, weights, targets):
    families = overlap_families(left, right, targets)
    degrees = sample_degrees(families, weights)
    count = max(map(len, degrees.values()), default=0)
    samples = [sampled_product(left, right, weights, 2**j) for j in range(count)]
    expected = {w: 0 for w in targets}
    for u, a in left.items():
        for v, b in right.items():
            if not (u & v) and (u | v) in expected:
                expected[u | v] += a * b
    for w in targets:
        result = 0
        if w in degrees:
            result = sum(c * samples[j][w] for j, c in enumerate(decoder(degrees[w])))
        assert result == expected[w], (w, result, expected[w])
    return count


def check_products():
    random = Random(1729)
    # Enumerate every possible pair of supports on a two-element universe.
    subsets = range(4)
    for f_mask, g_mask in product(range(16), repeat=2):
        left = {u: 2 * u - 3 for u in subsets if f_mask & (1 << u)}
        right = {v: 3 * v - 1 for v in subsets if g_mask & (1 << v)}
        compare_with_direct(left, right, [1, 2], subsets)
    # Larger examples include arbitrary coefficients, sparse requested outputs,
    # and markers with widely separated degrees.
    for m in (3, 4, 5):
        for _ in range(12):
            all_sets = range(1 << m)
            left = {u: random.randrange(-8, 9) for u in all_sets if random.randrange(2)}
            right = {v: random.randrange(-8, 9) for v in all_sets if random.randrange(2)}
            targets = [w for w in all_sets if random.randrange(3)]
            weights = [random.randrange(1, 5) for _ in range(m)]
            compare_with_direct(left, right, weights, targets)
    support = {0: 2, 1: -3, 6: 7}
    assert compare_with_direct(support, support, [1, 1, 1], range(8)) == 3
    assert compare_with_direct(support, support, [2, 1, 1], range(8)) == 2


def check_blocks():
    for sizes, expected_count in [([1, 1, 1], 4), ([1, 2, 4], 8)]:
        support = {0}
        offset = 0
        subset_sums = {0}
        for size in sizes:
            block = mask(range(offset, offset + size))
            support |= {s | block for s in support}
            subset_sums |= {d + size for d in subset_sums}
            offset += size
        families = overlap_families(support, support, support)
        profiles = sample_degrees(families, [1] * offset)
        assert profiles[0] == subset_sums
        assert max(map(len, profiles.values())) == expected_count


def clause_reduction(variable_count, clauses):
    # Data coordinates start with four unit anchors and one double anchor.
    # Then come variable coordinates, fresh shifts, selectors and output tags.
    units = [1 << i for i in range(4)]
    double = 1 << 4
    variables = [1 << (5 + i) for i in range(variable_count)]
    next_coordinate = 5 + variable_count
    gadgets = []

    def equality(a, b):
        nonlocal next_coordinate
        shift = 1 << next_coordinate
        next_coordinate += 1
        gadgets.append({a, b, a | shift, b | shift})

    for unit in units[1:]:
        equality(units[0], unit)
    equality(double, units[0] | units[1])
    for variable in variables:
        gadgets.append({variable, units[0], double})
    for clause in clauses:
        assert len(set(clause)) == len(clause) == 3
        equality(sum(variables[i] for i in clause), sum(units))

    data_sets = sorted({0}.union(*gadgets))
    selectors = {c: 1 << (next_coordinate + i) for i, c in enumerate(data_sets)}
    next_coordinate += len(data_sets)
    all_selectors = sum(selectors.values())
    left = {c | selectors[c] for c in data_sets}
    right = set()
    targets = []
    for gadget in gadgets:
        tag = 1 << next_coordinate
        next_coordinate += 1
        targets.append(all_selectors | tag)
        right.update(tag | c | (all_selectors ^ selectors[c]) for c in gadget | {0})

    all_reached = {u ^ v for u in left for v in right}
    families = overlap_families(left, right, all_reached)
    relevant = {w for w, overlaps in families.items() if 0 in overlaps}
    assert relevant == set(targets)
    assert all(families[t] == gadget | {0} for t, gadget in zip(targets, gadgets))
    return families, next_coordinate


def check_reduction():
    examples = [
        (3, [(0, 1, 2)], True),
        (4, [(0, 1, 2), (1, 2, 3)], True),
        (4, list(combinations(range(4), 3)), False),
    ]
    for variable_count, clauses, satisfiable in examples:
        families, coordinates = clause_reduction(variable_count, clauses)
        found = False
        for assignment in product((0, 1), repeat=variable_count):
            weights = [1] * coordinates
            weights[4] = 2
            for i, value in enumerate(assignment):
                weights[5 + i] = 1 + value
            degrees = sample_degrees(families, weights)
            meets_budget = max(map(len, degrees.values())) <= 3
            satisfies = all(sum(assignment[i] for i in clause) == 1 for clause in clauses)
            assert meets_budget == satisfies
            found |= meets_budget
        assert found == satisfiable


if __name__ == "__main__":
    check_products()
    check_blocks()
    check_reduction()
    print("Weighted products, shared-sample decoding, block profiles and clause gadgets passed.")
