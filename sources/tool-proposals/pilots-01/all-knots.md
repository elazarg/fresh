# Every knot has a planar signed axis-parallel host

Every tame knot type occurs as a designated cycle of a connected,
balanced signed xyz pattern with planar abstract graph. Moreover,
using the order-locking prisms and the planar splice of the preceding
constructions, a connected planar signed pattern can force that
specified cycle to be the given knot or its mirror in every legal
placement with freely ordered coordinates. The host constructed here
has $12(n+2)$ vertices starting from a grid diagram with $n\ge3$
rows, with two stabilizations included. The completed forcing
pattern has size linear in $n$. The two-row grid gives the
unknot, which already occurs in every placement of a cube pattern.

This is a statement about one fixed set of coordinate equalities
and signs. The abstract graph by itself has a knotless spatial
embedding because it is planar. The proof uses the existing
order locks and connected splices after it constructs the host.
[Order-locking prisms](order-gadget-prisms.md) · [Connected splice](connected-ports.md)

## The coordinate plan for one side

A one-component grid diagram has two marks on each row and each
column. It gives a cycle alternating between rows and columns,
where each column connects the rows of its two marks. List the rows
in cyclic traversal order as $r_0,\ldots,r_{N-1}$, starting just
after a column with extreme x-value. Subscripts in this proof are
cyclic. Let $y_i>0$ be the actual ordinate of row $r_i$.
Assume $y_0$ is a strict local extremum in
$(y_{N-1},y_0,y_1)$. No global condition on the other $y_i$
is required.

At each mark $(x,y_i)$ put an original low turn at height $L_i<0$
and an original high turn at its column height $H(x)>0$.
These make the usual grid lift, with row sticks below column
sticks. Each low turn needs one y-edge. Add its partner
$(x,Y_i,L_i)$ with a private negative $Y_i$, and a second
new point $(x,Y_i,h)$ at one auxiliary low height $h<0$.
Choose $Y_0<Y_1<\cdots<Y_{N-1}<0$. At each $L_i$,
the four vertices of that row make a rectangle. The new corners
at $Y_i$ are joined vertically to the auxiliary plane. In
the plane at $h$, use the row and column connections of the
grid with the same abscissae and with the new $Y_i$ order.
This planar polygon has no crossings. Every column but the
wraparound column connects consecutive $Y$ values. The
wraparound column is at an extreme x-value, so no row has it
strictly inside its horizontal interval.

There are two possible contacts of a y-edge of the low side
with vertical segments from another row on the same column.
The two rows in a column have distinct positive ordinates.

- To avoid contact with the original vertical segment over
  row $i$, require $L_i<L_j$ when $y_i>y_j$. Then an
  original vertical that reaches another low height is farther
  out in positive y than the y-edge at that height.
- The new vertical at $Y_i$ could meet the y-edge of row
  $j$ only if $L_j$ lies between $L_i$ and $h$.
  When that happens require $Y_i<Y_j$, placing the
  vertical beyond the negative endpoint of that y-edge.

Both requirements compare only the two rows sharing a column.
To satisfy them, write $t_i=1$ if $y_i>y_{i+1}$ and
$t_i=0$ otherwise. Put $L_i<h$ exactly when $t_i=1$
for $i<N-1$, and choose either side for $L_{N-1}$.
Inside each group, give the $L_i$ distinct levels in
decreasing order of $y_i$, using only negative heights.
For $Y_i<Y_{i+1}$, the two contact rules permit either side
for $L_{i+1}$ exactly when $1[L_i<h]=t_i$.
Indeed if $t_i=1$, then $L_i<L_{i+1}$, and the permitted
side pairs are (below, below) and (below, above). If $t_i=0$,
the pairs are (above, above) and (above, below). For the wrap
edge $Y_{N-1}>Y_0$ the same rule in reversed orientation
requires $1[L_0<h]=1-t_{N-1}$. This is exactly the local
extremum assumption $t_0=1-t_{N-1}$. Thus all comparisons
are simultaneously satisfiable. Levels can be chosen as
integers within their groups.

For the high side, interchange the roles of rows and columns
and reflect the vertical coordinate. Give each high turn two
new partners at $x=X_j<0$, one at the original column height
and one at a common auxiliary height above zero. This works
when a column immediately after an extreme row in the cyclic
traversal has a local extremum in x. The low and high auxiliary
parts are in disjoint z bands. The original verticals are the
only segments joining the bands.

## All line counts, spatial contacts and signs

On the low side the row edges have different y-keys for
original corners and new corners. The original vertical
lines fix positive x and positive y. The new low verticals
have positive x and negative y. Within each class their
fixed coordinate pair comes from a unique grid mark. The
new high verticals have negative x and positive y. At the
common auxiliary heights each row and column has exactly
two marks by the original grid incidence. In an original
low plane the two transverse edges use distinct columns,
and the original high planes satisfy the transposed argument.
These are all occupied axis lines, and each contains exactly
its two designated endpoints.

The rectangles at distinct row heights lie in disjoint
planes. The auxiliary polygon at $h$ is simple. Original
verticals have positive y and miss the auxiliary polygon;
new low verticals have negative y and miss all original low
row edges. Two low verticals at distinct xy locations are
disjoint. The potential vertical intersections with the
transverse y-edges were exhausted by the two contact checks
above. At their own row heights each vertical meets only its
designated endpoint. The high side is the same argument
with the axes exchanged. New edges cannot cause any
contacts across the low/high bands. This verifies the whole
graph for closed segments.

