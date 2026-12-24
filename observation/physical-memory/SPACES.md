# Three programs, six spaces

**Seven returned values from twelve operations test two geometric properties at once.**
In any geodesic space the [twelve-operation test](RING.md#twelve-operations-with-reads-alone)
succeeds exactly when **both** the [nine writes](#nine-writes-on-a-tree) and the
[eleven-operation test](RING.md#eleven-operations) can succeed. The two older tests use final values.
The new one needs only the values returned during the run. With landing
orders [twelve writes on just four sites](RING.md#twelve-writes-on-four-sites)
give another way to ask the same question.

One can also ask whether **at least one** of the two older tests can succeed. That takes
[nine operations](#nine-operations-for-a-triangle), which succeed exactly when some three points
form a proper triangle. So every combination of the two properties has a test of its own.

| Test | Fails exactly on, among geodesic spaces | Least number of operations |
|---|---|---:|
| [Nine operations on two registers](#nine-operations-for-a-triangle) | Intervals | 9 |
| [Nine writes](#nine-writes-on-a-tree) | Real trees, including intervals | 9 |
| [Eleven operations](RING.md#eleven-operations) | Intervals and circles | 11 |
| [Twelve operations](RING.md#twelve-operations-with-reads-alone) | Real trees and circles | 12 |

There is no fifth combination. An interval fits into every circle and every tree once it is
shrunk, so a test that fails on one of them fails on intervals too.

Both tests of size nine have a converse for **any metric space**. If the final values of the nine
writes are impossible, every finite execution can be reproduced on some tree, with all distances and
times preserved. For the nine on two registers the same holds with a line, apart from one kind of
space with four points.

The last column allows even the full landing orders. Up to eight operations everything
fits a [line at rest](MINIMAL.md#the-search), up to ten a
[circle](RING.md#why-eleven-is-minimal), and up to eleven either a circle or a tree.
These bounds apply to arbitrary programs. The conjunction concerns the **space**.
The two older programs may use different placements, times and even different parts.
With [only isolated sites](#why-geodesic-spaces-matter) the equivalence can fail.

## Six spaces with three yes-or-no questions

All parts are at rest. Each question asks whether *some* placement and timing
gives the specified read values. A single run that misses them cannot give a negative
answer. Flat Euclidean space, the round sphere and hyperbolic space have dimension
at least two. The tree has a branch.

| Program | Line | Tree | Circle | Euclidean | Sphere | Hyperbolic |
|---|---|---|---|---|---|---|
| [12 operations](RING.md#twelve-operations-with-reads-alone) | no | no | no | yes | yes | yes |
| [19 operations](MINIMAL.md#nineteen-operations-for-a-closed-loop) | no | no | yes | no | yes | no |
| [29 operations](ORDERS.md#hyperbolic-space-with-29-or-23-operations) | no | yes | no | no | no | yes |
| **Answers** | **000** | **001** | **010** | **100** | **110** | **101** |

**Three questions are minimal.** Two binary questions give at most four answers,
even if the second depends on the first. These three cost 60 operations in total.
With landing orders the same table costs 51, using 12, 16 and 23. Those totals
are upper bounds.

**At least two questions must cost 14 or more** in any fixed list of three.
Consider just the Euclidean plane, the sphere and the hyperbolic plane.
By the [lower bound through thirteen](MINIMAL.md#the-lower-bound), every shorter
outcome possible anywhere fits the plane. Both curved spaces can reproduce any
planar witness by shrinking it into a small patch, since the inequalities are
strict. Thus shorter questions give identical answers on these three spaces.
One more bit cannot distinguish them. In particular the sum for three fixed
questions is at least $9+14+14=37$, since a question below nine is constant
on all six spaces. For the exact rows displayed above the bound is
$12+14+14=40$.

The first row follows from the classification in RING. For the second, a great circle
carries the 19 and every CAT(0) space forbids them. For the third, the 29 run on a
tripod and in the hyperbolic plane. They fail on every complete manifold of
nonnegative curvature, including the circle. The same proofs apply to the versions
with specified landing orders.

## On finite networks

Let parts sit anywhere along the edges of a connected finite network.

| Question | Programs that run exactly then |
|---|---|
| Is there a cycle? | nine writes, 19 |
| Is there a point with three directions? | 11, 29, 55 |
| Both? | 12, 17 |

[RING](RING.md) proves the entries for 11, 12, 17 and 19. [ORDERS](ORDERS.md)
gives the 29. The nine writes and the 55 are proved below. Outside networks the
answers can diverge. For example, the plane passes the 12 and fails the 17.

## Every complete space

The 17 and 55 have a further use. Together they constrain the curvature and topology
of a complete space. The space may be closed or infinite.

**Theorem.** Let $M$ be a connected, complete Riemannian manifold without boundary.

1. If some loop in $M$ cannot be shrunk to a point, the 19 are possible.
2. Let $M$ have dimension two or more. The 17 are **impossible exactly when** $M$ is simply connected
   and has no positive sectional curvature.

A closed manifold of dimension two or more is never of the kind in part 2. So it always allows
the 17, as [RING](RING.md#the-17-need-only-one-point-off-the-circle) shows directly.
[BEND](BEND.md) proves that the 55 are possible exactly when some sectional curvature is negative.
Together:

**Corollary.** The 17 and the 55 are both impossible in Euclidean space of every dimension and on a
circle, and in no other complete space.

| Space | 17 | 55 |
|---|---|---|
| Euclidean | no | no |
| Hyperbolic | no | yes |
| Sphere | yes | no |
| Flat torus | yes | no |
| Closed surface with two or more holes | yes | yes |

Earlier versions of this statement assumed that $M$ is simply connected. With three more programs one can
name a single space. Among complete spaces, **Euclidean 3-space is the only one** where the 17 and
the 55 are impossible, the 11 are possible (no line and no circle), the
[35 for a third dimension](COMPACT.md) are possible, and the 90 for a fourth are impossible.

*Proof.* Let $\ell(p)$ be the length of the shortest loop through $p$ that cannot be shrunk. It is
positive, and $|\ell(p)-\ell(q)|\le2\,d(p,q)$.

**A place where the loop is almost shortest.** For every $\varepsilon>0$ there is a $p$ with
$\ell(q)\ge(1-\varepsilon)\ell(p)$ for all $q$ within $3\ell(p)$. Otherwise we could step from any
point to a better one again and again. The loops shrink geometrically, so the steps have a finite
total length and converge. At the limit $\ell$ would be zero.

**It is almost a circle.** Take the shortest loop $c$ through such a $p$ and scale its length to 8. Let
two points on $c$ divide it into arcs $a\le b$. A path of length $s$ between them forms a loop
with each arc. Not both can be shrunk, since $c$ cannot. So $s+b\ge8-8\varepsilon$, that is
$s\ge a-8\varepsilon$. As $\varepsilon\to0$, all distances on $c$ tend to those on a circle. The 19
run on a circle with room to spare. This proves 1.

**Part 2.** If $M$ is simply connected without positive curvature, it is CAT(0) and the 17 fail. If it
has positive curvature somewhere, they run in a small patch
([MINIMAL](MINIMAL.md#seventeen-operations-for-positive-curvature)). In the remaining case there is no
positive curvature, but there is a loop that cannot be shrunk. Take the loops $c$ for
$\varepsilon\to0$. Use the places $A,B,C,x,y,z=0,2,5,0,6,4$ from RING, with $p$ at 1. On a circle all
loop sums hold weakly. In the tight ones $y$ occurs only on the right. So it is enough to move $y$ a
little farther from $A$, $B$ and $C$ at once.

A path from $y$ to $A$ or $C$ that is not a deformation of the short arc has length at least about 6.
From $y$ to $B$ both arcs have length 4, and any path that is a deformation of neither has length at
least $4-8\varepsilon$.

* *Such third paths to $B$ have lengths tending to 4, for some sequence $\varepsilon\to0$.* Then three
  paths join $y$ and $B$, and any two form a loop that cannot be shrunk, of length tending to 8.
  By the argument above the distances on all three tend to those in a graph with **three edges of length 4
  between two points**. The 17 run there with room to spare. Measure along each edge from the first
  point. Put $A$ and $x$ at $\frac32$ on one edge, $y$ at $\frac72$ on another, and $B,z,C$ at
  $\frac12,\frac52,\frac72$ on the third.
* *Otherwise* they are all longer than $4+3h$ for some $h>0$ that we may take as small as we like. Move
  $y$ by $h$ at a right angle to $c$. Lift to the universal cover. The straight path to a lifted $A$,
  $B$ or $C$ that deforms to an arc of $c$ starts at nearly a right angle to the move. For the arc
  through the corner at $p$ this is so because its length is within $8\varepsilon$ of the distance,
  which leaves a thin triangle. Without positive curvature, a distance $d$ then grows at least to
  about $\sqrt{d^2+h^2}$. Every other path stays longer than $4+2h$. So all three distances grow by a
  fixed amount and by at most $h$, and for small $\varepsilon$ all loop sums are strict. $\square$

A cusp shows why "almost shortest" is needed. In a hyperbolic cusp the loops get shorter
for ever, and there is no shortest one. The program runs there too.

The three equal paths are not an oddity of the proof. In the graph with three equal edges one cannot
start from a shortest cycle and move $y$ off it. The new edge leads to the opposite point just as fast.

## Nine operations for a triangle

```
A  Rx1 Wx3 Ry0 Wy2
B  Ry1 Wy3 Wx2
C  Wy1 Wx1

Final x = 3, y = 3
```

**Theorem.** In any metric space this outcome is possible exactly when some three points
satisfy all three triangle inequalities strictly, that is, **none of them lies between the
other two**. Nine is minimal, even if the landing orders are given.

*Proof.* The values force three loops in each of the four landing orders they allow.

| Loop | Inequality | With B and C at $x$ |
|---|---|---|
| A2 A3 B1 B3 | $Bx+By<Ax+Ay$ | $xy<Ax+Ay$ |
| A2 A4 B2 B3 | $Ay+Bx<Ax+By$ | $Ay<Ax+xy$ |
| A1 A3 C1 C2 | $Ax+Cx<Ay+Cy$ | $Ax<Ay+xy$ |

Put B and C where $x$ is. Then these are the three strict triangle inequalities for $A,x,y$. The
checker verifies that the three make all other loop sums negative, so there is a schedule. Conversely let
the three inequalities hold for any placement. Since $Bx+By\ge xy$, $By-Bx\le xy$ and $Cy-Cx\le xy$, the
triangle $A,x,y$ is strict. Up to eight operations everything fits a line
([MINIMAL](MINIMAL.md#the-search)). $\square$

**With reads alone** append `Ry3` to A and `Rx3` to B. These eleven operations force the same three
loops. Eleven is minimal by [GEOMETRY](GEOMETRY.md#eleven-operations-with-read-values-alone).
The older program for this question in [COMPLETE](COMPLETE.md#what-follows) has 24.

**What the failure means.** Let every three points of a metric space have one between the other two. By a
theorem of Menger the space is then a subset of a line, or it has exactly four points $P,Q,R,S$ with
$PQ=RS$, $QR=SP$ and $PR=QS=PQ+QR$. These four fit on a circle. So **excluding this one outcome
guarantees that every finite execution can be reproduced on a line**, preserving distances and
times, if the space has more than four points. A geodesic space fails exactly when it is an interval.

**The rectangle.** Fix $x$ and $y$ and give each place P the sum $Px+Py$ and the difference
$Px-Py$. The sum is at least $xy$ and the difference lies between $-xy$ and $xy$. The nine ask that none
of these three limits is attained. On a circle there is a fourth limit, the largest possible sum. The
[eleven](RING.md#eleven-operations) ask that none of the four is attained. That is all that the
extra thread is for.

The search for a line had listed this program among its
[17 first obstructions](MINIMAL.md#the-search). The other 16 have only writes, and
[the checker](minimal_check.py) shows that they all fail on every tree. So among tests of size nine this
is the only one that tells a tree from a line, up to renaming.

"At rest" matters for the registers here. While they rest, the outcome is impossible on a line even if the
threads move. If the registers move too, a line allows it. This agrees with
[GEOMETRY](GEOMETRY.md#eleven-operations-with-read-values-alone), where every nine-operation test that fails on a
line with motion has only writes. The nine writes below are such a test.

## Nine writes on a tree

```
A  Wx1 Wy1 Wz1
B  Wy2 Wz2 Wx2
C  Wz3 Wx3 Wy3

Final x = 1, y = 2, z = 3
```

**Claim.** In any metric space the outcome is possible exactly when four points
violate the tree four-point condition. In a geodesic space it is impossible
exactly on a real tree. The exclusion holds even with arbitrary edge lengths
and infinitely many branches.

[DIMENSION](DIMENSION.md#every-pair-seen-first) has the matching fact for readers. On a tree at
most two of any number of writes can each be the last to arrive somewhere.

*Proof.* The final values force five loops, in every landing order that agrees with them.

| Loop | Inequality |
|---|---|
| B1 B3 A1 A2 | $Ay+Bx<Ax+By$ |
| C1 C3 B1 B2 | $Bz+Cy<By+Cz$ |
| A1 A3 C1 C2 | $Az+Cx<Ax+Cz$ |
| C1 C2 A1 A2 B1 B2 | $Ay+Bz+Cx<Ax+By+Cz$ |
| B1 B3 A1 A3 C1 C3 | $Az+Bx+Cy<Ax+By+Cz$ |

The threads span a tripod, perhaps a degenerate one, with centre $m$. A register hangs off some
point of it, at a depth $s\ge0$ along the leg of one thread, measured from $m$. Its distance to
that thread is shorter by $2s$ than if it hung off $m$, as far from the other two threads as now. Every loop here has the same registers and
the same threads on both sides. So it compares only these savings. Write $X_A$ for the saving
of $x$ if it is on A's leg, and 0 otherwise. The inequalities become

$$
X_B+Y_A>X_A+Y_B,\quad Y_C+Z_B>Y_B+Z_C,\quad Z_A+X_C>Z_C+X_A,
$$
$$
X_C+Y_A+Z_B>S,\qquad X_B+Y_C+Z_A>S,\qquad S=X_A+Y_B+Z_C .
$$

By the fourth, one of $X_C,Y_A,Z_B$ is positive. The program is symmetric under
$A\to B\to C$, $x\to y\to z$, so take $X_C>0$. Then $x$ is on C's leg and $X_A=X_B=0$. The first
inequality gives $Y_A>0$, so $Y_B=Y_C=0$. The second then gives $Z_B>0$, so $Z_A=0$. The fifth
now says $0>0$.

**Conversely, four points suffice.** Suppose four points in any metric space
have one strictly largest pairing sum,

$$
PQ+RS>PR+QS,\qquad PQ+RS>PS+QR.
$$

Put the threads $A,B,C$ at $P,R,S$ and the registers $x,y,z$ at $Q,S,R$.
The five inequalities above say exactly that the diagonal is the unique
**maximum weight matching** of threads to registers, with distance as weight.

| | $x=Q$ | $y=S$ | $z=R$ |
|---|---:|---:|---:|
| $A=P$ | $PQ$ | $PS$ | $PR$ |
| $B=R$ | $RQ$ | $RS$ | $0$ |
| $C=S$ | $SQ$ | $0$ | $RS$ |

Indeed, the first two swaps involving A lose by the strict pairing inequalities,
and the remaining swap loses $2RS>0$. The three-cycles have weights $PS+SQ$
and $PR+RQ$, each bounded above by one of the losing swaps by the triangle inequality.

Why does this produce a schedule? Initially give each thread $i$ a single issue
time $t_i$ for its three writes. To win at its own register $r_i$ it needs

$$
t_i-t_j>d(j,r_i)-d(i,r_i)\qquad(j\ne i).
$$

On every simple cycle the right sides sum to the change in weight on permuting
just that cycle. All such changes are negative, so the strict difference constraints
have a solution. Spread each triple slightly in program order, avoiding ties.
Its winning margins persist. Thus the matching condition is also sufficient.

**If the largest sum always ties, every finite set fits a tree.** Here
is the usual four-point argument. Start with two sites joined by an edge.
When adding $p$, choose two old sites $a,b$ minimizing
$h=(pa+pb-ab)/2$. Attach $p$ by a twig of length $h$ at distance $pa-h$
from $a$ along the path to $b$. The triangle inequalities allow this.
For any other old site $c$, minimality and the tie give

$$
pc+ab=\max(pa+bc,pb+ac).
$$

The distance to $c$ in the enlarged tree satisfies the same identity
by projecting $c$ onto the path from $a$ to $b$. This proves the induction.
Thus **excluding one final outcome of nine writes guarantees that every
finite execution can be reproduced on some tree**, preserving even its
distances and times. Conversely that outcome cannot run on a tree.

For a geodesic space this makes the space itself a real tree. Two points
at the same parameter on shortest segments with the same endpoints must
coincide, by embedding those four points in a tree. For a triangle, take
on each side the point at the distance of the tripod centre from its
endpoints. Embedding these three points and the corners in a tree shows
that the three points coincide. $\square$

## Why geodesic spaces matter

The conjunction at the start can fail when only isolated sites are
available. Take four sites $P,Q,R,S$ with $PQ=3$ and all other distances
between distinct sites equal to 2.

* The nine writes work since $3+2>2+2$.
* For the 11 put $x=R,y=Q,A=S,B=P,C=D=R$. The two chains in
  [RING](RING.md#eleven-operations) become $2<4<5$ and $-1<0<2$.
* The outcome with seven reads requires [five distinct sites](RING.md#three-inequalities).
  It fails here. The [twelve writes](RING.md#twelve-writes-on-four-sites)
  still work. Put $A=P,z=Q,B=y=R,C=x=S$ to get $2<3<4$.

## The 55 operations on a branch

BEND proves that its values force $AB>3a$, $2BC>3b$ and $2CA>3c$ for the distances $a,b,c$ of
the threads to one register O, and that a flat placement cannot satisfy them.

**On a line or a circle** they fail as well. Give each thread its signed distance from O along the
shorter way. The distance between two threads is at most the difference of these numbers, so
the flat bound applies.

**On a branch** they hold. Take a line through O with B at distance $4-e$ on one side and C at
$2-e/4$ on the other. At distance $1-e$ from O towards B attach a twig of length $e$, and put
A at its end. Then $a=1$ and

$$
AB-3a=e,\qquad BC-\tfrac32b=\tfrac e4,\qquad CA-\tfrac32c=\tfrac e8 .
$$

These are BEND's radii with $x=3e/2$, and its order of operations works without change. The
figure can be shrunk to fit any point with three directions. In a network such a point has a
neighbourhood that is a star with shortest paths inside it.

This fits the picture of a tree as an extreme case of negative curvature. A single branch point
passes.

## The other entries

* Small pieces of a sphere and of the hyperbolic plane come as close to flat ones as we like. So the
  nine writes and the 11 operations run there.
* The 19 and 17 fail in every CAT(0) space, which covers lines, trees, flat and hyperbolic space.
  The 17 fail on a circle by an [exact check](RING.md#the-17-need-only-one-point-off-the-circle).
  A great circle of the sphere carries the 19.
* The 55 fail in every complete space of nonnegative curvature, which covers the sphere.

"At rest" matters. The curvature tests fix the parts relative to one another, and
[OPTICAL](OPTICAL.md) says which observers count as that.

## Check

    .venv/bin/python -B observation/physical-memory/spaces_check.py

It checks the counts and distinct columns given the geometric results, derives the
five loops for every compatible landing order, and checks the matching argument
and the 27 ways to hang three registers on a tripod. It checks the isolated
four-site example, including all 4,096 placements for the seven reads.
It decides the
triangle test on a line with moving parts. It replays the nine writes
on a circle, the 17 on three equal edges and in a hyperbolic cusp, and the 55
on twigs down to length $10^{-6}$. The triangle test and the geometric certificates for the three rows
are in [minimal_check.py](minimal_check.py) and [orders_check.py](orders_check.py).
No person has read the proofs.
