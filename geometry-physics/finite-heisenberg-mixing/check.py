from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from random import Random


def vector_add(x, y, p):
    return tuple((a + b) % p for a, b in zip(x, y))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def multiply(left, right, forms, p):
    x, z = left
    y, w = right
    half = pow(2, -1, p)
    bracket = tuple(sum(a * dot(row, y) for a, row in zip(x, form)) for form in forms)
    return vector_add(x, y, p), vector_add(vector_add(z, w, p), tuple(half * c for c in bracket), p)


def powers(gate, forms, p):
    value = (0,) * len(gate[0]), (0,) * len(gate[1])
    for _ in range(p):
        yield value
        value = multiply(value, gate, forms, p)


def histogram(word, forms, p):
    zero = (0,) * len(forms[0]), (0,) * len(forms)
    counts = Counter({zero: 1})
    for gate in word:
        next_counts = Counter()
        for step in powers(gate, forms, p):
            for state, count in counts.items():
                next_counts[multiply(state, step, forms, p)] += count
        counts = next_counts
    return counts


def variation(word, forms, p):
    counts = histogram(word, forms, p)
    size = p ** (len(forms[0]) + len(forms))
    total = sum(counts.values())
    deviation = sum(abs(size * count - total) for count in counts.values())
    deviation += total * (size - len(counts))
    return Fraction(deviation, 2 * size * total)


def support_under_reuse(gates, forms, p):
    zero = (0,) * len(forms[0]), (0,) * len(forms)
    seen = {zero}
    todo = [zero]
    while todo:
        state = todo.pop()
        for gate in gates:
            neighbor = multiply(state, gate, forms, p)
            if neighbor not in seen:
                seen.add(neighbor)
                todo.append(neighbor)
    return len(seen)


def translation_test(word, forms, p):
    # Enumerate seeds and characters to check the stated criterion directly.
    horizontal = [gate[0] for gate in word]
    lift = [gate[1] for gate in word]
    length = len(word)
    zero = (0,) * len(forms[0])
    horizontal_image = set()
    kernel = []
    for seed in product(range(p), repeat=length):
        endpoint = tuple(dot(seed, column) % p for column in zip(*horizontal))
        horizontal_image.add(endpoint)
        if endpoint == zero:
            kernel.append(seed)
    if len(horizontal_image) != p ** len(zero):
        return False
    for character in product(range(p), repeat=len(forms)):
        if any(character):
            polar = [[0] * length for _ in word]
            for i in range(length):
                for j in range(i + 1, length):
                    bracket = tuple(sum(a * dot(row, horizontal[j])
                                        for a, row in zip(horizontal[i], form)) for form in forms)
                    polar[i][j] = polar[j][i] = dot(character, bracket)
            linear = [dot(character, z) for z in lift]
            if not any(dot(seed, linear) % p and all(dot(seed, row) % p == 0 for row in polar)
                       for seed in kernel):
                return False
    return True


def standard_form(n):
    return tuple(tuple(int(j == i + n) - int(i == j + n)
                       for j in range(2 * n)) for i in range(2 * n))


def matching_orders():
    n, p = 2, 3
    forms = (standard_form(n),)
    basis = [tuple(int(i == j) for j in range(2 * n)) for i in range(2 * n)]
    gates = [(vector, (0,)) for vector in basis] + [((1, 1, 0, 0), (1,))]
    correct = 0
    for order in permutations(range(2 * n + 1)):
        success = all((order.index(i) - order.index(i + n))
                      * (order.index(2 * n) - order.index(i + n)) > 0 for i in range(n))
        assert variation([gates[i] for i in order], forms, p) == (0 if success else Fraction(2, 9))
        correct += success
    assert correct == 54
    return correct


def circuit_omissions():
    forms = (((0, 0, 1, 0), (0, 0, -1, 1), (-1, 1, 0, -1), (0, -1, 1, 0)),)
    gates = [(tuple(int(i == j) for j in range(4)), (0,)) for i in range(4)]
    gates.append(((-1,) * 4, (1,)))
    for p in (3, 5):
        assert variation(gates, forms, p) == 0
        order = [gates[i] for i in (0, 2, 1, 3, 4)]
        assert variation(order, forms, p) > 0
        for deleted in range(5):
            remainder = gates[:deleted] + gates[deleted + 1:]
            assert support_under_reuse(remainder, forms, p) == p ** 5
            assert variation(remainder, forms, p) > 0


def vector_center():
    forms = (((0, 0), (0, 0)), standard_form(1))
    word = [((1, 0), (0, 0)), ((0, 1), (0, 0)), ((1, 0), (1, 0)), ((0, 0), (0, 1))]
    for p in (3, 5):
        assert variation(word, forms, p) == 0
        assert translation_test(word, forms, p)
        # Direct multiplication checks the displacement of each seed direction.
        gate_powers = [list(powers(gate, forms, p)) for gate in word]

        def endpoint(seed):
            state = ((0, 0), (0, 0))
            for i, value in enumerate(seed):
                state = multiply(state, gate_powers[i][value % p], forms, p)
            return state

        seeds = list(product(range(p), repeat=4))
        required = {(0, z) for z in range(p)}
        constant_directions = set()
        for t, z in product(range(p), repeat=2):
            direction = (-t, 0, t, z)
            displacements = set()
            for seed in seeds:
                original = endpoint(seed)
                shifted = endpoint(vector_add(seed, direction, p))
                assert original[0] == shifted[0]
                displacements.add(tuple((a - b) % p for a, b in zip(shifted[1], original[1])))
            if len(displacements) == 1:
                constant_directions.add((t, z))
        assert constant_directions == required


def random_words():
    rng = Random(8091)
    checked = 0
    for central_dim in (1, 2):
        forms = (standard_form(1),) if central_dim == 1 else (standard_form(1), ((0, 0), (0, 0)))
        p = 3
        for _ in range(110):
            gates = [(tuple(rng.randrange(p) for _ in range(2)),
                      tuple(rng.randrange(p) for _ in range(central_dim)))
                     for _ in range(rng.randint(2, 6))]
            assert (variation(gates, forms, p) == 0) == translation_test(gates, forms, p)
            checked += 1
    return checked


def main():
    correct = matching_orders()
    circuit_omissions()
    vector_center()
    checked = random_words()
    print(f"All 120 orders checked ({correct} exact), five deletions at two primes preserve generation,")
    print(f"two-center example verified, and {checked} exact distributions match the translation test.")


if __name__ == "__main__":
    main()
