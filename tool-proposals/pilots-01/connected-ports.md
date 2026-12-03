# A connected planar xyz pattern forcing a trefoil

The 60-point host and all 624 order-locking prisms in
[the disconnected construction](order-gadget-prisms.md) can be joined
into a single signed xyz pattern with planar abstract graph. Every
legal placement contains the original 20-vertex trefoil cycle or
its mirror. The construction uses finite chains of cubes to route
the connections.

## Routing a vertex sum

Start with a finite legal signed xyz placement, possibly disconnected.
An occupied axis line has exactly two marks, of opposite signs.
Select disjoint pairs of ports, with no two selected vertices
adjacent, and with opposite signs within each pair. There is a legal
extension that deletes the ports and replaces each pair by a chain of
vertex sums with cubes. Every original edge with both endpoints
unselected survives.

A tree of connections between planar components yields a connected planar graph.

This proof supersedes the earlier routing argument. The opposite-octant
port rule put all three replacement segments through the deleted
port, and the earlier bend rule could put two replacement segments
through the deleted join. The repaired main chain uses exactly one
opposite-ray pair at every splice.

### Normalize the endpoint ray products

Write the ports as $p,q$, with ray vectors $r_p,r_q$. For
$r=(r_x,r_y,r_z)$, put $P(r)=r_x r_y r_z$. The main chain requires
$P(r_q)=-P(r_p)$. If this fails, preliminarily replace $p$ by the opposite
corner $p'$ of a tiny cube. Anchor the cube at $p$, with all three
displacements along the old rays at $p$ and shorter than the three old
edges. Choose its opposite-corner coordinates fresh on their axes. In a
sufficiently small neighborhood the only old segments are those three
incident rays. Delete the old mark and the cube corner at $p$, and splice
the three pairs of neighbors on the same-ray intervals between their
endpoints. These intervals miss $p$ and each other. On each old ray the
retained cube skeleton meets the splice only at the corresponding
short-edge endpoint. The three shared lines are precisely the old incident
lines. Any other cube line has a fresh fixed coordinate. Give the cube
corner at $p$ the opposite sign to the old mark. Its opposite corner $p'$
then has the old mark's sign, its ray vector is $-r_p$, and it is the new
port. This is an ordinary planar vertex sum at an intermediate stage. The
new port is nonadjacent to every other selected port. Make these
preliminary modifications before constructing the routing arcs, so later
routes see the modified legal placement.

### Choose the routes and displacement signs

To route a pair, take a simple rectilinear polygonal arc joining its
ports. Its first and last segments leave their respective ports
in a direction opposite to the existing edge on that axis. The
arc otherwise avoids the original graph and all other routing arcs.
Here is one way to choose the arcs successively. At the two ports
draw short disjoint stubs satisfying these direction conditions,
with their interiors avoiding the graph and the previously completed
arcs. Join the stub tips in the complement of the graph and the
previous arcs. The complement of finitely many segments is path
connected: for two points in the complement, a generic intermediate
point gives a two-segment path avoiding the obstacles, since the
bad intermediate points lie in finitely many planes or lines.
A polygonal path in this open set has positive clearance from the
obstacles, so partition it into sufficiently small pieces and replace
the pieces by coordinate steps. Trim the resulting walk from its last
visit to the first stub before its first visit to the second stub.
Retain the two stub portions to the ports and erase any loops,
subdividing at intersections and overlaps first. This leaves
nonzero initial and final segments on the prescribed rays. If an axis
is missing from the arc, insert a small rectangular detour in that
direction along an interior subsegment. A sufficiently small
neighborhood of that subsegment misses the rest of the route away
from its immediate continuation, as well as the obstacles.
Thus every route can use all three axes.

Merge redundant collinear vertices before subdividing. At each port choose
a stub on an axis directed opposite to the existing edge. In the
orientation from $p$ to $q$, prescribe the initial link's three
displacement signs by flipping $r_p$ on the stub axis only. Prescribe the
final link by taking $r_q$ on its stub axis and $-r_q$ on the other two.
The two prescribed displacement vectors have the same product by the endpoint normalization.

