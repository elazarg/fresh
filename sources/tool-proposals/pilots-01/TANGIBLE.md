# T5 — Crossing minimization leaves knot type undetermined

**[P] External result.** For every $n\ge3$ there is one fixed
planar xyz surface with distinct levels for its faces and one
designated cycle. Among coordinate orders minimizing spatial
edge crossings, that cycle attains every knot admitting an
$n$-grid diagram. In particular a single 84-vertex input has
a crossing-minimal drawing where the designated cycle is an
unknot and another where it is a trefoil. Both have zero spatial
crossings. This uses Eppstein's published fixed-surface input
with independent coordinate levels.

**[P] Hardness boundary.** On connected planar inputs to the
distinct-level problem, the minimum crossing count is always
zero and one optimum is knotless on all graph cycles. Existing
legality hardness with prescribed shared face levels rests on
constraints absent from these inputs.

## Published baseline

Section 12 of Eppstein's preprint asks how difficult it is to
minimize crossings by permuting the coordinate values of a
given xyz surface. The next question considers sharing levels
between faces to reduce volume. Here crossings are contacts
of straight axis segments in space. A knot diagram projected
from an already crossing-free spatial drawing can have
crossings. The planar xyz graph theorem gives a unique
colored xyz surface up to permuting the axis colors.
[Eppstein, arXiv:0709.4087, Theorem 8 and §12](https://arxiv.org/pdf/0709.4087) ·
[Version of record, JGAA 17(1), 2013](https://jgaa.info/index.php/jgaa/article/view/paper283)

Theorem 4 of Eppstein–Mumford yields an embedded orthogonal
sphere for every cubic, bipartite, 3-connected planar graph.
By the unique planar xyz surface theorem, its bicolored face
cycles agree with those of the given planar surface. Assign
each bicolored cycle its own nearby level within its original
coordinate cluster. The endpoints of an axis edge agree on
their two transverse cycles, so the edge remains straight and
axis-parallel. Nonincident edges have positive separation, and
the three incident edges at a vertex keep different axes.
Small perturbations therefore preserve the embedded graph by
isotopy. The original sphere embedding makes every cycle
unknotted, which persists after separation. This gives a
zero-crossing knotless placement with independent face levels.
[Eppstein–Mumford, §4 and Theorem 4, JoCG 5(1), 2014](https://jocg.org/index.php/jocg/article/view/2932) ·
[Preprint](https://arxiv.org/abs/0912.0537)

## Why the two-ring host meets that input exactly

The common unlocked host from the [knot spectrum construction](knot-spectra.md)
depends only on the alternating row-column incidence cycle.
An $n$-grid becomes an $N=n+2$ grid after the two exterior
stabilizations. The host has $12N$ vertices and $2N$
x-levels, $2N$ y-levels and $2N+2$ z-levels, totaling
$6N+2$. Its planar xyz surface has exactly $12N/2+2=6N+2$
faces by Euler's formula. Every used level contains at least
one bicolored face cycle, since the two edge directions
transverse to that level's normal preserve it and form cycles.
Thus each level is used by exactly one face. Its legal
placements are literal permutations of the levels of one
fixed xyz surface, after passing to integer ranks.

For every knot with an $n$-grid, its completed $N$-grid
witness is crossing-free and has the same signed incidence.
The relabeling by the row-column incidence cycle preserves
the designated cycle. The unknot admits a stabilized grid
of the same size. Thus knot type can vary even among optimal
orders of one fixed surface.
[Planar two-ring completion](all-knots.md)

## Finite check and boundary of transfer

**[S] Fixture.** In a five-grid, put marks in row $i$ at
columns $i$ and $i+j\pmod5$, indexed from zero. Use $j=1$
for the staircase unknot and $j=2$ for the trefoil fixture.
The respective projected grid curves have zero and three
crossings. The three-crossing curve has a nonconstant Fox
3-coloring in the earlier exact check. The [fixture checker](xyz_optimal_orders.py) uses the host routines to
stabilize both inputs, build both completions, verify abstract
planarity and test all pairs of the 126 spatial segments
in each, canonically rename the row and column labels by
cyclic traversal, and compare the resulting signed triples.
They agree exactly on 84 vertices, with dimensions 14, 14,
16, and the same signed 28-edge cycle in traversal order.
Each coordinate class is one bicolored cycle. The checker
verifies all six Gauss visits and a nonconstant Fox 3-coloring,
in addition to the empty unknot code. The finite test compares
two witnesses.
The all-$n$ result follows from the level count and the
general completion proof. The input checker used in this
run had SHA-256

    a880651d319cd1ec0a645c1fc41b34660d3640a33de222f4ab5f378e224c6c80

This workspace provided no repository commit identifier.
The checker passed with

    .venv/bin/python -B sources/tool-proposals/pilots-01/xyz_optimal_orders.py

Claude cross-check pending.

[Three-crossing trefoil certificate](knots_and_brackets.md)

The [existing legality reduction](order-gadget-prisms.md)
uses coordinate labels shared across distinct prism faces.
For instance, pinning two different middle indices of the
same public triple gives an impossible planar union of
gadgets. Splitting those shared labels allows each prism to
take its own legal order, and separate placements supply
zero crossings. The obstruction vanishes under the operation
needed to turn the reduction into independent face levels.
Joining gadgets by planar splices still yields an abstract
planar graph, to which the distinct-level optimum theorem
applies.

Patrignani proves hardness for three-dimensional orthogonal
drawings with a prescribed sequence of directions along each
edge. That model fixes edge shapes and searches for locations
of vertices and bends. The pin proof needs prescribed
equalities between otherwise distinct face coordinates.
Dropping those equalities loses the demonstrated constraint,
so the pin proof does not strengthen Patrignani's result.
[Patrignani, JDA 6(1), 2008](https://doi.org/10.1016/j.jda.2006.06.002)

The geometric distinction lies inside the published
crossing-minimization problem, even in its spherical case
where deciding optimum zero is trivial. Hardness of
distinct-level crossing minimization on nonspherical
surfaces remains outside this result. The fixture also
does not separate shadow numbers of knots with the same
minimum grid number. It compares different optimal orders
of one host, while a shadow number minimizes over hosts.
