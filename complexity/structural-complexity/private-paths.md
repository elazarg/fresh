# Can the binary examples agree exactly?

**DT56.** Yes. With binary probes and **identical** optimal costs
for every standalone search task, an independent input can produce
the following joint costs.

| Required output | A | B |
|---|---:|---:|
| Equality in [DT52](gates.md#dt52--an-equality-test) | $\Theta(N)$ | $\Theta(N^2)$ |
| Any selected bit in [DT54](gates.md#dt54--two-permissible-outputs) | $\Theta(\log N)$ | $\Theta(N\log N)$ |

In the second row the board may permit both bits. By
[DT50](rectangle-transfer.md) the first row attains the largest
possible order of growth in source cost for a unique bit.

The idea is to charge one bit at a time for reading a proposed
strategy. We have to allow queries **anywhere** in that strategy.
Preventing jumps by fiat would change the decision tree model.

## One private path per strategy

Take any binary device A. For each finite binary decision tree of
A probes with no repeats along a path, B has a separate table with
a bit at each internal node. This is a finite menu. Conditional
on the true answer $y$, a table is legal precisely when following
its bits from the root traces a real path of A at $y$. All bits
off that path are arbitrary. Tables are independent given $y$.
A unit probe names a tree and a node, addressed by the string of
left and right turns leading there.

B can follow the table for any standalone A strategy at its exact
cost. Repeated probes in a strategy can first be removed. Conversely
A can answer **any** B probe by making the A probe written at that
node, even on a branch inconsistent with earlier replies. This
supplies legal tables, witnessed by the same A input throughout.
Hence all standalone costs are identical. To use this construction
for a lower bound we must exhibit hard legal tables simultaneously
for all the queried trees.

## The two binary sources

Use $N\ge8$. Put $m=N$ for equality and $m=\lceil\log_2 N\rceil$
for the selected bit. Use the stable-row A of the appropriate
[example](gates.md), replacing each column probe (vector probe in
the equality case) by a separate binary block of threshold $d=6m$
as in [DT53](gates.md#dt53--binary-replies). The row and reply
fit in $d$ bits. In the board case also encode the fallback as
**one** block of threshold $6N^2$, containing the whole board.
A block of threshold $d$ has $8d$ coordinates, and under a uniform
encoding of any fixed reply, any $d-1$ coordinates are independent
fair bits. Indeed the projection of the affine solution space is
surjective by DT53 and its fibers have equal size.

Build B from this binary A by the table construction above. On
the common external side encode each $k_i$ in a block of threshold
$m$. Keep the equality guesses $[x=v]$ as unit binary probes.
Thus A costs $O(m)$ by reading whole blocks. The matching lower
bound follows by answering zero for fewer than $m$ probes. Two
opposite completions remain, avoiding all guesses in the equality
case. A whole strategy table on B suffices to try all $N$ columns
on one row. One external lookup or equality test then finishes
in $O(Nm)$ probes.

## Why jumping ahead cannot save a factor

We prove that no deterministic B algorithm of cost at most
$T=\lfloor Nm/4\rfloor$ works. We can grant the algorithm direct
lookups of $k_i$ at price $m$ instead of binary reads of those
blocks. Such a lookup simulates the block by paying on its $m$-th
distinct read and extending earlier zeros. Pad the algorithm on
impossible histories so it always respects its budget.

We first generate a **provisional** transcript. At the end we
will complete it in two incompatible ways. Use a fresh row for
each table that reaches $m$ distinct queries, called its activation.
Avoid rows already assigned or looked up. There are at most
$T/m$ activations and lookups combined.

* Reply zero to equality guesses. For each external lookup use
  the reserved column for that row, choosing one if needed.
* Up to and including activation answer zero in a table. At
  activation fix its fresh row. Provisionally let all gates miss
  on that row, or let all board cells be zero. Choose independent
  uniform encodings of those logical replies, including an all-zero
  fallback board when applicable. Condition on zeros at the A
  coordinates written at the first $m$ queried nodes of the table,
  whether on or off the path. There are at most $m$ such constraints
  per block, so this is possible.
* These encodings specify a path through the submitted tree. Answer
  future queries on the path by its bits, and off the path by zero.
  Trace the **whole** provisional path privately. List each ordinary
  block when the path first reads its $6m$-th coordinate. Reserve
  $k_i$ outside the columns tested in row $i$ by the first $N-1$
  blocks of this list, or the entire list if shorter. This reservation
  can influence later probes through external lookups.

For an activated table freeze the shortest initial path segment
sufficient to settle its queried nodes. Specifically, for each
queried node address $p$, keep the common prefix of $p$ and the
provisional path, **plus the next path bit**. This includes either
the reply at the node or the turn away from it. Take the longest
of these segments. An internal address cannot strictly extend a
leaf of the same tree. Preserving the segment therefore preserves
the status of every queried node, including off-path queries.

Call a block heavy if this segment reaches its threshold. Count
ordinary heavy blocks with weight one and a heavy fallback with
weight $N$. We claim that some provisional run has total weight
**less than $N$**.

### Counting adaptive guesses

Fix a possible overall transcript and, for each activated table,
guess one queried address responsible for its longest segment.
The transcript specifies the queries since the algorithm is
deterministic. There are at most $2^T$ transcripts, encoding a
lookup in $m$ bits and a bit in one, with termination determined
by the algorithm. There are at most $T^{\lfloor T/m\rfloor}$
choices of addresses.

For a fixed guess the required path bits **before the final turn**
in each segment are a prefix of the guessed address. We do not know where this prefix ends. We can bound its
probability by specifying how much weight it must reach.

For each table and proposed integer weight $w>0$, follow its
guessed address from the root. Find the first node, up to and
including the addressed node, for which the probes so far have
heavy weight at least $w$. If none exists the event is impossible.
To reach this node the path must match the preceding address bits.
Each contributing block of threshold $d$ specifies at least $d-1$
distinct coordinates there. Even after the initial zero constraints
this costs at least $d-1-m$ independent fair bits per block, using
only subsets of size at most $d-1$ including the constraints.
This is at least $4m$ per ordinary block and $4mN$ per fallback
since $m\le N$. Hence the probability is at most $2^{-4mw}$.

If the total weight reaches $N$, distribute $N$ units among the
activated tables without exceeding their weights. There are at
most $2^{N+\lfloor T/m\rfloor}$ such weak compositions. For each
fixed transcript the activation rows and initial zero constraints
are fixed. Use independent random seeds per activation to sample
the conditioned blocks. The event of realizing this transcript
and these weights implies the specified prefix events on those
seeds. We bound the probability of the prefix events directly,
**without conditioning on the final transcript**. This also covers
any information leaked by the reserved columns.

Thus the bad probability is at most

$$
 2^T T^{\lfloor T/m\rfloor}
 2^{N+\lfloor T/m\rfloor} 2^{-4mN}<1,
$$

using $\log_2 T\le 2m$ and $m\ge3$. This argument is only for
existence of a hard input against each deterministic algorithm.

### Two actual completions

Take a run of weight below $N$. No fallback is heavy. On each
assigned row the heavy ordinary blocks form an initial part of
the list used for reservation, so their columns avoid $k_i$.
Finish any unreserved columns arbitrarily.

* For equality, prescribe a zero at every heavy test and a one
  at each reserved cell. DT52 supplies $2^N>T+1$ matching labels.
  Choose $x$ avoiding all guesses, and take either $y=x$ or a
  different matching $y$.
* For the board, set all heavy cells to zero. Set the selected
  cells all to zero or all to one.

Heavy blocks keep their replies. Each lighter block can encode
its new reply while preserving all coordinates in the frozen
segment. No other provisional coordinates need be kept. Earlier
off-path answers can simply be set to zero. In an unactivated
table even **all** queried nodes together specify fewer than
$m$ coordinates, so zeros extend at any row and either answer.
Unqueried tables are unrestricted apart from legality.

Both inputs now realize the entire transcript and force opposite
answers. This proves the lower bounds. The menus may be enormous.
The result measures binary reads, with free local work and no
bound on address length or private storage.

[Finite checks](check_rectangles.py) test the prefix accounting
and the ability to complete off-path replies.
