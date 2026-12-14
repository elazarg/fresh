# Finding the measurements that can be added

[Foundations](README.md) · [Known degrees](efficient-counts.md) · [Decoder](score_decoder.py) · [Tests](check_hidden_degrees.py)

If two experiments compete for the same object, doing them
together may give a smaller answer than adding their separate
readings. When can the instrument itself tell us **which**
readings are safe to add?

## FC57 · Matching queries without the degrees

Recall the [group experiment](efficient-counts.md#fc53--recovering-a-graph-from-matching-sizes-on-groups).
A hidden graph has vertices grouped under $n$ names. Edges go
between groups. We choose a set of names and learn the maximum
number of disjoint edges on the selected vertices. Each group
is incident to at most $d$ edges, with $d$ fixed. If each vertex
has neighbors in distinct groups, the score on two names counts
all edges between them.

**Theorem.** The edge counts between all pairs of groups can be
recovered in deterministic polynomial time with $O_d(n)$ adaptive
queries. **Only the bound $d$ is needed.** The degrees may vary,
and even the total number of edges can be unknown.

Dropping the condition on neighbor groups still allows recovery
of all pairwise matching sizes. Edge multiplicity then need not
be identifiable. One edge and two edges sharing an endpoint
between the same two names can give identical answers to every
query. The theorem follows from FC60 below.

### Why a single check can miss interference

Take edges $ax,ay,bx$ with one vertex per name. Querying
$\{a,b\}$ together with $\{x,y\}$ gives two. Splitting the
target into $x$ and $y$ separately gives one plus one.
Yet $a$ alone can see two possible partners and can only use
one. The difference is invisible until we change the source
of the measurement too.

The proof arranges that a positive difference certifies a
conflict, then uses a short list of partitions on **both**
sides to expose a constant fraction of the conflicts. It
never guesses an unobserved degree.

## FC60 · Learning pair values from subadditive counts

A query of a subset $D$ of $n$ names yields an integer $H(D)$.
The unknown graph has weights $w_{ab}=H(\{a,b\})\ge0$ for
distinct names and an edge wherever the weight is positive.
Suppose $\sum_{b\ne a}w_{ab}\le d$ everywhere. Assume the
following three properties.

1. A score is nonnegative and is zero exactly on independent
   sets, including the empty set.
2. It adds over disjoint sets with no edge between them.
3. If $A,B$ are disjoint independent sets, write
   $F(S,Y)=H(S\cup Y)$ for $S\subseteq A$, $Y\subseteq B$.
   Splitting either argument into disjoint parts cannot decrease
   the sum. For example
   $F(S_1\cup S_2,Y)\le F(S_1,Y)+F(S_2,Y)$ for disjoint $S_1,S_2$.

**Theorem.** For fixed $d\ge1$ the whole table of pair values can
be recovered in deterministic polynomial time with $O_d(n)$
adaptive queries. For $n\ge8$ these can be restricted to at most
$n-4$ names per query. The order is optimal over this class.
Even unweighted hidden perfect matchings give $\exp(\Omega(n\log n))$
possibilities on even $n$, with at most $n+1$ answers per query.

The same algorithm handles several instruments.

* A maximum matching on hidden groups satisfies these properties
  since any matching splits into matchings on the parts. So does
  maximum **weight** matching for positive integer edge weights
  when the pair scores obey the degree bound.
* For a simple graph, take the rank of the principal adjacency
  submatrix on $D$ over any given field. Independent sets give
  zero and disconnected unions give block sums. On two independent
  sets the score is twice the rank of their rectangular adjacency
  matrix, subadditive under row and column splitting. This recovers
  a bounded-degree graph from **rank alone**. The same argument
  recovers the support of a symmetric zero-diagonal matrix, with
  no claim to recover its nonzero coefficients.
* Pair contributions may also represent nonzero vectors. Report
  the dimension of the span of contributions with both ends
  selected. If the components of every induced subgraph span
  a direct sum, this gives another example. Subadditivity is the dimension
  inequality for a sum of spaces.

### Step 1. Find a partition where little is lost

We give the argument for $m$ unresolved names, using only subsets
of those names. Forget resolved names at the next stage. No
subtraction of known degrees is required. Throughout, constants
in the cost may depend on $d$.

Use the [short list of colorings](efficient-counts.md#1-a-small-list-of-partitions)
from FC53. It has $O_d(\log(m+1))$ members, each with at most
$8d^2$ colors. Two distinct names coincide on at most a fraction
$\delta=1/(4d^2)$ of the list. The construction greedily minimizes
the sum of weights of colliding pairs, doubling a pair's weight
each time it collides.

First form independent classes greedily by testing whether adding
a name gives score zero. Keep each class at size at most
$\lfloor n/4\rfloor$. There are at most $d+1$ nonfull classes
and a bounded number of full ones. Refine these classes by one
coloring at a time. For each resulting partition, sum the scores
over unions of two different classes, counting each class pair
once. Choose a partition of largest sum $W$.

Write $E=\sum_{a<b}w_{ab}$ on unresolved names, solely for analysis.
Each score on a class pair is at most the sum of its pair weights
by splitting. Each edge contributes its full weight whenever it
forms an isolated two-name component between its two classes.
For either endpoint, at most $d-1$ other neighbors could coincide
in color with its partner. By averaging and property 2,

$$
                    0\le E-W\le 2(d-1)\delta E.
$$

For each ordered pair of classes $A,B$, measure
$\alpha_a=F(\{a\},B)$ for $a\in A$. Call $a$ bad towards $B$
if its deficit

$$
                    \Delta_a=\sum_{b\in B}w_{ab}-\alpha_a
$$

is positive. A name is bad if bad in at least one direction.
These deficits are unknown. They sum over all ordered class
pairs and sources to at most $2(E-W)$ because
$\sum_{a\in A}\alpha_a\ge F(A,B)$. Since $2E\le dm$, **at most
half the names are bad**. We next find them exactly.

### Step 2. Make the source readings add

For one ordered class pair, partition $A$ into batches $P$
satisfying

$$
                      F(P,B)=\sum_{a\in P}\alpha_a.
$$

Insert each name into the first batch preserving this equality.
Names with $\alpha_a=0$ have no neighbor in $B$ by property 1
and may be omitted. Only a name sharing a neighbor in $B$ with
an existing batch member can fail the insertion test, by property
2. There are at most $d(d-1)$ such competing names. Hence a
bounded number of batches and $O_d(m)$ probes suffice.
By subadditivity the equality holds on every $S\subseteq P$
as well. A strict deficit on $S$ would persist after the other
sources were added.

### Step 3. Expose the conflicts within one batch

Maintain a set $U\subseteq P$ of sources still under examination.
For one coloring, let $B_j$ be its color classes on $B$. For a
subset $S\subseteq U$ the measured gain

$$
               G(S)=\sum_j F(S,B_j)-\sum_{a\in S}\alpha_a
$$

is nonnegative by step 2 and subadditivity. It is subadditive
on disjoint source sets and satisfies

$$
               0\le G(S)\le\sum_{a\in S}\Delta_a .
$$

For each coloring compute the sum of these gains over the color
classes of $U$ under the **same** coloring. If $k$ sources in
$U$ are bad towards $B$, some coloring scores at least $5k/8$.

Indeed each such $a$ has a hidden neighbor set $N_a$ in $B$.
Among the names of $U$, at most $d(d-1)$ others share any
member of $N_a$. If they all avoid the color of $a$ and the
members of $N_a$ have distinct colors, $a$ and its neighbors
form a separate component in the measurement of its source
class. Its contribution to that class's gain is exactly
$\Delta_a\ge1$. Contributions from all such isolated sources
add, and the rest has nonnegative gain. At most
$d(d-1)+\binom d2$ color coincidences have to be avoided.

By the union bound the success fraction for any such source
is at least $1-3d^2\delta/2\ge5/8$. Summing proves the claim.

Choose the coloring with largest sum. If its sum is zero, stop.
Otherwise bisect each positive source cell, keeping both children
of positive gain and continuing down to singletons, using the
same target partition. Subadditivity implies that total gain
cannot fall through this search. Each surviving singleton is
bad, with gain at most $d$. Thus at least $5k/(8d)$ bad sources
are found and none are falsely accused. Remove the discovered
sources from $U$ and repeat. A cell of zero gain in a single
coloring may hide a conflict. The stopping test uses the entire
list on the remaining sources.

**Cost.** Scanning the colorings costs $O_d(\log(m+1))$ probes
per iteration and there are $O_d(\log(m+1))$ iterations. At
depth $j$ the bisections have at most $O_d(\min(2^j,k))$
positive cells, because each contains a bad source. This gives
$O_d(k(1+\log(m/k)))$ probes for that search. The sum is
$O_d(m)$ as $k$ falls geometrically. For instance, in the
range $m/2^{i+1}<k\le m/2^i$ there are boundedly many iterations
costing $O_d(m(1+i)/2^i)$ each. The full scan overhead
$O_d(\log^2(m+1))$ is also $O_d(m)$.

### Step 4. Recover all edges touching good names

For each ordered pair $A,B$ and each batch $P$ keep the sources
$Q\subseteq P$ good towards **every** target class. Then

$$
        F(Q,B)=\sum_{a\in Q}\alpha_a
              =\sum_{a\in Q,b\in B} w_{ab}.
$$

The first equality holds by step 2, the second by step 3.
Splitting cannot reduce the score, and the sum of all pair
weights is an upper bound on every subdivision. Consequently
**every subrectangle is additive**,

$$
               F(S,Y)=\sum_{a\in S,b\in Y}w_{ab}
               \qquad(S\subseteq Q,\ Y\subseteq B).
$$

Use each color class on $Q$ in each of the short list of
colorings as a source pool $S$. For fixed $S$ the instrument
now gives subset sums of the vector
$(\sum_{a\in S}w_{ab})_{b\in B}$ with entries in $\{0,\ldots,d\}$.
[Detecting matrices](efficient-counts.md#4-decoding-bounded-integers-with-subset-sums)
recover it in polynomial time and $O_d(m/\log(m+1))$ queries.
A zero rules out all edges from $S$ to that target name.
Every nonneighbor occurs in such a pool for some coloring, since
its color can coincide with one of at most $d$ actual neighbors
on at most a fraction $d\delta<1$ of the list. Read each remaining
pair directly for its weight.

This costs $O_d(m)$ probes in total because there are boundedly
many class pairs and batches. Remove the good names and recurse.
At most half remain, proving the theorem.

## Small inputs and reproducibility

The [implementation](score_decoder.py) first tries the initial
partition and only maximizes $W$ if necessary. It also switches
to direct binary search on independent classes if it has spent
$n\lceil\log_2(n+1)\rceil$ queries. The direct algorithm tests
each name against subsets of another independent class, following
positive tests down to individual neighbors. It costs
$O_d(n\log(n+1))$ queries. Whenever the switch occurs the main
algorithm has already spent that order of queries, so this adds
at most a constant factor to its proven bound. Without this
switch the constants in the linear bound can be large.

On the 160-name cycle in the [checks](check_hidden_degrees.py)
the construction alone used 68,943 rank queries. With the
switch it used 2,468. Directly reading every pair would take
12,720. These figures illustrate the cost of the construction on one
example. Binary search alone can also be competitive at this size.

## Can all queries be chosen in advance?

**[FC65–67](fixed-scores.md) give a partial answer.** Yes for
ordinary maximum matching size and principal adjacency rank.
For all the scores here a logarithmic message selecting one
further batch suffices. Typical independent sparse queries
can be defeated by an instrument chosen after the list.

The proof needs feedback to find the classes that can be measured
together. Does a fixed list of $O_d(n)$ queries always suffice
to recover the pair scores in FC60, even with unrestricted
decoding? The [quartic lower bound](cascades.md#fc48--the-cost-of-fixing-all-queries-in-advance)
for the observer experiment concerns directions beyond pair scores.
It leaves this question open.
