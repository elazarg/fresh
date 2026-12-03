"""Replay the Gravity and Switch Seats tests using only the Python standard library."""
from collections import deque
from functools import cache
from itertools import combinations, permutations
from math import comb, factorial
from pathlib import Path
import json


def simulate_gravity(blocks, width, height):
    """Remove a full bottom row, then move active blocks sequentially bottom first."""
    occupied = {cell: label for label, cell in enumerate(blocks)}
    deadlines = [None] * len(blocks)
    for tick in range(1, height + 1):
        if all((x, 1) in occupied for x in range(width)):
            for x in range(width):
                deadlines[occupied.pop((x, 1))] = tick
        for x, y in sorted(occupied, key=lambda cell: cell[1]):
            if y > 1 and (x, y - 1) not in occupied:
                occupied[x, y - 1] = occupied.pop((x, y))
    return tuple(deadlines)


def rank_deadlines(blocks, width):
    columns = [[] for _ in range(width)]
    for label, (x, y) in enumerate(blocks):
        columns[x].append((y, label))
    for column in columns:
        column.sort()
    deadlines = [None] * len(blocks)
    for layer in zip(*columns):
        deadline = max(y for y, _ in layer)
        for _, label in layer:
            deadlines[label] = deadline
    return tuple(deadlines)


def predicted_summaries(n, width, height):
    if width == 1:
        return comb(height, n) * factorial(n)
    return sum(comb(height, k) * factorial(n)
               // (factorial(width) ** k * factorial(n - width*k))
               for k in range(n // width + 1))


def check_boards():
    plans = [(n, w, h) for n in range(1, 5) for w in range(1, n+1) for h in (n,n+1)]
    plans += [(5, 2, 5), (5, 2, 6)]
    geometries = labelings = 0
    for n, width, height in plans:
        cells = [(x,y) for x in range(width) for y in range(1, height+1)]
        summaries = set()
        for occupied in combinations(cells, n):
            literal = simulate_gravity(occupied, width, height)
            assert literal == rank_deadlines(occupied, width), (n, width, height, occupied, literal)
            # Dynamics ignore labels. Permuting the initial labels permutes the
            # simulated signature in exactly the same way (including duplicates).
            summaries.update(permutations(literal))
            geometries += 1
            labelings += factorial(n)
        assert len(summaries) == predicted_summaries(n, width, height), (n, width, height)
    return len(plans), geometries, labelings


@cache
def literal_pair(initial_a, initial_b):
    """BFS legal swaps between an a-seat and a b-seat; every other seat stays fixed."""
    def neighbors(state):
        aa, bb = state
        for u in aa:
            for v in bb:
                yield (tuple(sorted((set(aa) - {u}) | {v})),
                       tuple(sorted((set(bb) - {v}) | {u})))
    def adjacent(pair):
        return pair[1] - pair[0] == 1
    if adjacent(initial_a) or adjacent(initial_b):
        return False
    start = (initial_a, initial_b)
    seen, queue = {start}, deque([start])
    while queue:
        state = queue.popleft()
        for nxt in neighbors(state):
            if adjacent(nxt[0]) and adjacent(nxt[1]):
                return True
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return False


def seat_scores(seats):
    positions = {}
    for i, v in enumerate(seats):
        positions.setdefault(v, []).append(i)
    literal = formula = 0
    for a, b in combinations(positions.values(), 2):
        literal += literal_pair(tuple(a), tuple(b))
        p, q, r, s = sorted(a+b)
        formula += a[1] > a[0]+1 and b[1] > b[0]+1 and q == p+1 and s == r+1
    return literal, formula


def double_words(n):
    counts = [2] * n
    word = []
    def enumerate_words():
        if len(word) == 2*n:
            yield tuple(word)
            return
        for i in range(n):
            if counts[i]:
                counts[i] -= 1
                word.append(i)
                yield from enumerate_words()
                word.pop()
                counts[i] += 1
    yield from enumerate_words()


def matchings(labels):
    if not labels:
        yield ()
        return
    u = labels[0]
    for i in range(1, len(labels)):
        v = labels[i]
        for tail in matchings(labels[1:i] + labels[i+1:]):
            yield ((u,v),) + tail


def gadget_half(matching, dummy_start):
    return tuple(label for i,(u,v) in enumerate(matching)
                 for label in (u,v,dummy_start+i,dummy_start+i))


def check_seats():
    cases = 0
    for n in range(1, 6):
        for word in double_words(n):
            reference, predicted = seat_scores(word)
            assert reference == predicted, word
            cases += 1
    gadgets = 0
    widths = []
    for m in range(1, 5):
        choices = list(matchings(tuple(range(2*m))))
        rows = set()
        for left in choices:
            row = []
            for right in choices:
                a = gadget_half(left, 2*m) + gadget_half(right, 3*m)
                expected = len(set(left) & set(right))
                assert sorted(a) == sorted(tuple(range(4*m))*2)
                literal, formula = seat_scores(a)
                assert literal == formula == expected
                row.append(literal)
                gadgets += 1
            rows.add(tuple(row))
        assert len(rows) == len(choices)
        widths.append(len(rows))
    return cases, gadgets, widths


def official_samples():
    tasks = json.loads((Path(__file__).with_name('samples.json')).read_text())
    samples = 0
    for task in tasks[:2]:
        for sample in task['samples']:
            it = iter(map(int, sample['input'].split()))
            if task['id'] == 'abc391_d':
                n, width = next(it), next(it)
                blocks = [(next(it)-1, next(it)) for _ in range(n)]
                queries = [(next(it), next(it)-1) for _ in range(next(it))]
                reference = simulate_gravity(blocks, width, max(y for _,y in blocks))
                assert reference == rank_deadlines(blocks,width)
                results = ["Yes" if reference[a] is None or reference[a] > t else "No" for t,a in queries]
            else:
                results = []
                for _ in range(next(it)):
                    n = next(it)
                    reference, predicted = seat_scores([next(it) for _ in range(2*n)])
                    assert reference == predicted
                    results.append(str(reference))
            assert list(it) == [] and results == sample['output'].split()
            samples += 1
    return samples


if __name__ == '__main__':
    print('Gravity grids, geometries and labeled boards:', *check_boards(), flush=True)
    print('Switch Seats arrays, ordered matching gadgets and widths:', *check_seats(), flush=True)
    print('Official input/output sample files (two tasks):', official_samples(), flush=True)
