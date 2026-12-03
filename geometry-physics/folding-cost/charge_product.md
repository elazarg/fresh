# A three-halves folding overhead from unequal fibers

For a finite set of real marks, let $C(A)$ be the smallest possible
maximum trajectory charge in a collapsing schedule. A trajectory
is charged at a fold precisely when the mark does not lie at the
crease. The original folding pilot uses charges to tensor a
three-generator example. Here unequal fibers give a stronger
charge bound. There are full signed sums on $6r$ independent
positive generators with $F(A)\ge9r$ and $G(A)=6r$ for every $r$.

## Rank is a lower bound on every charge

Suppose $m$ folds with creases $a_1,\ldots,a_m$ collapse to $t$.
Writing the inverse map along any particular trajectory expresses
its coordinate at level $i$ as an integral linear combination
of $a_{i+1},\ldots,a_m,t$. If an occupied mark is zero at level
$i<m$, its coordinate after the next fold is $|a_{i+1}|$.
Thus $a_{i+1}$ lies in the rational span of
$a_{i+2},\ldots,a_m,t$. If a mark is zero at the last level
then $t=0$. These are triangular eliminations. The $m$ possible
affine-rank generators $a_2,\ldots,a_m,t$ have rank at most the
number $M$ of levels $1,\ldots,m$ at which *no* mark is zero.
The first crease $a_1$ is a common translation in the inverse
expression for the original coordinates. Consequently
$$
r(A)\le M\le\text{charge of each trajectory}.
$$

If the largest trajectory charge equals $r(A)$, then $M=r(A)$
and no mark can add a charge at any zero-occupied level. A
zero-occupied level must therefore have all marks zero, so it
and everything after it can be omitted: the zero value has
only one preimage. Prior to the first such level each fold
uses one charge, and if there is no such level there are
exactly $r(A)$ folds. In particular
$$
F(A)>r(A)\quad\Longrightarrow\quad C(A)\ge r(A)+1.
$$

## A weighted charge bound across scales

Let $S$ be a finite coarse set, and $B_s$ a finite nonempty set
for each $s\in S$. For all sufficiently small $\varepsilon>0$,
the union of the clusters $s+\varepsilon B_s$ has charge at least
$$
\left\lceil\log_2\sum_{s\in S}2^{C(B_s)}\right\rceil .
$$
To prove it, suppose there exist arbitrarily small scales at
which the clusters collapse with charge at most $q$. Use only
the prefix ending at the first singleton. Each such fold uses
at least one charge on an original trajectory, so the schedule
has at most $q\sum_s |B_s|$ folds. Pass to a subsequence of fixed
length. As in the [original pilot](../../sources/tool-proposals/pilots-03/pilot-fold.md),
creases outside the current interval can be moved to its nearest
endpoint, with subsequent creases transported by translations.
This only reduces charge and puts all creases in a common bounded
interval. Pass to a subsequence of limiting creases. They
collapse $S$ by continuity.

Let $c_s$ be the coarse trajectory charges. At any charged
coarse step, every trajectory in the corresponding fine cluster
stays strictly on one side of the actual crease for sufficiently
small scales in this subsequence. That step is an isometry on
the cluster and charges all its trajectories. Delete those
steps, transporting the remaining creases by the intervening
isometries. This gives a collapse on $B_s$ with largest charge at
most $q-c_s$, so $q\ge c_s+C(B_s)$ for every $s$.

The occupied preimage tree of the coarse collapse has
$\sum_s 2^{-c_s}\le1$. Reading the tree backward, a positive
location has at most two preimages, each receiving half its
weight. A zero location has at most one, receiving all the weight.
Combining the inequalities gives
$\sum_s 2^{C(B_s)-q}\le1$, as claimed.
If all $B_s=B$, the same proof also gives the stronger uniform
statement $C(S+\varepsilon B)\ge C(S)+C(B)$ by choosing the
coarse trajectory with largest charge.

## Six generators

