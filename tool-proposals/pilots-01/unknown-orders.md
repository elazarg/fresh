# Trefoil ambiguity when coordinate orders are missing

**Theorem.** The following promise problem is NP-complete under
polynomial-time many-one reductions that always produce promised instances.
This holds with a designated cycle of exactly 28 edges.

- The input contains three labeled sets of coordinate levels, a list of
  distinct signed triples of labels, a cyclic list of marks specifying $C$,
  and one integer coordinate assignment $P_0$ to all the labels. Any two
  fixed labels on different axes that occur together in a triple occur in
  exactly two triples, with opposite signs. Join those two marks by an
  edge parallel to the remaining axis. This defines the abstract graph.
- The graph is connected and planar, and $C$ is a simple cycle of the
  graph. A legal placement is an injective assignment of levels on each
  axis such that the resulting closed edge segments meet only at shared
  endpoints. The placement $P_0$ is legal and realizes the unknot on $C$.
  In every legal placement, $C$ is an unknot, a trefoil, or a mirror
  trefoil. The knot promises concern $C$.
- The question is whether a legal placement of the same labeled signed
  pattern realizes either trefoil handedness on $C$. Only the pattern
  and the designation are fixed when searching for this placement. The
  coordinates in $P_0$ witness one possible reconstruction.

Legality and the ambient isotopy class depend only on the three
orders of the levels. Indeed, increasing piecewise-linear
homeomorphisms matching the levels, interpolated with the identity,
give an ambient isotopy taking the segments to their counterparts.
Thus a trefoil witness necessarily has an order triple different
from $P_0$. Each order triple can be realized using the integer
ranks of its labels. Reversing orders on any set of axes applies the
corresponding ambient reflections. [Orders and legality](knot_order_placements.md)

## Membership in NP

Guess the three permutations of the labels. Use their ranks as
coordinates, reconstruct the edge segments by grouping marks on their
axis lines, and test each pair of closed segments for intersection.
For segments with a common endpoint, accept an intersection consisting
of that endpoint alone. This is polynomial time in the size of the
pattern.

Compute a regular polygonal projection of $C$, with over and under
information. One way to bound this step is to rank-compress the labels
used by $C$ again, independently of all other labels. The resulting
cycle lies in $\{1,\ldots,28\}^3$ and has the same knot type. There
are finitely many such rank cycles, so enumerating rational directions
and testing for a regular projection takes a bounded number of steps
on this finite set. A simple polygon admits a regular projection in
a generic direction, and the projected segment, crossing, and depth
tests can use exact rational arithmetic.