Subdivide each straight segment into two or three links and thicken the
perturbed links to axis-aligned boxes, one cube skeleton per box. The
principal axis of a link is the axis of its unperturbed segment. At a
subdivision join keep the displacement sign on the principal axis and flip
the other two signs. At a bend from $a$ to $b$, keep the displacement sign
on $a$ and flip the other two signs. Thus at every join exactly one
coordinate, the incoming principal axis, separates the two boxes. Along
any straight segment the two transverse signs at its last link are either
the initial signs or their simultaneous negatives, at our choice by
subdivision parity. Choose this parity so that at the coming bend the
outgoing link on $b$ has the prescribed principal direction. Continue in
order. On the last straight segment choose parity to match either of the
target transverse signs. Equality of the products and the fixed principal
sign imply the other target sign matches too. Either parity is available
using two or three links per straight segment. All incoming/outgoing
terminology uses the orientation from $p$ to $q$.

### Realize the signs and choose fresh levels

Keep endpoint coordinates fixed. On all links choose the absolute
transverse displacements strictly increasing with link index, using
disjoint increasing open bands inside $(0,\varepsilon)$, and give them the
prescribed signs. To see independence, do this on each axis separately on
every consecutive run of vertices with constant unperturbed coordinate.
Each such run has at most one fixed endpoint because some link uses that
axis. Anchor at the fixed endpoint when present and form the coordinates
by summing the signed tiny increments forwards or backwards. With no fixed
endpoint the start coordinate may vary in a small open interval. Hence the
other coordinates are as close to their unperturbed levels as desired. For
sufficiently small $\varepsilon$ every principal displacement retains its
sign and is longer than each transverse displacement. The increment bands
and unanchored start intervals give an open parameter set. Equality
between two internal levels on the same axis, or with any prior level on
that axis, is a proper affine hyperplane in these parameters. Within a run
the difference includes at least one independent increment, and different
runs have independent parameters, with no two fixed endpoints in one run.
Avoid the finite union, across all runs and routes. Equalities among
original port coordinates are harmless and are left fixed. This chooses
fresh levels for the internal corners, and every other coordinate of a
cube corner is deliberately inherited from one of its two selected
corners.

### Check the geometric contacts

At every main-chain join, delete the two coincident corners and
replace each pair of incident edges of the same axis by the segment
between their surviving endpoints.

Nonadjacent boxes and boxes on distinct routes have positive clearance
before perturbation. Boxes away from the ends likewise miss the
existing graph.
At each internal join the one separating coordinate confines the
intersection to the two faces in the join plane. In that plane the faces
lie in the same quadrant because the other two displacement signs flip
and the rays from the join agree. The outgoing face has strictly longer sides in
both directions. At a straight subdivision this follows from the chosen
bands. At a bend, one outgoing face side is principal and the
corresponding incoming side is transverse, and the other side grows by the
bands. The two planar rectangular skeletons therefore intersect only along
their two incident rays, up to the short endpoints. On the unique
separating axis the replacement segment passes through the deleted corner.
On each other axis its interval runs from the short endpoint to the long
endpoint and misses the corner. These three intervals are disjoint. The
remaining edges of the two cubes meet these intervals only at their
intended endpoints. In particular the end of a short
overlapping incident edge is an intended splice endpoint, even though it
lay on the longer incident edge before the splice.

At an original or modified endpoint, the principal edge of the cube points
opposite the old edge and the two transverse edges point along the old
rays. Choose perturbations small enough that the transverse cube sides are
shorter than the corresponding old edges and the end box misses every
nonincident old edge. The old rays intersect the box only along the
transverse incident edges and at the corner. The principal splice crosses
the deleted port and the two transverse splices miss it on their
respective same-ray intervals. Thus the endpoint splices are also
disjoint. Each splice is contained in the old pair of incident segments.

For contacts between distinct joins, use the closed star of each
splice corner, consisting of its three incident segments with their
endpoints. Every point in such a star agrees with the corner in at
least two coordinates. Any two sets of two coordinate indices
intersect, and opposite cube corners differ in all three coordinates.
Their closed stars are therefore geometrically disjoint. Adjacent
cube skeletons intersect only within the two stars at their common
join, by the nested-face check. A star at the opposite end of either
cube cannot reach that intersection. Nonadjacent boxes and boxes on
distinct routes remain separated by clearance.

In the placement after endpoint normalization, closed stars at
distinct selected ports can meet only at a common neighbor, since
the ports are nonadjacent and the old graph is legal. A common
neighbor remains an intended endpoint of the replacement segments
using its incident legs and may also be an endpoint of an untouched
edge. Within any one skeleton, a retained edge meets a deleted leg
only at its free endpoint, which is also an endpoint of the
replacement segment using that leg. The same-join checks above cover
the additional short endpoints where two skeletons overlap. These
checks apply together because each replacement segment lies in the
union of the two closed stars for its own join.

