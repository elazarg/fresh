# How many connected regions must an experiment control?

A device reads one independent bit at each vertex of a connected simple graph
$G$. Each run of the experiment sets one coin bias per connected block of a
partition of the vertices. The partition can change between runs. We know
the exact mean output for every allowed setting.

Let $R(G)$ be the least number of blocks sufficient to distinguish every pair
of real readouts. Equivalently, when does the union of these parameter spaces
determine every multi-affine polynomial $F(p)$? Indeed the expected readout
is multi-affine and its values at Boolean corners recover the device. All
lower bounds below also use genuine Boolean devices.

## A plausible combinatorial answer

Choose disjoint pairs of vertices, including possible nonedges. How many
connected blocks are needed to separate the endpoints of every chosen pair?
Let $S(G)$ be the maximum of this minimum over all pairings.
Then $R(G)\ge S(G)$, witnessed by

$$
F(p)=\prod_{(u,v)}(p_u-p_v).
$$

On Boolean corners this is $0$ or $\pm1$, so the two devices can flag the
positive and negative cases. These products are also two-row
[Specht polynomials](https://ems.press/content/serial-article-files/46866#page=41).
The tempting conjecture is that whenever a device difference is invisible,
some single such product is invisible too.

## RG1 · Exact thresholds on trees and cycles

On an $n$-vertex tree both numbers are $\lfloor n/2\rfloor+1$.
On an $n$-cycle both are $\max(2,\lfloor n/2\rfloor)$.

**Upper bounds.** If $F$ vanishes on allowed partitions, so does each
homogeneous component by common scaling. Vanishing extends to all real
block parameters by polynomial identity. For a nonzero component $H$ of
degree $d>n/2$, use $(\prod_v p_v)H(1/p)$ instead. It is nonzero,
multi-affine, has degree $n-d$, and vanishes on the same partitions by
continuity. Thus it suffices to detect degrees $d\le\lfloor n/2\rfloor$.

Take a spanning tree. Change coordinates to one root bias and the increments
along the edges. A nonzero monomial involves at most $d$ increments.
Setting all other increments to zero retains that monomial and needs at
most $d+1$ blocks. This proves the general upper bound.

For a cycle, take a spanning path. Degrees zero and one are handled with
two blocks. Suppose $d\ge2$ and $H$ is invisible with $d$ blocks.
Every monomial must involve $d$ distinct increments by the preceding
argument. Fix the $d$ increments in one monomial, set the rest to zero
and choose those $d$ nonzero with sum zero. The closing edge then has
zero increment, so only $d$ cyclic blocks are needed. The monomial is
the sole survivor, a contradiction.

**Lower bounds.** On a rooted tree pair vertices by edge-disjoint paths.
Process the children first. Each sends up at most one unused vertex along
a free path. Pair those vertices and the current vertex arbitrarily, passing
a leftover up if necessary. At the root at most one remains. Each of the
$\lfloor n/2\rfloor$ paths requires a different cut edge. On a cycle
use a maximum matching of actual edges. Each of those edges must be a
block boundary, and separating even one pair requires at least two blocks.

## RG2 · The first failure of pair separation

Start with the cycle $0,1,2,3,5,4,6,0$ and add chords $03,14$.
Here $S=2$ but $R=3$. Take the difference of two products

$$
F=(p_0-p_3)(p_2-p_5)(p_4-p_6)
  -(p_1-p_4)(p_2-p_3)(p_5-p_6).
$$

Among connected bipartitions, the only one separating all three pairs
in **either** product is $\{0,1,2,6\}\mid\{3,4,5\}$. There the products
have the same sign and magnitude. At Boolean corners they cannot have
opposite nonzero signs. Indeed separating both forces $p_0=p_2=p_6$ and
$p_3=p_4=p_5$ and $p_1=p_0$ by the six pair constraints.
Thus $F$ is the expectation difference of two Boolean devices. On the
corner with ones exactly at $0,2,4$ it equals one. The spanning cycle
gives the upper bound three.

For reproducibility, the [finite check](check.py) enumerates the 63
candidate bipartitions and all 105 matchings of three pairs. Every matching
is separated somewhere. Any smaller matching extends to such a matching.
The same check establishes minimality in number of vertices. For each
connected graph through six vertices, up to isomorphism, it computes $S$
and verifies full column rank in each required degree at $S$ blocks.
The columns are $d$-subsets. For each partition group the columns by
their vectors of block counts. Each group contributes one indicator row,
precisely one coefficient of the restricted polynomial. This tests
injectivity over the rationals and hence over the reals.

## RG3 · Can the gap grow?

**Update.** The [planar constructions](graph_growth.md) prove a linear
gap. Attaching each copy at a single root preserves disjoint variable
sets for the product below.

Is $R(G)-S(G)$ bounded on connected graphs? A concrete attack is to glue
copies of the seven-vertex graph at a vertex. Restricting a connected
partition to a piece still gives connected blocks. Products of invisible
polynomials would require extra blocks in every piece, but the shared
vertex may create a square and demands pairing vertices across pieces
may also drive up $S$. A construction must control both effects.

[Survey](README.md)