Guess a color in $\mathbb F_3$ on each diagram arc between
undercrossings. Require a nonconstant assignment and check at every
crossing that the sum of the under colors is twice the over color.
Existence of a nonconstant Fox 3-coloring is invariant under Reidemeister
moves. The crossing-free unknot diagram has only constant colorings,
and the three distinct
colors on the arcs of the standard trefoil diagram give a nonconstant
coloring, also for its mirror. Therefore on the promised domain this
certificate accepts exactly the desired alternative placements.
[Fox 3-coloring](https://arxiv.org/abs/math/0608172)

## A fixed host with two reference orders

Use the one-component case of the
[finite link spectrum construction](link-spectra.md), at its common-host
stage. For explicit starting grids take the marks in row $i$ at
columns $i$ and $(i+d)\bmod 5$, for $i=0,\ldots,4$ and $d=1,2$.
Both are one-component grids. For $d=1$ the projected grid polygon
has no crossings. For $d=2$ its three crossings have cyclic Gauss
word $abcabc$ with alternating over and under and three equal
crossing signs, the standard trefoil diagram up to mirror. With
zero-based levels the crossing locations are $(1,3),(2,1),(3,2)$.

The two exterior stabilizations and the two-ring completion give
legal integer placements of planar seven-grid hosts, preserving
these knot types. A one-component seven-grid has a row-column
incidence cycle with 14 marks. Identifying the two incidence cycles
by row and column roles and alternating signs identifies the entire
labeled host pattern and the designated central cycle. The common
host $H$ has 84 signed marks. Its central cycle $C$ has two turns
for each of the 14 grid marks, hence 28 edges. Fix its two legal
reference placements $H_0,H_1$, realizing the unknot and trefoil
respectively. These are constant data. They can be constructed by the
integer rank and level assignments in the host construction, independent
of the SAT input. [Planar grid completion and its checker](all-knots.md) ·
[Identification of the hosts](knot-spectra.md#one-host-for-all-diagrams-of-the-same-size)

## Conditional locks

Reduce from 3-SAT with exactly three literals per clause, allowing
repeated literals. Use a private Boolean switch $s$, with values
encoded as middle indices 0 and 1 of an indexed triple. Write
$m(A)$ for the middle index of any indexed triple $A$. For each
axis take the union of the consecutive triples in its two reference
orders and fix one indexing of each of those unordered triples.
For every triple $A$ in the union impose
$$
(s,m(A))\in\{(0,m_{H_0}(A)),(1,m_{H_1}(A))\}.
$$
If $s=b$, the comparison on each consecutive triple in the
reference order of $H_b$ specifies its middle. All successive
differences in that order therefore have the same sign, forcing
exactly that order or its reversal. Every independent reversal
of the three orders of $H_b$ satisfies the tests with $s=b$.

For each clause of the input formula $\Phi$, compute its Boolean
value $c$ with two OR gates and any needed NOT gates. Require
$$
(s,c)\in\{(0,0),(0,1),(1,1)\}.
$$
Give each input variable the Boolean domain. This expresses
$s=1\Rightarrow\Phi$. When $s=0$, setting the input variables
to 0 and evaluating the gates gives an explicit assignment for
every formula. When $s=1$, an assignment exists exactly when
$\Phi$ is satisfiable.

Every relation used here has at most four rows and constant arity.
Implement each relation with the pinned graph and prism compiler
of [Arbitrary order lists from six-cycle prisms](order-relations.md).
In that compiler a relation with $r$ rows has the fixed graph
on $\{0,1,2\}^r$, with terminal column words and pinned constant
words. A satisfying row gives the entire pinned coloring by a
coordinate projection. The pinned-coloring characterization gives
necessity. Copies, pins and routed inequalities reduce to
constant-size networks of six-cycle prisms. Use the prescribed
private labels for each occurrence, so even overlapping public
triples use separate copy units and share no occupied line.
Given values at the ports of any one local network, enumerate its
constant-size middle assignments to find a witness. Choosing the
least witness in a fixed ordering is sufficient.

This produces $O(|\Phi|+1)$ prisms and a pattern with line
counts independent of the order. To realize a satisfying assignment,
use $H_s$, choose fresh private in-plane labels inside a common
box in the order dictated by each private middle index, and put
each prism in its private exterior slab on its normal axis.
Private in-plane levels can be assigned in consecutive integer
blocks strictly between one wall of the box and the host levels
on that axis. Exterior slab levels can likewise be chosen as
successive disjoint integer pairs outside the box. The slab and
line-separation proofs of the compiler give a legal disconnected
placement in polynomial time. In particular, this step constructs
a witness for $s=0$ without solving $\Phi$.

## A uniform splice with polynomial-time coordinates

Put the host and prisms in a fixed path, host first. Use an
auxiliary host port off $C$, and one or two pairwise nonadjacent
lower-face ports in each prism. Flip the signs of entire prisms as
needed along the path to pair opposite signs. Connect each pair
using the adaptor followed by the 24 opposite-corner cubes of
the [uniform connector](knot-spectra.md#uniform-planar-connections-for-all-witnesses).
The path determines the incidence. Each cube has entry bit 0
and exit bit 1 on each axis, with three new labels
at each internal corner. At a splice identify the entry or exit
corner labels as prescribed, delete the two coincident corner
marks, and match the surviving endpoints along the same axis.
The signs are fixed by alternating along the cube edges and
pairing opposite signs at every deletion. The abstract graph is
a connected planar iterated vertex sum, and $C$ and the
upper constraint faces of all prisms are retained.
[Planarity and retained faces](connected-ports.md#connectivity-and-planarity)

Here is a polynomial-time implementation of the geometric
extension. It applies to either reference placement and its
chosen prism witness.

1. Rank the disconnected placement. Around each port use a box
   of radius $1/4$ in the maximum norm. In integer coordinates
   distinct ports are at distance at least 1 and nonincident old
   segments are at distance at least 1 from a port. Put the one
   adaptor cube at each source using the given ray-product rule.
   Its three offsets can be chosen strictly below $1/8$ in
   magnitude, avoiding previously used levels on their axes by
   testing a polynomial grid of offsets on the required side.
   The target ports lie in disjoint boxes. Perform the adaptor
   sums and rank the resulting placement again. The old and new
   ports for the main chains now meet the same integer clearance
   bounds and have the required opposite ray products.

2. Build the twelve-leg route from the uniform connector proof.
   Starting at the source $p$, update coordinates in the order
   $x,y,z$ using fresh $a,b,c$ close to $p$. In the middle,
   update $x,y,z,x,y,z$ to $U,V,W,d,e,f$, with $d,e,f$
   close to the target $q$. Finish by updating $x,y,z$ to
   the coordinates of $q$. Choose $a-p_x$ and $f-q_z$
   opposite the old incident rays on their axes. The two
   staircases fit in the port boxes and the middle legs fix
   fresh levels, as in the uniform construction.

   For the grid choices let $M$ bound the total number of
   old levels and the new levels to reserve,
   counting both options for $U$ per route. This bound is
   linear in the number of marks plus routes. Choose the
   staircase levels and $V,W$ on the common mesh
   $1/D$, with $D=16(M+1)$. At each staircase coordinate
   there are $M+1$ choices of small offsets on either
   prescribed side. For $V,W$ one can choose unused integers.
   Reserve two fresh options for $U$, on opposite sides of
   $a$ and within distance $1/(4D)$ of it, on the finer
   mesh $1/(4D(M+1))$. Each side again has $M+1$ choices.
   Since $a$ and $d$ are distinct on the first mesh,
   $\operatorname{sgn}(d-U)$ is fixed across the options.

3. The two choices for $U$ switch the required direction
   of leg 4 alone. The sign rule of the uniform connector
   chooses one or two links per leg to propagate the transverse
   flips and meet the target signs. Switching leg 4 toggles
   the link-count parities on legs 3, 4 and 5. Thus choose
   the even total and pad with pairs of links to exactly 24.
   Subdivide each leg into equal lengths according to the
   chosen counts. All unperturbed corners and old endpoints
   now lie on one mesh $1/Q$. One can take
   $Q=4D(M+1)\operatorname{lcm}(1,\ldots,24)$.

4. Apply the increasing transverse widths of the connector
   proof using $\varepsilon=1/(100Q)$. On link $j$,
   for $1\le j\le24$, choose each unsigned transverse
   increment in $(j\varepsilon/25,(j+1)\varepsilon/25)$,
   with its prescribed sign. On each run with constant
   unperturbed coordinate, anchor at its fixed endpoint
   when present. Otherwise take the starting displacement
   as a parameter in $(0,\varepsilon)$. All routes use all
   three principal axes, so no run has two fixed endpoints.
   Every displacement of a corner is bounded by
   $25\varepsilon=1/(4Q)$. Nonadjacent unperturbed link
   segments, and links disjoint from an old segment, have
   at least $1/Q$ clearance in the maximum norm, since these are axis segments
   on the same mesh. In particular this applies across routes,
   and against old segments except the designated end contacts.
   Thickening a link to the box with its perturbed endpoints as
   opposite corners expands its coordinate intervals by at
   most $1/(4Q)$ on either side. Its principal displacement
   retains its sign and length at least $1/(2Q)$, longer
   than any transverse displacement. At adjacent boxes the
   increased widths give the nested-face inequalities in
   the splice proof. At the ports the transverse widths are
   shorter than the corresponding old edge lengths. These
   are the clearance and local length conditions for the
   closed-segment checks in that proof.

   To ensure freshness deterministically, form the affine
   equations for equality of an internal corner level with
   an old level or another internal level on the same axis.
   Coordinates are sums of the signed increments, with
   the starting displacement added on unanchored runs.
   Each equality has a nonzero parameter coefficient.
   Within one run the difference across distinct positions
   contains a private increment, and distinct runs have
   independent parameters. Every internal position on an
   anchored run is separated from its anchor by at least
   one increment. If there are $B$ equations, assign
   parameters in a fixed order, with $B+1$ equally spaced
   rational interior candidates per interval. At each
   parameter exclude the roots of equations for which this
   is the last variable with nonzero coefficient. There are
   at most $B$ forbidden candidates. This satisfies all
   freshness conditions with polynomially many exact rational
   operations on numbers of polynomial bit length. In fact
   the endpoints of all intervals have a common denominator
   dividing $2500Q$, so the candidate choices can share
   the denominator $2500Q(B+2)$.

The spliced placement is legal by the nested-face, disjoint-star,
and line-count checks of the connector proof. The arithmetic
above supplies the required strict inequalities and avoids all
unintended level equalities. The route, subdivisions,
and displacements serve only to compute coordinates. The
entry and exit label incidence stays fixed across every witness.
Finally rank every surviving label on each axis. This gives
integer coordinates at most the number of levels on that axis,
which is $O(|\Phi|+1)$. The complete signed pattern, the
cycle and the witness $P_0$ from $s=0$ are therefore
polynomial-time output.

## Soundness, completeness, and reconstruction

In any legal placement of the connected output, the intact
upper faces still impose all the primitive prism predicates.
The signed pairing of their edges is fixed by the occupied
line keys. The compiler therefore enforces the conditional
locks and the implication $s=1\Rightarrow\Phi$. If $s=0$,
the retained cycle uses the orders of $H_0$ up to axis
reversals and is unknotted. If $s=1$, it uses the orders of
$H_1$ up to axis reversals and is a trefoil or its mirror.
This comparison needs the retained cycle and the forced
orders on its labels. Thus every output satisfies the
universal knot-type promise, and a trefoil placement implies
that $\Phi$ is satisfiable.

If $\Phi$ is satisfiable, take a satisfying input assignment
and set $s=1$. The gate relations, middle-index networks, slab
placement and uniform splice yield a trefoil placement of the
same signed pattern. The reduction has already supplied an
unknotted placement with $s=0$, regardless of satisfiability.
This proves the claimed promise NP-completeness.
[Karp's 3-SAT reduction theorem](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf)

For reconstruction, even with the exact coordinate equalities,
all signs, the planar abstract graph, and one complete legal
reconstruction supplied, it is NP-complete on this promise to
decide whether the missing orders can change the designated
cycle from an unknot to a trefoil. Equivalently, deciding whether
the supplied unknot type is forced on that cycle is coNP-complete
on the same promised domain. Abstract planarity here is a
condition on the graph. Knotlessness of the entire supplied
spatial graph would be an additional hypothesis beyond the
unknot witness for $C$.

Eppstein proved that recognizing xyz graphs among arbitrary abstract graphs is NP-complete and gave a linear-time recognition test for planar graphs. He also asked how hard it is to minimize crossings by permuting coordinate values on an xyz surface. The decision problem here takes the coordinate equalities and a valid drawing as input. Its observable is the knot type of one specified loop across the remaining orders. [Eppstein, Theorems 8 and 10 and §12](https://arxiv.org/pdf/0709.4087)

There is a closer comparison on the knot side. For an ordinary plane knot shadow whose crossing choices are independent, Medina, Ramírez-Alfonsín and Salazar give a graph test for whether any assignment produces a trefoil. This happens exactly when the shadow has a vertex that fails Tutte's cut-vertex condition. In the xyz reconstruction problem the choices refer to shared coordinate orders. Edges far from the loop can constrain which orders around the loop extend to a legal placement of the whole graph. That dependence is where the SAT instance enters the reduction. [Medina, Ramírez-Alfonsín and Salazar, Theorem 3](https://arxiv.org/pdf/1710.06470)
