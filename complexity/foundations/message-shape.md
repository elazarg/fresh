# What should a short message say?

[Foundations](README.md) · [Experiment and full feedback](feedback-search.md) · [Checks](check_message_shape.py)

The reader sees a linear measurement. The controller gets one
bit from the reader. What should that bit do? On six buttons
an optimal bit is **majority of three parities**. It leaves
exactly as many candidates as any nonconstant parity. But now
we can walk through all 32 candidates, moving one step each
time. Every parity forces at least three extra steps.

We give two consequences. The worst additive cost of insisting
on one linear bit grows as $\Theta(2^{4n/7})$. And the complete
invariant for [full feedback with every partner](feedback-search.md#fc41--what-survives-composition)
can miss a **constant factor** of the cost when two bits are withheld.

## Experiment and travel

Use [FC40](feedback-search.md#fc40--the-cost-to-visit-any-number-of-candidates).
A hidden starting point $x$ in the binary $n$-cube moves by $e_i$
on press $i$. Just before moving from position $y$, read
$(My)_i$ for a known binary matrix $M$. The second device flips that reading on every edge
incident to the all-ones point $v$. Decide which device we have
with certainty, for every start, in one uninterrupted run.
Here $M$ is arbitrary. The extra identities of FC39 are **not**
assumed.

Write $H$ for a matrix of $r$ independent rows spanning the row
space of $M$. Conversely any such $H$ can be padded with zero
rows to make $M$. The displacement to the defect is $z=x+v$.
All readings on the first device are determined by the syndrome
$Hz$ and the walk already taken. A budget of $b$ bits allows at
most $2^b$ completed walks there. They induce a partition of
the syndromes into cells $S$. In the linear version the walk
must be determined by $b$ parities of $Hz$. Offsets, arbitrary
processing of the message and choice of walk are free.

For a cell $S$, let $L(S)$ be the shortest walk visiting

$$
                     V(S)=\{z:Hz\in S\},
$$

starting anywhere, with each step flipping one coordinate.
Minimize the worst $L(S)$ over partitions, giving $W_b$, or
$W_b^{\rm lin}$ for linear messages. In either model the
corresponding worst-case press optimum $T$ satisfies

$$
                          W\le T\le W+11n+1 .
$$

Indeed, couple the starts on the two devices. Without visiting
$z$ on the first device we cannot see a difference. Conversely,
[calibration](feedback-search.md#the-experiment-and-the-budget)
recovers the syndrome on both devices in $10n$ presses and
returns to the origin of the walk. Send the cell, spend at
most $n$ moves getting to its chosen start, then follow the
walk. An extra step suffices for a singleton. Check each
reading against the calibrated prediction. The message itself
gives no evidence about which device is present.

## FC49 · The cost of insisting on one parity

**Theorem.** Among all binary $n$-button baselines the largest
$T_1^{\rm lin}-T_1$ is $\Theta(2^{4n/7})$. The same holds for
travel alone.

**Linear benchmark.** Write $N=2^{n-1}$. A nonconstant linear
message is a parity of $w$ buttons in displacement coordinates,
where $w$ is the weight of a nonzero row combination of $H$.
Each cell is a hyperplane with $n-w$ independent unit directions.
Weight-two directions complete a basis. Thus its exact travel
by FC40 is

$$
                        N-1+2^{w-1}-1 .
$$

Arbitrary messages cost at least $N-1$ by volume. For $r\ge3$,
the mean weight over nonzero combinations is at most
$n2^{r-1}/(2^r-1)\le4n/7$. This proves the upper bound.
At ranks zero and one there is no advantage in a nonlinear
partition. At rank two a balanced partition is affine and an
unbalanced one needs at least $3N/2-1$ moves. The parity of
weight at most $2n/3$ already does as well or better for $n\ge3$.

**The six buttons.** Label three-bit columns by integers, with
addition given by bitwise XOR. Use the columns

$$
                            1,2,4,3,5,6 .
$$

The four syndromes $S=\{0,1,2,4\}$ and their translate $S+7$
are the two majority classes. Every pair of distinct members
of $S$ differs by one of the six columns. In the cube, the
following list wraps around to form a cycle in $V(S)$.
Bit zero is the first button.

```text
 0  1  9 11 10  2 34 50 51 55 23 21 17 49 57 41
45 44 36 38 39 47 15 31 30 26 58 56 60 28 20  4
```

All 32 numbers are distinct, have the required syndromes,
and consecutive entries differ in one bit. Translation by
any word of syndrome 7 handles the other class. A nonzero
parity has weight at least three, giving the claimed gap.

**Duplicating buttons.** Duplicate any one column. Project to
the old cube by combining the corresponding two bits by XOR.
The old cycle has two copies, one at each fixed value of the
new bit. Choose an edge of the duplicated direction. Delete it
from both copies. Flipping the new bit joins opposite endpoints
across the two copies, making one cycle. All directions remain
available for repetition. Each original direction occurs at
least twice on a closed cycle using it and only two of its
doubled occurrences were removed. The displayed cycle uses
every direction.

**Sharp exponent.** Use $t$ copies of **all seven** nonzero
columns. Every nonzero parity has weight $4t$. For the same
majority message, fix the $t$ bits on column 7. Each of the
$2^t$ resulting pieces is one of the two six-direction cycles
just constructed, since fixing those bits merely translates
the syndrome by 0 or 7. Join their traversals in any order
at cost at most $n$ per join. This gives

$$
           W_1\le N-1+(n-1)(2^t-1),\qquad
           W_1^{\rm lin}=N-1+2^{4t-1}-1 .
$$

For general $n=7t+j$, $0\le j<7$, add $j$ zero columns.
Take both copies of each cycle at each doubling, traversing
one in reverse and joining corresponding ends by the new
direction. Parity weights stay the same. The gap survives the
linear calibration allowance. For one bit this exponential
saving is a vanishing fraction of the total search.

## FC64 · When a complete cost profile stops predicting cost

Fix $k\ge3$, $n=3k$, $r=2k$, $b=r-2$ and $N=4\cdot2^k$.
Each message now leaves four syndromes on average. Construct
two matrices in independent blocks of syndrome coordinates.
A triangle consists of the three nonzero columns of a two-bit
block. A single column on a private bit is called a singleton.

* **A** has the six buttons above, three singletons and $k-3$
  triangles.
* **B** has $k$ triangles.

The kernels both have $k$ independent directions of weight
three and no shorter nonzero words. In the six-button block
take the triples of columns $(1,2,3),(1,4,5),(2,4,6)$.
Thus [FC40–41](feedback-search.md) give the **same travel at
every prefix, with every direct-sum partner**, under full
feedback. With partial feedback the exact values are

| Baseline | Arbitrary message | Linear message |
|---|---:|---:|
| A | $17N/16-3$ | $37N/32-3$ |
| B | $5N/4-3$ | $5N/4-3$ |

In particular, the ratio of the two unrestricted **press**
costs at this budget tends to $20/17$, even after accounting
for calibration. In A alone the linear penalty tends to a
factor $37/34$.

### Upper bounds

For A reveal all but the six-button syndrome, and send its
majority. This uses $r-2$ bits. For each cell there are $N/32$
copies of the cycle, indexed by the free triangle choices.
Take these choices in Gray order. Between copies spend three
moves, leaving the six buttons where the preceding traversal
ended and starting the next cycle there. This costs
$N-1+2(N/32-1)$.

For linear messages leave free the plane on columns $1,2,3$
of A, or a whole triangle of B. In A the space of compatible
moves has three independent unit directions, then two further
directions of weight two since the other three columns of the
six-button block agree modulo that plane. The remaining $k-3$
directions cost three. In B there are three unit directions
and $k-1$ of weight three. Apply the FC40 formula.

### Lower bounds

A cell of five or more syndromes already costs at least
$5N/4-1$. We may assume all cells have four. Draw a graph on
the four syndromes of a cell. Join two when they differ by
a column. All columns are distinct and nonzero, so every
edge has exactly one button. This graph describes the steps
that stay inside the cell.

Record the $N$ candidates in order of first visit. Each
successive distance costs at least one. If the list splits
into $h$ runs of unit distances it costs at least $N-1+h-1$.
A step of distance at least three contributes a further
unit. Revisits and detours cannot invalidate this bound.

**Affine cells.** A plane contains at most three column
directions. With two or fewer, the unit components have
size at most four, already forcing $N-1+N/4-1$. With three,
these columns sum to zero. They lie in one triangle or
inside the six-button block by independence of the blocks.
The triangle case has exactly the cost computed for B.
Every triple summing to zero in the six-button block has
the same computation as the plane of $1,2,3$. This finishes
the linear lower bounds and handles affine cells of either
partition.

**Other cells.** The six pairwise differences are all distinct,
since repetition would make the four syndromes an affine
plane. A connected component on $s$ syndromes and $e$ edges
lifts to unit components of size at most

$$
                           s\,2^{e-s+1}.
$$

Indeed fix a starting vertex above one syndrome. For any
ending syndrome the parities of the traversed edges must
have the prescribed odd endpoints. The $e-s+1$ parities
off a spanning tree determine the tree parities by leaf
removal. Edge parities determine the final cube vertex.

For A this gives size at most 16 unless the graph is complete.
Thus $N-1+N/16-1$ suffices as a lower bound in all incomplete
cases. For a complete graph each triangle comes from one block
and triangles sharing an edge must use the same block. Only
the six-button block supplies six columns. All other syndrome
coordinates are fixed throughout the cell. There are $N/32$
choices of the other button bits, and changing choice takes
at least three steps. This gives the first entry of the table.

**B requires a path argument.** Each triangle of syndromes
must use up one entire block. Two triangles sharing an edge
are impossible with six distinct differences. A forest lifts
to components of size at most four. A four-cycle is impossible
as four distinct columns in B cannot sum to zero. A triangle
and an isolated vertex have at least $N/4$ singleton runs
from that vertex alone.

That leaves a triangle with a pendant edge. A triangle
traversal flips three distinct bits, so it lifts to six-cycles
with two opposite vertices each carrying a leaf. Every such
eight-vertex component needs at least two runs. A spanning
path would have to start and end at its leaves, requiring
a path through the six-cycle between opposite vertices.
Deleting one edge of the cycle can only give adjacent ends.
So $h\ge N/4$ again. This proves the table.

## How large a fraction can the message save?

**[FC68 and FC70](linear-penalty.md) answer the ratio question
below.** With two bits withheld, the sharp limiting travel
ratio is $7/6$. They also give the exact maximum additive
penalty at every shortfall for fixed kernel dimension.

For $b=r-2$ the table gives a limiting linear-to-arbitrary
ratio $37/34$. What is the sharp supremum as the number of
buttons grows? A cell can have few components and still lack
a spanning path, as B illustrates. It would be useful to know
when that distinction changes the best **partition**.
