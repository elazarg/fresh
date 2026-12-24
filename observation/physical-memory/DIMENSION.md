# What memory tests say about the shape of space

[Follow-up proofs and checks](GEOMETRY.md) give the nine-operation minimum,
the exact one-way and two-way visibility bounds in flat space, and explicit
tests separating the sphere from the plane and networks from every Euclidean space.

This continues [the ladder](LADDER.md) and [the note on motion](FORWARD.md). The world is
the same: threads and locations move through a space more slowly than signals, a write lands
at the first point of its location that its signal reaches, and a read returns the last
visible landing subject to local forwarding. FORWARD.md characterizes the executions that happen in
*some* space. Here the question is what an execution says about the space it happened in.

Each write has two events, its issue and its landing. A landing is
in view exactly when it can signal the read. A pending own write can
still be returned by forwarding. The write-only tests here observe
landing order or final values. The visibility tests use separate
readers, so no forwarding arises in them.

Two families of tests give two different numbers.

| Space | How many of $n$ writes can each be the last to arrive somewhere | Largest $n$ for which every pair of $n$ writes is seen first somewhere |
|---|---|---|
| line, or any tree | 2 | 2 |
| circle | all | 3 |
| plane with square unit ball | 4 | 4 |
| Euclidean plane | all | 4 |
| flat torus | all | 7 |
| Euclidean space | all | at least 5 (classically any $n$) |

The first column counts the directions a signal can arrive from. The second says which
complete graphs can be drawn in the space. A test of 55 operations separates the plane from
three-dimensional space.

## Clocks

For the realization argument use $k$ continuous **clocks**, strictly
increasing on timelike paths, such that one event can signal another
exactly when no clock is smaller at the receiver. Lower bounds based
on incomparable pairs need only the order representation.

- A line has two: $t-x$ and $t+x$.
- A normed space whose unit ball is a polytope with $k$ facets has $k$: one $t-n\cdot x$ per
  facet normal $n$.
- The Euclidean plane has no finite number.

An execution **fits $k$ clocks** if each location alone is sequentially consistent and clock
values can be given to all issues and landings so that

1. every clock increases along a thread, and along the landings of one location;
2. a landing is not before its issue in any clock, and equal to it in at least one;
3. when a read returns another thread's write, no clock is larger at the landing;
4. when a read misses a write, some clock is larger at the landing than at the read; when a
   write lands after another at the same location, some clock is larger at its issue than at
   the other landing.

Every execution of a $k$-clock world fits $k$ clocks: rule 2 says that a signal at maximal
speed is on the boundary of the cone, and rule 4 lists the pairs that cannot signal.

- **One clock is sequential consistency.** Rule 2 merges issue and landing, which leaves one
  total order. Compared on all 244,703 executions of the ladder's enumeration.
- **Two clocks are exactly the worlds on a line.** Given the values, let each thread pass
  through its issues and each location through its landings. Rule 1 makes these paths slower
  than signals. On such a path a point met exactly at signal speed is the first one reached,
  so each landing is the first arrival. A read sees a landing exactly when both clocks allow
  it, and rules 3 and 4 then fix its answer. Every positive answer of the checker is replayed
  this way in exact arithmetic.
- **Up to six operations a line is enough.** All 88,331 executions of the enumeration that
  happen in some world also happen on a line. The 2,001 outside TSO are decided exactly; a
  TSO execution is a world with one place, which lies on a line. At this size motion on a
  line gives everything that FORWARD.md's networks give.
