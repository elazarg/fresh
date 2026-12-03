# Sharp transients with uniformly weighted ultrametrics

Let $N$ be the number of equally weighted points. Take the preperiod
to be the first tick from which the orbit is periodic. For an arbitrary
initial finite ultrametric, the sharp worst preperiod is

| $N$ | Worst preperiod |
|---|---:|
| 1 | 0 |
| 2 or 3 | 1 |
| 4, 5 or 6 | 2 |
| $N\ge7$ | $2\lfloor\log_2(N-3)\rfloor$ |

The result holds for labeled metrics and for the orbit viewed up to
isometry. The starting distances may have arbitrary positive scale.

Use the quotient recursion in [equal-mass-cascade.md](equal-mass-cascade.md).
At each node of the original ultrametric tree, keep its child blocks and
count each block by its integer number of observers. One simultaneous
merge round takes two ticks. At the first tick distinct active blocks
have distance proportional to the sum of their sizes. At the second
tick all blocks with a common size merge, and their internal newly
formed cross distances freeze. Distinct surviving sizes then alternate
between the first-tick sums and the total mass of the node. For two
surviving blocks the two values coincide. The global preperiod is at
most the maximum of the bounds for these individual original nodes,
since original modules remain insulated.

## Why a late merge still has to double

A block formed in round r≥2 must use at least one block formed in
round r−1. Two still-active blocks of equal size that were both
present before round r−1 would already have merged then. Follow one
such parent backwards at each round. Sizes along this lineage are
multiplied at each step by the number of equal blocks being merged.
Thus the final size is an initial positive integer times r integers
at least two. It is at least 2^r, and if larger it is at least
3·2^(r−1). This argument allows a large old spectator to be recruited.
It forces the *ancestral* newly formed mass to double even in that case.

For r≥2, a mixed round r that actually merges some blocks needs at
least 2^r+3 observers in the node. If the lineage is larger than
2^r, the size excess is at least 2^(r−1), and mixed sizes require
at least one observer outside the merged block. Otherwise the
lineage exactly doubles. It begins by merging exactly two singleton
blocks in round 1 and must merge exactly two size-2 blocks in
round 2. If there are at most two observers outside the final
lineage block, they start as either singleton blocks or a size-2
block. Any outside singleton would join the first merge. An
outside size-2 block would have to join the second, in addition to
the newly formed size-2 block and its other size-2 partner. A second
size-2 block cannot have been produced at round 1, since all the
singletons merge together. Both possibilities contradict the exact
doubling lineage. In round 1 alone, a mixed merge requires at least
four observers, achieved by sizes (1,1,2).

If the last merge round r is all-equal, a node may finish earlier.
With two equal active blocks the pair sum already equals the whole
node mass. For r≥2 this node is stationary on those cross distances
from tick 2r−2. For r=1 arbitrary initial scale can require one
tick. With at least three equal blocks the first sum tick 2r−1
makes their cross distances stationary. These blocks each have
size at least 2^(r−1) by the lineage argument. At r=2 a total of
six points would require three size-2 blocks after round 1. There
can be at most two: one newly formed by merging two singletons and
one left over from the original size-2 class. Thus this exceptional
odd case takes at least seven points. For r≥3,
3·2^(r−1)≥2^r+3, so all later odd cases cannot increase the
worst preperiod past the table.

More explicitly, when N≥7 set R=floor(log₂(N−3)). A mixed round
r≥R+1 is impossible by the mixed threshold. An all-equal round with
at least three blocks at r≥R+1 is also impossible by the odd-case
bounds. An all-equal last round with two blocks at r=R+1 has no
effect after tick 2R, and r≥R+2 would require at least 2^(R+2)
observers. A node with no merges is already on a two-cycle after
at most one tick, since its original scale may differ from the
even-tick mass. The same argument at small N gives the stated
first three rows. This accounts for the one-tick initial scaling
and the final period-two phases.

## Realizing the thresholds

For r≥2 start a ball with child sizes
$1,1,2,4,\ldots,2^{r-1}$ and one extra size-3 child.
Use uniform weight on all points, a common cross distance at the
top, and stationary equilateral child interiors. The binary
chain doubles once per round, while the size-3 child never joins.
At tick 2r−1 the two size-2^(r−1) children have not yet merged
for purposes of counting witnesses across to the size-3 child.
At tick 2r their cross distance to that child strictly increases,
and no distance decreases. Thereafter the ball is stationary.
The sum of pair distances certifies the change even if point
labels are forgotten. The node uses exactly 2^r+3 points.

At four points use child sizes (1,1,2), with the same final
strict increase in cross distances. To realize either threshold
inside any larger N, make the example one child of an outer
ball, with the leftover points its other child. Use a stationary
equilateral metric on the leftovers and choose the large outer
cross distance to be one. The outer pair-sum quotient is then
stationary and the example retains its local transient, with
every metric value measured in the new observer units. Finally
a rescaled equilateral metric at N=2 or 3 becomes stationary
at the first tick and can differ from that stationary metric
in its initial diameter.

Run `python3 -B time/counting-distances/uniform_transients_check.py`.
It applies the actual distance update to complete matrices for every
top-level size partition through 12 points and checks the threshold
examples through five merge rounds, including an outer-ball padding.