The low original turns have alternating signs along the
row-column incidence cycle and the high original turns
have the opposite sign to their corresponding low turns.
At a given mark, write $s$ for its low original sign.
The two added low points have signs $-s,s$, in order
from the original low point. The two added high points
have signs $s,-s$, in order from the original high point.
Original row- and column-partner marks have opposite
values of $s$, so all occupied lines pair opposite signs.

## Why two stabilizations suffice

Every tame knot admits a one-component grid diagram. Use
at least three rows, stabilizing first if necessary. View
one of its extreme columns as a vertical interval between
rows of ordinates $a$ and $b$. A local grid stabilization
replaces that vertical interval by the following three
sticks. Take a new outer column beyond the chosen extreme
and a fresh row of ordinate $r$ just beyond $b$ in the
direction away from $a$. Extend the horizontal stick at
$a$ to the new outer column. Run vertically there from
$a$ to $r$, then across to the old extreme column at
$r$, then vertically at the old column from $r$ to $b$.
The row at $b$ remains in place. All row and column counts
are still two. This replacement is an exterior-strip
detour. It introduces no crossings, since the new long
segment is outside the original x-range and the short
segment at the old extreme column can be made arbitrarily
close to $b$. Old crossings along the moved segment
cannot occur at an extreme column. Thus the isotopy type
of the standard lift is preserved.

The new outer column is followed, in a suitable traversal
direction, by the row $r$ with neighbors $a,b$. Since
$r$ lies just beyond $b$ away from $a$, this row is a
local extremum. Choose the original extreme column with
at least one of $a,b$ not an extreme row. Such a column
exists: otherwise both extreme columns would use the same
two extreme rows, forming a separate four-mark component.
Hence at least one of the two extreme y-rows after the
stabilization lies outside the local triple $a,r,b$.
At such an extreme row apply the transposed stabilization.
This produces the high-side condition. The affected row
lies outside the triple, so the earlier two cyclic
adjacencies are untouched. The altered column is neither
of the two columns connecting the rows of that triple,
since those columns have both partners in the triple.
The fresh x-value can be taken arbitrarily close to the
altered column, so the earlier chosen extreme x-column
remains extreme. Both local extrema are therefore present
in the final grid, with two additional rows and columns.
[Cromwell on grid and arc presentations](https://bibliotekanauki.pl/articles/1342364.pdf)

## Planarity of the abstract host and forcing

There are three abstract perimeters. The central perimeter
is the grid lift. Corresponding to each central vertex the
inner perimeter uses the first new low point if that vertex
is low and the second new low point if it is high. It
follows the row pairings at the individual low levels, the
column pairings in the auxiliary plane, and the new
vertical edges between these. The unused row edges of
that auxiliary plane close disjoint three-edge arcs of
the perimeter by chords. Draw these chords in its inner
disk. The outer perimeter and chords are the transposed
version, drawing those chords outside it. Draw the three
perimeters concentrically and the low and high spokes
in their respective annuli, preserving cyclic order.
This accounts for every edge, giving a connected planar
cubic abstract graph.

Pin all successive coordinate triples of the host by the
existing order-locking construction. Its legal witnesses
extend any legal ordered host. Each host level order is
then preserved up to reversal, so product homeomorphisms
of the coordinate lines identify each allowed host cycle
with the original knot up to mirror. To make the full
support connected use the existing planar port splice.
A host port may be selected off the central cycle. The
prism ports lie outside the constraint faces. Thus the
designated cycle and the comparisons in the constraint
faces survive. The construction applies uniformly without
needing a knot-specific gadget.

Write $N=n+2$. The host has $2N,2N,2N+2$ coordinate levels
on the three axes. There are $6N-4$ successive triple pins,
with 24 prisms per pin. Each prism adds 12 marks, and the
routed splice adds at most 112 net marks per paired join.
There is one join per prism when joining the host and prisms
in a path. The final number of marks is therefore at most
$12N+124\cdot24\,(6N-4)$. [Routed-size bound](routed-size.md)

The old shifted-reflection host does not establish this
planarity claim. Contract each consecutive four-turn block
on each of its four quadrant cycles. The two kinds of
reflection bridges then give a square in each block, so
the resulting graph contains the minor
$C_4\square C_n$, and hence $C_3\square C_3$ for $n\ge3$.
The latter has 9 vertices, 18 edges and exactly six
triangles. It is bridgeless and its planar faces would
number 11. Their perimeters would total at least
$6\cdot3+5\cdot4=38$, exceeding 36. Thus the old host
is nonplanar. The two-ring host above uses different
auxiliary connections.

## Example and finite checks

Starting from the five-grid trefoil, the stabilized seven-grid
has these occupied columns in ascending row order:

| Row | Columns | Low height | Low auxiliary ordinate |
|---:|:---|---:|---:|
| 1 | 1, 4 | −6 | −1 |
| 2 | 3, 5 | −7 | −5 |
| 3 | 4, 6 | −17 | −2 |
| 4 | 2, 5 | −18 | −6 |
| 5 | 1, 2 | −19 | −7 |
| 6 | 6, 7 | −20 | −3 |
| 7 | 3, 7 | −21 | −4 |

Here the low auxiliary plane is at −14. In ascending column
order the high heights are 4, 5, 6, 7, 19, 20, 21 and the
high auxiliary abscissae are −7, −6, −4, −1, −5, −2, −3,
with auxiliary plane at 14. This instance has 84 marks before
adding the order locks.

The checker compares the signed Gauss codes before and after
stabilization and independently checks the abstract graph for
planarity. It groups every axis line and tests every pair of
closed coordinate segments in the resulting embedding. It
passes on 102 grid lifts with 3 to 10 rows, using exact rational
coordinates for the stabilization and then integer ranks.

    .venv/bin/python -B sources/tool-proposals/pilots-01/all_knots_check.py
