# When motion changes the memory model

This follows up on [the ladder](LADDER.md). All claims here are for
finite executions with ordinary reads and writes, values identifying
their writers, local forwarding and the specified landing order.

| Assumption | Result |
|---|---|
| Arbitrary nonnegative per-operation delays, FIFO within each thread, location and kind | The read-before-write test in the ladder is exact |
| Threads and locations may move below signal speed in an arbitrary geodesic metric space | The two maximal-speed rules are exact. A single reachability computation suffices |
| Threads may move and each location travels with its only writer | Exactly release-acquire (RA) in the read/write fragment |
| Fixed metric table, locations may be separate from writers | Agrees with the moving model through seven operations by finite reduction and enumeration. Eight separate them |
| Fixed table, locations at their only writers | Contained in RA. They first differ at [nine operations](#nine-and-twelve-are-minimal) if delays are symmetric, and at twelve if they may depend on the direction |

The embedding below constructs a space for a **single execution**.
It can be a network with branching paths. No claim is made that a given
Euclidean dimension, or a single space and schedule chosen before all
tests, realizes all allowed outcomes.

## Eliminate forwarding choices

Use $T_e$ for an issue event and $M_e$ for its effective point at the
location, a landing for a write and a view for a read. Let $po$ be
thread order, $mo$ the order of landings at each location, $rf$ the
write-to-read edges, $rfe$ those between different threads, and $fr$
the edges from a read to all writes later than its source in $mo$.
An initial read has $fr$ edges to every write at its location.
Coherence means that each location in isolation is sequentially
consistent, equivalently that $po$ restricted to each location together
with $mo,rf,fr$ is acyclic.

Coherence is necessary. At one thread and location, both the last
write in view and the last prior own write move monotonically forward
in landing order. A read returns the later of the two. A subsequent
own write must land after both. Breaking ties between reads of the
same version in program order gives the required serialization.

**Observation.** Given coherence, FIFO and the issue/landing timing
rules, the only additional effective-time comparisons needed for reads
are $rfe$ (weak) and $fr$ (strict). For an external source all prior
own writes precede the source in $mo$, so they are already in view.
For an own source coherence makes it the latest prior own write.
If it is still pending it wins, and otherwise $fr$ prevents any later
write from being in view. An initial read has no prior own write.
Conversely even a forwarded read is before all later landings in its
view. This removes the case split in the original solver.

## Arbitrary delays

Put the above comparisons and $mo$ on the effective points. Add FIFO
on the effective points for the same thread, location and kind, and
$po$ on issues. Add $T_w\le M_w$ for writes and $M_r\le T_r$ for reads.
Eliminating issue nodes simply replaces every excursion through them
by $M_r<M_w$ for a read before a write on that thread. The remaining
graph has exactly the edges in the ladder's free-delay test. A cycle
must contain a strict edge, since weak read-to-read FIFO edges alone
respect program order and $rfe$ ends in a read. Conversely an acyclic
graph admits a strict topological numbering, including the issue nodes.
Take the differences for the delays. This proves both directions.

## Maximal speed with motion

Build a graph $G$ containing only issues and **write** landings. Use

- $po$ on issues and $mo$ on landings,
- $T_w\to M_w$ for each write,
- $M_w\to T_r$ for each external read of $w$.

**Criterion.** In addition to coherence require the following.

1. $G$ is acyclic.
2. If $v$ is earlier than $w$ in landing order, $T_w$ cannot reach $M_v$.
3. If $r$ misses $v$ (an $fr$ edge), $M_v$ cannot reach $T_r$.

These are necessary for first arrival at a location and for a read to
see the latest point that can signal to it. A directed cycle would
contain strict local progress. Own reads remain covered by forwarding.

**Why the ladder rules imply the criterion.** Paths between landings in
$G$ reduce to $mo$ and segments comprising $rfe$ followed by a
read-before-write step. Thus a cycle violates the base ordering.
In a violation of 2 a path starting at $T_w$ must either use its own
landing, already impossible by acyclicity, or leave the thread via a
later write $w'$. The first rule in the ladder forces $M_w\le M_v$.
In a violation of 3 the path enters the last thread through an external
read $r'$ no later than $r$. If it is $r$ itself the source is already
at least $v$. Otherwise the second rule forces $M_v\le M_r$.
Both contradictions use a strict edge in the reverse direction.

**Constructing a world.** Give the $N$ vertices times in topological
order separated by at least $2N+1$. Make an undirected network with
an edge for each graph edge. Its length is the positive time difference
minus one, except on $T_w\to M_w$, where it is the full difference.
Join disconnected components by edges longer than the whole time span.
Use the shortest-path distance on the network, including edge interiors.

A directed path fits within its time budget. A simple path going
backwards even once pays at least twice one time gap in excess of
the net time, while saving at most $N-1$ from shortened edges. Thus
a signal can get from an earlier vertex to a later one exactly for
the prescribed reachability. Moreover, $T_w\to M_w$ is the only
directed path between those endpoints. An alternative must enter
$M_w$ from a prior landing, contrary to 2. Hence that edge takes
exactly the available time.

Run each thread along shortest paths between consecutive issue
vertices, and each location between consecutive landings. They have
strict slack, so their speeds are less than one. Keep them stationary
beyond the marked times. Locations with no writes can stay anywhere.
The exact distance to $M_w$ prevents reception at any earlier point
on the same subluminal trajectory, by the triangle inequality.
At a read, $rfe$ ensures receipt of the requested external write
and 3 excludes all later ones. Taking the latest available location
point gives a view, and the forwarding observation gives the answer.

Such a world satisfies both closure rules by causality. In particular
if the later write's landing reaches a point at the earlier write's
location, the earlier issue reaches it too. The read rule follows by
following the thread forward from the earlier read. This completes the
equivalence with the fixed point and the first-arrival interpretation.
The construction allows the storage locations themselves to move.

## When the only writer carries the location

Use the [RA/SRA terminology](https://plv.mpi-sws.org/sra/) in the
restricted sense of the ladder checker. Let $hb$ be the transitive
closure of $po\cup rf$, and $eco$ that of $mo\cup rf\cup fr$.
RA requires acyclic $hb$ and no $hb$ edge reversed by $eco$.

With one writer per location, this is equivalent to coherence, acyclic
$hb$ and no missed write $w$ with $w\mathrel{hb}r$. Indeed write
order follows the writer's program order. A read before another
operation in $hb$ carries its source into that operation's causal past.
Thus an inversion of versions at the same location either misses such
a write or gives an $hb$ cycle. A read followed by its own source in
$hb$ also gives a cycle. Conversely RA gives coherence by sorting
operations at each location by version, putting the write first and
ordering tied reads by thread order.

In a physical execution $hb$ is causal, and the signal from a writer
travelling with its register reaches any read in its causal future.
For sufficiency use the same network construction on $hb$ alone, with
every edge shortened. The write happens at its issue. Every read gets
its source and no later version. This proves the moving equivalence.

Two related inclusions hold with **arbitrary numbers of writers**.

- Strong RA adds acyclicity of $hb\cup mo$ and implies the free-delay
  criterion. In any proposed free-delay cycle contract runs from one
  write to the next. A run through reads starts with $rfe$ and continues
  through same-thread reads at one location. If it ends by program
  order it gives $hb$. If it ends by $fr$ it gives $mo$ by coherence.
- In a moving world, adding the condition that no $hb$-prior write
  is missed implies RA. Paths of $hb$ lift to paths on issues in $G$,
  since internal reads-from already follow program order. Same-location
  writes ordered by $hb$ must land in that order by criterion 2.
  A read's source precedes any $hb$ successor of the read. These facts
  exclude the same version inversions as above.

## Why seven is the last size with no advantage from motion

Here locations can be distinct from their writers. This result uses
a finite search after the following reduction.

For fixed distances, put $s_e=d(i,x)$ on a write and $s_e=-d(i,x)$
on a read. In effective times a program-order edge $a\to b$ has
strict lower bound $s_b-s_a$. The $mo,rfe,fr$ edges have bound zero.
One can take **all** bounds strict, since a cycle of weak $rfe$ edges
alone is impossible. By the forwarding observation this is exact for
a coherent execution. Thus only simple cycles in the graph of
$po,mo,rfe,fr$ matter. Each must have negative weight. This follows
by summation and, conversely, by adding a tiny positive slack to each
edge and using longest path weights.

Take a smallest moving execution that fails for every fixed table.

1. A location used by one thread alone can be deleted. Its answers
   follow local order for any schedule, so its operations can always
   be reinserted in open time gaps. Locations without writes likewise
   impose no constraints.
2. Each cyclic strongly connected component must contain at least four
   operations. A cycle cannot stay at one location, by coherence.
   A simple cycle must have at least two stretches of location edges
   separated by thread edges, since a single stretch between two
   operations of one thread cannot reverse their program order.
   Thus at most one cyclic component exists through seven operations.
3. Retain just that component, restricting both orders. If a retained
   read loses its source, mark it initial. No retained write at that
   location could precede the lost source in landing order, since it
   would have a path through the source back into the component.
   The resulting execution is still moving-realizable by deletion,
   and preserves all internal comparison edges. Every metric table
   on the surviving threads and locations extends to the rest by
   placing missing points sufficiently far away. Thus a smallest
   failure is strongly connected.
4. There must be two threads of length at least two. With just one,
   any excursion from it through singleton threads stays at a single
   location and cannot reverse its order. Each used location has at
   least two operations on nonsingleton threads. Otherwise its edges
   could connect to the rest through at most one vertex, preventing
   any simple cycle through another event there. Singleton threads
   must be writes, since a singleton read can always be inserted at
   its requested view. A singleton write must have both an incoming
   and an outgoing location edge.

[seven_check.py](seven_check.py) lists thread-length partitions, names
locations by first occurrence, and orders singleton threads by location.
For each location separately it enumerates operation kinds, sources
and landing orders and keeps the coherent choices. It takes their
product and applies the connectivity and motion tests. Some equivalent
labellings remain.

| Operations | Connected candidates | Moving | Fixed tables replayed | Single-writer RA among candidates |
|---:|---:|---:|---:|---:|
| 4 | 9 | 6 | 6 | 1 |
| 5 | 60 | 39 | 39 | 5 |
| 6 | 1,225 | 735 | 735 | 50 |
| 7 | 13,139 | 7,429 | 7,429 | 273 |

For the fixed tables the search solves 1,643 distinct rational systems
after caching equal sets of cycle inequalities. It imposes positive
distances and $d_{ix}\le d_{iy}+d_{jy}+d_{jx}$. These inequalities are
sufficient for a metric extension by shortest paths on the bipartite
graph, since they shorten every odd path of length at least three.
It then constructs strict issue times with integer arithmetic and
checks actual reads and landing orders by replay. The last column is
also checked with the separate fixed broadcast solver.

### Eight operations with two fixed locations

Put $x$ at 0 and $y$ at 10. In the first round both threads are at 10.
At times 0 and 1 the writer issues $x=1$ then $y=1$. At 2 and 3 the
reader gets $y=1$ then $x=0$. Both move to 0. At 100 and 101 the writer
issues $y=2$ then $x=2$. At 102 and 103 the reader gets $x=2$ then
$y=1$. This realizes the ladder's two message-passing rounds.

For a fixed table, writing at A and reading at B, the first round needs
$\omega_{Ay}+\rho_{By}<\omega_{Ax}+\rho_{Bx}$. The second requires the
opposite, even without symmetry. Thus the boundary is eight, including
for the intermediate physical model where the threads alone may move.

### Twelve operations separate fixed broadcast from RA

Keep $x$ and its writer A at 0, and $y$ and its writer B at 10.
They set their own registers to 1 at time 0 and to 2 at time 100.

| Reader | At 2, 3 | At 102, 103 |
|---|---|---|
| C | at 0, reads $x=1,y=0$ | at 10, reads $y=2,x=1$ |
| D | at 10, reads $y=1,x=0$ | at 0, reads $x=2,y=1$ |

The readers change places between rounds at speed below one. These
reads satisfy RA. For arbitrary fixed directed delays from each writer
to each reader, the first round forces

$$
D_{AC}+D_{BD}<D_{BC}+D_{AD}.
$$

Add the two reader inequalities to cancel the unknown write times.
The second round forces the reverse. Thus even fixed asymmetric delays
cannot implement this execution. The eight-operation example uses two
locations belonging to one writer at different places, so it does
not bear on this question.

### Nine and twelve are minimal

With each location at its only writer there are three levels: fixed
positions with symmetric delays, fixed positions with directed delays, and
motion, which is RA. **They first separate at nine and at twelve
operations.** The [nine](MOTION.md#three-labs-that-each-hold-their-own-value)
are three labs that each see one neighbour and miss the other. Up to renaming this program
and its mirror image are the only ones of that size.

*Lower bounds.* Take a smallest RA execution that no fixed table produces.
Local reads of a thread's own location and locations that no other thread reads give no
constraint. An operation on no loop can be deleted, as in
[SHORT](SHORT.md#what-needs-enumeration). So the first operation of
a thread is a read of some write or a write that another thread misses,
and its last is a read that misses a write or a write that is read. A thread with a single read can
sit at that location. Of two consecutive reads of the same version one can go. At least two threads
have more than one operation.

[broadcast_search.cpp](broadcast_search.cpp) lists all executions with these properties.
Landing orders are program orders here, so they add nothing. For each execution it looks for a
table that obeys the triangle inequality, and for issue times, all in integers.

| Operations | RA executions | No symmetric table found | No directed table found |
|---:|---:|---:|---:|
| 4 | 1 | 0 | 0 |
| 5 | 3 | 0 | 0 |
| 6 | 32 | 0 | 0 |
| 7 | 135 | 0 | 0 |
| 8 | 1,536 | 0 | 0 |
| 9 | 11,114 | 2 | 0 |
| 10 | 125,384 | | 0 |
| 11 | 1,176,384 | | 0 |

Every table that is found is a proof. The two failures at nine are the program above and its mirror
image, which no symmetric table allows.

## Reproduction

Run from the repository root.

    .venv/bin/python -B observation/physical-memory/forward_check.py --full
    .venv/bin/python -B observation/physical-memory/seven_check.py

The [first checker](forward_check.py) compares the issue graph, both
maximal-speed formulations and the arbitrary-delay tests on 244,703
ladder executions. It constructs the signal metric for 88,331 accepted
cases and checks the single-writer characterization on 44,437 cases.
It also replays the two examples on a line and runs the search for locations at
their writers, up to ten operations or with `--full` eleven. The separate seven-operation
search uses the reduction above.