### Check line counts and signs

A line fixes two coordinates. If either fixed level is fresh, it occurs
only in boxes incident to its owning internal corner. Two boxes can share
that line only when both fixed levels come from the common corner,
precisely a splice line. An end box can share an old line only when both
fixed levels belong to its port, precisely an old incident line. Two end
boxes at distinct ports cannot share such a line because their ports
in the placement being spliced would be adjacent. Each shared line loses the two
coinciding corner marks and retains exactly the two other endpoints. A
cube's opposite corners have opposite signs, so choose the alternating
cube signs successively with opposite signs at each deleted pair. This
works at the final port because the two ports began with opposite mark
signs, a property preserved by the endpoint normalization.

### Connectivity and planarity

Each splice is a colored vertex sum. Remove a small disk around
the selected vertex in each sphere drawing, then glue the boundary
circles so the three same-axis neighbors are matched. The orientation
of one drawing can be chosen to realize either cyclic order of the
three ports. The preliminary cubes and the main-chain cubes subdivide
edges of the component tree, so the sums can be performed one at a
time between separate connected components.

At each stage every vertex has exactly one edge of each axis color.
Each edge lies on a cycle using its color and any one of the other
colors, since those two colors form a finite 2-regular graph. Thus
there are no bridges. A connected bridgeless cubic graph has no cut
vertex, since one of the components left by deleting a cut vertex
would have been attached to it by a single edge. Deleting the splice
vertex from either component therefore leaves that component connected,
and the three new edges connect the two remnants.

## Applying the route to the locks

Use the legal witness from the disconnected construction and arrange
its components in a list starting with the host and ending with a
prism. For the host port choose an inner auxiliary vertex without
a spoke to the central cycle. Removing it breaks only the inner
cycle, whose remaining path still has spokes to the central cycle.
The outer cycle retains its spokes as well. In each internal prism
choose two nonadjacent vertices on the lower six-cycle. Its upper
six-cycle remains intact, with each retained lower vertex joined
to it by the original normal edge. In the final prism choose just
one lower vertex. Connect each consecutive pair of components
using their designated ports. Each prism's entire bipartition may
be flipped independently, working down the list, to make the signs
opposite across every connection. Nonadjacency of the selected ports
holds within each prism by construction and between components by
the original strict line count.

In any legal placement of the resulting pattern, all six edges
around the upper face of each prism are still prescribed on the
same coordinate lines. Each indexed triple retains every level on that face. For triples
$A,B$ and omitted cells $(A_i,B_{\pi(i)})$, write $m(A)$ and $m(B)$
for the indices of the respective middle levels. Only the middle
row and middle column can cross in their interiors. They do so
exactly when their common cell is omitted, giving the necessary
inequality $m(B)\ne\pi(m(A))$. Thus every pin in the disconnected
system still enforces its original betweenness relation, and the
host levels remain ordered as in the original witness up to
whole-axis reversals. The 20 edges of its designated trefoil
cycle all survive. The coordinate orders determine its embedding
up to product homeomorphisms of the axes, so it is a trefoil or
its mirror. The route construction provides a legal witness, and
the planar abstract graph admits a knotless embedding on a sphere.

The routing proof gives a finite legal placement by strict inequalities
and finite avoidance. A [nine-segment route](routed-size.md) bounds the
trefoil construction by 77,436 marks. The coordinates of the full
connected placement are given by choices in the proof.

## Relation to earlier knot forcing

Eppstein explicitly considers permuting coordinate levels to change
crossings in an xyz graph drawing and allowing several parallel faces
to share a level. Eppstein and Mumford construct orthogonal polyhedra
whose skeletons realize the abstract planar graphs in their theorem.
Here the input also specifies which parallel faces must share a level.
Those equalities survive every allowed placement and let the prisms
constrain the order of other levels. [Eppstein, §12](https://arxiv.org/pdf/0709.4087) ·
[Eppstein and Mumford, Theorem 4](https://arxiv.org/abs/0912.0537)

Knot-inevitable projections are another close precedent. They start
with a projection and vary the crossing information. In this problem
the input is a set of coordinate equalities, and a permutation of
levels can change the projection itself. The literature comparison
does not establish priority for forcing under these quantifiers.
[Taniyama](https://doi.org/10.1090/S0002-9939-1995-1301531-0) ·
[Tsukamoto](https://doi.org/10.1006/jctb.1997.1805)