- **Nine writes need three clocks.**

  | Thread 1 | Thread 2 | Thread 3 |
  |---|---|---|
  | `x := 1` | `y := 2` | `z := 3` |
  | `y := 1` | `z := 2` | `x := 3` |
  | `z := 1` | `x := 2` | `y := 3` |

  Final state `x = 1`, `y = 2`, `z = 3`: each thread writes its own location first and its
  write lands there last. Take $A_i$ to be the issue of thread $i$'s first write and $B_j$ the
  later of the two other landings at location $j$. Then $A_i$ signals $B_j$ for $i\ne j$, and
  $A_j$ does not signal $B_j$. If two of the three exceptions used the same clock $c$, then
  $c(A_1)>c(B_1)\ge c(A_2)>c(B_2)\ge c(A_1)$. So no world on a line produces this final
  state, whatever the motion. A fixed arrangement in the plane does: threads at the corners
  of a triangle and each location at the midpoint of the side opposite its owner.
  [Exhaustive replay through eight operations](GEOMETRY.md#why-the-line-first-fails-at-nine-operations)
  now shows that nine is minimal with final values. With only read
  values the [minimum is eleven](GEOMETRY.md#eleven-operations-with-read-values-alone).

The clocks are a vector timestamp. On a line two numbers per event decide every "could have
seen" question, for any number of threads.

### One family of spaces does everything

**Claim.** For an execution these are the same:

1. it happens in some world of FORWARD.md, with threads and locations moving in some space;
2. it fits $k$ clocks for some $k$;
3. it happens in $\mathbb R^k$ with the sup norm for some $k$.

*Proof.* A sup-norm space is a world, so 3 gives 1.

From 1 to 2, use the criterion of FORWARD.md: the graph on issues and landings has no cycle,
no issue reaches an earlier landing of its own location, and no landing reaches a read that
misses it. Take one clock per write $w$. The only edges into the landing of $w$ come from
its issue and from earlier landings of the same location, so the issue reaches the landing
by the direct edge only. Merging the two events therefore leaves no cycle, and the position
in a linear order of the merged graph is a clock in which landing and issue are equal. Take
one more clock per pair $(a,b)$ that must not signal: the position in a linear order, plus a
fixed large jump at $a$ and at every event $a$ reaches. The criterion says $a$ does not
reach $b$, so this clock is larger at $a$. Every one of these clocks increases along every
edge.

From 2 to 3, with clocks $c_1,\dots,c_k$ and $k\ge2$, put each event at time
$t=\sum_m c_m$ and at the point with coordinates $t-c_m$. Between two events the time
difference is at least the sup-norm distance exactly when no clock decreases. The rest is
as on a line: threads and locations pass through their events more slowly than signals,
each landing is at signal speed from its issue and so is the first arrival, and rules 3 and
4 fix the answers of the reads. $\qquad\blacksquare$

In the other direction $\mathbb R^k$ with the sup norm has the $2k$ clocks $t\pm x_m$.

- FORWARD.md builds a network for each execution. One family of spaces is enough: the
  maximal-speed row of the ladder is the memory model of the sup norm.
- Euclidean spaces of all dimensions together do less
  ([242-operation test](GEOMETRY.md#a-network-execution-impossible-in-every-euclidean-dimension)).
  So what a world can do is decided by the shape of its unit ball and not only by its
  dimension: the cube does everything, the round ball does not.
- The construction uses as many dimensions as there are writes and pairs that must not
  signal, at most 21 in the enumeration. The least number is the clock number above.

All 88,331 executions of the enumeration that happen in some world are replayed in the
sup-norm space built this way, in integer arithmetic.

## A write that arrives last

Take $n$ writers of $n$ locations and $n$ readers. Reader $j$ reads the other $n-1$
locations and sees the writes, then reads location $j$ and misses its write. For $n=2$ this
is IRIW.

The reader's last read is an event that every landing but one can signal. The same argument
as for the nine writes shows that two readers cannot use the same clock, so the test needs
exactly $n$ clocks (checked for $n\le5$). This is
[Charron-Bost's bound](https://doi.org/10.1016/0020-0190(91)90055-M) on the size of vector
clocks, read as a memory test.

- In a space whose unit ball has $k$ facets at most $k$ writes can each be last somewhere.
  A square unit ball allows 4 and not 5.
- In the Euclidean plane any number can: put the writers on a regular polygon and reader
  $j$ slightly beyond the centre, away from writer $j$. The same works on a circle.
- On a line or a tree at most 2 can. This follows from the next section, because three
  writes that are each last among the three are a triangle there.

So a large IRIW-style test does not detect dimension. It detects that signals arrive from
many directions.

## Every pair seen first

Take $n$ writers of $n$ locations and one reader for each pair. The reader sees its two
writes and then misses the other $n-2$. For $n=3$ this is the previous test.

**Claim.** If this happens in a space with shortest paths, the complete graph on $n$
vertices can be drawn in the space without crossings. In a network it is a minor of the
network.

Let $p_i=(t_i,x_i)$ be the landings and $f_i(X)=t_i+d(X,x_i)$ the first time $p_i$ is visible
at place $X$. The reader for $\{i,k\}$ gives a place where $f_i$ and $f_k$ are below every
other $f_m$. Label the pair so that $f_i\le f_k$ there.
Move along a shortest path towards $x_k$. Then $f_k$ falls at rate one and no
$f_m$ falls faster, so $k$ stays ahead of the rest. Either $f_i=f_k$ is reached, or the path
ends at $x_k$ with $p_i$ able to signal $p_k$. The second is excluded because another reader
sees $k$ without $i$. So there is a place $X_{ik}$ where $i$ and $k$ tie ahead of all others.
The same monotonicity shows that the region where $i$ is strictly first contains a shortest
path from each of its points to $x_i$. These regions are connected and disjoint. From
$X_{ik}$ a shortest path to $x_i$ and one to $x_k$ meet no third region, and leave the set
where $i$ and $k$ tie into the first and the second region. Contracting each region to a
point draws the complete graph. In the plane this is the planarity of the
[additively weighted Voronoi diagram](https://doc.cgal.org/5.0/Apollonius_graph_2/index.html).

Consequences:

- line or tree: no triangle, so $n\le2$;
- circle: $n\le3$;
- plane, sphere, or any planar network such as a two-dimensional mesh: $n\le4$, because the
  complete graph on five vertices is not planar;
- torus: $n\le7$.

The bounds are reached: three points on a circle, a triangle with its centre in the plane,
seven lattice points on a flat torus, a tetrahedron with its centre in space.

**The 55-operation test.** Five writers and ten readers, each reader with five reads. It
cannot happen in any planar world and happens in three-dimensional space with fixed
positions. This test fits four clocks, and the plane with square unit ball has four clocks
and still cannot produce it. Clocks and drawings of graphs are independent restrictions.
A [shorter test of 35 operations](COMPACT.md#dimension-with-35-operations) uses the order of the
subsets of four elements instead of a drawing.

The sets of writes that one read can see therefore have VC dimension 2 on a line and exactly
4 in the plane (a triangle whose centre writes later shows all 16 subsets). In space a
tetrahedron with a late centre shows all 32 subsets of five writes.

## Euclidean space is not enough for release-acquire

Put each location at its only writer, as in the RA row of the ladder. For a finite partial
order $P$ build a test with one thread and one location per element $e$: read the location
of every $a<e$ and see its write, write the own location, then read every other location and
miss its write.

- It satisfies RA, so by FORWARD.md it happens in some network world.
- It happens in a world whose space is $\mathbb R^d$ only if the write events realize $P$ as
  the order "can signal" in $d+1$ dimensions, that is, only if $P$ is an order by inclusion
  of balls in $\mathbb R^d$.
- With locations at their writers it fits two clocks exactly when $P$ has order dimension
  at most two (40 orders checked against a direct test of the dimension).

[Felsner, Fishburn and Trotter](https://page.math.tu-berlin.de/~felsner/Paper/sphere.pdf)
showed that the product of three chains of length $n$ is not such an order in any dimension
once $n$ is large. Its test satisfies RA and fits three clocks, yet no Euclidean space of any
dimension produces it while locations stay at their writers. So the branching networks of
FORWARD.md cannot be replaced by Euclidean space in that row. The test is astronomically
large. An [explicit 242-operation test](GEOMETRY.md#a-network-execution-impossible-in-every-euclidean-dimension)
also rules out arbitrary third-party placement.

## Follow-up on the four questions

1. Requiring three clocks takes nine operations with final values and eleven with read values alone.
2. Even if locations move separately, some network executions have no Euclidean realization.
3. Six writes cannot show all 64 subsets in space. The original search reached 60 of the
   62 nonempty proper subsets. The [affine argument](GEOMETRY.md#an-affine-obstruction)
   excludes at least one.
4. [A sphere admits an execution the plane excludes](GEOMETRY.md#a-98-operation-sphere-experiment).
   The standard conformal embedding gives the other inclusion. The two numbers in
   the table above are the same for both.

## Checks

```
.venv/bin/python -B observation/physical-memory/dimension_check.py          # about 30 s
.venv/bin/python -B observation/physical-memory/dimension_check.py --full   # about 1 minute
```

The checker decides "fits $k$ clocks" exactly and replays every two-clock answer as a world
on a line. It also writes down the clocks of the sup-norm construction without a solver and
replays them. The statements about given spaces (line, tree, circle, torus, plane, space) are
checked by placing observers at sample points: the positive ones are exact up to rounding,
the negative ones are random trials that support the proofs above and do not replace them.
The search for a smaller three-clock execution (`--sample`, about ten minutes) took 62,000
random programs with seven or eight operations on two or three locations. Among their
55,498 realizable executions outside TSO none needs three clocks.
