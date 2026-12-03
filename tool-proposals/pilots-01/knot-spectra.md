# Planar signed patterns with a prescribed finite knot spectrum

For a cycle fixed in a signed xyz incidence pattern, its spectrum
is the set of its knot types over all legal placements of the
coordinate labels. A legal placement assigns distinct levels on
each axis, keeps the exact opposite-sign pair on each occupied
axis line, and has no interior edge intersections or unintended
contacts.

**Theorem.** For any nonempty finite list of tame knots, there is
a single connected signed xyz pattern with planar abstract graph
and one designated cycle whose spectrum is exactly the list
together with its mirrors. Also, at each $n\ge3$ there is one
unlocked connected planar pattern on $12(n+2)$ marks on whose
designated cycle every knot admitting an $n$-grid is realizable.

The common host follows from the planar completion in
[All knots](all-knots.md). The proof below gives exact
disjunction of host orders and constructs one fixed connector
pattern that works across the resulting witnesses.

The same conclusion for several designated cycles controls their
joint link type, including how they link one another.
[Ordered link spectra](link-spectra.md) · [Alternative uniform connector](simultaneous-ports.md)

## One host for all diagrams of the same size

The row-column incidence graph of a one-component $N$-grid is
an alternating $2N$-cycle on the row and column labels. The
marks correspond to its edges, with alternating signs. Any two
such cycles of the same length have a relabeling preserving the
row/column roles and the alternating signs, by choosing the
starting edge and traversal direction.

In the planar two-ring host, a mark between row $r$ and column
$c$ uses only the original and auxiliary labels for that row
and column: one original x and one auxiliary x per column, one
original y and one auxiliary y per row, one low height per row,
one high height per column, and the two common auxiliary
heights. Its six labeled triples and their signs therefore
depend only on the abstract incidence cycle. The ordering
choices in the construction alter the numerical levels and
none of those labels or triples. The cyclic designation of the
original grid-lift polygon is preserved.

