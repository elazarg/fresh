# What can a signed incidence pattern force about a knot?

**Subsequent result.** Networks of six-point faces can force an order
on the coordinate levels of a planar host. This gives a connected
pattern in which every legal placement realizes a trefoil or its
mirror on the designated cycle. [Order constraints](order-gadget-prisms.md) ·
[Connected construction](connected-ports.md)

Fix three finite coordinate-label sets and a signed set of triples
in their Cartesian product. A placement assigns distinct real levels
within each axis. The paired triples on each occupied axis line are
joined by a segment. We call the placement legal if these segments
meet only at common endpoints. The question is whether a pattern with
at least one legal placement can force a knotted cycle in *every*
legal placement even though its abstract graph has a knotless spatial
embedding.

Three conclusions narrow that question. A coordinate order fixes the
entire spatial isotopy class. The previous reflected-grid pattern can
realize every knot admitting a grid diagram of the same size on a
single designated cycle, and can also make all four of its grid
cycles unknotted at once. A planar abstract graph can only force
knotting if the pattern identifies the coordinate levels of some
distinct parallel face cycles. The general forcing question remains
unresolved.

## Orders, legality and geometry

The legality and the spatial isotopy type of a legal placement depend
only on the three linear orders on the coordinate labels. Two
placements with the same orders are related by the product of three
increasing piecewise-linear homeomorphisms of the line, matching
levels label by label. Interpolating each homeomorphism with the
identity gives an ambient isotopy carrying each axis segment to its
counterpart. Reversing one entire axis order gives a reflection, which
preserves whether a cycle is knotted. A permutation of individual
levels need not fall in either class.

There is an exact finite test for legality. Distinct parallel segments
have distinct supporting lines, since the fixed pattern requires two
points per occupied line. For perpendicular segments to intersect,
their coordinates along the remaining axis must agree. If they do
and have no common endpoint, the remaining two requirements are
strict betweenness conditions, one in each segment's direction.
Endpoint-on-interior incidence would add a third marked point to
one occupied line and is already excluded. Thus feasibility of all
free-order placements is a constraint problem on three total orders,
with each possible collision forbidding a conjunction of two
betweennesses. It suffices to use integer ranks for all levels.

