"""Check the action and dictionary counts on small cases."""

from collections import deque
from functools import cache
from itertools import combinations, product


GOAL = (0, 0)
FINISH = 0


def transition(state, action):
    index, bit = state
    if action == FINISH:
        return GOAL if bit == 1 else None
    if index < action:
        return (index, 0) if bit == 1 else None
    if index == action:
        return (index, 1) if bit == 0 else None
    return state


def shortest(n, cell):
    start = frozenset((index, 0) for index in cell)
    goal = frozenset({GOAL})
    queue = deque([start])
    distance = {start: 0}
    paths = {start: 1}
    word = {start: ()}
    while queue:
        belief = queue.popleft()
        if belief == goal:
            return distance[belief], paths[belief], word[belief]
        next_distance = distance[belief] + 1
        for action in range(n + 1):
            target = frozenset(transition(state, action) for state in belief)
            if None in target:
                continue
            if target not in distance:
                queue.append(target)
                distance[target] = next_distance
                paths[target] = 0
                word[target] = word[belief] + (action,)
            if distance[target] == next_distance:
                paths[target] += paths[belief]
    raise AssertionError("No safe plan reached the goal")


def expected_word(cell):
    word = ()
    for index in cell:
        word = word + (index,) + word
    return word + (FINISH,)


def partitions(indices):
    if not indices:
        yield ()
        return
    index, *remaining = indices
    for partition in partitions(remaining):
        yield ((index,),) + partition
        for position, cell in enumerate(partition):
            yield partition[:position] + ((index,) + cell,) + partition[position + 1:]


@cache
def parse_dictionaries(word):
    """Enumerate the distinct nontrivial substrings used by binary parses."""
    if len(word) == 1:
        return {frozenset()}
    dictionaries = set()
    for split in range(1, len(word)):
        for left, right in product(
            parse_dictionaries(word[:split]), parse_dictionaries(word[split:])
        ):
            dictionaries.add(left | right | {word})
    return dictionaries


def minimum_shared_dictionary(words):
    return min(
        len(frozenset().union(*dictionaries))
        for dictionaries in product(*(parse_dictionaries(word) for word in words))
    )


def check(n):
    indices = tuple(range(1, n + 1))
    results = {}
    for size in indices:
        for cell in combinations(indices, size):
            length, count, word = shortest(n, cell)
            assert length == 2 ** size
            assert count == 1
            assert word == expected_word(cell)
            results[cell] = length, word

    best_worst = {}
    for partition in partitions(indices):
        k = len(partition)
        worst = max(results[cell][0] for cell in partition)
        best_worst[k] = min(best_worst.get(k, worst), worst)
        if n <= 3:
            words = [results[cell][1] for cell in partition]
            assert minimum_shared_dictionary(words) == 2 * n - k

    for k in indices:
        assert best_worst[k] == 2 ** ((n + k - 1) // k)
    print(f"n={n}: belief and partition checks passed")


if __name__ == "__main__":
    for n in range(1, 8):
        check(n)
    print("Shared dictionary enumeration passed for n <= 3")