Start each $n$-grid with the two exterior stabilizations
from the planar-host proof. The resulting grids all have
$N=n+2$ rows and columns and preserve the original knots.
After relabeling, they give legal placements of one and the
same planar pattern on $12N$ marks. For a finite list with
different grid sizes, first stabilize to a common size $n$
and then apply the two exterior moves. This yields one fixed
host and one legal reference order triple for each target
knot. Whole-axis reflection always remains admissible and
accounts for the mirror closure.
[Cromwell on grid and arc presentations](https://bibliotekanauki.pl/articles/1342364.pdf) ·
[Two exterior stabilizations and planar completion](all-knots.md)

## A Boolean clause in middle-label locks

Use the middle-index variable $m(T)\in\{0,1,2\}$ of an
ordered triple of coordinate labels. The primitive prism on
two triples on different axes forbids
$m(Y)=\pi(m(X))$ for a chosen permutation $\pi$.
The existing copying networks move a middle index to a fresh
disjoint triple on either axis, and the pin network can
exclude a single value, leaving the other two available.
Use a fresh copy of each variable per constraint occurrence.
Place logical variables on one axis, and use copies on fresh
triples of other axes when needed. In particular the following
direct constraints can always have distinct ports and
different axes. All triple bands other than the original
public comparisons use private levels.

Here is a useful two-edge relation. Let $x$ be Boolean
with domain $\{0,1\}$, and let $y$ have all three values.
To forbid only $(x=0,y=b)$, introduce a Boolean $z$.
Use a prism from $x$ to $z$ forbidding value 0 when
$x=0$, and value 2 when $x=1$. This is an injective
partial prescription for its permutation. Use another
prism from $y$ to $z$ forbidding value 1 when $y=b$,
and values 0 and 2 for the two other inputs in either order.
If $x=0$, only $z=1$ remains from the first constraint.
It is lost precisely at $y=b$. For $x=1$ both Boolean
values remain and one constraint cannot remove both.
Relabel the Boolean values to handle a negative literal.

For a clause with three literals, use a private ternary
selector $s$. For each $i\in\{0,1,2\}$ forbid the
conjunction of literal $i$ being false and $s=i$ by
the relation above. The selector can be chosen precisely
when the clause is true. Repeated literal occurrences use
separate ports tied by copies. The usual Boolean reduction
of a longer disjunction to clauses of length three uses
private existential Boolean variables, so this realizes
any prescribed finite allowed set of Boolean vectors.
[Primitive, domains, and copies](order-gadget-prisms.md)

For completeness, choose one fresh reference label $p$
per axis as an external end of the host levels. For every
pair $a,b$ of old labels on this axis exclude the index
of $p$ as the middle of $(p,a,b)$. This makes $p$
extreme relative to the host labels. The remaining middle
index tells whether $a$ or $b$ is nearer to this end.
The vector of such comparisons records the entire order
on that axis as read away from the reference end. Apply
this to each axis. Use a Boolean formula admitting exactly
the comparison vectors of the desired reference order
triples. For example introduce one Boolean selector per
listed vector, require at least one selector, and make
each selected vector imply its complete comparisons.
A long disjunction $u_1\vee\cdots\vee u_k$ may be split
into clauses
$$
 (u_1\vee u_2\vee t_2)\ \wedge\
 (\neg t_2\vee u_3\vee t_3)\ \wedge\ \cdots\ \wedge\
 (\neg t_{k-2}\vee u_{k-1}\vee u_k)
$$
with private Boolean variables, padding short clauses by
repeated literals when necessary. This has an extension
exactly when the original disjunction is true.

Every input to a bare prism in this network has a fresh
side from its occurrence copies, so the slab separation
proof for the existing gadgets applies. Within each copy
or domain-locking gadget the existing disjoint-port
convention is retained. Each variable triple other than
the host comparisons can be put at any distinct private
levels realizing its chosen middle, with separators chosen
after all public levels. Thus the network has exactly the
specified order triples up to independent reversals, and
each designated host placement extends to the disconnected
union of the very same prisms. Local constraints alone do
not imply the absence of contacts for arbitrary interleavings
of the private slabs, but the construction supplies a legal
extension for each required witness.
[Prism composition and coordinate slabs](order-gadget-prisms.md)

## Uniform planar connections for all witnesses

The disconnected host and all its prisms are planar.
Connect them along a fixed path, using one port off the
host cycle and one or two nonadjacent ports outside the
constraint face of each prism. Choose the sign of each
prism's whole bipartition along the path so each paired
join has opposite signs. The choices are combinatorial
and fixed once. A connector consists of an endpoint
adaptor cube, then a chain of exactly **24 cubes** with
opposite ports. Its axes at each port are matched to
like axes. The geometric directions and subdivisions
used to place these cubes may vary between witnesses.

### One adaptor handles either endpoint ray product

At the source port $p$, always insert one tiny cube
anchored there. Let $r_p$ be its three signed incident
rays in this witness. For the initial adaptor cube choose
its three displacements either all agreeing with $r_p$,
or agreeing except on one axis. The old and adaptor
corners at $p$ are deleted, and the remaining endpoints
are joined axis by axis. On agreement axes the new
segment stays on one ray and misses the deleted point.
At most one interval passes through the deleted point
on a disagreement axis. Because the new box is tiny,
the splice has no unintended contacts with the old
graph. Choose all new levels fresh. The cube's opposite
port has the negated displacement vector, so its ray
product can be given either sign, independently of the
fixed adaptor incidence. This arranges the required
opposite ray-product relation with the destination port
for the routing lemma. The sign of the new port as a
marked vertex is the same as the old one, by the
alternating cube signs. This is distinct from its
geometric ray product.
[Local splice and ray products](connected-ports.md)

### Twelve legs give both subdivision parities

Refer to the nine-leg route of the size bound. Its
initial staircase goes from $p$ via fresh levels
$a,b,c$ to $(a,b,c)$, and its terminal staircase is
from $(d,e,f)$ to $q$. Keep those two three-leg
staircases but replace the middle three legs by six,
with fresh $U,V,W$:
$$
 (a,b,c)\to(U,b,c)\to(U,V,c)\to(U,V,W)
 \to(d,V,W)\to(d,e,W)\to(d,e,f).
$$
Every middle edge fixes two fresh coordinates. End
staircases are within disjoint small boxes around the
ports, and the other routes have their own fresh
levels. Within one route, the updated axes cycle x,y,z.
For any nonadjacent pair with at least one middle leg
there is a common fixed axis updated between the legs.
The earlier and later levels on that axis differ since
the intermediate levels are fresh and each is used
once before the old endpoint. Thus each such pair has
disjoint supporting lines. The opposite staircases
already lie in disjoint boxes, including if some
coordinates of their original ports agree. Adjacent
legs use different axes and meet only at the specified
vertex. This gives rectilinear routes with the same
clearance properties as the nine-leg construction.
[Routed-size construction](routed-size.md)

Choose $U$ on either side of $a$ with the sign
of $d-U$ held constant. For $d>a$ take both
choices of $U$ below $d$; for $d<a$ take both
above $d$. This changes the principal direction of
leg 4 and no other leg's direction.

For a link whose principal axis is $i$, the sign
transition at its following join flips the two other
signs. Denote that flip by $F_i$. Let $k_j$ be
the number of links used along leg $j$, and take
initially $k_j\in\{1,2\}$. From the first link of a
nonfinal leg $j$ to the first link of the next leg
the sign update is $F_i^{k_j}$, including the bend.
Because the next axis differs from $i$, the parity
of $k_j$ can set the next required principal sign.
On the final leg choose the parity to make its
terminal vector match the target, using equal products
of the initial and target displacement vectors.

Changing the required principal sign at leg 4
flips the choices of parity at legs 3, 4 and 5.
Indeed the differences are successively $F_z$,
$F_zF_x=F_y$, and $F_zF_xF_y=1$, after which
all remaining choices agree. It therefore flips the
total link-count parity. Choose the even version.
At this point the number of links is at most 24.
Adding two links to any leg leaves its sign transition
and principal directions unchanged. Pad in this way to
exactly 24 links. The usual strictly increasing
transverse widths and fresh-level perturbations in
the routing lemma now realize these signs with
disjoint boxes and splices. The proof of those
clearance statements uses only finiteness and the
strict width inequalities, so the padded legs cause
no new obstruction.
[Box-level perturbations and geometric splices](connected-ports.md)

The pattern of the resulting chain depends on which
corner is identified with which port and which axis
edges are paired at each splice. These choices are
the same in all witnesses. Subdivision between legs,
principal directions, signs of displacements and
nearby lengths determine the placement but do not
determine the incidence. Internal corner levels on
each axis are fresh in every witness and can use
the same fresh names. The endpoint adaptor is present
in all witnesses. Thus each paired join has one fixed
incidence description, including all its signs and
coordinate equalities, across every prescribed placement.

Perform all adaptors and routes simultaneously with
distinct fresh levels and disjoint old port boxes. The
same line-separation and local interval checks ensure
exact line counts and no intersections throughout.
Planarity follows because the path connects planar
components and each cube attachment is a planar
vertex sum matched by axes. All constraint faces and
the designated cycle avoid deleted ports. In any
legal placement of the connected pattern the
retained faces still impose the same logical
constraints. Conversely the construction just given
extends each chosen disconnected witness using exactly
the fixed connected pattern. This is an assertion
about an explicit witnessing extension for every
order, and makes no claim that all placements of
the connector are legal for those orders.

## Exactness and small checks

The necessity of the locks fixes each legal host
order to a listed one, up to reversing axes. Increasing
coordinate homeomorphisms carry order-equivalent
placements into one another and preserve the
designated knot. Reflections give only a listed knot
or its mirror. All listed knots occur by the uniform
connector construction, and reflecting any legal
witness gives its mirror. Other cycles of the full
spatial graph are outside the designated-cycle
spectrum.

Finite scratch checks verified the two-edge Boolean
relation for all inputs and the route-line separation for
all eight endpoint coordinate-agreement masks. They
also checked all 32,768 choices of same-product initial
and terminal displacement vectors and of interior
principal signs. Flipping leg 4 changes exactly the
three stipulated subdivision parities. These are
checks of the logical and routing components. The
full finite-spectrum theorem uses the constructive
extension above.
