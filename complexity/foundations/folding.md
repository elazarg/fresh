# Can carrying a signal also certify that it survived?

[Foundations](README.md) · [The reset experiment](hidden-resets.md) · [Checks](check_folding.py)

Suppose a machine sometimes forgets everything. A useful run needs
$k$ different buttons to have acted since its last reset. The lamp
must both transmit a distinction and give evidence that the
transmission really happened. [FC33](hidden-resets.md#fc33--how-much-hidden-memory-does-the-test-need)
gave these jobs separate memories, taking order $k^2$ hidden states.

**Linear states suffice.** The reader can bring many possible
preparations to the same small region by deciding which of two
buttons to press first. The chance that a fresh reset lands in the
right region then becomes small. This use of feedback has a converse.
With one prescribed order per attempt, **quadratic states are necessary**,
even if the tester can quit an attempt based on the readings and
choose any new order on restarting.

## Experiment

Use [FC24–28](coalitions.md). Each of two machines starts from
a full-support equilibrium preserved by every intended button.
Each press independently performs its intended transition with
fixed probability $0<p<1$ and otherwise replaces the state by
an independent preparation. There is one nondisturbing binary
lamp. The reader sees no reset flag. On every set of fewer
than $k$ labels the two machines agree on all experiments,
including arbitrary repetitions and interleavings. This property
passes between the intended and noisy kernels by
[FC27](coalitions.md#fc27--how-much-of-a-long-test-survives-random-erasure).

Aim for total variation distance at least $1/2$ between the
transcript laws. We count machine states. The tester has free
storage and computation. Count presses and fresh preparations
against a hard budget $T$. The construction also pays for every
reading. The lower bound allows readings after every action for free.

## FC37 · Linear states with adaptive button order

For every fixed $p$, $O_p(k)$ states per machine suffice at
$T=O_p(p^{-k})$. The intended kernels are permutations that are
their own inverses, the equilibrium is uniform, and just one
button changes. The noisy kernels are symmetric and strictly
positive. Both orders are optimal by [FC24–27](coalitions.md).

### A binary tree followed by a chain

For large $k$ let $d=\lfloor\log_2 k\rfloor$ and
$L=k-1-2d\ge3$. Take a complete binary tree of height $d$.
Subdivide each edge once. Give each leaf a private source
linked to it by one edge. Append an $L$-edge chain from the root
to a sink. Take two copies indexed by a sign $s\in\{0,1\}$.
Each button swaps the ends of all edges with its label and
fixes all other vertices.

* A single button joins each source to its leaf.
* Level $j$ from the leaves upward, $0\le j<d$, has buttons
  $a_j,b_j$. Label the two edges from a left child to its
  parent in order $a_j,b_j$. Use $b_j,a_j$ on the right.
  Edges of any one label form a matching.
* Each chain edge has its own label. In the second machine
  only, the final edges cross between signs.

Make $D$ identical copies of this entire apparatus, only one
enabled. The others are permanently dark between resets.
Write $\alpha=1/D$, a small positive constant depending on
$p$. In the enabled copy the lamp reads

* $s$ at sources and sinks,
* the side bit $y$ at a child, zero for left and one for right,
* $1-y$ at the intermediate vertex between that child and its parent,
* $t\bmod 2$ at chain positions $0\le t<L$, starting at the root.

There are $O_p(k)$ states. If the final label is missing there
is no change. Otherwise omitting any earlier label separates
every source from the sink in the underlying graph. Exchange
signs on the root side of the twisted edge wherever still
connected to its penultimate vertex, leaving the sink fixed.
This repairs the twist and preserves every reading because no
source is exchanged. Uniform resets also commute with the
relabeling. Thus all smaller experiments agree.

### One attempt

Read the lamp initially and after every press. Use the source
button first. At each tree level read the current bit $y$
and apply the two labels in the order prescribed for side $y$.
Require a lamp flip on the **first** press of the pair.
Then traverse the chain in order. Require flips on the first
$L-1$ chain presses. Accept if all requirements pass and
the final lamp differs from the initial one.

Without resets the first two required chain flips force the
walk to have reached the root. The two transpositions have to
act consecutively through their common vertex. Reverse the
actual sequence of button labels from the root. At each level
the second press takes the parent back to the intermediate
vertex on the specified side, and the first takes it back to
that child. Finally the source button recovers its source.
Thus precisely the enabled sources pass on the twisted machine
and nothing passes on the ordinary one. Enabled sources have
mass at least $c\alpha$ for an absolute $c>0$.

When there is a reset, every piece uses fewer than $k$ labels,
so all such contributions agree, including the controller's
adaptive decisions. The acceptance gap is at least $c\alpha p^k$.

### Why resets rarely counterfeit the signal

Consider the full $k$-press attempt without early termination.
A reset cuts the $k+1$ reading instants just before its new
reading. For any fixed cuts the pieces start afresh and follow
intended permutations. Divide the probability by $p^k$, so
each cut has weight $a=(1-p)/p$.

Every four consecutive instants contain a required flip pair.
In a piece of at least four instants starting at position $i$
(counting from zero), the chance of passing is at most

$$
             C\alpha w_i,\qquad w_i=2^{-i/2}+1/k.
$$

Indeed one of the first three intervening presses requires a
flip. At a tree level $j$ at most $C'2^{d-j}$ vertices are
moved by either possible label in an enabled copy. On the chain
only constantly many are moved. Before that press there are at
most two adaptive steps. Take the union of preimages under the
bounded number of possible permutation words. The bound is
uniform over previous readings. In particular $\sum_i w_i=O(1)$.

Here is a summation that also includes arbitrarily many short
pieces. Give each piece an extra factor $A=\max(1,a)$ to cover
all cut weights. In any consecutive run of $q$ instants made
up of pieces of at most three instants, each disjoint four
instants require some enabled piece because of the prescribed
flip. At least $\lfloor q/4\rfloor/3$ distinct pieces must be
enabled, even if the flip straddles a cut. One may union bound
over their possible identities. Summing over compositions of
$q$ and over enabled subsets costs at most

$$
                     (4A)^q\alpha^{\lfloor q/4\rfloor/3}.
$$

Include $q=0$. The sum $B$ over $q$ is finite when $\alpha$
is sufficiently small. Fix the starting positions of all long
pieces. Before the first such position and after each long
piece we may sum a run of short pieces at cost at most $B$.
The chosen short lengths determine the lengths of the long
pieces. Summing over long starts now costs at most

$$
                 B\prod_{i=0}^k(1+B A C\alpha w_i)=O_p(1).
$$

This proves acceptance probability $O_p(p^k)$ on both sides.
Stop at the first violation. In any next four instants after
a fresh press, four resets to disabled copies force a violation,
with probability at least $((1-p)(1-\alpha))^4$. Thus expected
cost per attempt is bounded, including preparations and readings.
As in [FC30](hidden-resets.md#bounding-every-accidental-match),
count acceptances on $\lceil C_p p^{-k}\rceil$ independent
attempts. The means differ by at least $C_p c\alpha$ and
the variances are $O_p(C_p)$. Threshold halfway and truncate
at a sufficiently large constant multiple of the expected
total cost. Chebyshev and Markov give error at most $1/4$
per machine. Finitely many short lengths can use FC27 with
constants enlarged.

## FC77 · How much order choice can replace hidden states?

Let each menu have at most $n$ states. Fix all controller coins.
After any past history, until the next voluntary fresh preparation,
require that the possible future button words be prefixes of a
list of at most $M$ prescribed words. The list can depend on
the past, and stopping and restarting are free decisions in this
count. It suffices that the condition hold up to length
$k+\lfloor k/8\rfloor$. In particular one may choose an entirely
different fixed order at every voluntary restart. Count a fresh
preparation as an action, and allow a free initial preparation.

**Theorem.** For all such testers, writing $\Delta$ for transcript
total variation distance,

$$
 \Delta\le C_p\sqrt{(T+1)p^k M n/k^2}
                +C_p(T+1)p^{k+\lfloor k/8\rfloor}.
$$

Consequently at $T=O_p(p^{-k})$ and constant advantage,
$Mn=\Omega_p(k^2)$. There is no reversibility requirement.
FC33 attains the state order for $M=1$, and the tree above
uses at most $2^d\le k$ orders on any attempt.

### The difference must occupy many cuts

Fix a prescribed word of $l=k+r$ presses, $0\le r\le k/8$.
Read at every instant. Let $P,P'$ be the intended transcript
laws, $D=P-P'$. At a cut $1\le i\le l$, use readings $0$
through $i-1$ as rows, $i$ through $l$ as columns. For central
cuts $k/3\le i\le 2k/3$ both margins agree. Their product
$Q_i$ is the common law if just press $i$ is replaced by a
reset. This uses stationarity and the prescribed order.
Let $d_i$ be the rank of the signed matrix at this cut.

Two bounds hold for the set $I$ of central cuts,

$$
       \sum_{i\in I}d_i\le 2n(r+1),\qquad
       \sum_z D(z)^2/Q_i(z)\le4d_i.
$$

Zero over zero contributes zero. To see the first, stack the
prefix row vectors of unnormalized hidden-state probabilities
after the first $i-1$ presses. Pair these with suffix columns
starting with press $j$, followed by its first reading. Take
the difference of the two factorizations. The full block matrix
has rank at most $2n$. Restrict both indices to one residue
modulo $r+1$. For $i<j$ the concatenation has length
$l-(j-i)<k$, so every block above the diagonal vanishes.
The rank is at least the sum of the diagonal ranks. Sum over
residues.

For the second, divide the joint matrix by the square roots
of its row and column margins, deleting zero rows and columns.
The resulting operator has norm at most one by Cauchy–Schwarz
applied to the two functions of the jointly sampled variables.
The difference has norm at most two and rank $d_i$, so its
squared Frobenius norm is at most $4d_i$. Hence by the
arithmetic-harmonic mean inequality,

$$
        \sum_z\frac{D(z)^2}{\sum_{i\in I}Q_i(z)}
          \le\frac{4\sum_{i\in I}d_i}{|I|^2}
          =O(n(r+1)/k^2).
$$

The same estimate, up to an absolute factor, holds for any
subset of at least $k/4$ central cuts.

### Conceal one reset inside an otherwise disclosed schedule

Pad the controller to $T$ actions by making fresh preparations
after it stops. Draw independent reset
coins even for voluntary preparations, ignoring the coin at
those steps. Initially disregard which actions the controller
will choose. A failed coin cuts the instants into pieces. Call
a piece large if it has more than $\lfloor k/4\rfloor$ instants.
Group consecutive large pieces into maximal clusters.

For a cluster occupying $k+r+1$ instants with $0\le r\le k/8$,
conceal whether it consists of a single piece or two pieces
separated by a single cut in $I$ relative to the cluster
start. Conceal only these alternatives, and only when one
of them occurs. Both pieces in every such alternative are
large. Disclose all other cuts and the endpoints of the
concealed blocks to the analyst. The controller follows
its old policy. Given this disclosure, the concealed choices
are independent across blocks with weights $1$ and
$a=(1-p)/p$ for each possible cut. This follows by direct
multiplication of coin probabilities. The boundary cuts
still prepare fresh states.

Call the disclosure exceptional if some **disclosed** piece
contains at least $k$ survivals. This is measurable without
opening any concealed block.
Except with probability $O_p((T+1)p^{k+\lfloor k/8\rfloor})$,
every piece containing $k$ or more consecutive survivals is
inside such a concealed block. Indeed a longer run requires
at least $k+\lfloor k/8\rfloor$ successes, or a run of $k$
successes is immediately next to another large piece. In
the latter case use the start or end of the run adjacent to
the separating cut and require $k$ successes on one side
and at least $\lfloor k/4\rfloor$ on the other. Union bound
over positions. The expected number of concealed blocks at
a fixed $r$ is at most $(T+1)p^{k+r}(1+a|I|)$ by summing over
their possible starts.

### A bound conditional on every earlier history

Within one concealed block, write $P,P'$ for the two branch
laws conditional on no failed coin, and $Q_i$ for the common
laws with a single failed coin at $i$. They now use the
actual adaptive policy. Both sides of the cut use fewer
than $k$ presses, so these latter laws agree. The conditional
mixtures are $(P+a\sum_iQ_i)/(1+a|I|)$ and the analogous
primed law. Their squared Hellinger distance, using the
sum of squared differences of square roots, is at most

$$
    \frac{1}{a(1+a|I|)}\sum_z
       \frac{(P(z)-P'(z))^2}{\sum_{i\in I}Q_i(z)}.
$$

To bound this sum, split each observed branch at **voluntary**
preparations as well. Unless one stretch of ordinary presses
has length at least $k$, its numerator vanishes. Such a
stretch is unique. Write $u,v$ for the numbers of actions
before and after it, so $u+v\le r$. The marginal readings
of the stretch include its initial preparation and its last
press. The shorter prefix and suffix contributions are common
factors in $P,P'$ and every $Q_i$, since the central cuts
lie inside the stretch. Fix the preceding transcript. For
each fixed order on this stretch the branch probabilities
are precisely entries of the corresponding fixed-word laws,
restricted to the readings where that order was chosen.
The voluntary restart decision at the end is also just
a restriction. All these factors are probabilities of specific
transcripts, with no normalization by the probability of the
restart decision. Sum suffix probabilities at cost at most one.

The fixed-word calculation applies to the translated cuts
$i-u$. Both sides are shorter than $k$, their number is
$|I|$ and the residue argument holds for any such set.
There are at most $M$ orders after fixing the history
**before** the initial reading of the stretch, with a factor
of at most two if the order list is chosen after that first
binary reading. Sum the prefix factors at cost at most one
for each $u,v$. Summing over the $O((r+1)^2)$ positions,
the squared Hellinger distance on this block is at most

$$
                     O_p(M n(r+1)^3/k^3).
$$

For fixed disclosure outside the exceptional event, all
other pieces have identical conditional transcript laws.
Squared Hellinger distances bounded uniformly given each
past add as upper bounds over successive blocks. This follows
by factoring the square-root affinity one block at a time.
Average over disclosures, which have the same law in both
models. Use the expected count above and
$\sum_{r\ge0}(r+1)^3p^r<\infty$. Total variation is bounded
by the square root of the squared Hellinger distance. Adding
the exceptional probability proves the theorem. A randomized
controller satisfies the same bound by revealing its coins.

[FC80](order-memory.md) matches this bound throughout the range
from one to $k$ available orders, including slower tests.

## A remaining question

The feedback variable here counts different physical orders.
What happens if its cost is the expected number of bits sent
on *aborted* as well as completed trials? Many available
orders can still cost very little on average when the
controller stops at the first inconsistency.
