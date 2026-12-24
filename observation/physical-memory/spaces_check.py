"""Which of five programs run on a line, a tree, a circle, flat space, a sphere and the hyperbolic plane? See SPACES.md.

.venv/bin/python -B observation/physical-memory/spaces_check.py      (a few seconds)

Checks the two entries that are new here: nine writes on a tree, and the 55 operations of BEND.md on
every branch. Also replays the nine writes on a circle.
"""
from fractions import Fraction as F
from itertools import product

from acceleration_check import replay as replay55, shared
from minimal_check import check_loops, landing_orders, parse, replay, ring_distance, schedule, table

NINE = parse(['Wx1 Wy1 Wz1', 'Wy2 Wz2 Wx2', 'Wz3 Wx3 Wy3'])
FINAL = {'x': 1, 'y': 2, 'z': 3}
LOOPS = {
    'Ay Bx < Ax By': 'B1 B3 A1 A2',
    'Bz Cy < By Cz': 'C1 C3 B1 B2',
    'Az Cx < Ax Cz': 'A1 A3 C1 C2',
    'Ay Bz Cx < Ax By Cz': 'C1 C2 A1 A2 B1 B2',
    'Az Bx Cy < Ax By Cz': 'B1 B3 A1 A3 C1 C3',
}


def nine():
    orders = [o for o in landing_orders(NINE) if all(o[r][-1] == v for r, v in FINAL.items())]
    check_loops(NINE, LOOPS, orders)
    # On a tree a register is a branch of the tripod A, B, C and a depth s >= 0 there. Up to terms
    # that cancel in every loop, only the distance to the thread at its end changes, by -2s.
    # Each slack is linear in the three depths, so its sign for depths 0 or positive settles all.
    for arms in product('ABC', repeat=3):
        slack = []
        for text in LOOPS:
            left, right = (side.split() for side in text.split('<'))
            coefficient = [0, 0, 0]
            for side, sign in ((right, 1), (left, -1)):
                for thread, register in side:
                    k = 'xyz'.index(register)
                    coefficient[k] -= 2*sign*(arms[k] == thread)
            slack.append(coefficient)
        # A loop with no positive coefficient cannot have a positive slack.
        blocked = any(max(c) <= 0 for c in slack)
        # Otherwise a sum of loops has none.
        blocked |= any(max(map(sum, zip(a, b))) <= 0 for a in slack for b in slack)
        assert blocked, (arms, slack)
    size = 6
    d = table([0, 2, 4, 3, 5, 1], ring_distance(size))
    assert any((t := schedule(NINE, o, d, F(1, 100))) and replay(NINE, t, d, o) for o in orders)
    print('nine writes: five forced loops, impossible on every tree, replay on a circle')


def branch():
    """O on a line, B at 4-e and C at 2-e/4 on either side, A at distance 1 from O on a twig of
    length e. The three excesses are e, e/4 and e/8, and the radii are those of BEND.md with x = 3e/2."""
    for e in (F(1, 150), F(1, 1000), F(1, 10**6)):
        radii = [F(1), 4-e, 2-e/4]
        sides = [radii[1]-(1-e)+e, radii[1]+radii[2], 1+radii[2]]
        assert [sides[0]-3*radii[0], sides[1]-F(3, 2)*radii[1], sides[2]-F(3, 2)*radii[2]] == [e, e/4, e/8]
        yield 3*e/2, radii, sides


if __name__ == '__main__':
    nine()
    for x, radii, sides in branch():
        rows, same, _ = shared(x, x/10**4)
        assert same == radii and len(rows) == 55
        replay55(rows, radii, sides, saved=2)
    print('55 operations: replay on a tree with an arbitrarily short twig')
