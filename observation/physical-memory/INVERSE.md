# How much of a shared memory can its histories reconstruct?

A positive result for the [shared-location model](LADDER.md) needs only
two threads and three locations, or three threads and two locations.
There is a counterexample with arbitrarily many threads and locations
if zero delays are allowed freely.

## What is observable

Use a fixed table of nonnegative delays. A thread $i$ at time $t$ writes
to location $x$ at effective time $t+\omega_{ix}$ or reads its state at
$t-\rho_{ix}$. A read returns the latest earlier write by its own thread
to this location if that write is still ahead of the read's view. This
is local forwarding. Otherwise it returns the latest write in the view,
including a write exactly at the view time. Landings at one location
are strictly ordered. Each thread has a strict program order.

The data consist of **all possible finite executions** with those
orders and the source of each read. We may tag writes uniquely and use
a location repeatedly. Landing order is part of the observation, even
for writes that no read returns. The theorem does not assume that
final values alone reveal this order.

**Theorem.** Suppose every round trip $u_{ix}=\omega_{ix}+\rho_{ix}$
is positive. If the table has at least two rows and two columns and
at least one dimension is at least three, two such tables give the
same data exactly when, for some $a>0$ and offsets $p_i,q_x$,

$$
\omega'_{ix}=a\omega_{ix}+q_x-p_i,\qquad
\rho'_{ix}=a\rho_{ix}+p_i-q_x.
$$

It suffices to observe experiments on subarrays of sizes $2\times3$
or $3\times2$. Each experiment can keep the role of every cell fixed,
so a given thread only writes or only reads each particular location
in that experiment. The roles can change between experiments.

In particular, if both tables are symmetric between reads and writes,
one recovers the whole table up to scale. There is no triangle
inequality assumption. With at least **three threads**, tagged read
results alone suffice, even if the landing order is hidden.

**Easy direction.** Map issue times to $at+p_i$ and effective times
to $am+q_x$. All order comparisons at the same thread or location,
including pending-write comparisons, survive.

## A reusable comparison

Fix the roles, with at least one writer per location. Use the signed
shift $s_{ix}=\omega_{ix}$ for a writer and $s_{ix}=-\rho_{ix}$ for a
reader. There is no forwarding in this subexperiment. Regard the table
as a bipartite graph on threads and locations. Traversing $i$ to $x$
has weight $s_{ix}$ and the reverse traversal has weight $-s_{ix}$.

**Walk lemma.** One can tell whether any closed walk has negative total
weight. Make a separate operation for each edge traversal. At each
thread join require the first issue to precede the next. At a location
join require the first effective point to precede the next as follows.

| First, next | Evidence required |
|---|---|
| Write, write | First precedes next in landing order |
| Write, read | Read returns this write or a later one |
| Read, write | Read returns the initial value or a strictly earlier write |
| Read, read | Add a marker write that the first misses and the second sees or passes |

The marker uses any designated writer of that location. These conditions
are a finite union of full histories. Unspecified local orders and
returned versions may be chosen freely. Write-to-read comparisons can
be weak. Every thread join is strict, so adding the inequalities gives
strict negativity.

Conversely distribute the negative of the weight as positive gaps at
all joins. Starting with any time, traverse each edge by its signed
shift and each join by its gap. This closes exactly. Insert markers
strictly inside their gaps, computing their issue times by subtracting
the write delay. Perturb operation times slightly to remove incidental
ties, preserving all gaps. Sorting the resulting times gives valid
local and landing orders. Other writes may intervene, which is why
the test accepts a later version. No fresh locations are needed.

