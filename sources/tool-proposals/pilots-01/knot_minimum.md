# A 60-point completion of the prescribed trefoil lift

The 20 vertices of the positive-quadrant five-grid lift in
[knots_and_brackets.md](knots_and_brackets.md) extend to a connected
balanced support of **60 points and 90 segments**. The original
cycle and its coordinates survive, including all over/under
information. The prior 80-point construction works for arbitrary
grid diagrams. This smaller construction uses the geometry of
this grid and a choice of two auxiliary heights.

## Two planar pieces

Use zero-based row and column indices. A mark `(r,c)` has
`c=r` or `c=r+2 mod 5`. Write `x=c+1`, `y=r+1`,
`L=10−2r`, and `H=20+2c`. The original points are
`(x,y,L),(x,y,H)`, with signs `s,−s` where `s=+1` on
the diagonal marks and `s=−1` elsewhere.

Set
`Y=(−5,−2,−4,−3,−1)` and
`X=(−5,−3,−2,−4,−1)`. For each mark append four points.

| Point | Sign |
|---|---|
| `(x,Y[r],L)` | `−s` |
| `(x,Y[r],5)` | `s` |
| `(X[c],y,H)` | `s` |
| `(X[c],y,25)` | `−s` |

The first added point receives the missing y-edge from the old
low turn, pairs horizontally with its row partner and vertically
with the second added point. The second point lies in the z=5
plane, where the reordered row intervals and column intervals form
a crossing-free polygon. The two remaining points implement the
transposed scheme for the high turns in the z=25 plane. The
checker groups *every* coordinate line, verifies exactly two
opposite signs, checks every pair of segments for unwanted
intersection, and verifies connectedness and preservation of the
20-point cycle.

The same 12n construction applies whenever each side admits such
a reordering and an auxiliary height. A practical sufficient
criterion for the low side is an ordering of distinct negative
ordinates Y giving a crossing-free planar drawing at the auxiliary
height h, and the following compatibility test. Whenever the
two marks in a column lie at rows r and a and L[a] is strictly
between L[r] and h, require Y[r] < Y[a]. This puts the vertical
segment from the new row-r turn to its auxiliary plane outside
the y-edge attached to the row-a original turn. Choose h in the
low height band, avoiding all old levels. On the high side use
the transposed condition. The two sets of new edges then occupy
disjoint height bands. Original vertical edges meet no new
horizontal edges except at designated turns, by the monotonicity
of the low and high heights. Choosing a permutation just to clear
the auxiliary plane can fail this additional compatibility test.

## An exact obstruction at 40 points

Forty points would attain the basic 8n lower bound. At equality,
each added point must lie on one of the 20 distinct outstanding
lines of the original turns. At each low height there are just
two old turns and their two new y-partners. The original x-line
already has its two old points, so the new partners must share
another ordinate and pair on their own x-line. At each high
height the transposed argument gives one new abscissa. There
are no free height variables. A new vertical partner can belong
to another turn of the same height family, so assigning only
low-to-high pairs would miss possibilities.

The checker formulates this necessary form over real x/y
coordinates with exact linear arithmetic and Boolean constraints.
It requires exactly one opposite-sign equal-xy partner for each
new point, forbids matching any old xy-line and forbids equal-xy
partners at the same height. For any two active segments with
disjoint endpoint indices it requires strict separation in a
coordinate. This is exactly disjointness because the coordinate
boxes of axis-parallel segments equal the segments, including
degenerate overlaps and incidental touches. Shared endpoints
have distinct axes by the line constraints. The ordering of the
original levels can be compressed monotonically because the
problem at 8n depends only on coordinate order and equality.
The 5-grid instance is UNSAT. Exact SAT models for 3- and 4-grid
offset-two controls are rechecked by direct line grouping and
segment comparisons.

Thus the specific prescribed five-grid lift needs at least
42 points, since any balanced support has equally many plus
and minus points. This lower bound is solver-assisted, with an
explicit completeness argument for the encoding above. It makes
no claim about alternate lifts of a trefoil or about the optimum
between 42 and 60.

The 60-point certificate uses only the Python standard library.

    python3 -B sources/tool-proposals/pilots-01/knot_minimum.py --completion-only

The exact lower check additionally requires the Python package
`z3-solver`, available in the workspace virtual environment.

    .venv/bin/python -B sources/tool-proposals/pilots-01/knot_minimum.py
