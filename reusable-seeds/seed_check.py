"""Exact checks of the six-card uniform extraction experiment in seed.md."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def pairings(cards):
    if not cards:
        yield ()
        return
    first, *rest = cards
    for i, second in enumerate(rest):
        for remaining in pairings(rest[:i] + rest[i + 1:]):
            yield ((first, second),) + remaining


def check_selectors(cards, contexts):
    cells = list(combinations(cards, 2))
    # Each pair occurs in three pairings. One selection per pairing forces five pairs.
    assert all(sum(cell in context for context in contexts) == 3 for cell in cells)
    families = {
        frozenset(family)
        for family in combinations(cells, 5)
        if all(len(set(context).intersection(family)) == 1 for context in contexts)
    }
    stars = {frozenset(cell for cell in cells if center in cell) for center in cards}
    assert families == stars
    print(f"{len(contexts)} pairings, {len(families)} exact selectors, all stars")


def encode(cells, seed):
    trits = []
    residual, slot = divmod(seed, 2)
    for cell in cells:
        trit, slot = divmod(cell[slot], 2)
        trits.append(trit)
    return tuple(trits), 2 * residual + slot


def check_uniform(contexts):
    for n in range(1, 4):
        all_outputs = set(product(product(range(3), repeat=n), range(2)))
        for fixed_pairings in product(contexts, repeat=n):
            labels = [encode(cells, seed) for cells in product(*fixed_pairings) for seed in range(2)]
            assert len(labels) == len(set(labels)) and set(labels) == all_outputs
        print(f"All {len(contexts) ** n} length-{n} contexts give a bijective encoder")


def check_nonuniform(contexts):
    seed_law = (Fraction(1, 3), Fraction(1, 3), Fraction(1, 6), Fraction(1, 6))
    target = {(word, seed): mass / 9
              for word in product(range(3), repeat=2) for seed, mass in enumerate(seed_law)}
    for fixed_pairings in product(contexts, repeat=2):
        measured = Counter()
        for cells in product(*fixed_pairings):
            for seed, mass in enumerate(seed_law):
                measured[encode(cells, seed)] += mass / 9
        assert measured == target
    print("Exact returned law (1/3, 1/3, 1/6, 1/6) on all 225 two-round contexts")


if __name__ == "__main__":
    cards = tuple(range(6))
    contexts = tuple(pairings(cards))
    check_selectors(cards, contexts)
    check_uniform(contexts)
    check_nonuniform(contexts)
