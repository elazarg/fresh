# How much of a graph experiment has to wait?

[Foundations](README.md) · [Adaptive decoder](hidden-degrees.md) · [Checks](check_fixed_scores.py)

For a graph of bounded degree, a fixed list of linear size can
recover every edge from **matching sizes** on induced subgraphs.
The same holds for **ranks of principal adjacency matrices**.
The graph may be chosen after seeing the entire list.

What matters for this argument is whether agreement on small
experiments determines larger ones. When it need not, we get
three different conclusions.

* With deterministic exact recovery, all but $O(n^\eta)$ of
  the $O(n)$ queries can be fixed in advance, for **any**
  constant $0<\eta<1$. One short message selects the rest.
* With a small chance of error for each fixed input, all
  queries can be made in parallel.
* A natural way to sample linear lists fails with high
  probability if the hidden instrument can be chosen after
  seeing the list, even under [all three FC60 axioms](hidden-degrees.md#fc60--learning-pair-values-from-subadditive-counts).

The proofs allow exhaustive, potentially very expensive planning
and decoding. FC60 gives a polynomial-time adaptive algorithm.

## FC65 · One list for scores determined by the induced graph

Use $n$ names. A hidden simple support graph has maximum degree
at most a constant $d$. A score $H(D)$ of a subset $D$ is
zero on singletons and the empty set, takes weights from
$\{1,\ldots,d\}$ on edges and zero on nonedges, and **adds
over connected components of the induced graph**. Allow any
rational scores on larger connected sets. All constants below
can depend on $d$ and the fixed exponents. We charge queries.

**Theorem.** Suppose on every subset the score is a fixed
known function of the weighted induced graph there, including
the names if needed. Then $O(n)$ deterministic nonadaptive
queries recover the weighted graph. The same holds if, for some
constant $s\ge2$, every score disagreement on a subset implies
one on a further subset of at most $s$ names, for any two
admissible instruments.

For the first assertion take $s=2$. This includes maximum
matching size or maximum matching weight on an ordinary
weighted graph, the rank of a simple graph's adjacency matrix
over a fixed field, and minimum vertex cover size. These
scores add on disjoint components. Even on perfect matchings
they need $\Omega(n)$ queries by counting labelled matchings
and the $O(n)$ possible replies to one query. Grouping several
vertices under one name can break the hypothesis. Two edges
out of one group can meet at the same vertex or at different
vertices with the same pair scores but different joint matching
sizes. We do not infer a fixed-list bound for arbitrary groups
from the first assertion.

Here and below deterministic search through candidate instruments
requires an effective way to test consistency. For known computable
graph scores enumerate graphs. For the more general assertion,
the theorem is a separating-list result. Enumerating a consistent
description suffices if the admissible class is effectively enumerable.

### A first list that localizes all short disagreements

**Lemma.** Fix $s\ge2$ and $0<\alpha<1$. With $O(n)$ fixed
queries one can ensure the following. Any two compatible
descriptions differ on fewer than $n^\alpha$ sets of size at
most $s$ connected in the **union** of their support graphs.
There is no bound on the values on larger connected sets,
or even on the number of possible instruments per graph.

We use finite descriptions. Put $\beta=\alpha/(2s)$ and
take a fixed $L>s$ with $\beta L>3$. For each candidate graph
specify its scores on all connected sets of size at most $L$,
fixing the known singleton and pair rules. Require agreement
with a reply only if every component of the query in this
candidate has size at most $L$. Then sum the indicated scores.
This relaxation always includes the true graph. All constraints
on the unspecified values are rational linear equations.

There are only $O(n)$ variables per graph. In a bounded-degree
graph any connected set of size $j$ containing a given vertex
can be visited by a walk of length $2j-2$ starting there,
using a spanning tree. This also bounds the number containing
any particular vertex by a constant for fixed $j$.

**Separation of a fixed pair of descriptions.** Sample a query
by including each name independently with probability
$p=n^{-\beta}$. Call the query good if all components in the
union graph have size at most $L$. The probability of failure
is at most $O(n p^L)$ by counting connected sets of size $L$.
For analysis, extend each description by assigning zero to
larger connected sets and still adding over components.

Suppose at least $n^\alpha$ short connected sets disagree.
Greedily select $\Omega(n^\alpha)$ of them with disjoint closed
neighborhoods in the union. Each choice excludes only boundedly
many others. For each selected set $U$, two events are useful.

* Its entire closed neighborhood is absent.
* Exactly $U$ is present in its closed neighborhood.

Each event has probability at least $c p^s$ for a fixed
$c>0$ and large $n$. Reserve equal probability $c p^s$ from
each event, treating that part of the distribution as a fair
coin of total mass $2c p^s$. Independently across neighborhoods
use this mixture. With probability $1-O(n^{-\alpha/2})$
at least $\Omega(n^{\alpha/2})$ coins are active by the variance
bound. Expose everything except their outcomes. The score
difference is a constant plus independent fair bits with
nonzero coefficients. Indeed the selected sets are isolated
on either outcome. Flip the bits with negative coefficient.
Every level set is an antichain, of probability at most
$O(n^{-\alpha/4})$ by the [chain argument in FC47](cascades.md#a-general-reconstruction-lemma).
Consequently the probability that the query is bad **or**
gives equal scores is $O(n^{-\alpha/4})$.

**Why unbounded nuisance values are allowed.** We cannot simply
count pairs of score functions. Fix both weighted graphs and
sample $q=Cn$ queries independently. Every good query gives
one affine equation on the two lists of variables requiring
the score difference to vanish. A simultaneous solution makes
the equations consistent. Some at most $an$ of their rows
span all of them, for a constant $a$ depending only on the
variable bound, including the constant column.

Guess the indices of those rows, in at most $2^q$ ways, and
expose only those queries. If their equations admit a solution
with at least $n^\alpha$ short disagreements, choose one
canonically from these equations alone. Otherwise this guess
cannot witness failure. For the guess to work, every remaining
query must be bad or give equality on the chosen solution,
because every other good equation would be in the span.
The queries still unexposed are independent. Thus the failure
probability per graph pair is bounded by

$$
                2^q\left(O(n^{-\alpha/4})\right)^{q-an}.
$$

There are $\exp(O(n\log n))$ pairs of weighted graphs. A
large constant $C$ suffices. A successful list can be found
by finite search. For each graph pair impose all good equations,
then count the short differences not identically zero on the
solution space. Over the rationals a finite union of proper
affine subspaces cannot cover that space, so all such differences
can be nonzero simultaneously. This proves the lemma without
having to enumerate possible transcripts.

### Completing a fixed list under the witness hypothesis

For actual instruments agreeing on the first list, take their
inclusion-minimal sets of disagreement, meaning the sets on
which they differ but agree on every proper subset. Each is
connected in the union graph by additivity, has size at least
two, and by hypothesis has size at most $s$. There are fewer
than $m=\lceil n^{1/4}\rceil$ by the lemma with $\alpha=1/4$.

Make a further **fixed** list hitting each potential differing
pair $e$ while avoiding full inclusion of every other minimal
set on any such list. A random subset of density $1/(2m)$
contains $e$ with probability $1/(4m^2)$. Given this event
each other set is contained with probability at most $1/(2m)$,
since it has a name outside $e$. Thus $O(m^3\log n)=o(n)$
samples suffice by a union bound over $n^{O_s(m)}$ possibilities.

One more condition is needed. Scores could coincide by
cancellation on a superset of the sole minimal disagreement.
Require the sample also to exclude all external neighbors of
$e$ in the union, at most $4d$ names. Using density
$1/(4m+8d)$ gives the same bound, including a union bound
over possible neighbors. Now $e$ is isolated, and the remainder
has no disagreement. This separates the instruments and proves
FC65. Both lists are chosen before seeing any reply.

## FC66 · A second batch below any prescribed positive power

**Theorem.** Return to arbitrary component scores, with no
witness hypothesis. For each fixed $0<\eta<1$, a deterministic
first list of $O(n)$ queries followed by $O(n^\eta)$ simultaneous
queries suffices for exact pair recovery. The second list
can be selected from $O(n\log n)$ prearranged menus by sending
$O(\log n)$ bits. Alternatively use a fresh random second list
independent of the first replies. For every fixed instrument
the error probability is at most $\exp(-\Omega(n^{\eta/2}))$.
This version can ask **all** queries at once.

**Construction.** Take $\alpha=\eta/4$, $s=\lceil16/\eta\rceil$
in the lemma. After the first replies pick any consistent
finite description with graph $J$. For every other consistent
description there are fewer than $m=\lceil n^\alpha\rceil$
differing sets of size at most $s$ connected in its union
with $J$. These include every differing pair.

A suitable second list for $J$ has the following property.
For every pair $e$ and every family of at most $2m$ sets
of sizes 2 through $s$ other than $e$, some query

1. contains $e$ but no external neighbor of its endpoints in $J$,
2. contains no member of the family in full, and
3. induces components of size at most $s$ in $J$.

Such a list leaves a **unique pair table**. Otherwise take two
descriptions fitting both rounds that differ at $e$. Use both
families of short disagreements against the reference, removing
$e$. On the selected query both graphs agree with $J$ off $e$
and at all edges from $e$ to the rest. Hence $e$ is isolated
from the rest in both. Each remaining component in $J$ is
small and connected in both union graphs, so its scores agree
in both descriptions with the reference. All components are
small enough that the finite descriptions must respect this
reply. They predict different answers, a contradiction.
The reference itself need not fit the second batch.

**Cost.** Use independent random subsets of density
$p=n^{-\eta/4}/16$. Conditional on including $e$, the probability
of violating the first two requirements is at most
$(2d+2m)p\le1/4$ for large $n$. Each forbidden set has
at least one name outside $e$. A connected set
of size $s+1$ has at least $s-1$ names outside $e$, so
the conditional probability of violating the last condition
is $O(n p^{s-1})=o(1)$. Each query succeeds with probability
$\Omega(n^{-\eta/2})$. With $\lceil n^\eta\rceil$ samples,
failure has probability $\exp(-\Omega(n^{\eta/2}))$ even
after a union bound over the $n^{O_s(m)}$ requirements.

For one fixed graph, a random list therefore works with
probability at least $1/2$ for large $n$. A union bound
over all graphs gives a family of $O(n\log n)$ lists
with at least one suitable list per graph. Enumerate families
to find one and test their finite properties to choose the
index. The per-input randomized claim uses the same argument
with the reference chosen from the first replies alone,
independently of the fresh masks. Rare failure may leave
several compatible pair tables, which the decoder can report.
Round sampling probabilities down to dyadic numbers within
a factor two if desired. All small sizes can use direct pair
queries.

## FC67 · When the instrument can be chosen last

The gap in quantifiers is real for the preceding sampling
method. Here is a limitation for a range of densities.

**Theorem.** Fix $C,\epsilon>0$. Take at most $Cn$ independent
queries, with independent inclusion of each vertex at density
$p_i$ for query $i$. Allow each $p_i$ to be $1/2$ or at most
$(\log n)^{-1/2-\epsilon}$. With probability tending to one,
**the entire list** misses a pair difference between two
monotone integer instruments satisfying FC60 with $d=14$.
This includes lists at the two polynomially small densities
of the preceding proof. It does not exclude structured lists.

**How to hide an edge.** Reserve two names $u,v$ for the pair.
For each query containing both find a set of other names
which is connected and nonbipartite in a common background
graph, is contained in this query, and is contained in **no
other query**. Call it the signature of that query. The first
instrument counts induced background edges, with $u,v$
isolated. The second adds edge $uv$ and subtracts one per
induced component containing at least one whole signature.

On a sampled query the correction exactly cancels the new
edge. On the pair alone the scores differ. The correction
vanishes on bipartite induced graphs, so both instruments
are additive on cuts between independent sets. They add
over components and vanish exactly on independent sets.
Adding one vertex can increase the number of corrected
components by at most one and only if an edge is added.
This proves monotonicity.

**Sparse queries.** Split the remaining names into two
roughly equal reserves. Write $h=\lceil6\log_2 n\rceil$.
The expected number of sparse queries needing a signature
is $O(n/(\log n)^{1+2\epsilon})$. With high probability
they need $o(n)$ names at $h$ per query by Markov's inequality.
Densities below $n^{-2/3}$ give any such query with probability
$O(n^{-1/3})$. Process the others in order. Select $h$ unused
members of the first reserve from each query needing them.
Before depletion the mean available is $\Omega(n^{1/3})$,
so a binomial tail bound and a union bound suffice. On these
disjoint sets put a path with a triangle at the beginning.

To check privacy against **earlier** queries despite this
ordering, first expose just the flags at $u,v$. Whenever
the chosen query has enough unused names, take a uniformly
random $h$-subset of its available members. Conditional on
earlier choices and success this is uniform on unused names
by symmetry. With high probability each earlier query uses
at most $0.55$ of the original reserve by a binomial tail
bound. As only $o(n)$ names have been used, its share of
the unused reserve is at most $0.6$. The chance of containment
is at most $0.6^h$. Against later queries the
bound is $2^{-h}$ by independence. Both allow a union
bound over $O(n^2)$ comparisons.

**Half-density queries.** In the second reserve form disjoint
blocks of $h$ layers of five names each. Join all names within
one layer and all names between successive layers. Maximum
degree is fourteen. A given half-density query takes at least
three names in the first layer and at least one in each later
layer with probability

$$
                          \tfrac12 (31/32)^{h-1}.
$$

With $h=\lceil6\log_2 n\rceil$ this is at least $c n^{-0.28}$.
Across $\Omega(n/\log n)$ independent blocks each such query
succeeds somewhere with high probability, simultaneously
for all queries. Use all its selected names in the first
successful block as its signature. They are connected and
contain a triangle. The signature depends only on that query
in this reserve, so another query contains it with probability
at most $2^{-h}$. A union bound proves the claim. Both reserve
constructions use only disjoint background components.

## What is still open?

[FC63](hidden-degrees.md#can-all-queries-be-chosen-in-advance)
asks for a **single** deterministic list of linear size for
all FC60 instruments. FC67 excludes one sampling strategy.
It cannot exclude dependence between the queries, for example
a list containing deliberate comparisons of nested sets.

For a simple general upper bound, $O_d(n\log n)$ fixed queries
suffice. For each vertex $v$ compare $D$ and $D\cup\{v\}$
on $O_d(\log n)$ half-density sets of the other names. Take
a list realizing every pattern on up to $4d+2$ names, which
exists by a union bound. If two candidate graphs disagree
at $uv$, some test contains $u$ and avoids all other neighbors
of $u,v$ in both graphs. The increments then give the two
different pair scores, independently of the rest of the
instrument. Can comparisons like these be shared across
vertices without knowing which tests to group?

If changing one name costs one move, [FC72–74](moving-tests.md)
give the fixed-walk price $\Theta(n\log n)$ even for a binary
decision on four unknown active names. They separate the
costs of motion, feedback and taking readings. FC63 permits
arbitrary jumps between queries.
