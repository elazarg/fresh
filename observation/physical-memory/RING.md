# What a circle cannot do

On a circle a signal travels along the shorter arc. All parts stay at rest,
and distances are symmetric, as in [MINIMAL](MINIMAL.md).

**A circle and a circle with an arbitrarily short branch can be told
apart in eleven operations with final values, or twelve with reads
alone. Both are minimal.**

| Among geodesic spaces | The test fails exactly on |
|---|---|
| [Nine with final values](SPACES.md#nine-operations-for-a-triangle) | Intervals |
| [Eleven with final values](#eleven-operations) | Intervals and circles |
| [Twelve with one writer, read values alone](#twelve-operations-with-one-writer) | Intervals and circles |
| [Twelve with read values alone](#twelve-operations-with-reads-alone) | Real trees and circles |
| [Twelve writes with landing orders](#twelve-writes-on-four-sites) | Real trees and circles |

This separates two questions about a network. Can a signal leave a path
in a third direction? Can it go all the way around? The 11-operation test detects the
first property and the [19-operation test](MINIMAL.md#nineteen-operations-for-a-closed-loop)
detects the second. Both the 12 and the 17 test their conjunction on networks.
The plane passes the 12 and fails the 17.

| Connected finite network, parts allowed along edges | 11 | 12 and 17 | 19 |
|---|---|---|---|
| Interval or point | no | no | no |
| Tree with a branch | yes | no | no |
| Circle | no | no | yes |
| Cycle and a branch | yes | yes | yes |

## Eleven operations

Letters name threads, lower-case letters registers. The digits distinguish
writes to a register. Initially both values are zero.

```
A  Rx1 Wx4 Ry0 Wy2
B  Wy3 Rx0 Wx2
C  Wy1 Wx1
D  Ry1 Wx3

Final x = 4, y = 3
```

Write $s_P=Px+Py$ and $d_P=Px-Py$. The outcome is possible at the specified
positions **if and only if**

$$
s_D<s_A<s_B,\qquad d_B<d_A<-d_C.
$$

For necessity, these four loops use only the reads and the two last landings.

| Loop | Inequality |
|---|---|
| A2 A3 D1 D2 | $Dx+Dy<Ax+Ay$ |
| A1 A4 B1 B2 | $Ax+Ay<Bx+By$ |
| A2 A4 B1 B3 | $Ay+Bx<Ax+By$ |
| A1 A3 C1 C2 | $Ax+Cx<Ay+Cy$ |

For sufficiency take the writes in numerical order on each register.
[The checker](minimal_check.py) derives all twelve distinct loop sums and verifies
by rational linear arithmetic that the four inequalities and triangle
inequalities force all twelve costs to be negative. The strict difference constraints
then have a schedule. Without the bound $s_A<s_B$ thread D is not needed, and
[nine operations](SPACES.md#nine-operations-for-a-triangle) ask only for a triangle.
To use only reads, append `Ry3` to A and `Rx4` to each of B and D. Each new read must see a version later than its own thread's
write. They force the same four loops and can all be issued late in the
original witness. This 14-operation version still works on a tripod.
[Twelve operations with one writer](#twelve-operations-with-one-writer) do the same.

**Why a circle fails.** Put $l=xy$ and let the circumference be $L$. Every
point on the circle satisfies at least one of

$$
s_P=l,\qquad s_P=L-l,\qquad d_P=-l,\qquad d_P=l.
$$

The endpoints $x,y$ and their antipodes divide the circle into the four
corresponding arcs. In the $(s,d)$ plane this is the boundary of a rectangle.
The two chains force A strictly inside it. An interval also fails since a
finite part of it fits in a short arc.

**Why a branch works.** Use a tripod. Put $x,y,A$ one unit out on different
arms, B two units beyond $x$, and C and D at $x$. The two chains are
$2<4<6$ and $-2<0<2$. Rescale to fit. On a finite network any vertex with
three incident directions provides such a small tripod.

## Which geodesic spaces pass?

A geodesic space has a shortest segment between every pair of points.
Here an interval can be bounded or unbounded, with or without endpoints,
and can be a point.

**Theorem.** A geodesic space fails the eleven-operation test exactly when
it is isometric to an interval or a circle.

*Proof.* Call a triangle strict when all three triangle inequalities are
strict. Suppose the test fails. For a strict triangle $x,y,A$ and any B
with $s_B>s_A$ we must have $d_B=d_A$. Otherwise interchange $x,y$ if
necessary to get $d_B<d_A$, and put C and D at $x$. Strictness gives the
other two inequalities.

Now take a strict triangle $u,v,w$ of diameter $r$ less than a tenth of
the diameter of the space. Choose B more than $3r$ from $u$, which is
possible by the triangle inequality. Write the sides as
$uv=a+b$, $uw=a+c$, $vw=b+c$ with $a,b,c>0$. Walk from $u$ towards $v$
along a shortest segment, writing $u_t$ for the point at distance $t$.
As long as the triangle $u_t,v,w$ is strict, the preceding observation
with registers $v,w$ gives

$$
u_tv-u_tw=Bv-Bw=uv-uw.
$$

Consequently $u_tw=a+c-t$. These three lengths stay strict until $t=a$,
so the identity holds up to $a$ by continuity. At $O=u_a$ the distances
to $u,v,w$ are $a,b,c$. The three segments from O form an isometric
tripod since each pair concatenates to a shortest path. This contradicts
failure of the test.

Thus all sufficiently small triangles are degenerate. Each point $p$
has a neighbourhood isometric to an interval. Indeed, take $q$ a small
distance $e>0$ from $p$. In the open ball of radius $e/3$ about $p$,
distance to $q$ preserves distances. For two points there, the side
between them is shorter than either side to $q$, so degeneracy makes it
the difference of those sides. The ball is connected by the segments to
$p$.

For completeness, a simple closed curve in such a space fills the space.
It is compact and also open by the local interval property. Its arc
length gives the circle metric since shortest paths are simple arcs.
Two different shortest segments with the same endpoints would give
such a curve between a separation and a reunion. If there is no such
curve, shortest segments are unique. Nor can they branch, by the local
interval property. The sides of a strict triangle would then form a
simple closed curve. Hence all triangles are degenerate. Signed distance
from a fixed point, with opposite signs for the two possible initial
directions, embeds the space as an interval. $\square$

## Twelve operations with one writer

With read values alone twelve operations answer the same question as the eleven. One thread does all the
writing and the other two only read.

```
A  Rx2 Ry1 Rz0
B  Rz2 Ry1 Rx0
C  Wx1 Wz1 Wy1 Wy2 Wx2 Wz2
```

Write $s_A(r)=Ar+rC$ for the length of the route from C to A through a register $r$. The outcome is possible at
the specified positions **if and only if**

$$
s_A(x)<s_A(y)<s_A(z),\qquad s_B(z)<s_B(y)<s_B(x).
$$

So C sends one short burst to three places. A receives it by way of $x$ first, then $y$, then $z$, and B
in the opposite order.

| Loop | Inequality |
|---|---|
| A1 A2 C4 C5 | $s_A(x)<s_A(y)$ |
| A2 A3 C2 C3 | $s_A(y)<s_A(z)$ |
| B1 B2 C4 C6 | $s_B(z)<s_B(y)$ |
| B2 B3 C1 C3 | $s_B(y)<s_B(x)$ |

Conversely let C issue its six writes almost at once. A reads $y$ between the arrivals of its two
versions by that route. By then version 2 of $x$ has arrived and version 1 of $z$ has not. The same holds for B.

**Theorem.** A geodesic space fails this test exactly when it is an interval or a circle. Twelve is
minimal, since [up to eleven operations](SPACES.md#why-eleven-operations-cannot-separate-a-circle-from-all-trees)
read values cannot tell a circle from any other space with a proper triangle.

**A circle fails.** Always $s_A(r)\ge AC$, and the largest value of $s_A$ on the circle is taken at the
point opposite C. So $y$ is neither C nor that point. The set where $s_A(r)\le s_A(y)$ is the shortest
arc from A to C, lengthened by the same amount at both ends. It ends at $y$, and it contains the shortest arc from $y$ to C
because $s_A(r)\le Ay+yr+rC$ there. The same is true for B. Two arcs that leave $y$ in the same direction are
nested. But $x$ is inside the first and outside the second, and $z$ is the other way round. An
interval fails since a finite part of it fits in a short arc.

**Every other geodesic space passes.** Put $x$ at A and $z$ at B. We need four points with

$$
AC<Ay+yC<AB+BC,\qquad BC<By+yC<BA+AC.
$$

On a tripod take C at the centre, A and B on two arms and $y$ closer to C on the third. In general write
$I(P,Q)$ for the set of points between P and Q, both included. Suppose that no such four points exist.

*Leaving a corner.* Let $A\notin I(B,C)$ and $B\notin I(A,C)$. Then both upper bounds above exceed the
lower ones. Follow a shortest segment from C to any other point. Both sums start at their lower
bounds and change continuously. While both are below the upper bounds, one of them has to stay at its
lower bound. So the segment starts inside $I(A,C)\cup I(B,C)$.

*A strict triangle covers the space.* Let $A,B,C$ form a strict triangle, let $T$ be the
union of its three sets $I$, and suppose $q\notin T$. Since $T$ is closed, its distance $m$ from $q$ is
positive. Let $0<\delta<m$ and take $p\in T$ with $pq<m+\delta$.

* Say $p\in I(A,B)$, at distance at least $\delta$ from A and from B. Take $A'$ and $B'$ at distance
  $\delta$ from $p$ on shortest segments to A and B. Then $A'B'=2\delta$ and the last step applies to $A',B',p$.
  Follow a shortest segment from $p$ to $q$ for a length $t<\delta$. Both sums are at most $\delta+2t<3\delta$, below the
  upper bounds. So the point is in $I(A',p)$ or $I(B',p)$, not in both, and by continuity always in the same one. At $t=\delta$ it
  arrives at $A'$ or $B'$. That point is in $T$ and nearer to $q$ than $m$, a contradiction.
* So $p$ is always within $\delta$ of a corner. Letting $\delta\to0$, some corner, say C, has $Cq=m$.
  A shortest segment from C to $q$ starts inside $T$. This again gives a point of $T$ nearer than $m$.

Hence $T$ is the whole space, and its diameter is at most twice that of the triangle. So all triangles of less than half the diameter of the space
are degenerate. By the [last part of the proof above](#which-geodesic-spaces-pass) the space
is an interval or a circle. $\square$

The program came out of a partial run of the circle search at size twelve. The proof does not depend on it.

## Twelve operations with reads alone

Three threads, three registers, seven reads and five writes. There are
no final observations. As above `Rx1`
requires a read returning 1, and `Wx1` writes 1.

```
A  Rx1 Ry0 Ry2 Rz1
B  Rx1 Ry0 Rz1 Wy2
C  Wy1 Wz1 Wz2 Wx1
```

**Theorem.** Among geodesic spaces this outcome is impossible exactly on
real trees and circles. A real tree is a geodesic space in which shortest
segments are unique and every geodesic triangle is a tripod, possibly
degenerate. This includes all intervals.

In particular the outcome tests the [conjunction of two older tests](SPACES.md),
one for leaving trees and one for leaving circles.

Twelve is minimal both for ruling out the circle with reads alone and
for ruling out **every tree and the circle together**, even with all
landing orders given. The [lower bound](#why-eleven-is-minimal) uses
the search through eleven. Here is the upper bound and classification.

### Three inequalities

These loops are forced in both landing orders allowed by the local
read constraints. They are also sufficient. With the landings in numerical order,
[the checker](minimal_check.py) verifies that all eight distinct loop
costs are negative by the three inequalities and the triangle inequality.

| Loop | Inequality |
|---|---|
| A1 A2 C1 C2 B3 B4 A3 A4 C3 C4 | $Ax+By+Bz+Cx<Az+Cy$ |
| A3 A4 C3 C4 B1 B4 | $Ay+Bx+By+Cx<Az+Cz$ |
| A3 A4 C3 C4 B1 B2 C1 C2 B3 B4 | $Ay+Bx+Bz+Cx<Az+Cy$ |

Move $x$ to C. This can only help since it minimizes $Ax+Cx$ and
$Bx+Cx$ simultaneously. The whole question reduces to five points.

$$
\begin{aligned}
AC+By+Bz &< Az+Cy,\\
Ay+BC+By &< Az+Cz,\\
Ay+BC+Bz &< Az+Cy.
\end{aligned}
\tag{1}
$$

**A tree fails.** The first and third inequalities imply
$Az+Cy>AC+yz$ and $Az+Cy>Ay+Cz$. On four points of a tree the two
largest of these three sums agree. Each edge of the spanning tree
either contributes equally to all three, or separates two pairs.
All edges making a two-against-two split make the same split, and
contribute twice to each of the two crossing sums.

**A circle fails.** Use $Az\le AC+Cz$ in the first inequality and
$Az\le Ay+yz$ in the other two. For each permutation $P,Q,R$ of
$C,y,z$ this gives

$$
BP+BQ<RP+RQ.
$$

Thus no shortest path from B to one of the three can go through another.
For instance if $BQ=BP+PQ$, then $BQ+BR\ge PQ+PR$. On a circle two
of the three shortest arcs from B must start in the same direction,
and the shorter lies inside the longer. The strict inequalities also
exclude coincidences.

**Five sites are necessary for this outcome.** The strict pairing
inequality requires four distinct points $A,C,y,z$. The three strict
bounds at B exclude B coinciding with $C,y,z$, and $B=A$ would
contradict the first inequality in (1) by $Cy\le AC+Ay$. Since we
can put $x$ at C, five also suffice in every positive case.

**Two witnesses.** In the plane put $y=(0,0), z=(35,0), B=(13,0)$,
$A=(0,12)$ and $C=x=(0,84)$. The three slacks are $14,18,2$.
On a circle of circumference four put $B,y,A,C$ at $0,1,2,3$
respectively, with $x$ at C. Attach a branch at B and put $z$ at
distance $h>0$ along it. The slacks are $2,2h,2$. This works for any
positive $h$, however small, provided the distances to $z$ go through B.

### A distance along a segment has only two possible shapes

Suppose the test fails everywhere. Take any shortest segment
$\gamma:[0,L]\to X$ parametrized by length and any point C. Write
$f(t)=d(C,\gamma(t))$. The triangle inequality puts the graph between
a V and an inverted V. **It must follow one of the two for the whole
segment.**

$$
\begin{aligned}
f(t)&=\max\{f(0)-t, f(L)-(L-t)\} &&\text{for all }t,\quad\text{or}\\
f(t)&=\min\{f(0)+t, f(L)+(L-t)\} &&\text{for all }t.
\end{aligned}
$$

To see why, put $g(t)=t+f(t)$ and $k(t)=t-f(t)$. Both are continuous
and nondecreasing. Suppose $s<t<u$ and

$$
k(s)<k(t),\qquad g(t)<g(u).
$$

Put $y,B,z$ at $s,t,u$ and start A at $y$. The first inequality
of (1) is an equality and the other two are strict. Moving A a
little to the left, to $v<s$, would make the first strict if
$g(v)<g(s)$. So $g$ must be constant just to the left of $s$.
Reversing the segment and exchanging $y,z$ shows that $k$ must be
constant just to the right of $u$. At an endpoint the corresponding
one-sided assertion is vacuous.

If $f$ ever falls strictly below the inverted V, take such a $t$
with $s=0,u=L$. Both strict conditions hold, and persist for all
small positive $s$. Thus $g$ is constant on an initial interval.
Here we use that a continuous function locally constant to the left at
every interior point is constant on the interval, by taking the first
point to reach any intermediate value.

Let $r>0$ be the last point with $g(r)=g(0)$. We have $r<L$. Choose a
new $t$ strictly between 0 and $r$. Then $k(t)>k(0)$, and every $u>r$
has $g(u)>g(t)$. The right-hand assertion makes $k$ constant from
$r$ to $L$. Thus $f$ first falls at speed one and then rises at speed
one, exactly the lower V.

### From the two shapes to the whole space

**Unique shortest segments.** Take C and a segment from $p$ to $q$.
The inverted V in a strict triangle would give two shortest paths
from C to its peak, one via each endpoint. They differ because a
single shortest path through both endpoints cannot end between them.
In a degenerate triangle one of the points lies on the segment between
the other two, which gives the lower V directly. So the lower V always
holds. At its minimum both triangle bounds are tight,
and the segments from C to $p$ and $q$ pass through the minimum point.
Every triangle is a tripod.

**Two different shortest segments.** Take two from $p$ to $q$, of
length $L$. Put C at parameter $s$ on the second where the segments
differ. On the first the lower V would be $|t-s|$, which would give
distance zero at $s$. So the distance is the inverted V,
$\min(t+s,2L-t-s)$. In particular the two points at $s$ are
$2\min(s,L-s)$ apart. The set of parameters where they differ is
both open and closed in $(0,L)$ by this formula and continuity.
Thus the union is an isometric circle.

**Nothing can lie outside that circle.** Otherwise take an outside
point $z$ with a nearest point B on the circle. On any arc shorter
than half a turn with B in its interior, distance to $z$ has an
interior minimum. Only the lower V is possible, with its minimum at B.
Hence $d(z,P)=d(z,B)+d(B,P)$ everywhere on the circle, including the
antipode by continuity. This gives the branch witness above, contradicting
failure of the test.

In fact the distance profiles alone exclude that last case. Scale the
circle to circumference eight with the junction at 0. Follow a shortest
path from the outside point to 0 and continue via 1 to 4. This is still a
shortest path. For distance to the point at 7, the value at 1 is 2. The
lower and upper bounds there are $0$ and $\min(2+2h,6)$ respectively,
where $h>0$ is the distance to the junction from outside. Thus the value
lies strictly between the bounds.

So **a geodesic space is a real tree or a circle exactly when every
distance profile follows one of the two bounds**. On a tree this follows
from the tripod, and on a circle from the two arcs to the antipode.
$\square$

## Twelve writes on four sites

Here is a second way to test the same property, this time specifying the
landing orders. Each digit is the required rank of that write at its register.

```
A  Wx2 Wy2 Wz1 Wz4 Wx3 Wy3
B  Wx4 Wz2 Wy1
C  Wy4 Wz3 Wx1
```

**Theorem.** In geodesic spaces this execution again rules out exactly real
trees and circles. Four sites suffice in every positive case. Both the
number of operations and the number of sites are minimal. Three sites
always fit a tree, by making a tripod with the given three distances.

For $P=B,C$ put $F_P(r)=Pr-Ar$. The condition for this execution is

$$
F_B(x)>F_B(z)>F_B(y),\qquad F_C(x)<F_C(z)<F_C(y).
$$

The first chain comes from loops `A4 A5 B1 B2` and `A2 A3 B2 B3`, the
second from `A1 A3 C2 C3` and `A4 A6 C1 C2`. The checker verifies that
these four force all twelve loop costs to be negative.

**Why trees and circles fail.** The two functions have to rank the three
registers in opposite orders. Both functions are nonincreasing along any
shortest segment starting at A. On a circle two such segments cover the
space. On a tree project each register onto the tripod of A, B, C.
Both differences stay unchanged, and the segments from A to B and from
A to C cover the tripod. In either case two registers share a segment,
which makes the rankings impossible.

**Why four sites suffice everywhere else.** Place $x=C$ and $y=B$. The
chains now say exactly

$$
\max(AC+Bz,AB+Cz)-BC < Az < \min(AB+Bz,AC+Cz).
$$

Take B and C as the endpoints of a shortest segment and A at distance
$t$ along it. For distance to $z$, the two bounds are precisely the V
and inverted V [above](#a-distance-along-a-segment-has-only-two-possible-shapes).
Thus a value strictly between them gives the execution. For instance,
take $B=(0,0), C=(8,0), A=(4,0), z=(4,3)$ in the plane.

If there is no such value, every distance profile follows one of the
two bounds throughout. Indeed the bounds either coincide everywhere
or are disjoint on the whole interior, where continuity prevents a
switch. By the [profile characterization](#from-the-two-shapes-to-the-whole-space)
the space is then a tree or a circle. $\square$

## Why eleven is minimal

The search in [minimal_search.cpp](minimal_search.cpp) with `--ring` uses
the [reductions in MINIMAL](MINIMAL.md#what-a-smallest-counterexample-looks-like)
with three changes.

* A forest of used pairs fits on a line by placing each new endpoint at
  the specified distance from its parent. A cycle suffices to keep a layout.
* Two threads and two registers always fit a circle. Use the four lengths
  of their alternating cycle as consecutive arcs. None exceeds the sum of
  the others. Missing lengths may be filled in from the original metric.
* Keep both kinds of parts that the plane search puts far away. There
  may be no room for them on the circle.

A placement on a line fits a short arc. Otherwise the search tries integer
positions on a circle, checking every retained loop. A tiny perturbation
can make all parts distinct while preserving those strict inequalities.
This also satisfies the discarded sums with only negative coefficients.
Misses go to exact
linear arithmetic with the two choices of arc, followed by replay of the
resulting rational schedule. A failed numerical search proves nothing.

| Operations | Layouts | Executions examined | Impossible on a circle with given landing orders |
|---:|---:|---:|---:|
| 10 | 48,979 | 6,718,561 | 0 |
| 11 | 364,170 | 132,282,783 | 8 |

The lower bound through ten allows observation of **every landing order**.
At eleven, all eight exceptional search cases have other landing orders giving the
same reads on a circle. This proves the lower bound of twelve with reads
alone. Indeed, an eleven-operation read counterexample would also be a
*smallest* counterexample with specified orders. Therefore it survives
the reductions. Distinct write tags suffice since they can always be
merged again after replay.

**Even specifying the landing orders cannot rule out both a circle
and every tree below twelve.** All eight exceptions use two registers and include reads,
as checked by the full run. Any such metric table fits a tree. Join the
registers by a segment of length $l=xy$. Attach each thread P by a
twig of length $(Px+Py-l)/2$ at coordinate $(Px-Py+l)/2$ from $x$.
The triangle inequalities make this possible. It reproduces every
thread-register distance, so the entire execution replays. Thus the
12 is also minimal for this stronger separation, with either observation
rule. Since every exception includes reads, twelve is also the minimum
for a write-only program excluding a circle with specified landing orders.

## The 17 need only one point off the circle

**Bare circle.** The outcome of the [17 operations](MINIMAL.md#seventeen-operations-for-positive-curvature)
is impossible.
Here is a finite certificate covering arbitrary real positions. Fix one
part at zero on a unit circle. In a half-turn, the other $n-1$ parts
each occur once, either in person or as their antipode. Choose which and
in what order, up to reflection. This gives $2^{n-1}(n-1)!/2$ cases.
Coincidences just give gaps of zero length.

Cut through each gap and its antipode. The distance between two parts
is the sum of the lengths of the gaps whose cuts separate them. Indeed,
on a half-turn the moving cut separates the pair for exactly the length
of their shorter arc. A loop slack is therefore the same weighted sum
of its values on these zero-one distances.

Number the loops in the order listed in [minimal_check.py](minimal_check.py),
starting at **zero**. There are 1,920 cases. In each, one of
the sums 0, 2, 3, 0+2, 1+2 and 1+2+3 of loop slacks, written by index, is nonpositive
on every cut of the case, hence on the circle.

This contradicts strict positivity. The check uses only integers.

**One point off.** Use a circumference of eight and the numerical landing
orders. Start at these positions.

| A | B | C | x | y | z |
|---:|---:|---:|---:|---:|---:|
| 0 | 2 | 5 | 0 | 6 | 4 |

All loop slacks are nonnegative. Of 75 distinct sums only three are
tight. In each of them $y$ occurs on the right and never on
the left. Any sufficiently small increase of all its distances works.
The checker also replays a branch of length $1/4$ exactly.

This proves the network table. A shortest cycle is isometric and unless
the whole network is that circle it has an incident extra edge. Put $y$ at the
junction and then a short distance down that edge. The shortest paths back to the
three threads go through the junction, with one exception: the new edge
may start a path to the opposite point that is as long as half the cycle.
Then three equal paths join two points, and [SPACES](SPACES.md#every-complete-space)
has another placement for that graph. Trees fail by the CAT(0) proofs in
MINIMAL.

**Flat cylinders and tori.** Take the circle around a cylinder and
move the specified register perpendicularly by $h$. Each affected
distance $d$ becomes $\sqrt{d^2+h^2}$. Thus even an arbitrarily thin
cylindrical band works. In particular the negative answer for a bare
circle does not make the test immune to topology.

More generally it works in every closed Riemannian manifold of
dimension at least two and nonpositive sectional curvature. Take a
shortest noncontractible loop. Such a loop exists by compactness
(a length-minimizing sequence has a uniformly convergent subsequence
after constant-speed parametrization, and sufficiently close loops
are homotopic). The fundamental group is nontrivial by Cartan–Hadamard.
The loop is a geodesic, and every shorter arc minimizes distance.
Otherwise a shortcut would give two shorter loops, at least one
noncontractible. Every minimizing path between two of its points is
one of the arcs. For a shorter arc use uniqueness in the universal
cover in the same homotopy class. At a half-turn, a competing path
joined to one of the two arcs would give a shortest noncontractible
loop and must join smoothly, so it too is an arc.

Lift to the CAT(0) universal cover and move the register a small distance
normally to the lifted geodesic. Distances to the minimizing lifts
strictly increase by right-triangle comparison. Other lifts cannot
intervene for sufficiently small moves, since a bounded ball contains
only finitely many lifts of each point. This proves the assertion and
includes flat tori of all shapes. Together with the small-patch theorem
in MINIMAL it implies that **every closed Riemannian manifold of dimension
at least two passes the 17**, whether it has positive curvature or not.
[SPACES](SPACES.md#every-complete-space) extends this to complete manifolds. The 17
fail only on those that are simply connected without positive curvature, and on a circle.

## Checks

From the repository root run
`.venv/bin/python -B observation/physical-memory/minimal_check.py --full`.
The default checks through ten operations, verifies the loop reductions,
and replays both twelve-operation programs in the plane and on a circle with a branch.
The full run adds the eleven-operation enumeration and checks all eight
exceptions. The classification of geodesic spaces is a mathematical argument
above. Finding the example took a search restricted to three threads and
three registers. The lower bound has no such restriction.