These conjunctions can exclude orders even for a small planar
pattern. Put a six-cycle in the 3-by-3 grid with the three cells of a
permutation deleted. Each row and column has two marks. The only
possible crossing consists of the horizontal edge on the middle row
and the vertical edge on the middle column, and it occurs exactly
when their central cell was deleted. Duplicate the six-cycle on a
second plane and pair corresponding vertices vertically to get a
complete connected signed pattern. Among the 36 pairs of orders on
the three x and three y levels, this constraint allows exactly 24.
It forbids combinations of middle labels, without preferring any
one order on a single axis. Eppstein already poses the problem of
permuting labels of a specified xyz surface to reduce edge crossings.
[Eppstein, §12](https://arxiv.org/pdf/0709.4087)

## One incidence pattern realizes many knot types

For any n, a one-component n-grid diagram can be viewed as a
bipartite incidence cycle with n row labels and n column labels,
whose edges are the marked cells. Each graph vertex has degree two,
and the knot traverses the cycle. All these row-column incidence
graphs are the same up to a relabeling preserving the bipartition.
The two alternating types of mark can also be preserved, by choosing
the direction and starting edge of the cycle identification.

The shifted-reflection completion in [the preceding pilot](knots_and_brackets.md)
makes a signed pattern determined entirely by this abstract
row-column incidence. Its x labels are a row-independent pair of
copies of each column label and its y labels are a column-independent
pair of copies of each row label. For each row there are two low
height labels, one for each x sign. For each column there are two
high height labels, one for each y sign. Which of the low or high
labels occurs in a vertex is specified by its row or column and
sign. These are labels, so changing the orders of the rows and
columns and making the corresponding changes to the height orders
changes none of the signed triples under the relabeling. The
preceding geometric verification applies whenever low heights
decrease with absolute row rank, high heights increase with absolute
column rank, all lows are below all highs, and the two copies at
each level are separated as in that construction.

Consequently a single signed pattern on 16n points realizes every
knot admitting a grid diagram of size n on the designated positive
quadrant cycle. The knot is the ordinary grid lift with horizontal
sticks below vertical sticks. In particular the same pattern has a
legal placement in which this cycle projects to a simple polygon.
Label the marks in row i by columns i and i+1 modulo n, for ranks
0 through n−1. All but the last row span consecutive columns.
On the final row, the columns in its interior have their vertical
edges strictly below it. The projected polygon has no crossing and
the lift is unknotted. The other three grid cycles are reflections
with perturbed heights that preserve their projected knot diagrams,
so all four grid cycles are unknotted in this same placement.

For the specific 5-grid trefoil of the preceding pilot, multiply
all row and column indices by 3 modulo 5 to turn step 2 into step 1.
The checker verifies that the trefoil and staircase placements have
the same signed incidence including all height-level classes, and
that both are legal. This says nothing about cycles using reflection
bridges, and therefore does not certify a knotless placement of the
whole pattern. [Cromwell on arc presentations](https://bibliotekanauki.pl/articles/1342364.pdf)

## An exclusion for planar patterns without merged coordinate levels

In a connected planar xyz graph, the edge directions specify three
two-color families of cycles. Eppstein's Theorem 8 identifies the
resulting xyz surface as the unique planar spherical map with its
face coloring, up to permuting colors. Each such face is a distinct
constant-coordinate cycle combinatorially. A given coordinate label
may be shared by several disconnected cycles of the same color,
but suppose it is not. The incidence pattern is then determined
by the colored face map, since each vertex lies in one face of
each color. The signs are determined by the connected graph's
bipartition up to global reversal.

Eppstein–Mumford's Theorem 4 supplies an embedded simple orthogonal
sphere with the same abstract graph. Its face map and coloring
agree up to a global permutation by the preceding uniqueness.
The face planes can be chosen with distinct levels within each
direction, as in their face-plane perturbation argument. Labeling
by our original faces gives a legal placement of the original
pattern, with every cycle on the embedded sphere. Each such cycle
bounds a disk on the sphere and is unknotted. Thus a planar
forcing pattern must identify at least two disconnected parallel
face cycles at a single coordinate level. The theorem about the
abstract planar graph alone does not preserve such equalities.
[Eppstein, Theorem 8](https://arxiv.org/pdf/0709.4087) ·
[Eppstein–Mumford, §4 and Theorem 4](https://arxiv.org/pdf/0912.0537)

There is also a direct exclusion for any connected pattern using
only two levels on some axis. Every marked site on one plane has
a counterpart on the other plane, so the plane graphs are copies
of a disjoint union of simple rectilinear cycles. Connectedness
leaves a single cycle. In every legal placement the graph lies on
the annulus obtained by extruding that simple plane curve, which
caps to an embedded sphere. All cycles are therefore unknotted.

## What still needs a certificate

A useful planar search class consists of identifying levels of
nonadjacent parallel faces in a known colored spherical xyz map,
checking the two-points-per-line condition before imposing metric
legality. The unmerged map supplies a proof of abstract knotlessness,
so the only remaining burden is on the equality constraints.
For a fixed choice of merges, the following reduces the search
exactly to separated-coordinate embeddings. Any legal merged
placement can split its coordinate levels into arbitrarily close
levels for the individual cycles. Edges retain their axes because
their two transverse face memberships are unchanged. Distinct
nonincident segments are finitely many disjoint compact sets, so
sufficiently small splitting preserves legality and the linear
interpolation is an isotopy of the graph. The split levels for
each merged class are consecutive. Conversely, start with a
legal separated placement having consecutive classes. Move the
per-axis levels continuously to one value per class while
maintaining all separate orders before the final instant. The
intermediate placements are isotopic to the first one. If the
collapse is legal, there is no edge shrinkage because the original
pattern kept its edge endpoint levels distinct, and the last
placement is part of the same graph isotopy. In particular a
knotless separated placement with a legal collapse gives a
knotless merged placement. Checking merely that a cluster is
consecutive does not test the endpoint collisions at collapse.

The finite order formulation separates crossing-free feasibility
from knot verification. For a positive example one would need an
explicit pattern with a legal order and a knot certificate in
every legal order, up to genuine symmetries. A nonconstant Fox
3-coloring or a nontrivial Alexander invariant certifies individual
knots. Their failure in a chamber does not certify knotlessness,
let alone that of the entire spatial graph. Taniyama and Tsukamoto show that a planar graph can have
a fixed projection whose every over/under assignment produces
a knot. Their projection is fixed, while the present problem
permits free coordinate permutations that may alter that
projection. They give a potential source of test diagrams if
the allowed order chambers can be shown to enforce the projection.
[Taniyama, Knotted projections of planar graphs](https://doi.org/10.1090/S0002-9939-1995-1301531-0) ·
[Tsukamoto, Any knot is inevitable in a regular projection](https://doi.org/10.1006/jctb.1997.1805) ·
[DeCelles et al. on planar immersions](https://msp.org/involve/2008/1-2/involve-v1-n2-p03-p.pdf)

Run the reproducible rank and crossing checks with

    python3 -B sources/tool-proposals/pilots-01/knot_order_placements.py