Take six rationally independent $g_i$ very close to the integers
$i=0,\ldots,5$, for example $i+\sqrt{p_i}/100$ with distinct
primes $p_i=2,3,5,7,11,13$. Form the full signed sum on generators
$1+\varepsilon g_i$. Its coarse sites are $2j-6$, where $j$ is
the number of positive signs. The fine fiber at $j$ is an affine
copy of the set of $j$-subset sums of the $g_i$. For each
$1\le j\le5$ the fiber has rank five, since its formal differences
span the subspace in which the sum of the six coordinates is
zero. The fibers $j=0,6$ are singletons.

For $j=2,3,4$ no first fold reduces rank. The cut test in
[trajectory.md](trajectory.md) says a rank-lowering cut has
indicator affine in the incidence vectors of the chosen subsets.
A nonconstant such affine function with two values must split
according to a single coordinate. Indeed three distinct linear
coefficients could be varied in a single slot with the other
$j-1$ elements held fixed, giving three values. If there are
two distinct coefficients each appearing at least twice,
choose two elements from those four, keeping the other $j-2$
fixed. Taking two from either class or one from each again gives
three values. So one coefficient is exceptional. For each
coordinate the intervals of subset sums that contain or omit
it overlap strictly at $g_i=i$, and this persists under the
given perturbations. This finite check is included below.
It rules out the required cut. Therefore $F>5$ and $C\ge6$ on
these three fibers.

The weighted sum is at least
$$
2+2\cdot 2^5+3\cdot 2^6=258>2^8.
$$
Hence the six-generator set $S$ has $C(S)\ge9$ at sufficiently
small scale. The generators can be made rationally independent,
for example by choosing small rational $\varepsilon\ne0$ and
using the rational independence of $1$ and the indicated square
roots. Mark cardinality gives $G(S)=6$.

Now start with $S$ and repeatedly take $S+\eta B$ with sufficiently
small positive scale $\eta$ and $B$ the preceding sumset. The
copies are disjoint and the generator lists concatenate. The
uniform charge bound gives $C\ge9r$ after $r$ blocks, and the
$64^r$ marks give $G=6r$. This proves a lower bound of $3/2$ on
a universal overhead constant if one exists. The argument leaves
boundedness and the optimal ratio open.

## Independent real and integer realizations

For rational independence of the full real generating list, choose
each scale $\eta$ transcendental over the field generated by the
seed and the preceding list. This field is countable, so such
positive scales exist arbitrarily close to zero. A rational
relation on the concatenated list would give a polynomial of
degree at most one in $\eta$ over that field. Each coefficient
must vanish, and independence within each block then makes the
original relation trivial.

For integer generators, use a separate compactness argument.
For a fixed number of labeled input marks and an integer budget
$q$, the set of inputs with $C\le q$ is closed. Given convergent
inputs admitting such collapses, stop each schedule at its first
singleton. The total charge bound limits the length to $q$ times
the number of labels. Pass to a subsequence of fixed length,
normalize exterior creases as above, and extract a convergent
sequence of crease lists. Final equality passes to the limit.
Any charged event in a limiting trajectory is a strict inequality
and persists along the subsequence, so the limiting schedule
still respects the charge budget. This includes coincident
labels and length-zero schedules.

Applying this closedness to the labeled signed sums makes
$C\ge9$ an open condition around the six-generator real seed.
Perturb to a positive rational generator tuple, preserving all
distinct marks, and clear denominators. Rescaling marks and
creases preserves charge. The resulting integer seed $S$ has
64 marks and $C(S)\ge9$. At each subsequent step choose
$\eta=1/Q$ for a sufficiently large integer $Q$ and rescale
$S+\eta B$ to $QS+B$. All generators are positive integers,
and after $r$ steps the $64^r$ marks give $G=6r$ and $F\ge C\ge9r$.
The integer generators are rationally dependent. The argument
gives no explicit integer seed or quantitative scale threshold.

Run `python3 -B geometry-physics/folding-cost/charge_product_check.py` for the
integer order margins and the exact subset-incidence ranks. The
small-scale assertion follows from the proof and uses no
numerical tolerance or numerical estimate of a sufficient scale.
