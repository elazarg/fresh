# When can one helper input be patched into another?

[DT60](helper-cube.md#remaining-question) · [Index](../RESULTS.md#dt69) · [Finite checks](check_patches.py)

**DT69.** In the [binary replacement problem](helper-size.md),
polynomial transfer of standalone Boolean functions and polynomial
B address length suffice for every unique joint output if the
independent helper is a product of any number of the following
factors, in any combination.

* An arbitrary promise on a block with at most $2^r$ legal words,
  where $r$ is polynomial in the original cost $t$.
* The satisfying assignments of any 2-CNF formula on any number
  of bits. Unit clauses are allowed.

A probe reads one bit. There is no charge for finding strategies.
There is no bound on how many probes would be needed to identify
a whole block. An example is a separate hidden marked position in
each of exponentially many arrays, accessible only by equality
tests. Each array can itself have exponential length. A different
example has constraints $x_i\Rightarrow x_j$ for every edge of an
arbitrary directed graph. The order of the graph can be exponential
and its components need not be small.

The proof pays for **possible completions on one path**. At most
$t$ factors occur on any path. One should not expand the entire
space of legal helper words when counting progress.

## A sufficient condition on partial assignments

Take a depth-$t$ source tree with leaves of unique output colors.
Write $Z$ for the nonempty helper promise. A pattern $P$ fixes
some helper bits. Write $z[P]$ for overwriting just those bits.
A pattern is usable here if it is extendible in $Z$ and

$$
                   z[P]\in Z\qquad\text{for every }z\in Z.
$$

For each reachable leaf, refine its helper requirements into
patterns extending them, covering **every** legal word at that leaf.
Keep its projected device label set $S_i$ and color on each
refinement. Duplicates are harmless. Let $M$ be the total number
of these records.

We need $\log_2 M$ polynomial in $t$ and the base construction
below for every no-split distribution. We do not
charge for the length of a single pattern. Even the overwrite
condition can be weakened to require that every set of at most
$2t$ coordinates of $z[P]$ has a legal witness.

Call a string with this last property locally legal. Overwriting a
locally legal string with any one of these patterns again gives
a locally legal string. For a test on at most $2t$ coordinates,
first choose a legal witness there and then apply the pattern to
that witness. This permits arbitrary sequences of overwrites.
The source computes a unique function even when frozen at a
locally legal string. Every path has a witness, and two paths
on private representations of the same label have a **common**
witness by taking the union of their helper probes. This is
the [DT64 majority argument](helper-size.md#agreement-on-a-fictitious-input).

## Getting patterns from promises

For an arbitrary small block touched by a leaf, branch into every
legal completion of the block consistent with that path. Specify
the whole completed block. Leave untouched blocks empty.

For a 2-CNF factor, take the literals fixed on the path and add
every literal forced by them under the formula. This single
pattern works. If overwriting a satisfying assignment were to
falsify a clause, some literal in it was changed to false. Thus
the other literal must be true in every legal completion of the
path. The pattern has already set it to true. A unit clause is
even simpler. All original legal completions obey the pattern.

Products preserve overwriting. At most $t$ small blocks need to
be completed and there are at most $2^t$ leaves, so
$M\le 2^{t(1+r)}$. This proves the stated reduction to patterns.
The familiar characterization of 2-CNF relations by majority is
reviewed by [Gopalan et al.](https://users.soe.ucsc.edu/~kolaitis/bio11/papers11/siamjc09.pdf#page=5).
The direct clause argument here uses only the definitions.

## Buying information from either side

Keep the actual B and helper transcripts. Retain records with a
possible B label in $S_i$ and a legal word satisfying both their
pattern and the helper transcript. At least one retained record
covers the actual input. Stop when their colors agree.

Use the [DT67 encoding and parameters](helper-cube.md#dt67--standalone-bits-already-suffice).
Specifically, $k=4(t+1)$, the standalone source budget is
$u=t(1+k)$, B addresses have length at most $L$ in a fixed-length
encoding, and $p$ bounds the B cost of any Boolean function of
A cost at most $u$. Choose a polynomially large power of two $m$
with

$$
 b=p(t+k(\lceil\log_2(m+1)\rceil+t)),\quad
 D=1+b(L+1),\qquad m\ge64(D+t+1).
$$

Split the remaining colors into two nonempty sides. Give each
side mass $1/2$ uniformly over its records. Put
$\alpha=1/(4mt^2)$. The mass of a literal counts **only patterns
explicitly setting it**.

* If both values of some bit have mass at least $\alpha$, read
  that bit of the actual helper. This discards mass at least
  $\alpha$.
* Otherwise call literals of mass greater than $2t\alpha$ heavy.
  Choose a string $z_*$ agreeing with every heavy literal and
  locally legal, as proved next. Then a random record $i$ from
  the distribution changes any given coordinate of $z_*$ under
  its overwrite with probability at most $2t\alpha$.

**Building the base on small blocks.** If the total record mass
touching a block is at most $2t\alpha$, use an arbitrary legal word
there. Otherwise take coordinate majorities among the touching
records. They all fix the entire block. For every coordinate the
opposing mass is less than $\alpha$ by the no-split condition.
For any $2t$ coordinates their combined exceptions cannot exhaust
the touching records. Thus some legal word realizes those
majorities together. This covers every heavy literal on the block.
The whole majority word may be illegal.

**Building the base on 2-CNF factors.** Two incompatible heavy
literals cannot occur. Indeed any pattern fixing the first would
also fix the negation of the second by closure. This contradicts
the no-split condition at the second literal. Each heavy literal
is individually possible. Pairwise consistency suffices here.
For a set of at least three such literals, take satisfying
assignments realizing all but the first, all but the second and
all but the third by induction. Their coordinate majority realizes
the whole set and satisfies each clause, since falsifying both
literals would require one of the three assignments to falsify
both. Use that legal extension. Independence of factors now gives
a locally legal $z_*$ on the product. No agreement with the actual
helper transcript is required of this fictitious input.

## Why B must eliminate many records

Draw $m$ independent records. For a sampled $i$, use the helper
string $z_i=z_*[P_i]$. For a fixed base path the probability of
touching a changed position is at most $2t^2\alpha\le 1/m$.
There is a sample list with both of the following properties.

1. On each of at most $2^t$ base paths at most $k$ sample indices
   touch a changed position.
2. For each B transcript of length at most $b$, let $V$ be its
   compatible labels. For **either side** of the color split, if
   its records with $S_i\cap V\ne\varnothing$ have mass at least
   $1/4$, more than $k$ sample indices belong to that set.

Indeed the exponential moment bounds from [DT64](helper-size.md)
give total failure probability at most
$2^t e\,2^{-k}+2^{D+1+k}(7/8)^m<1$. The second term counts
addresses and replies **across all algorithms**. Fix a good list
by finite search.

Compute the standalone function consisting of the base answer and
all sampled answers. It is unique because each string is locally
legal. On A, run the base and rerun only the at most $k$ samples
that touch that path, for cost at most $u$. On B use the sparse
encoding of the result in the definition of $b$. The transcript
of this computation alone fixes the vector, with at most $k$
sample answers differing from the base.

Look at the side opposite the base color. Every sampled record
on that side meeting the transcript's label set forces a different
answer at its sampled position. The overwritten helper satisfies
its path and the projected label admits a private witness for
that path. By property 2 less than $1/4$ of total mass on that
side can still meet the B label set. We have discarded more
than $1/4$ of total mass.

## Termination and limits

Each step removes at least an $\alpha$ fraction of the records
on one side. To keep a single potential, give a most numerous
color its own side if it has more than half the records.
Otherwise accumulate colors until reaching one quarter, so
both sides have at least a quarter. In the first case a small
minority could switch identities later. Instead count **unordered
pairs of retained records of different colors**. If a step
removes a fraction $\alpha$ of either side, it removes that
fraction of cross-side pairs. When one color is a majority,
cross-side pairs account for at least half the different-color
pairs. In the balanced case they account for at least $3/8$
since there are at most $M_{\rm live}^2/2$ pairs in total.
The integer potential starts at most $M^2$ and vanishes in
$O(\alpha^{-1}\log(2M))$ steps. Each step costs at most $1+b$.

The proof also works if a product promise is a **relaxation**
on which the completed source still determines a unique answer.
[DT68](conflict-core.md) describes how to test this by pairs
of paths. A counterexample to DT60 must evade such relaxations.

Even an easy-to-evaluate constraint can defeat the overwrite
argument. On the even-parity promise, fixing a nonempty proper
subset of coordinates by overwrite can change the parity of a
legal word. Pick one coordinate inside and one outside and flip
both before overwriting. Thus only whole words work as nonempty
universally legal patterns. When the parity spans more than $2t$
positions, local legality alone repairs this issue. The next
case to test is a connected system of **short, overlapping**
parity equations with many independent variables.
