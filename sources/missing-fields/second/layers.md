# Four neighbors suffice and three do not

Use the [connected experiment model](regions.md). Let $S$ be the worst
number of connected regions needed to separate the endpoints of a
matching, and $R$ the number needed to identify every readout.

**RG5.** Make $L\ge2$ layers of two vertices each. Join consecutive
layers by all four possible edges. There are no other edges. On this
planar graph of maximum degree at most four,

$$
S=2,\qquad R=
\begin{cases}
2q+1 & L=4q,\\
2q+2 & L=4q+1,\ 4q+2,\ 4q+3 .
\end{cases}
$$

The answer for $R$ is the same for real and Boolean devices.
The graph is planar by drawing a four-cycle for the first two layers
and inserting each next pair as two length-two paths inside a face
incident to the previous pair. It is bipartite by layer parity.

As in the [two-hub example](ratio.md), add an auxiliary matching
pairing the two vertices in every layer. A proper two-coloring of the
union with the requested matching exists because all cycles alternate.
Each color class now forms a path through all layers.

## Lower bound by determinants

Write $x_i,y_i$ for the two biases in layer $i$ and use the row

$$
             v_i=(1,x_i+y_i,x_i y_i).
$$

If a block reaches both sides of three consecutive layers, it meets
every one of them by connectivity. Its bias $b$ then gives
$x_i y_i=b(x_i+y_i)-b^2$ on all three rows, making their determinant
zero. On Boolean inputs the only possible rows are $(1,0,0),(1,1,0)$
and $(1,2,1)$, whose determinant is one.

Use layers $1,5,9,\ldots$ as distinguished layers, stopping at $L$.
Take the product of the following factors.

* On each distinguished layer use $x_i-y_i$.
* On each complete triple of intervening layers use the determinant
  of its three rows. Include a final complete triple after the last
  distinguished layer if there is one.

The variables are disjoint across factors. The product is multi-affine
and has Boolean corner values $0,\pm1$, including a nonzero value
because all factors can be made nonzero independently. Its positive
and negative corner indicators give two Boolean devices whose mean
difference is the product.

Nonzero output needs two different blocks on every distinguished layer.
No block can occur on two such layers by the determinant between them.
For $L=4q$ the last layer also needs a block that has never met a
distinguished layer, since otherwise such a block would meet all three
layers of the final determinant. This proves the lower bounds.

## Upper bound by interpolation from fixed layers

For $4q+1\le L\le4q+3$ choose $q+1$ fixed layers spaced four apart,
with at most one layer left over on either end. Start at layer 1 if
$L=4q+1$ or $4q+2$, and at layer 2 otherwise. Put each fixed vertex
in its own block with a distinct bias strictly between zero and one.

On any gap of three layers, the first can independently use either of
the two biases on its left, and the third either of the two on its
right. For each such choice the middle layer sees at least two distinct
biases on its neighbors, since the two fixed layers have disjoint sets
of biases. Its two vertices can independently use either value.
All assignments connect back to the appropriate fixed vertices.
Interpolate first in the middle two variables, then in the four variables
of the first and third layers. One leftover end layer is immediate by
the same two-point interpolation.

For $L=4q$ instead fix layers $2,6,\ldots,4q-2$, leaving a two-layer
tail on the right. Allow one more block. On the penultimate layer let
the first vertex use either adjacent fixed bias, and let the second
start the extra block with a freely chosen bias different from both.
The final two vertices can use either penultimate value independently.
Interpolate them first, then the penultimate layer. Two distinct free
choices suffice.

All gap and end experiments can be combined independently. Repeated
interpolation therefore determines the polynomial for every choice of
distinct fixed biases. Varying those biases in an open set determines
the whole polynomial. This proves the exact formula.

## RG6 · What changes with three neighbors?

For every connected simple graph on $n\ge5$ vertices of maximum degree
at most three we have

$$
S=\Omega(n/(\log n)^2).
$$

If the graph is planar, $S=\Omega(n)$. Thus four is the least maximum
degree permitting bounded $S$ and unbounded $R$, even without planarity.
On planar graphs of maximum degree three the ratio $R/S$ is bounded
since $R\le n$. The [linear additive gap](graph_growth.md) at degree
three remains compatible with this.

