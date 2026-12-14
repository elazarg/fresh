# How much hidden memory is a choice of order worth?

[Foundations](README.md) · [Adaptive folding and lower bound](folding.md) · [Fixed order construction](hidden-resets.md) · [Checks](check_order_memory.py)

There are $k$ buttons and a binary light. No experiment missing
even one button can distinguish the two versions of the machine.
A hidden reset is possible on every press. A fast test must
carry a distinction through all $k$ presses and make it possible
to recognize when the distinction survived.

If the order is fixed, the machine needs order $k^2$ states for
the fastest tests. With unrestricted feedback order $k$ suffice.
What happens in between? Up to constants, **each bit selecting
between orders can replace one bit of hidden state**, until only
order $k$ states remain.

## FC80 · Trading order choices for hidden states

Use the [FC30 experiment](hidden-resets.md#the-precise-comparison)
with fixed survival probability $0<p<1$. Count the possible
intended button orders of a trial from a fresh preparation.
A trial can be abandoned early, so every realized order must
be a prefix of one of the allowed words. Different readings
can select different words as a trial proceeds. No reset
flags are supplied.

**Time, state and order theorem.** Given $1\le L\le k$ and
an integer $1\le h\le\lceil k/L\rceil$, use $O_p(kh)$ states
per machine and at most $L$ orders. The optimal hard budget
for transcript variation $1/2$, up to constants, is

$$
                T=\Theta_p\left(p^{-k}\max\{1,k/(Lh)\}\right).
$$

The construction has uniform equilibrium, symmetric buttons
and just one button changed. It pays for every reading,
preparation and press. For necessity use [FC77](folding.md)
with $n=O_p(kh)$ and $M=L$. Its exceptional term is $o(1)$
even at $T=O_p(kp^{-k})$. The waiting time for $k$ consecutive
survivals gives the other lower bound by [FC27](coalitions.md).
These are asymptotic orders with constant factors allowed in
the state budget too. The end cases are informative.

* With $h=1$ a fixed order costs an extra factor $k$ in time
  and each doubling of the available orders can halve this cost.
* With $h=\lceil k/L\rceil$ the fastest time is achieved
  using order $k^2/L$ states. More states or orders can no
  longer improve the time by an unbounded factor.

First fold $R$ possible starting locations to one location
by choosing the order, where $R$ is the largest power of two
at most $L$. Then use a word with order $h$ possible values
to check that the state did not reset. The hidden register
must also represent the bit being transported.

### A tree, a line and a smaller physical representation

Write $r=\log_2 R$, so $R\le 2k/h$. Take $k$
large enough that $a=k-1-2r\ge k/2$ and $a\ge 12$.

Use a binary tree with $R$ leaves, a separate source joined
to each leaf, and a line of length $a$ from the root to
a sink. Subdivide each tree edge once. The source edges
share one label. At each level use two new labels. From
a left child to the parent the two labels occur in order
$A,B$, from a right child in order $B,A$. Each line edge
has its own label. There are $k$ labels. Each label acts
on disjoint edges. Give a bit to each location in this
description. The last edge of the line transfers a
complemented bit in the second machine, in both directions.

The locations are **not** the physical state space. Partition
them into cells.

* Each source, nonroot tree vertex and intermediate vertex
  has its own cell. The sink has its own cell.
* Number the nonsink line locations $0,\ldots,a-1$ starting
  at the root. Use one cell for each occurring pair
  $(\lfloor i/h\rfloor,i\bmod4)$.

There are $\Theta(R+k/h)=\Theta(k/h)$ cells of at most $h$ locations each.
Every edge has endpoints in different cells. For each label,
distinct edges of that label still use disjoint cells.
There is a minor degeneracy for $R=1$ when the root is
also the leaf. The source edge then enters the root cell
directly and the tree has no levels.

The actual state consists of a cell, a uniform binary seed
of $1+\lceil\log_2 h\rceil$ bits, an independent uniform
word $z$ of $d=\max(1,\lceil\log_2 h\rceil)$ bits, and
a uniform enable flag with $D$ settings. Only one setting
enables the lamp. Put $\alpha=1/D$. Use uniform measure
on this whole space. The total state count is
$\Theta_D((k/h)h^2)=\Theta_D(kh)$.

Within each cell give its locations pairwise independent
fair bits of the seed. Use the linear forms $(1,u)$ for
distinct strings $u$ of the remaining seed length. A press
on an incident cell moves to its partner cell and redraws
the seed uniformly subject to transferring the bit of the
departure location to the arrival location, with the
specified complement if applicable. The word undergoes
a specified involution described below. Elsewhere the press
is idle. These are intended kernels. Each nontrivial block
is symmetric since the two bit fibers have equal sizes
and the same condition works in reverse. Mix with a fresh
uniform draw with probability $1-p$ on every press.

**Why fewer buttons never suffice.** One may replace the
seed by independent bits in the current cell, redrawing all
but the transferred bit at every move. This gives the same
lamp laws on all tests. Between two moves the only possible
bit observation is at a singleton source or sink. Elsewhere
the next departure asks at most one bit, which agrees with
the prescribed arrival bit at the same location and is
independent at any other. A preparation or reset gives
an unconditional seed. This proves the equivalence by
induction, including idle calls.

With any label missing there is no path from any source to
the sink in the location graph, since every such path uses
every label. In the independent-bit representation complement
the bits of an appropriate set of locations to remove the
twist. If the twisted edge is present, assign equal flags
across every ordinary available edge and unequal flags
across the twist, with flag zero at every source and sink.
The location graph is a tree and no source is connected
to the sink, so this is consistent. If the twist is absent
use all zero flags. The change preserves the redraw rule,
the uniform law and the visible bits. This proves the
required equivalence even on experiments reusing buttons.

### Lamp schedule

A disabled lamp is always dark. When enabled, the lamp at
a source or sink shows its bit. A nonroot child shows
its side $y$ (left zero, right one), and its intermediate
vertex shows $1-y$. The nonsink line shows, according to
the location modulo four,

$$
                              0,\ 1,\ 0,\ z_0 .
$$

For a location $4j+3$ use the same transposition of word
bits $0$ and $j\bmod d$ on both incident line edges.
Use the identity word action elsewhere. This makes the
postulated lamp well defined on cells and all word
actions reversible.

Read initially and after every press. Press the source
label, then at each level read $y$ and take the order
$A,B$ for zero or $B,A$ for one. Require a lamp flip on
the first of those two presses. Follow the line labels
in order. Require the nonsink line readings to have the
pattern

$$
                   0,1,0,z_0,\quad 0,1,0,z_1,\quad\ldots
$$

cycling through **some** word of length $d$. At the sink
require the reading to differ from the initial one. Stop
at the first failed check. Every trial uses a prefix of
one of $2^r=R$ words.

Without resets, the first two line flips force arrival at
the root cell. The two consecutive line labels share just
one cell, and a flip requires motion since idle cells do
nothing. Reversing the realized sequence of cell permutations
then forces the original source cell. Conversely every
enabled source follows the prescribed path, carrying the
same bit to each successive location up to the final twist.
The word tests all pass. Thus without resets the event
never occurs on the first machine and has probability
$\Theta(\alpha Rh/k)$ on the second. With any resets the event
has the same probability on both by factoring each fixed
transcript at those resets into proper-label experiments.
Its unconditional probability gap is $\Theta(\alpha (Rh/k)p^k)$.

### Why false positives stay rare

We need an upper bound of $O_p((Rh/k)p^k)$ on the **entire**
event probability in either machine. Consider the complete
schedule even on histories that would stop. Use arbitrary
consistent continuation choices on failure. Divide by
$p^k$. A reset cuts the list of $k+1$ reading instants
into pieces starting at equilibrium. Each cut now costs a
factor $\rho=(1-p)/p$. Give each piece the factor
$A=\max(1,\rho)$ for an upper bound. We will sum over
all partitions. Bounds on a piece hold conditional on the
previous readings since its initial state is fresh.

Let the tree prefix include all instants strictly before
the root reading, and the tail start at the root. For any
string of successive **short pieces**, each of length
less than 12, the total weight at a prescribed combined
length $l$ is bounded by a sequence $G_l$ with

$$
       \sum_l G_l+\sup_l lG_l=O_p(1).
$$

Indeed every 12 consecutive instants in either region must
contain a lit reading, by the mandatory flips or constant
ones. At least $\lfloor l/12\rfloor/2$ distinct short
pieces must therefore be enabled, since one piece can
intersect at most two disjoint length-12 blocks. Allow any
choice of those pieces. One bound is
$G_l=(4A)^l\alpha^{\lfloor l/12\rfloor/2}$ including $G_0=1$.
It is summable uniformly once $\alpha$ is small enough.

For a tree piece of length at least 12, starting at instant
$i$ numbered from zero, its conditional success probability
is at most $C\alpha 2^{-i/2}$. A required flip within the
first four instants needs the cell to meet a label of that
level. At that level only $O(R2^{-i/2})$ cells are incident.
Over a bounded number of adaptive steps take a union bound
over the finitely many orders. Each fixed sequence of
intended cell permutations preserves uniformity. For any
prescribed prefix length the total weight of its partitions
is thus at most

$$
             \|G\|_1\prod_{i\ge0}
                 (1+CA\alpha\|G\|_1\,2^{-i/2})=O_p(1).
$$

To see the count, choose the starts of long pieces, then
the total short lengths before, between and after them.
This determines every long length.

Fix one candidate word for the tail. For a tail piece of
length $l\ge12$ its weight is at most

$$
                F_l=CA\alpha\frac{h}{k}(2^{-l/4}+1/h).
$$

Set $F_l=0$ for shorter pieces or lengths beyond $k+1$.
Within a bounded number of steps a required consecutive
$0,1,0$ forces the correct cell. Each such pair of moves
uses two distinct labels with just one shared cell. Given
this alignment the rest of the line is followed in the
intended cells. All but a bounded number of the expected
word checks thus constrain consecutive cyclic letters of
a uniform word. The word actions are predetermined even if
the piece starts midway through a transposition pair.
Equivalently use the inverse of the preceding line actions
to define a uniform virtual initial word once aligned.
This proves the estimate. The alignment cost is the mass
of one cell, of order $h/k$.

For a nonnegative sequence put $\|U\|_*=\sup_l lU_l$.
Here $\|F\|_1+\|F\|_*=O_p(\alpha)$. Choose $D$ large enough
that $\|F\|_1\|G\|_1<1/2$. The weights of partitions wholly
in the tail are bounded by the coefficients of

$$
               B=G*\sum_{q\ge0}(F*G)^{*q}.
$$

The star denotes convolution, with zeroth power the mass
one at zero. We have $\|B\|_1+\|B\|_*=O_p(1)$ since

$$
 \|U*V\|_*\le\|U\|_*\|V\|_1+\|U\|_1\|V\|_*,
$$

by writing each index as the sum of its parts. At the actual
tail length $N=a+1=\Omega(k)$ this gives $B_N=O_p(1/k)$,
sufficient when a cut separates the tree from the tail.

It remains to handle **one piece crossing the boundary**.
Let $i$ be its start in the tree prefix and $l$ the number of
its tail instants. The preceding prefix has weight $O_p(1)$.
If $1\le l<12$, ignore the whole crossing piece at cost $A$
and use $B_{N-l}=O_p(1/k)$. Summing over starts and lengths
costs $O_p((1+r)/k)=O_p(R/k)$.

For $l\ge12$ there are at most $C R 2^{-i/2}$ possible tree
orders remaining from $i$. An unfinished pair already has
its order fixed and each full remaining level has two choices.
For each such fixed order ignore the tree readings. At the
root instant its cell is uniform and its word is independently
uniform. The first two required tail flips force the root
cell. The subsequent word checks give, by a union bound over
the tree orders, weight at most

$$
      C A R 2^{-i/2}(h/k) J_l,\qquad J_l=2^{-l/4}+1/h
$$

for that piece. This avoids assuming uniformity after
conditioning on the adaptive tree readings. Truncate $J$
outside $12\le l\le k+1$. Then $\|J\|_1+\|J\|_*=O(k/h)$,
giving $(J*B)_N=O_p(1/h)$. Summing over all starts $i$ thus
costs $O_p(R/k)$. A union bound over $2^d=O(h)$ candidate
words proves the desired probability estimate.

Finally every trial has bounded expected cost independently
of $k,L,h$. Two consecutive resets to disabled states across
a required flip, or a disabled reset at a required one,
force rejection. Disjoint constant-size windows give a
geometric tail. [FC30's repetition argument](hidden-resets.md#bounding-every-accidental-match)
applies with $\lceil C_p(k/(Rh))p^{-k}\rceil$ trials. The
mean counts differ by $\Omega_p(C_p)$ and both variances
are $O_p(C_p)$. Threshold halfway and truncate at a large
constant times the expected total cost. Bounded small $k$ can
use the fixed-order construction with a larger constant.