For two closed walks $P,Q$ with a common starting point, the walk
$P^m(Q^{-1})^n$ tests $m w(P)<n w(Q)$. Reverse orientations as needed.
The signs and these rational comparisons determine the two sums up
to a common positive factor, including ties and zero. This transposes
the [clock-free delay argument](NOTES.md#what-all-untimed-tests-determine)
to reusable locations. In particular a rectangle has weight

$$
s_{ix}-s_{jx}-s_{iy}+s_{jy}.
$$

## Three columns or three rows

For **two threads** $i,j$, associate three marked numbers to each column
$x$. These are the possible differences $s_{ix}-s_{jx}$.

| Roles at $x$ | Number |
|---|---|
| Both write | $g_x=\omega_{ix}-\omega_{jx}$ |
| $i$ writes and $j$ reads | $g_x+u_{jx}$ |
| $i$ reads and $j$ writes | $g_x-u_{ix}$ |

Pick one number per column. Rectangles give their pairwise differences.
Comparing rectangles gives the chosen numbers up to a common positive
affine map. With three columns all choices are allowed.

To put all choices on one scale, select two unequal numbers from
different columns, fixing a unit and origin. They determine every
number of a third column. Keep one original anchor and choose an
unequal anchor in the third column to determine the other original
column. Repeat with the roles exchanged. Such choices exist because
each triple has positive width. Additional columns use the same two
original anchors.

For **two locations** $x,y$ use rows instead, with numbers
$s_{ix}-s_{iy}$ given by

$$
g_i=\omega_{ix}-\omega_{iy},\quad
g_i+u_{iy},\quad g_i-u_{ix}.
$$

Call the second and third choices $H_i,L_i$ respectively. Their roles
are complementary, so a pair of rows using $H$ and $L$ supplies both
a writer and a reader for each column. Start with such anchors
$H_i>L_j$ on different rows, possible after swapping rows because
$H_i>L_i$ on every row. They determine all three choices on a third
row $k$. At least one of $H_i\ne L_k$ and $H_k\ne L_j$ holds, since
both equalities would give $L_k>H_k$. That unequal complementary pair
recovers the other original row. With two full rows known, pick an
unequal complementary pair from them to recover the remaining row.

In both cases differences within each triple recover the round trips
up to scale. Differences between the both-write entries recover all
write rectangle sums on that subarray with the same scale. For larger
arrays take all pairs of threads if there are at least three columns,
or all pairs of locations otherwise. The scales agree on overlaps
because any common round trip is positive and the pairs are connected
by such overlaps.

Subtract $a$ times the original write table from the second. Every
rectangle sum of the residual table $B$ vanishes. Fix a thread $0$
and location $z$. Then $B_{ix}=B_{iz}+B_{0x}-B_{0z}$, precisely
$q_x-p_i$. The recovered round trips give the opposite offsets for
the read table. This proves the theorem.

**Hiding the landing order.** Whenever a location has a designated
reader, insert a read by it for every write at that location. Choose
its view time strictly between the landing and the next one, or after
the final landing. There is such a time because the sequences are
finite. Translate it to issue time, avoiding all local ties. Sort the
extra reads into program order, taking the finite union of possible
insertions. Seeing every tag in that order forces exactly the requested
landing order since the designated reader never writes there and its
view advances. Deleting the extra reads preserves the original outcomes.
With three threads and two locations the complementary anchors always
provide such readers. Apply that argument to each pair of locations,
aligning scales at common round trips. Equivalently, for three or more
locations a spare third thread can observe a two-thread experiment.

**Finite resolution.** Orient two nonzero rectangles and order them
so their weights satisfy $0<A\le B$. To bracket $A/B$ to width $1/k$,
compare $kA$ to $jB$ for $0\le j\le k$ by binary search. A walk uses
at most $8k$ operations plus at most $4k$ markers. Observing every
landing at most doubles this bound. These are bounds on the size of
individual histories. They presume access to exact possibility verdicts
for a finite disjunction of histories. They give no bound on how often
a physical apparatus will exhibit a witness.

**The linear dependence on precision can be necessary.** In a symmetric
two-thread, three-location table, set every distance to 1 except
$d_{1x}=1+\epsilon$, with $0<\epsilon<1$. These are metric tables by
the bipartite shortest-path construction. At $x$ and $y$ let both
threads write, and at $z$ let thread 1 write and thread 2 read. The
three column differences are $\epsilon,0,2$, so the two rectangles
measure $\epsilon/2$ and the preceding upper bound applies.

In **any** test of size at most $n$, even with mixed roles and
forwarding, the [fixed-table criterion](FORWARD.md#why-seven-is-the-last-size-with-no-advantage-from-motion)
reduces feasibility after coherence to signs of simple cycle sums.
Each is $m+k\epsilon$ with integers $m,k$ and $|k|\le 2n$, since
each edge contributes at most two signed distances. All these signs
are constant on $0<\epsilon<1/(2n)$. In particular $1/(8n)$ and
$3/(8n)$ are indistinguishable there. Measuring this normalized
ratio to worst-case error $\delta$ therefore needs histories of
length of order $1/\delta$ on this family. The bound concerns the
longest individual history and holds even with unlimited trials.

## Where the converse breaks

**One location or one thread.** With one location every execution is
coherent, and any coherent execution can be spaced out in a sequential
order with gaps greater than all round trips. With one thread the
latest earlier write always wins. These histories have no quantitative
resolution.

**One delayed connection.** On an arbitrarily large table let all
entries be zero except a single pair $(i,x)$ with positive write and
read delays $b,c$. All positive choices of $b,c$ give exactly the same
histories. For at least two rows and columns, $(3,2)$ and $(6,1)$ are
inequivalent under the displayed transformations. The write rectangle
through that cell scales by 2, the round trip by $7/5$.

To prove the stronger equivalence, take a realizing schedule. Form the
union $U$ of the intervals $[t,t+b]$ of all special writes. Change time
by a continuous increasing piecewise linear map $F$ of slope $b'/b$ on
$U$ and $c'/c$ off $U$. Apply it to every issue time. All writes now
land at the image of their old landing, so the landing orders and every
ordinary read are preserved.

For a special read at $t$ let $L$ be the landing of its latest prior
own write, or $-\infty$ if absent. Its answer is the latest write at
the **cutoff** $\max(L,t-c)$. There is no special write interval
inside $(L,t)$ if $L<t$. If $L\ge t$, the pending answer is immediate.
Otherwise $F$ has slope $c'/c$ from $L$ up to $t$, so

$$
\max(F(L),F(t)-c')=F(\max(L,t-c)).
$$

This covers ties and the case without prior own writes. The inverse
construction exchanges the two choices. Local forwarding hides exactly
the part of the read window where this change of clock is nonlinear.

**The positive two-by-two case.** With roles fixed within an experiment,
each choice gives at most the sign of one rectangle. Indeed the signed
shifts with that choice are equivalent up to row and column offsets and
a scale whenever those signs match. There are only finitely many sign
patterns. With arbitrary mixtures of reads and writes at the same cell
this argument no longer applies. Identification for that case is open
here, as is a full classification of partially zero tables.

## Checks

Run `.venv/bin/python -B observation/physical-memory/inverse_check.py`.
The [checker](inverse_check.py) exercises 4,104 repeated rectangle
comparisons, including 478 ties. It replays the negative cases with
1,280 marker writes in total and checks the decoded conditions from the
resulting histories. It recovers landing order from inserted reads on
1,035 histories and replays 500 schedules under the nonlinear
change of time. The proofs supply the impossibility direction.
