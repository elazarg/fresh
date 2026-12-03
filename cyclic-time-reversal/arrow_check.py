from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial


def reversed_delta(law):
    support = law.keys() | {word[::-1] for word in law}
    return {word: law[word] - law[word[::-1]] for word in support}


def check_discrete_walk(a, b, c):
    n = a + b + c
    span = a + b
    length = span + 1
    marks = {0, a, span}
    step_weights = {
        -1: Fraction(1, 5),
        0: Fraction(3, 10),
        1: Fraction(1, 2),
    }
    states = {(site, (int(site in marks),)): Fraction(1, n) for site in range(n)}

    for block_length in range(1, length + 1):
        law = Counter()
        for (_, word), weight in states.items():
            law[word] += weight
        delta = reversed_delta(law)
        if block_length == length:
            break
        assert not any(delta.values())

        new_states = Counter()
        for (site, word), weight in states.items():
            for step, probability in step_weights.items():
                next_site = (site + step) % n
                next_word = word + (int(next_site in marks),)
                new_states[next_site, next_word] += weight * probability
        states = new_states

    coefficient = step_weights[1] ** span - step_weights[-1] ** span
    clockwise_counts = Counter(
        tuple(int((site + j) % n in marks) for j in range(length))
        for site in range(n)
    )
    target = {
        word: coefficient * count / n
        for word, count in reversed_delta(clockwise_counts).items()
    }
    assert all(delta.get(word, 0) == target.get(word, 0) for word in delta.keys() | target.keys())

    error = Fraction(1, 4)
    noisy_delta = Counter()
    for word, mass in delta.items():
        if mass == 0:
            continue
        for outcome in product((0, 1), repeat=length):
            flips = sum(x != y for x, y in zip(word, outcome))
            noisy_delta[outcome] += mass * error ** flips * (1 - error) ** (length - flips)
    observed_tv = sum(abs(mass) for mass in noisy_delta.values()) / 2
    assert observed_tv == 4 * coefficient * (1 - 2 * error) ** 3 / n


def check_continuous_coefficient(a, b, c):
    n = a + b + c
    span = a + b
    marks = {0, a, span}
    clockwise, counterclockwise = 3, 2
    for count in range(span + 1):
        coefficient = Fraction(0)
        for directions in product((-1, 1), repeat=count):
            right = directions.count(1)
            rate_product = clockwise ** right * counterclockwise ** (count - right)
            for first_count in range(count + 1):
                second_count = count - first_count
                midpoint = sum(directions[:first_count])
                endpoint = 2 * right - count
                successful_starts = sum(
                    (site + midpoint) % n in marks and (site + endpoint) % n in marks
                    for site in marks
                )
                numerator = rate_product * successful_starts * (2 ** second_count - 2 ** first_count)
                denominator = n * factorial(first_count) * factorial(second_count)
                coefficient += Fraction(numerator, denominator)
        expected = 0
        if count == span:
            expected = Fraction(
                (clockwise ** span - counterclockwise ** span) * (2 ** b - 2 ** a),
                n * factorial(a) * factorial(b),
            )
        assert coefficient == expected


def maximum_threshold(n, alphabet=(0, 1)):
    maximum = 0
    for word in product(alphabet, repeat=n):
        if any(word[i:] + word[:i] < word for i in range(1, n)):
            continue
        reflection = word[::-1]
        if any(reflection[i:] + reflection[:i] == word for i in range(n)):
            continue

        doubled = word + word
        for length in range(max(1, maximum), n + 1):
            deck = Counter(doubled[i:i + length] for i in range(n))
            if any(reversed_delta(deck).values()):
                maximum = length
                break
    return maximum


def check_packed_necklaces(n):
    length = 2 * n // 3
    mask = (1 << length) - 1
    reversed_factors = [int(f"{x:0{length}b}"[::-1], 2) for x in range(1 << length)]

    def rotate(word):
        return (word >> 1) | ((word & 1) << (n - 1))

    # Every nonconstant necklace has a rotation with a leading zero.
    # Constant necklaces are reflection symmetric.
    for word in range(1, 1 << (n - 1)):
        rotated = rotate(word)
        while rotated > word:
            rotated = rotate(rotated)
        if rotated != word:
            continue

        factors = []
        for _ in range(n):
            factors.append(rotated & mask)
            rotated = rotate(rotated)
        if sorted(factors) != sorted(reversed_factors[factor] for factor in factors):
            continue

        reflection = int(f"{word:0{n}b}"[::-1], 2)
        rotated = reflection
        for _ in range(n):
            if rotated == word:
                break
            rotated = rotate(rotated)
        else:
            raise AssertionError((n, f"{word:0{n}b}"))


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--extended", action="store_true", help="also check periods 18 through 22")
    args = parser.parse_args()

    for gaps in [(1, 2, 3), (1, 2, 4), (1, 3, 4), (2, 3, 4), (2, 3, 5), (2, 4, 5), (3, 4, 5)]:
        check_discrete_walk(*gaps)
        check_continuous_coefficient(*gaps)
    print("Exact discrete and continuous checks passed for seven gap triples")

    for period in range(6, 18):
        assert maximum_threshold(period) == (2 * period) // 3, period
    print("Exhaustive binary necklace check passed for periods 6 through 17")

    for period in range(3, 9):
        assert maximum_threshold(period, (0, 1, 2)) == (2 * period) // 3, period
    print("Exhaustive ternary necklace check passed for periods 3 through 8")

    if args.extended:
        for period in range(18, 23):
            check_packed_necklaces(period)
        print("Independent packed necklace check passed for periods 18 through 22")
