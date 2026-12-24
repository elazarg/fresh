# What a circle cannot do

On a circle a signal travels along the shorter arc. All parts stay at rest,
and distances are symmetric, as in [MINIMAL](MINIMAL.md).

**Eleven operations are necessary and sufficient to tell a circle from a circle
with an arbitrarily short branch, given the reads and final values.** The same test detects every
geodesic space except intervals and circles. With reads alone the minimum lies
between 12 and 14.

This separates two questions about a network. Can a signal leave a path
in a third direction? Can it go all the way around? The 11 tests the
first property and the 19 in MINIMAL test the second. The 17 there
test their conjunction.

| Connected finite network, parts allowed along edges | 11 below | 17 in MINIMAL | 19 in MINIMAL |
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
then have a schedule. To use only reads, append `Ry3` to A and `Rx4` to each
of B and D. Each new read must see a version later than its own thread's
write. They force the same four loops and can all be issued late in the
original witness.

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
The default checks through ten operations and verifies the geometric
certificates. The full run adds the eleven-operation enumeration.
