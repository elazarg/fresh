# How short can a motion test be?

The cost is the total number of ordinary reads and writes. Each thread
and cell stays on one of the available lines. Several can share a line.
The tester sees only the returned values. Cells start at zero and a
thread forwards its own pending writes as in [FORWARD](FORWARD.md).

| Observation | Operations | Status |
|---|---:|---|
| Three bodies after distinct passes, last passer faster relative to the middle one | 8 | Minimum |
| Same, last passer equally fast or slower | 11 | Minimum |
| Same second case, if the landing order is given too | 9 | Minimum |
| At least three legs between two separated lines, or at least four | 7 each | Minimum |
| A third body receding from a pair at rest faster than one third of signal speed, watched after its pass | 14 | Upper bound |

The minima use finite exhaustive checks after the reductions below.
The first two rows exclude every stationary **directed distance**
table of any size. The triangle inequality matters. With unrelated
fixed delays for reads and writes, both the 11-operation outcome and
the [20-operation example](NETWORKS.md) are possible. The longer
construction tests the order of two specified round trips in general.

The small programs share an idea. A write followed by a read of
another thread's value **on the same cell** can force a whole round
trip. The other write must land after the reader's own write, or
forwarding and coherence prevent the read. The 11 and 14 are the
first two members of [one family](#one-program-for-a-route-comparison).
On a line the 11 compares two round trips in opposite orders and the
14 adds one more round trip on one side of that comparison.

The tests for the shape of space are longer. [COMPACT.md](COMPACT.md) shortens those.

## After two passes

Use [the post-pass experiment](ECHOES.md#statements), with the
observer of middle velocity called $A$. It passes $B$ first and $C$
last. Let $b,c>1$ be their echo factors relative to $A$. A relative
speed $v$ in signal units has factor $(1+v)/(1-v)$.

Normalize all clocks by outgoing flashes of $A$. Measure from the
last pass, with all three normalized clocks ranging over $t>0$.
This is the window used by **free_flight** in [echo_check.py](echo_check.py).
In its null coordinates $A$ passes $B$ at 0 and $C$ at 1. The clock
is $(u-1)/(b-1)$ on $A,B$ and $(v-1)/(b-1)$ on $C$, where $u,v$ here
are null coordinates. A signal to a different line arrives by the map
of its sender,

$$
A:\ t,\qquad B:\ P(t)=bt+1,\qquad C:\ Q(t)=ct.
$$

On the same line the map is the identity. A nonpositive inverse
reading means no signal from the watched interval has arrived.
This window matters. [PASSES](PASSES.md) studies watching through the passes.

### When the later passer is faster

If $c>b$, the round trips $P,Q$ switch order at $t=1/(c-b)$.
Put both threads on $A$, cell $x$ on $B$, cell $y$ on $C$.
Run [message passing twice](FORWARD.md#eight-operations-with-two-fixed-locations),
first before the crossing and then sufficiently far after it.
Here and below a column is a thread, read downwards. Table rows
impose no order between threads.

| Writer | Reader |
|---|---|
| write x = 1 | read y = 1 |
| write y = 1 | read x = 0 |
| write y = 2 | read x = 2 |
| write x = 2 | read y = 1 |

Issue each pair of writes close enough together and perform the
corresponding reads in the gap between returns. No fixed table can
reverse the two route delays. The [seven-operation bound](FORWARD.md#why-seven-is-the-last-size-with-no-advantage-from-motion)
rules out a shorter program.

### Eleven operations at any two speeds

This is the proposed 11-operation test with a smaller alphabet.
Cell $x$ uses three values including the initial value. Cell $y$ is a bit.

| Helper | U | V |
|---|---|---|
| write x = 1 | read x = 1 | write y = 1 |
| | write x = 2 | read x = 0 |
| | write x = 2 | read x = 2 |
| | write y = 0 | write x = 0 |
| | read y = 1 | read x = 2 |

**What the last two reads buy.** V's first 2 must come from U's first
write of 2. V then writes 0. To see 2 again, a fresh 2 must land after
that 0. Likewise U's write of 0 to $y$ must land before V's 1.
V's first read of 0 precedes its own write to $x$, so it sees the
initial value. Thus these two final reads force the orders that would
otherwise be hidden. With landing orders supplied, omit both final
reads to obtain the nine-operation witness.

**Why stationary delays fail.** Let $u_0,\ldots,u_3$ and
$v_0,\ldots,v_3$ be the first four issue times of U and V. Let
$z$ be the helper's landing on $x$. Denote the directed delays
to $x$ by $w_U,w_V$, those from $x$ by $r_U,r_V$, and those to
$y$ by $f_U,f_V$. The reads and forced landing orders give

$$
v_0<v_1<z+r_V,\quad z+r_U\le u_0<u_1,\quad
u_1+w_U+r_V\le v_2<v_3,
$$
$$
v_3+w_V<u_2+w_U,\qquad u_2<u_3,\qquad
u_3+f_U<v_0+f_V.
$$

Hence $u_2>v_0+r_U+w_V$ and $f_V>w_V+r_U+f_U$.
The route from V to $y$ via $x$ and U would beat a direct signal.

**Why motion succeeds.** Put the helper and $x$ on $A$, U and
$y$ on $C$, and V on $B$. With $h=(c-1)/(8bc+4b+4c)$ take

$$
(v_0,v_1,z,u_0,u_1)=h(1,2,3,4,5),\qquad
(v_2,v_3)=Q(u_1)+h(1,2),
$$
$$
(u_2,u_3)=P(v_3)/c+h(1,2).
$$

Here adding a scalar to a pair adds it to both coordinates.
The $x$ landings occur at $z,Q(u_1),P(v_3),Q(u_2)$ in that order.
The $y$ landings occur at $u_3<P(v_0)$ because
$(4bc+2b+2c)h<c-1$. Read $y$ finally at $P(v_0)+h$ and $x$ at
$Q(u_2)+h$. The schedule works however close the two speeds are to
zero. It uses the freedom to work arbitrarily near the last pass.

## Why ten cannot work when the later passer is no faster

Assume $b\ge c>1$. Tag every write uniquely and refine the returned
values to the tags of the actual sources in one moving realization.
Any stationary realization of those tags also realizes the original
values. Landing ranks are convenient names for the tags in the search.
Keeping the names never requires a second realization to keep their
landing order unless we explicitly test a **full execution**.

### What needs enumeration

Start with a shortest separating outcome. A thread-final write must
be read. Otherwise remove it and, in any stationary replay, restore
it sufficiently late. This observation applies to outcomes only.

The chosen moving execution fails stationary replay even if the
landing order is specified. Reduce it while retaining that failure.
Use the graph of thread order, landing order, external reads-from
and from-read edges in [FORWARD](FORWARD.md#eliminate-forwarding-choices).

* Delete an operation on no directed cycle and run the remaining
  schedule, updating the sources of reads whose write was lost.
  All original cycles survive. Reads retaining a source keep it.
  A read losing its source still misses all originally later writes.
  So every original cycle inequality remains necessary. Stationary
  replay of the reduced execution would satisfy all the original
  cycle inequalities, which suffice for replay of the original.
* Remove a cell used by one thread. It can always be restored on
  that thread in the open gaps of a stationary schedule. Cells with
  no writes are likewise dispensable.
* Repeat until every operation is on a cycle and every cell is shared.
  **Keep separate cyclic components.** Two four-operation cycles can
  demand incompatible inequalities on the same delays.
* A cycle needs at least two thread stretches, on at least two
  nonsingleton threads. With only one such thread every excursion
  stays on one cell and goes forward in that thread by coherence.
  Each cell needs at least two operations on nonsingleton threads.
  A simple cycle entering and leaving its cell edges must switch
  back to thread order at a different operation. A singleton read
  cannot be essential, as its thread can sit on the cell and read
  between landings. Delete such reads as well and repeat the reduction.

The C++ generator orders thread lengths, names cells by first use
and sorts the cell strings of equal-length threads. A lexicographically
least relabelling satisfies both conventions. On each cell, merge the
local thread orders, choosing reads or writes. Each read sees the last
write in this merge or the initial value. This generates all coherent
choices, including forwarded reads. Sort tied reads by index and order
singleton writers of the same cell by landing rank. Those permutations
cannot change a verdict. Discard a head without an incoming cell edge
and a tail without an outgoing one. Only at size ten require every
thread-final write to be read, since no operation could have been
deleted at that size.

### Two inexpensive filters

First apply the [moving graph criterion](FORWARD.md#maximal-speed-with-motion).
Then try to replay the full execution on a stationary table.
In effective times a thread edge $i\to j$ costs $s_j-s_i$, where
$s$ is the outgoing delay on a write and minus the return delay on
a read. The cell edges cost zero. Every cycle sum must be negative.
Contract consecutive edges of the same kind. Only simple alternating
cycles between the two transitive closures need enumeration.

One variable per **used directed channel** suffices. Require
nonnegative delays, each no longer than every alternative simple
path on these channels. This is exact by shortest-path completion,
adding sufficiently long missing edges for connectivity. Scale all
negative cycle bounds to at most $-1$. The solver tries the uniform
table first and then uses integer pivots. Every reported success is
checked by shortest paths and an independent issue-time schedule
on the original edges. Thus a missed cycle cannot give a spurious
success. Python checks each reported failure again with Z3.

| Size | Layouts | Local products | All vertices cyclic | Moving graph passes | Stationary failures | Survive speed filter |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 2 | 9 | 9 | 6 | 0 | 0 |
| 5 | 10 | 60 | 60 | 39 | 0 | 0 |
| 6 | 71 | 945 | 945 | 559 | 0 | 0 |
| 7 | 343 | 9,627 | 9,627 | 5,339 | 0 | 0 |
| 8 | 2,240 | 184,661 | 184,661 | 93,265 | 3 | 0 |
| 9 | 13,174 | 2,916,392 | 2,899,706 | 1,359,572 | 38 | 2 |
| 10 | 89,580 | 14,354,361 | 14,059,972 | 6,398,695 | 402 | 2 |

### A single check for a continuum of speeds

For every assignment of threads and cells to the three lines,
let $F_i$ take issue time to effective time. It is the identity,
$P,Q$ on a write, or $P^{-1},Q^{-1}$ on a read. The latter two
extend affinely to negative values for empty views. A cell edge
$i\to j$ gives an issue-time lower bound by $F_j^{-1} F_i$.
Thread edges preserve time strictly. Following a cycle from any
issue at $s>0$ must therefore give a composite strictly below $s$.

Write the composite as $r(s+D)$ with $r=(b/c)^p c^q$. A step $P$
multiplies $r$ by $b$ and adds the reciprocal of the **new** slope
to $D$. A step $P^{-1}$ subtracts the reciprocal of the **old**
slope and divides $r$ by $b$. Steps $Q^{\pm1}$ only change the slope.

If both final exponents are nonnegative, $r\ge1$. If in addition
every negative term of $D$ can be paired with a distinct positive
term with both denominator exponents no larger, $D\ge0$.
That cycle rules out the placement for **all** $b\ge c>1$.
Try every cyclic starting thread edge. This is only a sufficient
filter. Four executions remain.

### The four residual cases

The two at nine operations differ only by renaming. They are the
first nine operations of the eleven-operation witness, with the
last read omitted on each long thread. The two unread terminal
writes are U's 0 to $y$ and V's 0 to $x$. In a shortest separating
outcome each must either be followed by another operation on its
thread or be read. A read already present cannot have lost either
of these sources during deletion, since both writes survived.
With one operation to restore, the only way is
to append a read on one thread of the other's terminal write.
Both directions fail. U has already issued a later-landing write
to $x$ and V a later-landing write to $y$. Forwarding and coherence
forbid the requested source. This proves the two-operation gap
between specified orders and returned values.

The two cases at ten have no room for extra operations. Both have
a stationary replay when landing order is hidden. The checker tries
alternative orders with the same read tags and replays successful
schedules. In the case with two threads, change the order of cell
a from 1234 to 2134. In the case with three threads, change the
order of cell b from 123 to 132. Leave the other cell unchanged.

## Seven operations for the horizon comparison

Use the two never-coincident lines of [HORIZONS, Theorem 3](HORIZONS.md#statements).
Both tests use only two bits. In both, U writes to $x$ and then $y$,
and V sees the second write but misses the first. On different lines
the two routes, via either cell, take one direct leg. So U and V must
share a line, with $y$ local and $x$ remote. The programs use this
forced placement to count legs.

**Three legs.** This replaces the 12-operation test for an inertial
and a uniformly accelerated observer, who allow at most two legs.

| Helper | U | V |
|---|---|---|
| write x = 1 | read x = 1 | read y = 1 |
| | write x = 0 | read x = 0 |
| | write x = 1 | |
| | write y = 1 | |

U's first read sees the helper. V must have that 1 in view by its
last read, since the signal can pass through U and $y$. The 0 must
therefore be U's write, and U's following 1 has yet to arrive.
This proves the placement above and forces three legs,
$x\to U\to x\to V$. Conversely put the helper on $x$, let U read
its 1 after the first leg and send the 0 back. Send the next 1 and
write $y$ a little later. V reads $y$ locally, then reads $x$ in
the gap between the returning 0 and 1. Strict gaps fit whenever
three legs do, by continuity on open intervals.

**Four legs.**

| U | V |
|---|---|
| write x = 1 | read y = 1 |
| write y = 1 | read x = 0 |
| read x = 0 | read x = 1 |
| | write x = 0 |

V misses and then sees U's 1. U can get 0 only after V overwrites
that 1, since U would otherwise forward its own 1. The two hits
force $U\to x\to V\to x\to U$. Conversely issue the first two
writes and the first two reads close together at the start, then
follow the two round trips with small gaps.

With fresh tags this gives a family. For even $n\ge2$, start with
the first two writes and first three reads of the four-leg program.
Each further write to $x$ followed by a read of its tag on the other
thread adds two legs. For odd $n\ge3$, insert such exchanges between
the helper's 1 being read and the final three-leg program's write
of 0, swapping U and V as needed so the last receiver plays U.
Each echo must finish before the next starts. The cost is $n+3$
operations for even $n$ and $n+4$ for odd $n$.

**Lower bound.** Test the representative windows of lengths 3 and
2 from the same start, with unit delay. Sequentially consistent
outcomes fit on one line. Delete private cells and read-only cells,
which can be restored in open gaps. Write-only cells are irrelevant
to read values. Enumerate all remaining coherent nonsequential
executions, including singleton readers and noncyclic operations.
With at most one nonsingleton thread every coherent execution is
sequentially consistent, by merging the local orders along it.

For each placement use the strict issue-time bounds with integral
delays multiplied by $n+1$ and one unit of slack per edge. This
decides unlimited feasibility since a simple cycle has at most $n$
edges. Try the earliest positive schedule with either line assigned
the longer window. Whenever it fits, the reads still work after
truncation. A landing beyond a window was out of view of every
retained read, and own forwarding still works. The code requires
a bounded replay for **every** unlimited success up to placement.
These windows allow two legs from one side and one from the other,
just like the inertial and accelerated pair. Thus even the unlimited
pair has no extra outcome through size six. By inclusion the bound
applies to both the three-leg and the four-leg thresholds.

| Size | Replayed within the windows | Impossible even without windows |
|---:|---:|---:|
| 4 | 3 | 1 |
| 5 | 79 | 37 |
| 6 | 2,595 | 1,371 |

## One program for a route comparison

The helper writes 1 to $x$. Use $m\ge1$ and these two threads.

| U | V |
|---|---|
| write y = 1 | read x = 1 |
| read x = 0 | write x = 2, repeated $m+1$ times |
| read x = 2 | write y = 0 |
| repeat (write x = 0, read x = 2) $m$ times | read y = 1 |

The cost is $3m+8$ operations on a three-valued cell and a bit.
For $m=1$ this is exactly the eleven above, **with U and V exchanged**.

**Claim.** Fix the lines of $X$ (the cell $x$), U and V. Let $P,Q$
be the echoes of $X$ via U and V respectively, and $T$ the return
from $X$ via U then V. With the helper and $y$ free, this outcome
is possible exactly when, for some flash time $s$ on $X$,

$$
P^m(Q(s)) < T(s) \le Q(P(s)).
$$

The second inequality always holds by the relay inequality. Assume
signals arrive, as for the post-pass maps here. The proof needs
continuity and open clock intervals, with no inverse before a
line starts.

**Necessity.** Start at the landing $s$ of the helper's 1. V sees
it, then sends $m+1$ writes of 2. Between consecutive reads of 2,
U writes 0. By forwarding each read needs a different write of 2
from V, in order. The first 2 lands after $Q(s)$. Between each two
such landings there must be time for a signal to go to U and back,
since U's 0 must land before the next 2. The last 2 therefore
lands after $P^m(Q(s))$.

U's first 0 on $x$ is initial, so U writes 1 to $y$ before the
flash from $s$ reaches U. This 1 must land after V's 0 on $y$.
Thus a direct signal from U at its write cannot yet have reached V
by V's write, whatever the position of $y$. V sent the last 2 even
earlier. Its landing precedes $T(s)$.

**Sufficiency.** Put the helper on $X$ and $y$ with V. Issue U's
first two operations just before the flash reaches U. Have V read
and send the first 2 just after the flash reaches V. After each
landing of 2, let U see it and send 0 immediately, with small
positive gaps, stopping at the final read. Time V's next 2 to land
just after each such 0. The last
2 can land arbitrarily close to $P^m(Q(s))$ from above. The 1 on
$y$, when relayed from V to $X$, would arrive arbitrarily close to
$T(s)$ from below. The strict gap leaves room for V to write 0
locally after sending its last 2 and before seeing the 1. Finish
both reads. All the intermediate targets for V's landings are in
range because its first 2 already landed and all later times on
$X$ are reachable.

**On a line.** Coincident roles cannot work. If $X$ is outer,
$T$ is the far echo, which the sequence of echoes cannot beat.
Thus $X$ must be in the middle, and then $T=Q\circ P$ by
[ECHOES, Proposition 2](ECHOES.md#statements). For $m=1$ this is
exactly the comparison of the two orders. Here the lines must stay
in fixed spatial order. In the post-pass clocks
above, $P(Q(s))=bc s+1$ and $Q(P(s))=bc s+c$ when U passed
first. Exchanging the two roles reverses the inequality. So every
successful placement identifies the middle and the order of the
passes. With unnamed lines the observed result alone does not
assign external names to the roles. The checker tries all 27 placements
of $X$, U, V with the helper and $y$ left free in each of four examples.

## Fourteen operations for the speed threshold

Two observers are at rest and a third recedes on the same line,
watched after the last pass. Use the clocks of
[ECHOES, Theorem 3](ECHOES.md#statements). Take $m=2$. For
clarity the table labels successive landings on $x$ by distinct
tags. Replace odd tags after 1 by 0 and even tags by 2 to get the
three-valued version above.

| Helper | U | V |
|---|---|---|
| write x = 1 | write y = 1 | read x = 1 |
| | read x = 0 | write x = 2 |
| | read x = 2 | write x = 4 |
| | write x = 3 | write x = 6 |
| | read x = 4 | write y = 0 |
| | write x = 5 | read y = 1 |
| | read x = 6 | |

The cell must be in the middle. With U the stationary partner,
$P(s)=s+1$ and $Q(s)=Ks$, where $K>1$ is the moving body's echo
factor. The route test gives $Ks+m<K(s+1)$, exactly $K>m$.
The reverse assignment requires $K^m(s+1)<Ks+1$, impossible.

**Sufficiency.** Put the helper on $X$ and $y$ with V. Write
$s=1$, $h=(K-2)/(10K+12)$ and
$t_2=K(s+2h),\ t_4=t_2+1+3h,\ t_6=t_4+1+3h$.
The helper issues at $s$. In the displayed program order use

$$
U:\quad s-2h,\ s-h,\ t_2+h,\ t_2+2h,\ t_4+h,\ t_4+2h,\ t_6+h,
$$
$$
V:\quad s+h,\ s+2h,\ t_4/K,\ t_6/K,\ t_6/K+h,\ s+1+h.
$$

The even tags land at $t_2,t_4,t_6$. The 1 on $y$ lands at
$s+1-2h>t_6/K+h$, after the 0. Thus the test works for every
$K>2$, or speed above one third.

**Other thresholds.** For sufficiency take $h=(K-m)/(10K+6m)$,
keep $t_2$ and set $t_{2j+2}=t_{2j}+1+3h$ for $1\le j\le m$.
Use the same schedule with the extra rounds. The last gap on $y$
is positive because $(5K+3m)h<K-m$. So the test detects exactly
$K>m$, or speed above $(m-1)/(m+1)$. Minimality is open.

## Reproduce

    .venv/bin/python -B observation/physical-memory/short_check.py
    .venv/bin/python -B observation/physical-memory/short_check.py --full

The [Python checker](short_check.py) runs the examples and the
six-operation enumeration. Full mode builds the [C++20 search](short_search.cpp)
in a temporary directory, runs through ten operations and checks
the residual cases. No generated candidate list is required.