### Finding many disjoint boundaries that are matchings

Choose an integer $m\ge9$. A starting set is either a cycle of length
at most $m$, or the vertices of a path of one through eight edges
between distinct vertices of original degree at most two. It has size
at most $m$. Each vertex in it has at most one neighbor outside.

Repeatedly add any outside vertex with at least two neighbors already
inside. Each addition reduces the number of boundary edges by at least
one and leaves the newly added vertex with at most one outside neighbor.
At termination the whole boundary is a matching. The resulting set has
size at most $2m$, since initially there were at most $m$ boundary edges.

Every added vertex is at distance at most $\lfloor\log_2 m\rfloor$
from the starting set. To see this, direct two edges into each added
vertex from earlier neighbors. Each vertex supplies at most one such
edge because it had at most one outside neighbor upon entry. Tracing
backwards therefore gives a binary tree with no repeated vertices.
A vertex at distance $j$ needs at least $2^j$ distinct starting leaves.

Greedily repeat this procedure, seeking the next starting set outside
the closed neighborhoods of radius $\lfloor\log_2 m\rfloor+2$ of all
previously completed sets. Perform the additions in the original graph.
The completed sets remain at pairwise distance at least three, so
the union of their edge boundaries is a matching. In a partition
separating those pairs, a block intersecting a completed set cannot
leave it along any edge. Thus $S$ is at least the number of sets.

### Counting the sets

Let $b$ vertices belong to the union of excluded neighborhoods at
termination. Each completed set excludes at most $24m^2$ vertices,
since a radius-$j$ ball in maximum degree three contains at most
$1+3(2^j-1)$ vertices. It remains to show $b\ge n/95$.

In the remaining induced graph $H$, any two vertices of original
degree at most two have distance greater than eight, possibly infinite.
Their radius-four balls in $H$ are disjoint. Each ball contains at
least five vertices unless its entire component has size less than
five. Such a component requires an edge to the excluded vertices
by connectedness and $n\ge5$. Thus at most $n/5+3b$ vertices in $H$
have original degree below three. Summing original degrees, allowing
a loss of two for each such vertex and at most $3b$ edges to the
excluded vertices, gives

$$
  2|E(H)|\ge 3(n-b)-2(n/5+3b)-3b=13n/5-12b.
$$

If $|E(H)|\le5(n-b)/4$, rearranging yields $b\ge n/95$ as needed.
For planar graphs take $m=9$. No cycle of length below ten remains.
Euler's face count gives $|E|\le5|V|/4$ on each component. For example,
one can first remove leaves and isolated vertices, then every facial
walk in a remaining component has length at least ten.

For general graphs take $s=\lceil2\log_2 n\rceil+2$ and $m=2s$.
Here is a short version of the
[irregular Moore bound](https://web.math.princeton.edu/~nalon/PDFS/ahl1.pdf).
If $H$ had average degree above $5/2$, delete vertices of degree zero
or one until the remaining graph has minimum degree two and still has
average degree above $5/2$. More than half its vertices have degree
three. Start a walk at a uniformly chosen directed edge and take $s-1$
further steps, each chosen uniformly without immediate reversal.
The directed edge remains uniform at each step, since each possible
next edge has precisely as many predecessors as their common number
of choices. So the expected number $J$ of binary choices exceeds
$(s-1)/2$.

For a fixed starting edge each possible walk has probability $2^{-J}$
conditional on that edge. Thus the expected number of walks per starting
edge is $\mathbb E[2^J]\ge 2^{\mathbb E[J]}>n$. But the absence of
cycles of length at most $2s$ forces every walk to be simple and walks
from the same starting edge to have distinct destinations. This is a
contradiction. Consequently $S\ge n/(2280m^2)$ in both cases.

## RG7 · Do short cycles matter?

Is $R/S$ bounded on **all** connected graphs of maximum degree three?
The remaining possible growth is at most logarithmic squared. A family
giving an unbounded ratio must evade the short-cycle argument. A natural
first test is a sequence of cubic graphs of growing girth.

[Checks](check_layers.py) · [Register](../../../research/README.md)
