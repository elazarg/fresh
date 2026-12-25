"""Works out the tables of TABLE.md from a short list of facts and compares them with the text.

.venv/bin/python -B observation/physical-memory/table_check.py [--print]      (a few seconds)

A fact is a program with the spaces on which it is possible and impossible, an inclusion between
spaces, or a search. The proofs are in the notes. Here we check that the facts agree with one
another, that the sizes are those of the actual programs, and that no pair of spaces is left out.
"""
import re
import sys
from pathlib import Path

import loop_check as loop
import middle_check as middle
import minimal_check as minimal
import orders_check as orders
from compact_check import four_subsets, lattice, witnessed

HERE = Path(__file__).parent
SPACES = ['point', 'line', 'tree', 'circle', 'plane', '3-space', 'sphere', 'hyperbolic']
ALL = set(SPACES)
FLAT = {'plane', '3-space'}

# X -> Y: every outcome possible in X is possible in Y. A small piece of a curved surface is nearly
# flat, a large piece of the hyperbolic plane is nearly a tree, and a great circle is a circle.
INSIDE = {
    'point': ALL, 'line': ALL - {'point'}, 'tree': {'hyperbolic'}, 'circle': {'sphere'},
    'plane': {'3-space', 'sphere', 'hyperbolic'}, '3-space': set(), 'sphere': set(), 'hyperbolic': set(),
}


def size(rows, extra=0):
    return sum(len(row.split()) for row in rows) + extra


def programs():
    """name, size with read values alone, size with final values, possible on, impossible on."""
    _, rest = four_subsets()
    threads, _ = lattice(4, rest)
    lengths = [sum(map(len, threads)), sum(map(len, witnessed(threads, 4, (1, 2, 3, 4))))]
    thin = {'point', 'line'}
    return [
        ('two places', 4, 4, ALL - {'point'}, {'point'}),
        ('triangle', size(minimal.TRIANGLE, 2), size(minimal.TRIANGLE), ALL - thin, thin),
        ('four points', size(minimal.FOUR_POINT), 9, ALL - thin - {'tree'}, thin | {'tree'}),
        ('off a circle', size(minimal.THIRD), size(minimal.BRANCH), ALL - thin - {'circle'}, thin | {'circle'}),
        ('off trees and circles', size(minimal.TWELVE), size(minimal.TWELVE),
         ALL - thin - {'tree', 'circle'}, thin | {'tree', 'circle'}),
        ('positive curvature', size(minimal.CURVATURE), size(minimal.CURVATURE), {'sphere'}, ALL - {'sphere'}),
        ('closed loop', size(minimal.RING), size(minimal.ORDERED), {'circle', 'sphere'}, ALL - {'circle', 'sphere'}),
        ('branch or hyperbolic', size(orders.HYPERBOLIC), size(orders.DOUBLED),
         {'tree', 'hyperbolic'}, ALL - {'tree', 'hyperbolic'}),
        ('third dimension', lengths[0], lengths[0], {'3-space', 'sphere'}, ALL - {'3-space', 'sphere'}),
        ('third dimension, not a sphere', lengths[1], lengths[1], {'3-space'}, ALL - {'3-space'}),
    ]


# Every outcome of at most this size that is possible in some metric space is possible here.
# First with read values alone, then with final values or even the landing orders.
REPRODUCES = {'point': (3, 3), 'line': (10, 8), 'tree': (11, 8), 'circle': (11, 10), 'plane': (13, 13)}


def closure():
    inside = {x: set(ys) | {x} for x, ys in INSIDE.items()}
    for y in SPACES:
        for x in SPACES:
            if y in inside[x]:
                inside[x] |= inside[y]
    return inside


def show(low, high):
    return str(low) if low == high else f'{low}–{high}'


