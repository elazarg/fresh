from fractions import Fraction
from itertools import combinations


def pair_sums(marks):
    return {x + y for x, y in combinations(marks, 2)}


def fold(marks, center):
    return sorted({abs(x - center) for x in marks})


def audit(marks, centers):
    print(f"Marks {marks}")
    current = marks
    for center in centers:
        current = fold(current, center)
        print(center, [str(x) for x in current])
    assert len(current) == 1
    print("Pair sum | translated first image | least imbalance")
    for first_sum in sorted(pair_sums(marks)):
        first = fold(marks, Fraction(first_sum, 2))
        assert len(first) == 5
        first = [int(x - first[0]) for x in first]
        assert len(pair_sums(first)) == 10
        imbalances = []
        for second_sum in pair_sums(first):
            second = fold(first, Fraction(second_sum, 2))
            assert len(second) == 4
            a, b, c, d = second
            imbalances.append(abs(a + d - b - c))
        assert min(imbalances) > 0
        print(first_sum, tuple(first), min(imbalances), sep=" | ")


if __name__ == "__main__":
    audit([0, 8, 10, 29, 34, 67],
          [Fraction(65, 2), 18, Fraction(21, 2), 5])
    audit([0, 1, 2, 4, 8, 17],
          [Fraction(13, 2), 6, Fraction(5, 2), Fraction(3, 2)])
