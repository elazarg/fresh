# Planar signed patterns with a prescribed finite link spectrum

Let the spectrum record the ordered link formed by a specified
list of vertex-disjoint cycles, over all crossing-free placements
of a fixed signed xyz pattern with free coordinate orders.
For any nonempty finite list of ordered tame link types of a
common positive component count, there is a single connected
signed pattern with planar abstract graph whose spectrum is
exactly this list and its simultaneous mirrors. Components can
be taken unoriented or specified with a fixed cycle orientation.
In the oriented version, mirroring transports all the chosen
orientations by the ambient reflection.

The forcing applies to the designated sublink. Non-designated
cycles of the abstract host impose no additional equivalences
on its ordered link type. The proof uses the same finite
order-locking and uniform planar connectors as
[the single-cycle spectrum](knot-spectra.md).

## Detours that preserve the link diagram

In a multi-component grid diagram each row and column has two
marks. The bipartite row-column incidence is a union of cycles.
Distinct components have disjoint row sets and disjoint column
sets, although their coordinate ranges may interlace. Use the
usual lift in which all row sticks are below all column sticks.
[Cromwell on arc presentations](https://bibliotekanauki.pl/articles/1342364.pdf)

Apply the two exterior stabilizations of
[the planar host construction](all-knots.md) within each
component. When stabilizing at a column $x$ extreme for that
component, choose the new column $x'$ outward from that
component and so close to $x$ that there is no old column of
any component between them. The vertical stick between rows
$a,b$ at $x$ is replaced by a long vertical between $a,r$
at $x'$, a short horizontal from $x'$ to $x$ at $r$,
and a short vertical from $r$ to $b$ at $x$. Extend the
row stick at $a$ to the new column. Choose $r$ just beyond
$b$ away from $a$, with no other row of any component
between $b$ and $r$.

Every old crossing of the moved long vertical transfers to its
new position. A crossing row spans $x$ in its interior
exactly when it spans $x'$, since its ends have old column
labels and only the two endpoint rows use the moved column as an endpoint.
Its level lies strictly between $a,b$ exactly when it lies
strictly between $a,r$, excluding the endpoint row $b$.
At $b$ the new long stick is outward from the entire
component and so misses that row's stick, while the short
return stick reaches its unchanged endpoint. The moved stick
keeps its traversal direction. The added short sticks and the
extended part of the row at $a$ have no new crossings,
because their spans contain no old levels apart from their
designated endpoints. Along the other strands the relative
crossing orders are unchanged. Thus the planar grid diagram
changes by thin local detours preserving crossing order and all
over/under information, including crossings of distinct
components. Equivalently, the long stick slides in the thin
strip free of old column levels, with its crossing partners
retaining their levels above or below it. The transpose works
for the other stabilization.

Do this sequentially, taking all previously added levels into
account when choosing the globally adjacent new ones. The
proof that the second stabilization leaves the first local
extremum intact is internal to a component and is unaffected
by other grid labels. All detours may use rational positions,
then simultaneous rank compression gives an integer grid.
Any preparatory stabilizations needed to enlarge a component
can use the same globally thin exterior procedure.

## Combining the planar hosts without new contacts

For each component, use its two-ring completion with the old
abscissae and ordinates as in the modified grid. Choose every
original x and y coordinate positive. Allocate a distinct
negative y band to each component's low auxiliary ordinates,
and a distinct negative x band to each component's high
auxiliary abscissae. Allocate disjoint negative height bands
for the low pieces and disjoint positive height bands for the
high pieces. Within those bands put the original row or column
heights and the cap height according to the two-ring proof.
All lows remain below all highs, so these choices retain the
standard grid diagram of the original cycles. Choose all cap
and individual heights distinct, other than the equalities
within their own cap or row/column planes.

On a single side of zero, horizontal and transverse segments
from different components are in different planes. Vertical
segments in different components also have different line
keys. Here are the remaining potential contacts on the low
side.

- The original low row sticks, the parallel auxiliary sticks in
  the row planes, and the horizontal sticks in low caps have
  fixed y at either a positive row or a private negative y
  level. A vertical segment in another component has neither
  of those y levels.
- Transverse y-edges, including the cap's column connections,
  fix an original x used only by their own component.
  Original verticals and low auxiliary verticals of other
  components have other positive x levels. High auxiliary
  verticals are wholly above zero.
- Original verticals pass between the low and high pieces, but
  have positive x and y in their own component's labels.
  New high verticals do not reach the low band, and new low
  verticals do not reach the high band.

The high-side check interchanges x and y. Segments within a
component were verified by the single-component construction.
This proves legal geometry with closed segments, including
contacts between long y- or x-spokes and other pieces. It
also verifies the stronger requirement on infinite occupied
lines. Lines in a horizontal plane have their private or
component-specific height keys. A vertical line belongs to
the unique component specified by its positive coordinates or
by its private negative band. Each such line has precisely its
opposite signed pair from that component. The disjoint union
is thus a legal realization of the abstractly planar host,
with one connected component per member of the designated
link.

## One fixed incidence for the whole list

For each labeled component, make its grid size the same across
the target list by preparatory stabilizations, taking this
size at least three. The sizes for different components need
not agree. Then apply the two exterior stabilizations to each.
The common-host description in the single-knot proof applies
component by component. The union uses disjoint level names
on all three axes for distinct components. Thus the placements
give one identical signed pattern, with each component's
designation and order across the list preserved.

For oriented links, fix a direction on each abstract central
cycle before forming the pattern. The directed traversal of each
grid mark cycle alternates row and column passages. Choose its
two alternating mark signs consistently with the traversal
(for example plus on marks where the traversal next follows a
row). An incidence relabeling can then preserve axis roles,
traversal directions and signs simultaneously. The order locks
operate only on coordinate labels, so the selected cycle
directions remain part of the designation in every placement.
For unoriented links simply forget these directions.

The common planar host now has one legal reference order triple
per target link. Mark external end labels, read comparisons
relative to the respective ends, and use the finite Boolean
order locks to allow exactly the reference triples up to
independent whole-axis reversals. As in the single-knot case
these locks have extensions for each of the legal host
placements using the same coordinate labels for all prisms.

Finally connect the host components and all prisms along one fixed
path, keeping host ports off their designated cycles and prism
ports off the constraint faces. The uniform connector of the
single-cycle proof uses the same endpoint-adaptor and fixed
chain incidence for each paired join across all witnesses.
Different host components have no prior shared edges or line
keys. The connector's fresh levels and disjoint port boxes apply
as before. In any internal host component two nonadjacent
auxiliary ports can be selected, one from the low ring and one from
the high ring. List the hosts before the prisms. Each ring has both
signs, so the incoming port of each host can have sign opposite to
the previous outgoing port while the host signs remain tied to the
directed cycle. The two rings have no edge between them. Deleting
one port on each leaves two connected paths with surviving spokes
to the intact central cycle. In the prism suffix the bipartitions
can be flipped successively to match the required port signs.
The axes and assigned connectivity of
the old cycles survive all joins. As a path of planar vertex
sums, the resulting graph is planar and connected.
[Finite order locks and uniform connectors](knot-spectra.md)

For any legal placement the enforced order triple is one of the
references up to three possible axis reversals. On the entire
designated sublink, the product of increasing coordinate maps
after correcting those reversals gives a single ambient isotopy.
The reflections are simultaneous ambient reflections, giving
the reference link or its mirror. This operation neither permutes
designated components nor independently reverses any oriented
cycle. Every listed link has a legal witness and its reflected
witness realizes its mirror. Hence the spectrum is exact.

## Finite check with individually unknotted cycles

For two 2-row components, use every corner of each coordinate
rectangle. The rectangles with both axis level pairs
$\{1,3\}$ and $\{2,4\}$ give the Hopf-link grid lift. The
rectangles with the pairs $\{1,2\}$ and $\{3,4\}$ give
two unlinked unknots. Each component has a simple rectangular
projection. The first example's intercomponent crossings both
have the same sign, giving absolute linking number one. In the
second there are none. One preparatory stabilization and the
two exterior stabilizations per component yield two 5-row
components. The exact scratch check preserved the two
respective signed crossing sums, and verified every occupied
line and all pairs of closed segments in both 120-mark
disconnected host placements. These realize the same planar
host incidence and have 180 segments each. The general
connector proof supplies simultaneous extension to the final
connected spectrum pattern.

A smaller reproducible example uses 48 marks. Two rectangular
components have signed crossing sum of absolute value two in one
placement. Translating the second component's x-levels gives a
separating plane in a second placement of exactly the same pattern.
The checker also tests 16 interleaved grids. These finite checks
apply to the host before adding the order constraints.
[Checker](link-host-check.py) · [Uniform 28-cube connector](simultaneous-ports.md)

## Comparison with universal projections

Takimura studies the collection of links obtained from a fixed planar
projection by assigning its crossings. Such a collection always
includes the unlink. One can put the components in a fixed vertical
order and choose descending crossings within each. Universal knot
diagrams can contain any finite list of knots among their possible
resolutions. Here auxiliary axis-parallel segments exclude every
unlisted type on the designated cycles, even the unlink when it
is omitted from the list. Our literature search found these
precedents for the neighboring questions. Priority for the exact
finite-spectrum theorem remains unverified.
[Takimura on projection spectra](https://taniyama.w.waseda.jp/math-of-knots-v/report/12.pdf) ·
[Even-Zohar, Hass, Linial and Nowik on universal knot diagrams](https://arxiv.org/abs/1804.09860) ·
[Earlier xyz-drawing comparisons](connected-ports.md#relation-to-earlier-knot-forcing)