def matrix():
    inside, tests = closure(), programs()
    for name, _, _, yes, no in tests:
        assert not yes & no and yes | no == ALL, name
        assert all(inside[x] <= yes for x in yes), name     # a larger world can still do it
    cells = {}
    for x in SPACES:
        for y in SPACES:
            found = [t for t in tests if x in t[3] and y in t[4]]
            if y in inside[x]:
                assert not found, (x, y)
                cells[x, y] = None
                continue
            assert found, f'no program is possible on {x} and impossible on {y}'
            bounds = []
            for k in (0, 1):
                high = min(t[1+k] for t in found)
                low = 1 + max((REPRODUCES[z][k] for z in REPRODUCES if y in inside[z]), default=0)
                assert low <= high, (x, y, low, high)
                bounds.append((low, high))
            cells[x, y] = bounds
    return cells


def text(cell):
    if cell is None:
        return '—'
    reads, final = (show(*b) for b in cell)
    return reads if reads == final else f'{reads} / {final}'


def rows(cells):
    title = {'point': 'Point', 'line': 'Line', 'tree': 'Tree', 'circle': 'Circle', 'plane': 'Plane',
             '3-space': '3-space', 'sphere': 'Sphere', 'hyperbolic': 'Hyperbolic plane'}
    out = ['| Possible on ↓, impossible on → | ' + ' | '.join(title[y] for y in SPACES[:]) + ' |',
           '|---|' + '---|'*len(SPACES)]
    for x in SPACES:
        out.append(f'| **{title[x]}** | ' + ' | '.join(text(cells[x, y]) for y in SPACES) + ' |')
    least = []
    for y in SPACES:
        column = [cells[x, y] for x in SPACES if cells[x, y]]
        least.append([(min(c[k][0] for c in column), min(c[k][1] for c in column)) for k in (0, 1)])
    out.append('| *Anywhere* | ' + ' | '.join(map(text, least)) + ' |')
    return out


def final_reads(program):
    """The reads that only show that a thread's own 0 landed before another thread's 1."""
    ops = [(i, *op) for i, row in enumerate(program) for op in row]
    count = 0
    for i, kind, x, _ in ops:
        writes = [(j, v) for j, k, y, v in ops if y == x and k == 'W']
        if kind == 'R' and len(writes) == 2:
            assert sorted(v for _, v in writes) == [0, 1] and (i, 0) in writes and (i, 1) not in writes
            assert sum(k == 'R' and y == x for _, k, y, _ in ops) == 1
            count += 1
    return len(ops), len(ops) - count


def passes():
    """The two programs of PASSES.md, with and without final values."""
    blocks = re.findall(r'```\n(.*?)```', (HERE/'PASSES.md').read_text(), re.S)
    sizes = []
    for block in blocks:
        lines = [line.split(':', 1)[1] for line in block.splitlines() if line.strip().startswith('thread')]
        if lines:
            sizes.append(final_reads([[
                ('W', op.split()[0], int(op.split()[2])) if ':=' in op else ('R', op.split()[1], 1)
                for op in line.split(';')] for line in lines]))
    return sizes


def main():
    cells = matrix()
    table = rows(cells)
    if '--print' in sys.argv:
        print('\n'.join(table))
        return
    note = (HERE/'TABLE.md').read_text()
    for row in table:
        assert row in note, row
    pairs = [c for (x, y), c in cells.items() if x != y]
    never = sum(c is None for c in pairs)
    exact = sum(c is not None and all(a == b for a, b in c) for c in pairs)
    count = f'Of the {len(pairs)} ordered pairs, {never} are inclusions, {exact} are settled and {len(pairs)-never-exact} are ranges.'
    assert count in ' '.join(note.split()), count
    assert passes() == [(16, 12), (58, 46)], passes()
    assert all(f'[{a}](PASSES.md#examples) / {b} |' in note for a, b in passes())
    for filename, programs_by_observation in [
        ('LOOP', (loop.NINE, loop.NINE, loop.EIGHT)),
        ('MIDDLE', (middle.READS, middle.FINAL, middle.ORDERS)),
    ]:
        sizes = ' / '.join(str(size(rows)) for rows in programs_by_observation)
        assert f'[{sizes}]({filename}.md)' in note
    print(count, 'Every pair is covered.')


if __name__ == '__main__':
    main()
