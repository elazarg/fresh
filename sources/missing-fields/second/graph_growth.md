# The gap grows linearly, even on planar graphs of maximum degree three

This answers [RG3](regions.md#rg3--can-the-gap-grow). For connected partitions,
let $R$ be the number of blocks needed to determine every multi-affine readout.
Let $S$ be the number needed to separate all endpoints of any given matching
of vertex pairs. A pair need not be an edge.

Write $W$ for the cycle $0,1,2,3,5,4,6,0$ with chords $03,14$.
For the largest gap below, take two new vertices called hubs. Join each
of them to vertex $0$ of each of $t\ge1$ disjoint copies of $W$. Call this
graph $C_t$. It has diameter at most six, is planar, and satisfies

$$
 R(C_t)=2t+2,\qquad S(C_t)=t+2.
$$

Thus the gap is $t$ on $7t+2$ vertices and the ratio tends to two.
Planarity follows by attaching each planar copy at one vertex to a drawing
of $K_{2,t}$. Every vertex in a copy is within two edges of its root.

For a single-hub version there is an even shorter argument.
Attach $t\ge1$ disjoint copies of $W$ by one new bridge each to a single
new vertex $h$, using vertex $0$ as the root of each copy. Call this graph
$A_t$. Then

$$
 R(A_t)=2t+1,\qquad
 S(A_t)=t+1+\left\lfloor\frac{t+1}{2}\right\rfloor,\qquad
 R(A_t)-S(A_t)=\lfloor t/2\rfloor.
$$

There is a bounded-degree version. Start with a path of $t$ vertices
and attach one copy of $W$ by a bridge to each vertex, using root $2$.
The resulting graph $B_t$ has $8t$ vertices, is planar and has maximum
degree three. Draw the two chords on opposite sides of each cycle.
Then

$$
 R(B_t)=2t+1+\lfloor t/2\rfloor,\qquad
 S(B_t)\le 2t+1+\lfloor t/6\rfloor .
$$

In particular $B_{6q}$ has gap at least $2q$ on $48q$ vertices.
The lower bounds on $R$ hold even when comparing Boolean devices.

## The independent set argument

Here is a short proof of unboundedness that uses only the seven-vertex
result [RG2](regions.md#rg2--the-first-failure-of-pair-separation).
Take the product of its invisible cubics on the disjoint copies in $A_t$.
Since each copy hangs by a bridge, every connected block intersects it in a
connected set or the empty set. Each copy must see at least three blocks
for the product to be nonzero. At most one of these can contain the hub,
so at least $2t+1$ blocks are necessary.

For a matching, handle each copy's internal pairs by a connected
bipartition. Form the graph on copies with edges indicating pairs between
copies. Its maximum degree is at most seven. Exclude the one copy, if any,
paired to the hub. Greedily choosing a vertex and deleting it and its
neighbors gives an independent set of at least $\lceil(t-1)/8\rceil$
copies among the others. Merge just their root blocks with the hub.
All pairs are separated and the cost drops from $2t+1$ by the size
of the independent set. This already gives a linear gap.

For the sharper results, only the unmatched vertices in the root block
can cause conflicts.

## The local calculation

For a matching $M$ internal to one copy, choose a connected bipartition
separating $M$. Call the vertices in the root block that are unused by
$M$ **exposed**. They may have partners elsewhere in the graph.

* For either root $0$ or $2$, there is always a choice exposing at most two vertices.
* For root $0$ there is a choice exposing at most one except in the following six
  cases. Each listed alternative $a$ allows exposure exactly $\{0,a\}$.

| Internal pairs | Alternatives |
|---|---|
| $24$ | $1,3,6$ |
| $25$ | $1,3$ |
| $45$ | $3,6$ |
| $12,45$ | $3,6$ |
| $14,35$ | $2,6$ |
| $25,46$ | $1,3$ |

This finite lemma is proved by enumeration in [check_growth.py](check_growth.py).
For each of the $1+21+105+105=232$ matchings, try every proper vertex
subset containing the root. Keep it if both sides are connected and each
pair meets each side once. Delete the matched vertices from the root side
and tabulate the smallest possible remainder. The exact rank calculation
below uses the [same restriction matrix as RG2](check.py).

## Exact matching threshold on the star

Choose the local bipartitions as above. Start with the hub and all $2t$
local blocks separate. Put one vertex per copy and one for the hub in a
multigraph. Retain an edge for a pair between copies only when both
endpoints are exposed. Retain a hub pair only if its other endpoint is
exposed. The maximum degree is two and the hub has degree at most one.
Detaching a copy means keeping its root block separate from the hub. We
can merge every other root block with the hub if the detached copies cover
every remaining edge.

We can arrange for this multigraph to have no cycles, including no
two-edge cycles. On a cycle, select any vertex. It exposes $\{0,a\}$
and both of these vertices have exposed partners. Switch to $\{0,b\}$
with $b\ne a$ from the table. This removes the edge through $a$ and
breaks the cycle into a path. At most one new edge appears. Its other
endpoint lies outside the old cycle since every exposed vertex on that
cycle already had a partner there. If it appears, it joins the broken
path to an endpoint of a different path, as its partner had degree at
most one before the switch. Thus the number of cycles decreases.

On each remaining path start at an endpoint, choosing the hub first
if present, and detach the second, fourth and subsequent even positions.
These cover all edges and use at most $\lfloor(t+1)/2\rfloor$ copies in
total. After merging, the block count is at most $1+t+\lfloor(t+1)/2\rfloor$.
For the reverse inequality, demand the pair $12$ in each copy and pair
as many of the roots and the hub among themselves as possible. There
must be at least one block per copy missing its root, in addition to
the blocks containing the hub and roots. Every root in a block missing
the hub is in a different such block. Each pair among roots and hub
requires at least one of its roots to miss the hub, proving the bound.

## Two hubs can share all the root blocks

For $C_t$ include both hubs in the residual multigraph and retain any
pair between them. Each hub has degree at most one. Remove cycles by
the star argument. If a path between the hubs has even length, it has
an interior vertex. Switch that vertex from $\{0,a\}$ to $\{0,b\}$.
The removed edge splits the path and any new edge must leave the old
path, since all its vertices, including the hubs, had every exposed
endpoint in use. So the two hubs become disconnected.

Two-color the resulting paths with the hubs in opposite colors.
Merge all root blocks of each color with the corresponding hub, using
the fact that every root is adjacent to both hubs. The nonroot blocks
stay separate. This uses $t+2$ connected blocks and separates all pairs.
Demanding the pair $12$ in each copy and pairing the two hubs forces
at least this many.

## Matching threshold on the path construction

Suppose $b$ pairs lie entirely on the base path. Cut at most $b$ path edges
to separate these pairs, one edge per interval. Choose the local bipartitions
for root $2$. At most $t-2b$ copies contain an endpoint paired directly
to a path vertex. Exclude those copies from consideration for merging.
Among the remaining at least $2b$ copies, the multigraph of pairs with
both endpoints exposed has maximum degree two. A greedy independent set
has size at least $\lceil 2b/3\rceil$. Merge each selected root block into
the path block at its bridge. The chosen set prevents every conflict even
if the path cut did not already separate the two attachment points.
The cost is at most
$$
 1+b+2t-\lceil 2b/3\rceil=1+2t+\lfloor b/3\rfloor
 \le 1+2t+\lfloor t/6\rfloor.
$$

## Exact readout thresholds

Write $T$ for the base, either the single vertex or the path. A connected
partition induces connected partitions of $T$ and all copies. Its number
of blocks equals the number on $T$ plus the number on each copy,
subtracting one for every bridge whose endpoints share a block. This
follows by splitting any block that straddles a bridge. Conversely these
local partitions and any choice of mergers along bridges give connected
blocks.

For a copy write
$$
 A=(x_0-x_3)(x_2-x_5)(x_4-x_6),\qquad
 B=(x_1-x_4)(x_2-x_3)(x_5-x_6),\qquad F=A-B.
$$
Multiply the cubic $F$ from each copy by a product of differences along
a maximum matching of adjacent base vertices. Disjoint variables keep the
product multi-affine. The product takes values in $\{0,1,-1\}$ on Boolean
corners by RG2, and some corner makes it nonzero. Its positive and negative
indicators there are two Boolean readouts whose mean difference is this
polynomial. To detect it needs at least three local blocks on every copy
and $1+\lfloor |T|/2\rfloor$ on the base. The block count gives the claimed
lower bounds.

For the upper bound fix any admissible base setting with at most
$1+\lfloor |T|/2\rfloor$ blocks. Let $c$ be the bias at a particular
attachment point, and center the seven copy variables at $c$ by writing
$x_i=p_i-c$. The following local measurements each cost at most two
additional blocks.

1. Use at most two connected blocks on the copy, detached from the base.
2. Use three connected blocks and merge the root block with the base,
   fixing its centered value to zero.

A polynomial vanishing at all measurements of the first type must be
a linear combination of $F$ and $F^*=x_1 A-x_0 B$ in the centered variables.
Indeed the restrictions extend to real block values by polynomial identity,
so each homogeneous component vanishes separately. RG2 gives nullities
$0,0,1$ in degrees $1,2,3$ and constants are detected. The involution
$H\mapsto(\prod x_i)H(1/x)$ exchanges complementary degrees, preserves
vanishing on these partitions by continuity and sends $F$ to $-F^*$.

For the second type, use blocks $\{0,6\},\{1,3,4,5\},\{2\}$. Assign
centered values $(0,1,2)$ on these blocks for root $0$ and $(1,2,0)$
for root $2$. Both $F$ and $F^*$ are nonzero in either case. Scaling
these values separates the two degrees. Again it is valid to test real
parameters since the restriction vanishes identically in its two free
values. This proves local injectivity for every fixed attachment bias.

A polynomial invisible at the proposed budget is therefore zero in all
copy variables for each fixed base setting. Apply local injectivity to one
copy at a time, keeping the remaining measurements fixed. Finally each
coefficient in the copy variables vanishes identically by the base tree
threshold in [RG1](regions.md#rg1--exact-thresholds-on-trees-and-cycles).
This proves both equalities for $R$ on $A_t$ and $B_t$.

For $C_t$, multiply the local cubics by the difference of the two hub
biases. Every connected block still intersects a copy in a connected
set or the empty set, because all routes out pass through its root.
At least two blocks per copy miss its root and stay inside the copy.
The hubs need distinct blocks, giving $2t+2$ in all. Conversely, keep
the second hub in a singleton and use the first hub exactly as in $A_t$,
varying the second hub's bias freely. This gives the matching upper bound.

Run `.venv/bin/python -B sources/missing-fields/second/check_growth.py` from the workspace root.

## RG4 · Can the ratio exceed two?

**Update.** [Two regions for every matching](ratio.md) gives an
unbounded ratio. The [layered version](layers.md) also bounds the degree
of every vertex by four.

The two-hub construction gives $R(C_t)/S(C_t)=2-2/(t+2)$.
Is $R(G)\le 2S(G)$ for every connected graph? A first target for a
counterexample is a rooted graph with $S=2$ but $R\ge4$ and the same
local exposure property as $W$ at root zero. Attaching $t$ copies to two
hubs would then give $S\le t+2$ by the path coloring argument and
$R\ge 3t+2$ by multiplying invisible readouts. The latter lower bound
works for real readouts without needing the Boolean corner property.
To force $R\ge4$, first test the rank of restrictions to three blocks.

[Survey](README.md) · [Register](../../../research/README.md)
