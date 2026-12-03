# Merged face levels in vertex-spliced cubes

The search exhausts the genuinely merged signed patterns from two and
three vertex-spliced cubes. Four pass the axis-line incidence test.
Every simple cycle is unknotted in every legal order of all four patterns.
A 26-vertex four-cube pattern also has every simple cycle unknotted
in every legal order, even with two separate pairs of x-face levels
identified.

## The graphs and the merges

Give a cube vertices 0 through 7, with the edge in direction `a`
flipping bit `a`. A splice deletes a vertex of the current graph and
vertex 0 of a fresh cube, then joins their exposed neighbors by matching
edge directions. Give the fresh cube an offset of one plus the largest
current vertex label, before deletion. The splice preserves planarity:
remove a little disk around each deleted vertex on its sphere and glue
the boundary circles matching the three ports. The three port labels can
always be matched by choosing the orientation of one sphere. The splice
preserves bipartiteness by choosing the signs on the new cube so the
deleted vertices have opposite signs. The checker independently verifies
the signs.

For direction `a`, the two-color cycles using the other directions
supply the faces to be assigned levels on that axis. The splice joins the two
cycles incident to the deleted vertices into one for each opposite
direction. The search numbers these cycles starting at their first
vertex in dictionary insertion order. A merge tuple lists the level
class of each numbered face. The checker enumerates set partitions on
each axis and keeps precisely the assignments with distinct triples and
two vertices on every occupied axis line. These lines then recover the
spliced graph with its original directions and signs.

The first splice can be taken at vertex 0 by cube symmetry. For the
second splice, exchanging the two cube remnants and permuting axes
reduces the attachment vertices to 1, 3 and 7, representing Hamming
distances one, two and three from the deleted vertex in the original
cube. The four-cube test uses the splice sequence `(0, 7, 15)` and
the x merge tuple `(0, 1, 2, 2, 0)`. The y and z faces each retain
their five levels.

## Verification

Ranks are integers. For each axis the checker requires label 0 before
label 1, choosing one representative per reflection orbit. It excludes
an order exactly when two perpendicular edges in the same transverse
plane satisfy both strict betweenness conditions for a crossing.
Endpoint-on-interior contacts would give a third point on an occupied
line, which the incidence test already excludes.

The checker enumerates simple cycles by starting each one at its
least-numbered vertex and keeping one orientation. For a legal order
it projects the straight-edge embedding along integer directions,
using rational arithmetic for intersections and heights. It discards
a projection with coincident projected vertices, collinear supporting
lines of nonincident edges, a vertex-on-edge crossing, or a multiple
crossing. It reads a cycle's over/under word from the crossings of
edges belonging to that cycle. Each successful unknot test consists
of cyclic Reidemeister I deletions followed by either a diagram with
at most two crossings or a descending diagram. A descending diagram
has a start and traversal direction from which each crossing is first
encountered on its overpass. Different cycles can use different
projections. The resulting certificate applies to individual cycles
and makes no claim about simultaneous removal of links or about the
spatial isotopy type of the full graph.

A secondary test searches for a nonconstant Fox 3-coloring by
computing the nullity of the crossing equations modulo three.
Nullity greater than one certifies a nontrivial knot. A failed test
leaves the knot type unresolved unless an unknot certificate succeeds.

## Results

| Splice vertices | Valid merged patterns | Legal orders up to reflection | Simple cycles per graph | Orders with every cycle certified unknotted |
| --- | ---: | ---: | ---: | ---: |
| `(0,)` | 0 | 0 | 161 | 0 |
| `(0, 1)` | 0 | 0 | 906 | 0 |
| `(0, 3)` | 1 | 24 | 834 | 24 |
| `(0, 7)` | 3 | 69 | 834 | 69 |
| `(0, 7, 15)`, specified double merge | 1 | 50 | 4,207 | 50 |

Each three-cube pattern has 432 order representatives before the
collision test. The three valid merges in the `(0, 7)` case each
have 23 legal representatives. The double merge has 10,800 order
representatives before the collision test. It has 400 legal orders
before quotienting by reflections, and all 4,207 simple cycles were
certified in each of the 50 representative orders.

This excludes a forcing example in the full two- and three-cube
splice family with merged coordinates, and in the specified four-cube
pattern. Classification at four cubes is limited to that pattern.
The existence of a forcing pattern for general planar graphs, or
for general graphs admitting a knotless embedding, remains open here.

Run the checker from the workspace root.

    python3 -B sources/tool-proposals/pilots-01/forced-merged-cubes.py
