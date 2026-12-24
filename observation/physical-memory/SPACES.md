# Three programs, six spaces

**Through eleven operations, read values distinguish a point, an interval
of positive length, and all other geodesic spaces as a single class.** A tripod, a circle and a Euclidean plane give exactly the same answers.
At twelve, one outcome separates every tree from the circle, one separates the circle
from every branching tree, and one separates both from the plane.

This holds with all parts at rest, symmetric metric delays, and freedom to
place the parts anew for each outcome. The [classification](#why-eleven-operations-cannot-separate-a-circle-from-all-trees)
also covers isolated sites, where the first tests have two distinct meanings.

Four operations already distinguish a point from every space with two distinct
sites. Run `Wx1 Ry0` and `Wy1 Rx0` at different sites with $x$ and $y$ at
their writers. Both reads can miss the distant write. At one point this would
require each write to precede the other. From here on we group a point with
the intervals when asking which tests have a uniform answer on that class.

The [twelve-operation test for tree distances](#twelve-operations-for-the-four-point-condition) asks
whether some four points have a unique largest sum of opposite distances.
It gives exactly the same answer as the [nine writes](#nine-writes-on-a-tree),
even when only isolated sites are available. Failure of this one outcome means that
**every finite execution fits a tree**, preserving distances and times.
Allow one measured pause between two reads and its
[exact cutoff](#one-local-wait-measures-four-point-hyperbolicity) is twice
the four-point hyperbolicity of the space. On a circle that pause can
approach half a circuit of signal travel time.

## Four questions about geodesic spaces

In a geodesic space every pair of points has a shortest path. Consider two questions.
Can the space do something no tree can do? Can it do something no circle can do?
There are short tests for both questions, their disjunction and their conjunction.

| The specified outcome is possible on | Interval | Branching tree | Circle | Every other geodesic space | With final values | With read values alone |
|---|---|---|---|---|---:|---:|
| [Either](#nine-operations-for-a-triangle) | no | yes | yes | yes | 9 | 11 |
| [Outside trees](#nine-writes-on-a-tree) | no | no | yes | yes | 9 | [12](#twelve-operations-for-the-four-point-condition) |
| [Outside circles](RING.md#eleven-operations) | no | yes | no | yes | 11 | [12](RING.md#twelve-operations-with-one-writer) |
| [Both](RING.md#twelve-operations-with-reads-alone) | no | no | no | yes | 12 | 12 |

All numbers are minima. In the final-values column even giving the full
landing orders cannot lower them.

These are all the **nonconstant** possibilities for a single outcome whose answer
is uniform within each column of spaces. A finite set on a line fits a short arc
or a segment after rescaling, so a yes for intervals forces a yes everywhere. Also, any tree or circle can be included isometrically
in a space of the last kind by attaching a circle or a branch. Thus a yes anywhere
forces a yes in the last column. Other outcomes can distinguish spaces *within*
a column, as the curvature tests do below. The logical combinations concern the
space. The tests may use different placements, times and parts.

With final values the bounds come from the searches through eight for a
[line](MINIMAL.md#the-search), ten for a [circle](RING.md#why-eleven-is-minimal)
and eleven for the union of trees and circles. With returned values alone the
[lower bounds below](#why-eleven-operations-cannot-separate-a-circle-from-all-trees)
are stronger.

All pairs of spaces, with the open ranges, are in [TABLE](TABLE.md).

**Two fixed binary questions identify the four classes.** The two middle rows suffice.
With final values the minimum total is $9+11=20$ operations. With read values
alone it is $12+12=24$. Indeed with two fixed binary
questions each class must have its own answer pair, and each question must split
the four classes two against two. Only the two middle rows do that.

On arbitrary metric spaces the distinction between a proper triangle
and leaving the line is real. The latter takes
[ten with final values or eleven with reads](#ten-operations-for-leaving-the-line-even-with-isolated-sites).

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
With [last values](ORDERS.md#the-last-values-are-enough) the same table costs 51, using 12, 16 and 23. Those totals
are upper bounds.

**At least two questions must cost 14 or more** in any fixed list of three.
Consider just the Euclidean plane, the sphere and the hyperbolic plane.
By the [lower bound through thirteen](MINIMAL.md#the-lower-bound), every shorter
outcome possible anywhere fits the plane. Both curved spaces can reproduce any
planar witness by shrinking it into a small patch, since the inequalities are
strict. Thus shorter questions give identical answers on these three spaces.
One more bit cannot distinguish them. In particular the sum for three fixed
questions is at least $9+14+14=37$, since a question below nine is constant
on all six spaces.

**For read values alone the total is at least 40.** A question of at most
eleven operations is either impossible everywhere or possible on the
circle, every branching tree, the plane, the sphere and the hyperbolic
plane, by the [classification below](#why-eleven-operations-cannot-separate-a-circle-from-all-trees).
Two remaining bits cannot separate those five spaces. Thus the three costs are at least 12, 14 and 14
in increasing order. This bound also holds with landing orders if one
requires the exact rows displayed above.

The first row follows from the classification in RING. For the second, a great circle
carries the 19 and every CAT(0) space forbids them. For the third, the 29 run on a
tripod and in the hyperbolic plane. They fail on every complete manifold of
nonnegative curvature, including the circle. The same proofs apply to the versions
with specified landing orders.

## On finite networks

Let parts sit anywhere along the edges of a connected finite network.

| Question | Programs that run exactly then |
|---|---|
| Is there a cycle? | nine writes, [12 for four points](#twelve-operations-for-the-four-point-condition), 19 |
| Is there a point with three directions? | 11, [12 with one writer](RING.md#twelve-operations-with-one-writer), 29, 55 |
| Both? | [12 for trees and circles](RING.md#twelve-operations-with-reads-alone), 17 |

[RING](RING.md) proves the entries for 11, 17, 19 and the 12 for both properties.
[ORDERS](ORDERS.md) gives the 29. The other entries are proved below.
Outside networks the answers can diverge. For example, the plane passes
both programs of size 12 and fails the 17.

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
loops. Eleven is minimal by the [stationary search below](#why-eleven-operations-cannot-separate-a-circle-from-all-trees).
The older program for this question in [COMPLETE](COMPLETE.md#what-follows) has 24.

**What the failure means.** Let every three points of a metric space have one between the other two. By a
theorem of Menger the space is then a subset of a line, or it has exactly four points $P,Q,R,S$ with
$PQ=RS$, $QR=SP$ and $PR=QS=PQ+QR$. These four fit on a circle. So **excluding this one outcome
guarantees that every finite execution can be reproduced on a line**, preserving distances and
times, if the space has more than four points. A geodesic space fails exactly when it is an interval.
The [next test](#ten-operations-for-leaving-the-line-even-with-isolated-sites)
covers the exceptional four points too.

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

## Ten operations for leaving the line, even with isolated sites

A proper triangle and a failure to fit a line differ on exactly one
family. A **four-point rectangle** here means the four corners with the
*shorter perimeter* distances, so each diagonal has length $a+b$ for
positive side lengths $a,b$. It has no proper triangle but does not fit
a line. Even a square of this kind counts.

Here is the elementary argument for the exception. In a finite set with
no proper triangle take a diameter $pq=L$ and give each point its distance
from $p$ as coordinate. For coordinates $t,u$, if the distance is not
$|t-u|$, degeneracy with each endpoint forces it to be both $t+u$ and
$2L-t-u$. Thus the two points form another diameter, and the four form
a rectangle. A fifth point would have to be at its coordinate difference
from both new endpoints, since it cannot be at distance $L$ from one
without coinciding with the other. The two differences sum to less than
$L$ at every interior coordinate, a contradiction. This also covers an
infinite set. If all finite subsets fit the line, fix the images of two
distinct points. Distances to them determine every other image uniquely.

**Theorem.** One outcome detects exactly the metric spaces that do not
embed isometrically in a line. The minimum is **ten operations with
final values** or **eleven with read values alone**.

```
A  Wx1 Wy1 Wx3 Wz1
B  Rx1 Rz1 Ry0
C  Ry1 Rx0 Wx2

Final x = 3
```

Both locally possible landing orders force these three loops. In numerical
landing order the three inequalities suffice, as the [checker](minimal_check.py)
verifies against all five loop costs.

| Loop | Inequality |
|---|---|
| A1 A2 C1 C2 | $Ay+Cy<Ax+Cx$ |
| A3 A4 B2 B3 C1 C3 | $Az+Bz+Cx+Cy<Ax+By$ |
| B1 B3 C1 C2 | $Bx+Cy<By+Cx$ |

**On a line** write $d_P=Px-Py$ and $s_P=Px+Py$. The first and third
inequalities give $d_A>-d_C\ge-xy$ and $d_B<d_C\le xy$. Also
$s_B>s_C\ge xy$ by the middle inequality and $Ax\le Az+Bz+Bx$.
Thus B is outside the segment and must be beyond $x$, while A lies on
the other side of $x$ from B. Now $Az+Bz\ge AB=Ax+Bx$, and the
middle inequality requires $xy\le s_C<By-Bx\le xy$.

**On any proper triangle** use its vertices for $A,C,x$, put $B=z=A$
and $y=C$. The three conditions become its strict triangle inequalities.
**On any four-point rectangle** go around it in order $A,B,x,C$.
Put $z=A,y=C$. The three slacks are $2AB,2Bx,2AB$.

**Why nine cannot suffice.** Of the 17 cases in the line search the only
one that can run on a tree is the two-register triangle test. It fails on
the rectangle. Every other case consists solely of writes, so cannot be
a different ordering of the same program. Even merging tags cannot
join these possibilities. This proves minimality with final values,
even with landing orders given.

### Eleven operations on three bits

The [earlier binary test](GEOMETRY.md#eleven-operations-with-read-values-alone)
already answers this stronger question. The line fails even with movement.
Here is why all other metrics work at rest.

```
A  Rx1 Ry0 Ry1 Rz0
B  Rz1 Ry0 Ry1 Rx0
C  Wy1 Wx1 Wz1
```

Put A at $x$, B at $z$ and let C write at times $0,r,s$. A must hear
$x,y,z$ in that order and B must hear $z,y,x$. Strict gaps let each
issue its four reads.

* On a proper triangle put C at $z$ and write $a=xz,b=yz,c=xy$. Choose
  $\max(0,2b-2a)<r<b+c-a<s<2b$. These intervals are nonempty by the
  strict triangle inequalities. The arrival orders are
  $a+r<b+c<a+s$ and $s<2b<2a+r$.
* On a four-point rectangle go around in order $x,C,z,y$ with sides
  $a,b,a,b$. Choose $0<r<s<2\min(a,b)$. The orders are
  $a+r<a+2b<a+2b+s$ and $b+s<2a+b<2a+b+r$.

The [search below](#why-eleven-operations-cannot-separate-a-circle-from-all-trees)
proves the lower bound at rest. $\square$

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

## Twelve operations for the four-point condition

Three threads, three registers, six writes and six reads. Only the returned
values count. All registers start at zero.

```
A  Wx1 Wy1 Rx2 Rz0 Ry2
B  Wy2 Wx2 Rz1 Wy3
C  Wz1 Ry3 Rx0
```

**Theorem.** In any metric space this outcome is possible exactly when
four points violate the tree four-point condition. Twelve is minimal
for any realizable read outcome that rules out every tree.

The reads force the writes on each register to land in numerical order.
In particular A reads 2 after writing 1 on both $x$ and $y$. The two
writes by B to $y$ land in program order. Two loops suffice.

| Loop | Inequality |
|---|---|
| A3 A4 B3 B4 C2 C3 | $Ax+By+Bz+Cy<Az+Cx$ |
| A1 A2 B1 B2 A3 A4 B3 B4 C2 C3 | $Ay+Bx+Bz+Cy<Az+Cx$ |

The two loops are necessary. The [checker](minimal_check.py) verifies by
exact linear arithmetic that they force all eleven distinct loop costs
to be negative. Thus they suffice at the specified positions.

**Move $y$ to C and $z$ to B.** This can only help both inequalities.
The first gains the triangle slacks $By+Cy-BC$ and $AB+Bz-Az$.
The second gains $Ay+Cy-AC$ and the same slack at $z$. This leaves

$$
Ax+BC < AB+Cx,\qquad AC+Bx < AB+Cx.
$$

These are precisely the three ways to pair A, B, C and $x$, with one
unique maximum. Conversely any four points with a unique maximum can be
named this way. The [argument for the nine writes](#nine-writes-on-a-tree)
shows that this is exactly what rules out tree distances. For instance,
on a circle of circumference four take $A,C,B,x$ at $0,1,2,3$. The three
sums are $2,2,4$. $\square$

**Why two loops suffice.** There is also a direct schedule. Define

$$
m=\max(Ax-Bx,Ay-By),\qquad r=m+Bx+Ax.
$$

The two loop conditions together are $m+Bx+By+Bz+Cy<Az+Cx$.
Pick the issue time $T$ of B4 in the following open interval.

$$
\max(m,\ r-Az+Bz,\ r-Ay-By)<T<Ax+Cx-By-Cy.
$$

The middle lower bound is just the loop condition. The other two follow
by substituting $Az\le Ax+Bx+Bz$ and $Az\le Ay+By+Bz$ respectively.

Start A1 and A2 near zero, then put B1 and B2 just above $m$ so both
writes of A land before their counterparts in B. Issue A3 and A4 just
after B2's write can reach A, arbitrarily close to $r$. Make C1 land
just after A4's view of $z$, near $r-Az$. Then B3 can see it just
before $T$. Put A5 between the arrivals at A of B1 and B4, after A4.
This is possible by the last lower bound. Finally put C2 and C3 between
$T+By+Cy$ and $Ax+Cx$. They see B4 and miss A1. All choices near
limiting times can be made in this order with sufficiently small gaps
because the interval for $T$ is open. Only the order within a thread
constrains issue times, so $m$ may be negative.

**What this adds to the triangle test.** On arbitrary metric spaces the
two nine-operation outcomes together remove the four-point exception
in the [triangle theorem](#nine-operations-for-a-triangle). Both fail
exactly when every finite set fits a line. Indeed the tree test puts
that set on a tree. If its span branches in three directions, three of its
points form a proper triangle. Otherwise its span is a segment.
With read values alone the same two questions cost 11 and 12.

The two twelve-operation tests have different jobs. This one accepts a
circle and rejects every tree. The [other one](RING.md#twelve-operations-with-reads-alone)
rejects both. It needs seven returned values.

## One local wait measures four-point hyperbolicity

Until now the question has been untimed. Add one constraint to the
[six-read test](#twelve-operations-for-the-four-point-condition).
Let A wait **more than $h$** between `Rx2` and `Rz0`, with $h\ge0$.
All placements and other issue times remain free. Measure distances in
units of signal travel time.

**Theorem.** The outcome is possible exactly when $h<2\delta(X)$,
where $\delta(X)$ is the four-point hyperbolicity of the space.
Thus a single local clock measures a global geometric quantity.
This is a cutoff for *possibility* over all placements and schedules.

For four points let $M_1\ge M_2\ge M_3$ be the three sums pairing them.
Use the [four-point convention](https://arxiv.org/pdf/1803.06324#page=3)
$2\delta(X)=\sup(M_1-M_2)$, allowing infinity. This notion concerns
distances relative to tree distances. For instance, a circle has
positive four-point hyperbolicity.

*Proof.* Both loops traverse A3 to A4. Their slacks must therefore
exceed $h$. Conversely this suffices. In the direct schedule above,
increase $r$ by $h$ in the two lower bounds for $T$, and separate
A3 near $r$ from A4 just above $r+h$. The middle lower bound is now
exactly the stronger loop condition. The two triangle inequalities
still give the other bounds. The rest of the construction is unchanged.

Moving $y$ to C and $z$ to B still helps. With the largest pairing
named $AB+Cx$, the smaller slack is now exactly $M_1-M_2$. Taking
the supremum proves the claim, including failure at equality. $\square$

**On a circle the cutoff is half a circuit.** If the full signal travel
time is $L$, then $M_1\le L$ and $M_2\ge M_1/2$. The latter follows
because the other two sums together are at least twice either distance
in the largest sum, by the triangle inequality. Quarter turns attain
$L/2$ for the gap. On a tree even $h=0$ fails.

**The triangle test has a parallel measurement.** Wait between A2 and
A3, `Wx3` and `Ry0`, in the [nine-operation test](#nine-operations-for-a-triangle)
or its eleven-operation version. The outcome is possible exactly when
some triangle has perimeter minus twice its longest side greater than
$h$. Indeed all three loops cross this gap. Putting B and C at $x$
maximizes their slacks simultaneously, giving precisely the three
triangle slacks. Their minimum is the stated quantity.

The [checker](minimal_check.py) verifies both timed claims for arbitrary
$h\ge0$ by linear arithmetic. In each test, if the displayed slacks
exceed $h$, so do all the other loop slacks. A simple cycle in the
constraint graph with consecutive thread edges can use the chosen
edge at most once, so charging $h$ there leaves a strict schedule.
The untimed minimality bounds do not assume access to a clock.

## The longest wait and curvature

How long can A wait if the apparatus has a bounded size? Let $w(D)$ be the cutoff from the last
section when the two long distances, $AB$ and $Cx$, are at most $D$. In four familiar spaces a
square with diagonals $D$ is best.

| Space | $w(D)$ | As $D$ grows |
|---|---|---|
| Tree | $0$ | $0$ |
| Hyperbolic, curvature $-1/R^2$ | $2D-4R\,\mathrm{arsinh}\big(\sinh(D/2R)/\sqrt2\big)$ | stays below $2R\ln2\approx1.39R$ |
| Euclidean | $(2-\sqrt2)\,D\approx0.586\,D$ | no limit |
| Sphere of radius $R$, $D\le\pi R$ | $2D-4R\arcsin\big(\sin(D/2R)/\sqrt2\big)$ | reaches $\pi R$ |
| Circle of length $L$, $D\le L/2$ | $\max(0,\,2D-L/2)$ | reaches $L/2$ |
| Any metric space | at most $D$ | |

So in a hyperbolic space A never waits longer than $1.39\,R$, however large the apparatus. In a flat
space a larger apparatus always allows a longer wait. On a small part of a circle there is no wait at
all, as on a line.

Write $w_k$ for the entry of constant curvature $k$. A pause tests **every** upper bound $k\le0$ on the curvature.

**Theorem.** Let $M$ be a connected complete Riemannian manifold and $k\le0$. The wait stays within
$w_k(D)$ for all $D$ **exactly when** $M$ is simply connected and all its sectional curvatures are at
most $k$.

For $k=0$ the [17 operations](MINIMAL.md#seventeen-operations-for-positive-curvature) answer this
without a clock. This test has 12 but needs the pause and the number $D$, which has to come
from elsewhere, for instance from two echoes. At small sizes the wait also gives a value. On a closed
manifold of dimension two or more whose largest sectional curvature is $K$,

$$
w(D)=(2-\sqrt2)\,D+\tfrac{\sqrt2}{48}\,K\,D^3+o(D^3).
$$

*Proof.* Write $a=AB$, $b=Cx$, and $M_2\ge M_3$ for the sums $AC+Bx$ and $BC+Ax$, in some order. The wait is limited
by $a+b-M_2$.

**Any space.** By the triangle inequality $M_2+M_3\ge2a$ and $M_2+M_3\ge2b$. So $M_2\ge\max(a,b)$ and
the limit is at most $\min(a,b)$.

**Longer diagonals do no harm.** Glue a segment of length $t$ to the space at A and move A to its free end. Then
$a$, $M_2$ and $M_3$ all grow by $t$, and the limit does not change. So we may take $a=b=D$.
Gluing a segment at a point keeps a space CAT($k$).

**Curvature at most $k$.** Let $\varphi(d)$ be $\sinh(d/2)$, $d$ or $\sin(d/2)$ for curvature $-1$, $0$ or
$1$. Ptolemy's inequality holds in the form

$$
\varphi(a)\,\varphi(b)\le\varphi(AC)\,\varphi(Bx)+\varphi(BC)\,\varphi(Ax).
$$

On the sphere these are the chords. In the half-space model $\sinh(d/2)$ is the Euclidean distance divided by
$2\sqrt{p_nq_n}$, and these factors cancel. In any CAT($k$) space four points have a comparison
quadrilateral with the same sides and no shorter diagonals (Reshetnyak), so the inequality holds there too. (For $k>0$
the perimeter must be less than $2\pi/\sqrt k$.) Also $\varphi(u)\varphi(v)\le\varphi(\frac{u+v}2)^2$.
With $a=b=D$ this gives $\varphi(D)^2\le2\,\varphi(M_2/2)^2$, which is $D+D-M_2\le w_k(D)$. A
square has equality. On the whole sphere, extend the two diagonals along great circles instead.

**The circle.** If the four points lie on a half circle, they lie on a line and the limit is not positive.
Otherwise their four arcs add up to $L=M_2+M_3$, so $M_2\ge L/2$.

**The theorem.** A simply connected $M$ with curvature at most $k\le0$ is CAT($k$). For the converse
note that $w_k(D)\le(2-\sqrt2)D$. Suppose first that some sectional curvature $K$ exceeds $k$. Take a small square in
that direction, with its corners at distance $r=D/2$ from the centre. Its sides satisfy $s^2=2r^2-\frac13Kr^4+O(r^5)$, so it allows
more than $w_k(D)$. Now suppose that $M$ is not simply connected. It has [loops that are almost circles](#every-complete-space),
and quarter turns on them give a wait of almost $D$.

**Small sizes.** The square where the curvature is $K$ gives the lower bound. For small $D$ all four points lie in a
ball that is CAT($K$), which gives the upper bound. $\square$

**What is known.** The value $\ln2$ for the hyperbolic plane is due to
[Nica and Špakula](https://arxiv.org/abs/1408.0250) (2016).
[Jonckheere, Lohsoonthorn and Ariaei](https://ee.usc.edu/~jonckhee/pdf/IM-228_jonckheere_revised.pdf) (2011) propose
the ratio of this quantity to the size as a sign of curvature for networks, and give the bounds
for constant curvature. [Quraishi](https://arxiv.org/abs/2607.24096) (2026) proves the formula for the hyperbolic
plane. By [Buckley, Falk and Wraith](https://www.cambridge.org/core/journals/glasgow-mathematical-journal/article/ptolemaic-spaces-and-cat0/12F0F599B3DA140926CA37946905E84F)
(2009) Ptolemy's inequality holds in a complete manifold exactly when it is CAT(0). The program that measures the
quantity is new here. We have not found the theorem for $k<0$ or the last formula, but searched only briefly.

## Why eleven operations cannot separate a circle from all trees

**Theorem.** With read values alone every outcome possible in any metric
space through ten operations fits a stationary line. At eleven, every
possible outcome that fails on the line has one of exactly two meanings
on arbitrary metric spaces.

1. There is a proper triangle.
2. The space does not embed isometrically in a line.

Thus **every geodesic space other than an interval reproduces every
possible read outcome through eleven**. Every line witness shrinks into
a segment. Every other witness needs only the vertices of a proper
triangle, which all these spaces contain. In particular, even asking
*all* these questions adaptively cannot tell a single tripod from a
circle. At twelve the [four-point test](#twelve-operations-for-the-four-point-condition)
separates them. In fact **twelve is the first size for each pair** among
a branching tree, a circle and any space in the last column of the
[four-question table](#four-questions-about-geodesic-spaces). The four-point
test separates the tree from either of the other two, and the
[seven-read test](RING.md#twelve-operations-with-reads-alone) separates
those two from each other.

The two meanings agree in geodesic spaces. With isolated sites they
disagree on exactly the four-point rectangles. The theorem classifies
outcomes that **fail on a line**. An outcome that fits a line may still
require more sites than a small finite metric provides.

**Search.** The stationary claim requires a separate lower bound.
Allowing motion on the line, as in
[GEOMETRY](GEOMETRY.md#eleven-operations-with-read-values-alone), gives
more placements. A replay with moving parts would leave the stationary
question open.

Take a shortest counterexample to the line and distinguish all writes.
For each execution try to reproduce its landing orders on a line.
When this fails, try all locally consistent landing orders with the same
read tags by exact linear arithmetic. A single successful replay is
enough. The [enumerator](minimal_search.cpp) has a separate mode
`--line-reads`. In particular it keeps final reads that belong to no loop,
since they can still force an order.

Here are the reductions for this mode. In each deletion, the smaller
outcome is possible in the original space and a replay on a line would
extend to a replay of the original read values.

* A one-operation reader can sit at its register. A register with no
  writes or no reads can be dropped. If just one thread with several
  operations uses a register, restore that register at the thread and
  insert its accesses in order, interleaving any one-operation writers
  at that register.
* A thread's first operation can be dropped if it reads the initial
  value, or if it writes before all other accesses to that register.
  Issue it early on replay. In the write case replace reads of its tag
  by reads of the initial value before deleting it. No original read
  required the initial value there. An unread thread-final write can be
  issued after everything else. This includes one-operation writers.
* On consecutive accesses by one thread to one register, drop a read
  repeating the same tag as the preceding read or write. For two writes
  consecutive at the register too, with no intervening read, drop the
  first. Restore the dropped operation next to its neighbour.
* A forest of used thread-register pairs fits a line by attaching
  endpoints one at a time. With two registers $x,y$ also skip the case
  where $y$ occurs only twice. It must have a write and a read in
  distinct threads A and B. Preserve every distance to $x$. To see the
  write put A and B on the same side of $x$ and $y$ between them.
  This minimizes $Ay+By$ at $|Ax-Bx|$. To miss it put $y$ far away.
  Either way the original issue times work.

Through eight even the landing orders fit a line. The remaining sizes use
the same metric impossibility certificates and line placement checks
as [MINIMAL](MINIMAL.md#the-search). Counts are for the reduced search.

| Size | Layouts | Cases | Sent to exact check | Fail on a line with reads alone |
|---:|---:|---:|---:|---:|
| 9 | 9,032 | 476,197 | 2 | 0 |
| 10 | 61,466 | 9,030,210 | 33 | 0 |
| 11 | 435,697 | 179,973,721 | 851 | 16 |

For the cases sent to exact checking, [minimal_check.py](minimal_check.py)
solves directly for stationary positions and issue times. It simulates
each successful schedule in rational arithmetic. For the 16 remaining
cases it checks the following stronger statements.

**Every proper triangle works in all 16 cases.** Write the side lengths
as $a+b,b+c,c+a$ with $0<a\le b\le c$, renaming vertices as needed.
The checker places each thread and register on one of these three
vertices. Each loop slack is linear in $a,b-a,c-b$. It verifies that
the first coefficient is positive and the others nonnegative, so the
same placement works for any side lengths in this order.

**Exactly six cases also work on every four-point rectangle.** For
these the checker places the parts at corners and checks each slack
has nonnegative coefficients in the two side lengths, at least one
positive. The other ten cases use two registers. For any two fixed
registers the distances to them from all four corners fit a line. For
opposite corners put the other two between them. For adjacent corners
extend the side in both directions by the other side length. Coincident
registers are immediate. Thus a two-register outcome that fails on the
line must fail here too.

Together with the [four-point exception](#ten-operations-for-leaving-the-line-even-with-isolated-sites)
this proves the classification. Merging tags takes a union of the
possibilities for distinct tags. The two answers are nested, so the
union introduces no third answer. $\square$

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
It checks the triangle test on a line with moving parts. It replays the nine writes
on a circle, the 17 on three equal edges and in a hyperbolic cusp, and the 55
on twigs down to length $10^{-6}$. The triangle test and the geometric certificates for the three rows
are in [minimal_check.py](minimal_check.py) and [orders_check.py](orders_check.py).
For the stationary line search run

    .venv/bin/python -B observation/physical-memory/minimal_check.py --full

No person has read the proofs.
