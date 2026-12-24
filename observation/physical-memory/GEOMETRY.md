# What comes before a write, and what comes after it?

Four follow-ups to [the dimension experiments](DIMENSION.md). The
most informative change is to probe the **same events from both time
directions**. Four events can have every possible set of predecessors
and successors on a round sphere. Four events in the Euclidean plane
can have all the successor patterns, or all the predecessor patterns,
but cannot have both.

| Question | Result | Evidence |
|---|---|---|
| How small a test rules out a line? | Nine with final values, [eleven with read values alone](#eleven-operations-with-read-values-alone) | Exhaustive lower bounds, both allowing motion on the line |
| Can six writes in Euclidean three-space have all 64 views? | No. The largest shattered set has five writes | Proof in every dimension |
| Can an untimed test separate the round sphere from the plane? | Yes, with 98 operations and binary values | Proof and a stationary spherical realization |
| Can arbitrary placement of registers rescue Euclidean realizability? | No. A 242-operation test works on a cube network and fails in every Euclidean dimension | Reduction to [Meyer's Boolean lattice theorem](https://arxiv.org/abs/2610.02329) and explicit replay |

The two larger sizes are upper bounds. [COMPACT.md](COMPACT.md) lowers them to 35 for the sphere
and to 217 for the network, or 34 and 206 if threads may move. If both sides
must stay at rest, [MINIMAL](MINIMAL.md) gives 17 for both, and
[RING](RING.md) settles both thresholds for a circle at rest, 11 with final values
and 12 with read values alone.
All tests in this note use the
[ladder's model](LADDER.md) with first arrival, latest possible view,
strict local order and motion below signal speed. Every impossibility
allows moving threads and storage locations. The geometries in dispute
are fixed spatial metrics with signal speed one, so $(t,x)$ can signal
$(T,X)$ precisely when $T-t\ge d(x,X)$. We write this relation as
$\preceq$. No priority claim is intended.

## One direction gives exactly $d+2$ in Euclidean dimension $d\ge2$

A view of events $p_i=(t_i,x_i)$ at $q=(T,X)$ consists of the indices
with $p_i\preceq q$. The events are **shattered** if every subset is a
view. In a register test give each event its own write and let a fresh
reader see the desired subset first, then miss the rest. Its last
successful read witnesses the subset, because any other signal already
there would still be available at its later read. Conversely, a finite
list of strict arrival gaps allows these reads to be separated slightly.
The events being measured are the **landings** of the writes.

### An affine obstruction

A shattered family is an antichain, since a later event could never be
seen without its predecessor. For a nonempty proper view put

$$
Q_i(q)=\|x_i-X\|^2-(t_i-T)^2.
$$

A visible point has $Q_i\le0$. A missed point has $Q_i>0$. Indeed it
cannot be in the causal future of $q$, since then a visible point would
precede it. This last step is essential when squaring the cone inequality.

Among $d+3$ events in $\mathbb R^{d+1}$ there is a nonzero affine
dependence $\lambda$ with $\sum\lambda_i=\sum\lambda_i x_i
=\sum\lambda_i t_i=0$. Therefore

$$
\sum_i\lambda_i Q_i(q)=\sum_i\lambda_i(\|x_i\|^2-t_i^2)
$$

is constant. A view consisting exactly of the positive coefficients
makes it strictly negative. A view of the negative coefficients makes
it strictly positive. Both are nonempty. Zero coefficients cause no
problem. This rules out shattering $d+3$ events and improves the
bound obtained by lifting to unrestricted half-spaces by one.

### A matching construction

Place $d+1$ simultaneous writes at time zero at unit regular simplex
vertices $v_i$, so $v_i\cdot v_j=-1/d$ for $i\ne j$. Put another at
the origin at time $3/4$.

For a nonempty proper set $S$ of corners, look along
$X=c\sum_{i\in S}v_i$ with $c>0$. The selected corners are equally near
and strictly closer than all other corners. At $c=1/(8(d+1))$ the radius
$r=\|X\|$ is less than $1/8$, so the centre arrives first.
At $c=1$ the squared radius is $|S|(d+1-|S|)/d\ge1$. The selected
corners arrive before $\sqrt{r^2+1}<r+3/4$, so they can be seen without
the centre. All corners without the centre are visible at $4v_1$,
since $17+8/d<(4+3/4)^2$ for $d\ge2$. The remaining cases use the
origin. All separations have slack.

On the line the answer is two. The two light coordinates give lower
orthants in the plane. Of any three points, one is bounded in both
coordinates by the maxima of the other two, and cannot be excluded
while those two are included. Two incomparable points work.

## Two directions give exactly $d+1$ in flat space

Besides every view from the future, now ask for every subset as
$\{i:q\preceq p_i\}$ from some earlier probe $q$. A regular simplex
of $d+1$ simultaneous events works, by the direction argument above
and time reversal. For the upper bound take **$d+2$** events. There
is an affine dependence of just their spatial positions. Set

$$
\sum_i\lambda_i=0,\qquad \sum_i\lambda_i x_i=0,\qquad
a=\sum_i\lambda_i t_i,\qquad
b=\sum_i\lambda_i(\|x_i\|^2-t_i^2).
$$

Choose its sign so that $a\ge0$, and denote the positive and negative
supports by $P,N$. Now the sum of the signed squared intervals is
$b+2aT$. Take a future observer of exactly $P$ at time $T_+$, and a
past probe that signals exactly $N$ at time $T_-$. The same antichain
argument, in the respective time directions, gives

$$
b+2aT_+<0<b+2aT_-.
$$

This is impossible for $a=0$. For $a>0$ it would require $T_+<T_-$.
Yet $a>0$ says that the weighted mean time of $P$ exceeds that of $N$
(the total positive and negative masses are equal). Hence

$$
T_+\ge\max_{i\in P}t_i>\min_{j\in N}t_j\ge T_-.
$$

This also covers affine degeneracies and observers exactly on a light
cone. The proof needs neither synchronized writes nor stationary readers.

## A 98-operation sphere experiment

**The antipodal identity.** On the unit round sphere every one-way
view has a complementary view in the other direction. If $(T,X)$
sees exactly $S$ among finitely many events, increase $T$ slightly
to make all comparisons strict without changing $S$. Since
$d(-X,x_i)=\pi-d(X,x_i)$,

$$
t_i+d(X,x_i)>T
\quad\Longleftrightarrow\quad
(T-\pi)+d(-X,x_i)<t_i.
$$

The earlier probe at the antipode can signal exactly the events
missed by the original observer. Thus any shattered configuration on
the sphere already works in both directions. This is a statement
about possible witnesses. The executing threads need no access to
times or antipodes.

Let $I=\{1,2,3,4\}$ and let $S$ range over its six pairs and four
triples. All registers start at 0 and are written once, to 1. Give
every row instance its own thread. Each list of reads can use any
fixed index order within its block.

| Threads | Local order | Operations |
|---|---|---:|
| One source for each $S$ | Write $z_S$ | 10 |
| One writer for each $i$ | Read all six $z_S$ with $i\in S$ as 1, then write $x_i$ | 28 |
| One extra reader for each $i$ | Read $x_i$ as 1, then all four $z_S$ with $i\notin S$ as 0 | 20 |
| One observer for each $S$ | Read $x_i$ for $i\in S$ as 1, then all other $x_i$ as 0 | 40 |

Let $p_i$ be the landing of $x_i$. Each last-row observer witnesses a
future view of exactly $S$. In particular the $p_i$ are incomparable.
Let $q_S$ be the landing of $z_S$. If $i\in S$, that landing signals
a read before $x_i$ is issued, so $q_S\preceq p_i$. If $i\notin S$,
the extra reader sees $x_i$ and subsequently misses $z_S$. Transitivity
rules out $q_S\preceq p_i$ even if the register is far from its writer.
Thus $q_S$ is a past probe of exactly $S$. Singletons are automatic
by taking the corresponding event itself. Empty and full subsets use
sufficiently early or late times. The two-direction bound excludes the
flat plane.

**On the unit round sphere** place the four $x_i$ at regular tetrahedron
vertices $v_i$. For each $S$ put its source and observer at the unit
vector in the direction of $\sum_{i\in S}v_i$. The dot product with
$v_i$ is positive for members and negative for nonmembers. Its absolute
value is at least $1/3$, so all distances lie on the required side of
$\pi/2$ with margin at least $\arcsin(1/3)>1/3$.

Put every register at its writer. Issue the $z_S$ at $-\pi/2$.
Each $x_i$ writer reads at times $-0.06$ through $-0.01$ and writes
at zero. Its extra reader is colocated and reads from $0.01$ through
$0.05$. The upper observers start at $\pi/2$ with spacing $0.01$.
The margins suffice for every read. All positions are fixed.

This witnesses a global difference between two specified geometries.
It does not identify local curvature in an unknown medium. Likewise
the regular simplex on the unit $d$-sphere gives $d+2$ events with
all subsets in both directions. Each proper nonempty subset has a
strictly separating hemisphere.

## A network execution impossible in every Euclidean dimension

Here is a general way to prevent distant register placement from
evading an order obstruction. For each element $e$ of a finite poset,
give a writer a fresh register $x_e$. Have it read 1 from the registers
of all immediate predecessors before it writes 1. Then the landings
respect the order. To forbid $a\preceq b$, a separate thread reads
$x_b=1$ then $x_a=0$. If landing $a$ could signal landing $b$, it
could signal that second read. The separate reader closes the gap
between the issue and the landing of $b$.

It suffices to test a collection of forbidden pairs that implies all
the others by transitivity. A maximal element used only as a receiver
can be represented by its final read, dispensing with its write and
extra reader. The following concrete test uses both savings.

### The Boolean lattice with its two endpoints removed

Use the 62 nonempty proper subsets of $[6]$. The underlying geometric
obstruction is [David A. Meyer, *The Boolean lattice B6 is not a sphere
order*](https://arxiv.org/abs/2610.02329), an October 2026 preprint.
The paper's introduction explicitly includes the 62-element version.
Adding a common bottom and top would also be possible in any finite
Minkowski realization by placing events sufficiently early and late.

Take one thread per subset $A$. Use a distinct single-writer bit $x_A$
for $1\le |A|\le4$.

1. If $|A|\ge2$, first read 1 from each $x_{A\setminus\{i\}}$ for $i\in A$.
2. If $|A|\le4$, write 1 to $x_A$. Otherwise the unique index outside
   $A$ is $j$. Finish by reading $x_{\{j\}}=0$.

This gives 56 writes, $30+60+60+30=180$ successful reads and six
misses. Take $p_A$ to be the landing for a writer and the final read
for a size-five set. Every strict inclusion forces causal precedence
by concatenating the successful reads along covers. If $A$ is not
contained in $B$, choose $i\in A\setminus B$. Then

$$
p_{\{i\}}\preceq p_A,\qquad
p_B\preceq p_{[6]\setminus\{i\}}.
$$

The final read of the latter misses the former. Thus $p_A$ cannot
signal $p_B$. Strict inclusions have strict time progress, so this
is an order embedding. In Euclidean space we would obtain a ball
inclusion representation by using event positions as centres and
time coordinates, shifted to be positive, as radii. Meyer's result
excludes every finite dimension. The older
[Felsner–Fishburn–Trotter theorem](https://doi.org/10.1016/S0012-365X%2898%2900314-8)
also supplies an existence proof via the general construction above.

**Realization.** Put each thread and its register at its vertex of a
six-dimensional cube graph with edge length 100. Its metric is 100
times Hamming distance. Start the thread of $A$ at $110|A|$ and space
operations one time unit apart. A cover signal has arrived before
the first read at the next level. The missed singleton has six edges
to traverse, but less than 450 time units available. This is a fixed
network realization and also works in the taxicab metric of $\mathbb R^6$.

## Why the line first fails at nine operations

The upper bound is [the nine-write triangle](DIMENSION.md#clocks).
For strict margins use an equilateral triangle of side 2, each location
at the opposite midpoint. Writes at local times $0,0.1,0.2$ land at
$\sqrt3,1.1,1.2$ respectively. The first write lands last at its
destination. Three different coordinates are needed to certify the
three exceptional nonrelations in the clock argument.

### Reduction to a finite enumeration

Use the [comparison graph and reduction from the seven-operation
search](FORWARD.md#why-seven-is-the-last-size-with-no-advantage-from-motion).
Its vertices are operations. Its edges are thread order, landing order,
external reads-from, and from-read (a read to every write it misses).
For the line there is one further step required at size eight, since
two separate cyclic components could now occur.

**Components can be concatenated.** Split each write into its issue
and landing as in the [two-clock characterization](DIMENSION.md#clocks).
Every mandatory clock inequality projects to a comparison edge or
stays within a write. The choice of a clock to witness each miss
projects to a from-read edge. The requirement that the issue of a
later write cannot signal a previous landing imposes a strict inequality
in the direction of landing order in some clock. It too projects forward.
Order the strongly connected components topologically. Translate both
coordinates of every component by a common constant large enough for
all its points to exceed those of every preceding component. All
cross-component requirements then hold. Translations preserve each
write's required equality in at least one coordinate.

In a component, restrict the orders and make any read losing its
source initial. No earlier landing at that location can remain in
the component, since its path to the read through the lost source
would bring that source into the component. Thus the internal constraints
are exactly those needed, and deletion from a moving realization is valid.
This proves that a smallest separation is strongly connected, even if
the original execution contains several cycles.

The remaining reductions in the seven-operation search work unchanged.
A private location can travel with its only thread and a singleton
reader can sample at the requested location between landings. A
location without a write imposes no constraints. Every used location
in a minimal example needs at least two operations by nonsingleton
threads. Otherwise it attaches through at most one vertex and a cycle
through its other operations would contradict coherence. There are at
most four locations through size eight. At least two threads must have
length two or more. With just one, any excursion via singleton threads
would stay at one location and respect that thread's order.

The generator in [seven_check.py](seven_check.py) takes all thread-length
partitions surviving these reductions, all assignments of locations and
all coherent choices of operations and versions at each location. It
retains some duplicate labellings, including permutations of the last
three locations in the four-location case.

### Constructive line check

Start two copies of the [issue and landing graph](FORWARD.md#maximal-speed-with-motion).
For each read add a strict edge to its first missed landing in **one**
copy. For each consecutive pair of landings add a strict edge from
the earlier landing to the later issue in one copy. For each write
add a weak reverse edge from landing to issue in one copy to enforce
equality. Adjacent comparisons suffice by strict landing order.

[line_check.py](line_check.py) searches the two choices recursively,
maintaining reachability. A strict edge must not close a cycle. A
reverse edge may identify its two endpoints but no third vertex.
Indeed any longer cycle involves strict progress, since an external
reads-from edge ends at a read and any edge leaving a read is strict.
Use minus the number of reachable vertices as the coordinate. Along
an edge the reachable set shrinks, strictly unless the endpoints have
been identified. The two coordinates $u,v$ give time $(u+v)/2$ and
position $(v-u)/2$. The checker verifies all required strict inequalities,
first arrivals, returned versions and the resulting line trajectories.
A successful certificate for each case suffices for the lower bound.

| Operations | Connected candidates | Possible in some moving world | Replayed on the line |
|---:|---:|---:|---:|
| 4 | 9 | 6 | 6 |
| 5 | 60 | 39 | 39 |
| 6 | 1,225 | 735 | 735 |
| 7 | 13,139 | 7,429 | 7,429 |
| 8 | 310,354 | 163,311 | 163,311 |

No cycle on fewer than four operations survives coherence. The search
and the triangle therefore give the exact minimum in this model.

## Eleven operations with read values alone

**Theorem.** With only read values observed, eleven operations are
necessary and sufficient for an outcome possible somewhere but
impossible on a line with motion. Three bits suffice, and the positive
example is stationary in the Euclidean plane. The lower bound allows
arbitrarily many threads, cells and values. It allows motion on the
line even when the positive example is stationary.

[SPACES](SPACES.md#eleven-operations-on-three-bits) proves that this same
outcome works at rest in every metric space that cannot embed in a line,
even with just four isolated sites. It also proves the separate lower
bound with all parts at rest.

| Writer | Left reader | Right reader |
|---|---|---|
| write b = 1 | read a = 1 | read c = 1 |
| write a = 1 | read b = 0 | read b = 0 |
| write c = 1 | read b = 1 | read b = 1 |
| | read c = 0 | read a = 0 |

Put the writer at the origin, the readers with $a,c$ at $(-8,0),(8,0)$
and $b$ at $(0,6)$. Write at $0,1,2$ and let both readers read at
$12,14,18,20$. The left reader hears of $a,b,c$ at $9,16,26$,
the right reader at $25,16,10$.

**Why a line fails.** Write $a,b,c$ also for their landing events.
The left reader sees $a,b$ and misses $c$, so $c$ is strictly largest
in one null coordinate. Similarly $a$ is strictly largest in the other.
Call these coordinates $u,v$ respectively. The left reader also sees
$a$ while missing $b$, so $u_a<u_b$. By symmetry $v_c<v_b$. Thus

$$
u_a<u_b<u_c,\qquad v_c<v_b<v_a .
$$

But $b$ was issued first. In at least one coordinate its landing
equals its issue. Both later issues, and hence their landings, are
strictly larger in that coordinate. So $b$ would have to be both
in the middle and first. This last step uses first arrival. Plain
causal comparisons between landings and reads would miss it.

**Lower bound.** Suppose a shortest separating outcome has at most
ten operations. Pick a realizing execution and tag every write
uniquely. A replay with these read tags suffices, in any landing order.
Every cell must be read somewhere. Otherwise its operations can be
removed and restored in open gaps, choosing distinct landing times.
Every thread-final write must be read as well, since an unread one
can be restored at the end. A singleton reader can always sit at the
cell between the desired landings.

By the component argument above, some component of the full execution
must fail the line check. It needs at least nine operations. If it
has nine, it is a smallest full obstruction and the earlier reductions
apply to it. If it has ten, it is the entire program. Only in the
latter search do we require that all cells and all thread-final writes
be read. The same enumeration permits multiple writers and forwarding.

| Size | Strongly connected candidates | Pass moving criterion | Fail with order fixed | Fail on read values |
|---:|---:|---:|---:|---:|
| 9 | 2,859,152 | 1,341,866 | 32 | 0 |
| 10 | 11,822,638 | 5,420,767 | 4 | 0 |

All 32 nine-operation cases consist solely of writes to three cells.
Even one further operation cannot supply a read of each cell.
At ten the four cases are

```
Wa2 Wb1 Wb3 Wc1  |  Ra1 Rc1 Rb1  |  Wc2 Wb2 Wa1
```

and the variants exchanging the first two reads, changing the last
read to Rb0, or both. Digits name the landing ranks in the original
execution. Reverse just the order of the two landings on $c$.
All four now have two-clock schedules preserving every read tag.

The C++ search checks every success with integer coordinates. Python
and Z3 independently check all 36 fixed-order failures. Python then
replays each reordered case as an actual world on a line.

## Reproduce

    .venv/bin/python -B observation/physical-memory/view_check.py
    .venv/bin/python -B observation/physical-memory/line_check.py --full

The [view checker](view_check.py) constructs both binary experiments,
checks their forced paths and missed writes, and verifies their positive
realizations using integer or rational inequalities. It also checks the
simplex construction in dimensions 2 through 8. The general upper bounds
are analytic. The code relies on Meyer's non-embedding theorem and
does not verify its proof. The line checker without the flag stops
the lower-bound search at seven and tests both witnesses. Full mode also
builds the C++20 search for sizes nine and ten in a temporary directory.
