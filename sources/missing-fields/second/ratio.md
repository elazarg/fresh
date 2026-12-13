# Two connected blocks separate every matching, yet recovery needs linearly many

For every $t\ge1$ there is a planar, bipartite, 2-connected graph $G_t$ with
$5t+2$ vertices and diameter at most six such that
$$
                       S(G_t)=2,\qquad R(G_t)=t+2.
$$
Here $S$ is the number of connected blocks needed to separate any prescribed
matching of vertex pairs. The pairs may be nonedges. The number $R$ suffices
to determine every multi-affine polynomial by setting a common bias on each
connected block. The formula for $R$ remains exact for differences of Boolean
devices. This answers [RG4](graph_growth.md#rg4--can-the-ratio-exceed-two).
At $t=3$, two blocks separate every matching on 17 vertices, but even four
blocks fail to identify a Boolean device.

## Graph

Take two vertices $h,k$ called hubs. For each $i=1,\ldots,t$ make a disjoint
copy of $K_{2,3}$ with sides $\{x_i,z_i\}$ and $\{a_i,b_i,y_i\}$.
Both hubs are adjacent to both terminals $a_i,b_i$ of each copy. There are
no further edges. In the proof vertex names also denote biases, and the
copy index is suppressed locally.

To draw the graph, arrange the $2t$ two-edge paths from $h$ to $k$ in
parallel with intermediate vertices in order $a_1,b_1,\ldots,a_t,b_t$.
In the face between the two paths of each pair draw the paths $a,x,b$
and $a,z,b$. Between these two paths draw $x,y,z$. This proves planarity.
The hubs belong to the same bipartition side as all $x,z$. Start with
the cycle $h,a_1,k,b_1,h$. Each remaining path just described adds new
interior vertices between two distinct existing vertices, preserving
2-connectivity. All vertices are within three steps of $h$.

## A universal way to separate pairs

Alongside the requested matching impose the auxiliary matching
$$
                  hk,\quad x_i z_i,\quad a_i b_i\qquad(1\le i\le t).
$$
A union of two matchings is bipartite. Every cycle alternates between
the matchings, and a repeated edge may be kept just once. Take any proper
two-coloring of this union on the full vertex set, coloring isolated
vertices arbitrarily.

Each color contains a hub. Each terminal is adjacent to the hub of its
color. Each of $x,z$ is adjacent to a terminal of its color, and $y$ is
adjacent to one of $x,z$ of its color. Thus both color classes are
connected in $G_t$, and every requested pair is separated. One block
cannot separate a single pair.

## A quadratic invisible without a private block

Call a connected block **private** to a copy if it lies entirely inside
that copy. If no block is private to a given copy, the path from each
vertex of the copy to the outside within its block goes through a terminal.
Consequently $x,z$ each have one of the two biases $a,b$, and $y$ has
the bias of $x$ or $z$.

Consider the multi-affine quadratic
$$
               Q=(x-a)(y-b)+(x-y)(b-z).
$$
It vanishes in every such setting. When $y=x$ it reduces to $(x-a)(x-b)$.
When $y=z$ it reduces to $(z-a)(z-b)$. This remains true even if distinct
blocks are assigned equal biases.

On Boolean corners each summand lies in $\{-1,0,1\}$. For both to be
nonzero one must have $a=y=z$ and $b=x$, in which case the two terms
cancel. The corner $x=y=1$, $a=b=z=0$ gives $Q=1$.

The product
$$
                          (h-k)\prod_{i=1}^t Q_i
$$
uses disjoint variables, so it too is multi-affine, nonzero, and takes
only $0,\pm1$ on Boolean corners. Its positive and negative corner
indicators define two Boolean devices. The difference of their mean
outputs is this product by multi-affine interpolation. A nonzero value
requires a private block in every copy and distinct blocks containing
the hubs. Thus $R(G_t)\ge t+2$.

## One private block per copy suffices

Fix two distinct hub biases. An affine change of all bias coordinates
puts them at 0 and 1 and preserves multi-affinity. We only need parameter
values in the interval between them. We will measure the five variables
of each copy with at most one private block, attaching any other vertices
to a hub by paths of their own bias inside the copy and a terminal edge.

Consider the 32 local Boolean corners in the normalized coordinates.

* If $x\ne z$, any one of $x,z$ which lacks a terminal of its color
  can form a private block, including $y$ if appropriate. Since at least
  one color occurs among the terminals, this uses at most one such block.
* If $x=z$ and a terminal has their color, both connect to it. Only $y$
  might need a private block.
* If $x=z$ and neither terminal has their color, $x,y,z$ form a single
  private block when $y=x$. Otherwise we have one of the two corners
  $(x,z,a,b,y)=(0,0,1,1,1)$ and $(1,1,0,0,0)$.

For the two missing values set all five biases equal to $u$ in a single
private block. The two coefficients in the Boolean interpolation formula
are $(1-u)^2u^3$ and $(1-u)^3u^2$. Their ratio $u/(1-u)$ varies, so taking
$u=1/3$ and $u=2/3$ recovers both values after subtracting the other
30 contributions. The local measurements determine every multi-affine
polynomial in the five variables.

Any combination of these local measurements is possible in at most $t+2$
blocks. Every nonprivate part is connected to its corresponding hub.
Successively applying local interpolation to each copy therefore determines
the whole polynomial for the fixed hub biases. Varying the two hub biases
over distinct values determines the polynomial everywhere, by continuity.
This proves $R(G_t)=t+2$.

## Why five vertices?

Five is minimal for the following particular construction. Use a piece
with designated terminals, and require that every local matching is
separable by a connected partition of the piece in which each block
contains a terminal. Require also a nonzero multi-affine polynomial in
the piece variables vanishing on every such terminal-containing partition.

To see the obstruction with at most four vertices, a piece with only
terminals permits arbitrary biases. A single terminal cannot separate a
pair. With only one nonterminal it must have at least two terminal
neighbors, or pairing it with its sole neighbor would fail. For generic
distinct terminal biases, the nonterminal can then be set to either
neighbor's bias, determining any affine dependence on that variable.

The only case left has two terminals $a,b$ and two other vertices $x,z$.
To separate the matching $ax,bz$ requires the two connected blocks
$\{a,z\},\{b,x\}$. The matching $az,bx$ similarly forces the other two
adjacencies. Now $x,z$ can independently take either terminal's bias,
again giving full interpolation. Thus a smaller piece cannot work by
this mechanism. This argument does not bound the density of other types
of examples.

## Reproduction

The proof is by hand. The supplementary [exact check](check_ratio.py)
tests the local corners, the auxiliary coloring on every maximum matching
for one and two copies, and the graph properties at four sizes.

Run `.venv/bin/python -B sources/missing-fields/second/check_ratio.py` from the workspace root.
