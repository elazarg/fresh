# What does Zoom leave out?

In flat space a whole experiment can replace a single event on its own chain.
Call this [Zoom](LAWS.md#what-flat-space-forbids). What else do we need to describe
flat space by its finite histories?

- **At rest with finite delays**, four chains suffice to recognize Euclidean
  geometry and $d+2$ to recognize dimension $d$, given one extension rule.
  [Halve](#a-positive-characterization-at-rest) asks for two round trips where one
  fitted before. This forces midpoints. Both counts are sharp.
- **With free motion** who can signal whom and which events can be made by the same
  traveller are separate questions. Even knowing every finite causal order and
  having Zoom can leave the second question open.

Fix any positive finite spatial dimension $d$ and any bound $n$. Flat means Euclidean
space with signal speed one. At rest each chain stays at one point. With free motion
it follows any timelike path. We compare worlds by the histories of [LAWS](LAWS.md)
with freely placed chains and strict comparisons. Each row below gives a different
world, chosen **after** fixing $n$.

| Compared with flat space | What agrees | What eventually differs |
|---|---|---|
| [More histories](#sparse-obstructions), at rest or with free motion | Every history on at most $n$ chains, however long | A two-level order, one event per chain. This construction uses horizons |
| [Fewer histories at rest](#zoom-at-rest) | Zoom and every history on at most $n$ chains, however long ($n\ge 2$) | A history on $n+1$ chains |
| [Fewer histories with motion](#zoom-in-motion) | Zoom and every history with at most $n$ events **per chain**, with no bound on the number of chains | How often two echoes can exchange order on the same three chains |

All three give differences in read and write results by [HORIZONS, Theorems 1
and 2](HORIZONS.md#statements). In particular the last two rule out identifying
flat space by the six laws, Zoom and any finite battery of tests.
[COUNT](COUNT.md) gives an extension law for free motion using arithmetic on finite orders.

## Sparse obstructions

**Theorem 1.** For $d\ge 2$ there is a finite order of height two that cannot occur in
flat $d$-space although every part on at most $n$ vertices is a forest of signals
realizable in a stationary plane. Its maximum degree is at most $32(d+1)$.
This proves [LAWS, Theorem 7](LAWS.md#what-flat-space-forbids) in all remaining
dimensions.

*Many independent choices.* Take $n\ge 2$ by increasing it if necessary. Put
$D=32(d+1)$ and choose $N>2(1+D+\cdots+D^n)$. On two sides of $N$ vertices each
build a simple bipartite graph of maximum degree $D$, with $m=DN/2$ edges and no
cycle of length at most $n$. Before reaching $m$ edges, more than half of each
side has degree below $D$. Pick one such vertex on the left. Its ball of graph
radius $n$ has fewer than $N/2$ vertices. Join it to an unsaturated vertex on the
right outside that ball, allowing infinite distance. This keeps the required girth.

Choose **any subset** of the $m$ edges. Only the chosen edges give relations, from
left to right. This always defines a partial order. Give each vertex its own chain.

*Too few signs.* In a flat realization let $(t_i,x_i)$ be the event for vertex $i$.
For each candidate edge $ij$ the polynomial

$$
\|x_i-x_j\|^2-(t_i-t_j)^2
$$

is strictly negative for a chosen edge and strictly positive for an omitted edge.
For an omitted edge we require a miss in **both** directions. For a chosen edge
we can even ignore the required direction when counting. We have $k=2(d+1)N$
real coordinates and $m=8k$ quadratics. By [Warren's bound, Theorem 23 in
Alon, Moran and Yehudayoff](https://proceedings.mlr.press/v49/alon16.pdf#page=31),
the number of strict sign patterns is at most

$$
(4e\cdot 2m/k)^k=(64e)^k<256^k=2^m.
$$

So some choice is impossible. This is an existence proof. It does not say which
edges to keep.

*Small parts.* Every induced subgraph on at most $n$ vertices is a forest. Represent
it by closed disks of positive radii in a plane, with external tangencies exactly
on edges and all other disks strictly apart. Start separate trees far apart. Add
each child as a sufficiently small disk tangent at an unused point of its parent.
There are only finitely many other disks to avoid.

Put events at the centres, at times $-r_i$ on the left and $+r_i$ on the right
where $r_i$ is the disk radius. Edges are exactly at signal arrival. Increase all
time differences by a common factor $1+\varepsilon$. For sufficiently small
$\varepsilon>0$ precisely the edges become strict signals. $\square$

For $d=1$ use the [ring](LAWS.md#proofs) of more than $n$ events. Every small
part is a union of paths, so tangent intervals on the line do the same job.

### A larger world with exactly the same small experiments

A single forbidden history need not make a good counterexample among worlds.
Its compulsory extensions under the six laws might expose it much sooner.
Here they do not.

**Corollary 2.** Take flat space at rest or with free motion. There is a strictly
larger world in the sense of [HORIZONS](HORIZONS.md#setting) with the same histories
on at most $n$ chains, of *any length*. It agrees on all programs with at most $n$
parts, counting both threads and cells.

*Proof.* Use the impossible bipartite order above, or the ring in dimension one.
Make a new component with one real clock per vertex. From left to right along a
chosen edge, a signal sent at $s$ arrives at $s$. All other cross-clock signals
never arrive. These are valid arrival maps. No two cross-clock legs compose.
Put one event at 0 on each left clock and one at 1 on each right clock to get the
forbidden history.

Take any finite history on at most $n$ of these clocks, allowing several chains on
one clock. In the disk placement for these vertices replace each mark at time $s$
by a mark at the centre of its disk at time

$$
-r_i+\delta s\quad\text{on the left},\qquad
+r_i+\delta s\quad\text{on the right}.
$$

Across a tangency the test for arrival is exactly $s_{\rm left}<s_{\rm right}$.
Reverse signals and signals across nonedges still miss for small enough $\delta>0$.
The order within each clock is unchanged. This works for arbitrarily many marks
because we choose $\delta$ after seeing them.

Adjoin this component to the original flat world with no signals between components.
It retains every flat history. For any small set of chains the two finite pictures
fit together in flat space by moving them far enough apart. For a program on at most
$n$ parts, restrict the larger world to the lines used by its execution. All histories
of that restriction fit in flat space, so HORIZONS, Theorem 2 transfers the outcome.
The full forbidden history has a distinguishing program by Theorem 1 there. $\square$

Thus even a finite list of forbidden **program results** cannot characterize flat
space among worlds. An $s$-operation program uses at most $2s$ active parts. The
extra component has permanent one-way communication. No claim about this construction
is made under the additional requirement that every signal arrive.

## Zoom at rest

We will use a way of comparing distances directly in a history. Write $AB$ for
the distance between the sites of two chains. To demand $p AB<q CD$ with positive
integer coefficients, compare two walks with the same start and end marks on $A$.

- Require reaches along $p$ round trips to $B$, then a trip to $C$ and back.
- Require misses on a walk to $C$, then $q$ round trips there to $D$, then back
  to $A$.

Omit the connecting legs if $A$ and $C$ are the same chain. The elapsed time must
be above $2p AB+2AC$ and below $2q CD+2AC$. Conversely, choose it strictly between
these bounds and distribute the slack among the legs. A missed leg may have a
negative time difference. Sort all marks on each chain afterwards, perturbing to
avoid ties. A conjunction uses separate marks for each comparison on the same
chains. This gives a finite history witnessing the comparisons wherever they hold,
and every placement of that history preserves them. The history can depend on the
placement.

**Proposition 3 (an exact threshold in sites).** For each $n\ge 2$ there is a compact
subset $X$ of $\mathbb R^d$ with Euclidean delays that obeys Zoom and agrees with
stationary flat space on **every history on at most $n$ chains**, of any length.
Some history on $n+1$ chains is missing. All signals arrive, Any time holds and
echoes commute.

*Proof.* Make a list $F_0,F_1,\ldots$ of all sets of two to $n$ rational points in the
unit ball containing zero. At digit $j=1,2,\ldots$ use alphabet $F_{v_2(j)}$, where
$v_2(j)$ counts the factors of two in $j$. The indices begin

$$
0,1,0,2,0,1,0,3,\ldots
$$

Every alphabet occurs, and every finite prefix recurs arbitrarily late. Write $a_j$
for the minimum distance in the alphabet at $j$. Define

$$
s_1=1,\quad s_{j+1}=s_j a_j/(100n),\qquad
X=\left\{\sum_{j\ge1}s_j f_j : f_j\in F_{v_2(j)}\right\}.
$$

The scales decrease at least geometrically, so $X$ is compact. By using one
nonzero digit we have a rescaled copy of every listed configuration. Any strict
history on at most $n$ stationary sites survives rational approximation, translation
and simultaneous scaling in space and time. So all those histories occur in $X$.

*Zoom.* Truncate all the positions in an experiment after a common finite prefix.
This preserves its strict comparisons for a sufficiently long prefix. For a point
where we want to insert it, keep the first $2^k$ digits of that point. The next
$2^k-1$ alphabets repeat the initial ones because $v_2(2^k+j)=v_2(j)$ for
$0<j<2^k$. The scale ratios repeat too. Copy the truncated positions there, set
later digits to zero, scale time accordingly and translate to the chosen moment.
The copy approaches that event as $k$ grows.

*The first missing configuration.* For any $n+1$ distinct points let $j$ be the
first digit at which they do not all agree. Some two agree there. Their distance
is at most $2\sum_{i>j}s_i<4s_{j+1}$. Some two differ there, so the diameter is at
least $s_j a_j-4s_{j+1}$. Thus the diameter exceeds $2n$ times the least distance.
But $n+1$ equally spaced points on a line have diameter just $n$ times the least
distance. Demand that every pair distance be less than $2n$ times every other by
the walks above. These strict comparisons also force distinctness. $\square$

The metric is inherited from the ambient space. The subset need not contain paths.

### A positive characterization at rest

There is a way to ask for the middle of a segment without reading a clock.

**Halve.** In any history pick two chains $A,B$. Add a single chain $C$. Between
every two marks of $A$ that already contain a round trip through $B$, fit **two**
round trips through $C$. Do the same with $A,B$ exchanged, using the **same** $C$.
Extra marks may be inserted on the old chains. All old comparisons must survive.

Here a trip is a sequence of reaches. For example, if $a<b<a'$ with $a,a'$ on
$A$ and $b$ on $B$, require $a<c_1<a_1<c_2<a'$ with $c_1,c_2$ on $C$ and $a_1$
on $A$. The rule only asks for some extended history. It allows the original
placement to change.

**Theorem 4 (sharp numbers of chains).** Let the world have constant finite
delays satisfying the relay inequality, possibly directed.

1. **Is it Euclidean in some dimension?** Its histories are exactly those of
   stationary Euclidean space in some dimension, allowing zero and infinity,
   if and only if it obeys Halve and **every history on at most four chains**
   fits in stationary Euclidean three-space. Only one direction of inclusion
   is required here.
2. **Is the dimension $d$?** Its histories are exactly those of stationary
   flat $d$-space if and only if it obeys Halve and **agrees on all histories
   through $d+2$ chains** with that space.

Length is unrestricted in both parts. Both bounds are optimal. To recognize
three dimensions, five chains suffice. For a geodesic metric space Halve holds
automatically.

*Symmetry.* Compare the two directions around any triangle by the same
two-walk construction, with reaches on the faster walk and misses on the
other. A strict difference would give a history on three chains impossible
for symmetric delays. Thus $b_{ij}=(d_{ij}-d_{ji})/2$ has zero sum on every
triangle, so $b_{ij}=b_{0j}-b_{0i}$ for a fixed origin. Subtract $b_{0i}$ from
the times on each chain $i$. The delays become $(d_{ij}+d_{ji})/2$. Identify
points at zero mutual delay. We may work with a metric.

*What agreement checks.* On any fixed number of sites the walk comparisons
constrain a distance table up to scale as accurately as desired. For distinct
points normalize by a positive reference distance and bracket all other ratios
by rationals. Distinctness for two sites alone is witnessed by two incomparable
marks. Conversely finite strict histories survive sufficiently small errors in
the normalized table, by scaling event times too.

Consider all finite distance tables of the world, allowing repetitions, positive
rescalings and limits at each size as in [COMPLETE](COMPLETE.md#setting).
Thus an inclusion of histories on a bounded number of chains in a Euclidean
space gives the same inclusion of tables on that many sites. Indeed any actual
table of distinct points can be approximated there by the comparisons. Euclidean
tables of fixed dimension are closed, by translating one site to the origin and
taking a convergent subsequence of bounded placements.

*What Halve forces.* In Euclidean space choose the midpoint. Two trips to it take
the same total time as one to the other end. Strictness leaves room to insert all
the requested marks, including when the ends coincide.

Conversely, take an actual finite table with diameter normalized to one and a
pair $A,B$ at positive distance. For an integer $k$ bracket the ratios to a
diameter pair within $1/k$ of their true values. On the same chains add a walk of
$k$ round trips from $A$ through $B$ made of reaches, and a walk of $k+1$ round
trips of misses between the same endpoint marks. Add both walks also starting
at $B$. This is possible since $AB>0$.

Apply Halve once. In any placement of the extension, concatenating the new trips
on each side gives

$$
4k AC < 2(k+1)AB,\qquad 4k BC < 2(k+1)AB.
$$

These inequalities use the distances in the **new** placement. The brackets keep
its old sites close to the original table after rescaling. Let $k$ grow and take a
convergent subsequence. All new distances stay bounded by the triangle inequality,
which also forces $AC=BC=AB/2$ in the limit. Thus the closed tables admit an
extension by a midpoint of any pair. This applies to tables that are themselves
limits by a diagonal sequence. Repeated sites can be copied after the extension.

*Why four chains suffice in part 1.* Every four sites of a closed table fit
in Euclidean space. In particular, for a midpoint $M$ of $X,Y$ and any $V$,

$$
VM^2=\tfrac12(VX^2+VY^2)-\tfrac14 XY^2.
$$

This is the four-point step. Its geometric background goes back to Wilson and
[Blumenthal](https://scispace.com/pdf/a-note-on-the-four-point-property-hokksd4lsv.pdf#page=1).
Here the midpoint need only exist in an extension of a **limiting table**.
Different extensions may come from different placements.

Let $D$ be the matrix of **squared** distances of a finite closed table. For
two dyadic probability vectors $a,b$ add points $U_a,U_b$ by repeated midpoint
extensions. Use binary averaging trees with leaves repeated in the proportions
$a,b$. Then

$$
d(U_a,U_b)^2
= a^T D b-\tfrac12 a^T D a-\tfrac12 b^T D b
=-\tfrac12(a-b)^T D(a-b).
$$

Indeed this holds for two leaves since the diagonal is zero. If $a=(p+q)/2$
apply the four-point identity to the distances from $U_b$ to the new midpoint
of $U_p,U_q$. Substituting the three formulas for smaller trees gives the stated
one. The same induction works if $b$ splits.

The left side is nonnegative, so by continuity $z^T D z\le0$ whenever $\sum z_i=0$.
Every nonzero such vector is a positive multiple of a difference of probability
vectors. Hence the form $-D/2$ on the zero-sum subspace is positive semidefinite.
Factoring out its null space gives a Euclidean realization by sending site $i$
to $e_i-e_1$, with $e_i$ the coordinate vectors. Thus **every** closed table
is Euclidean.

*How much Euclidean space?* Take the supremum $r$ of the affine dimensions of
these finite configurations. For any simplex present in a closed table, repeat
the midpoint construction finitely often, keeping the old points. The enlarged
tables are Euclidean, so the midpoints are genuine vector averages. Dyadic convex
combinations are dense in the simplex. A scaled translate of any finite placement
of at most that affine dimension fits in its relative interior and can be
approximated jointly. Strictness transfers its history. Thus we get exactly
flat $r$-space for finite $r$, including a point for $r=0$. For unbounded $r$
we get the union over all finite dimensions, equivalently the histories of a
Hilbert space of infinite dimension.

Three chains cannot replace four. Attach a ray to a plane at the origin with
the path metric. It has midpoints. All triples fit in a plane, and it contains
a plane. Yet take two opposite unit vectors, the point at distance one along
the ray, and the origin. Each outer pair is distance two apart and has the
origin as midpoint. Three distinct Euclidean points cannot have the same
midpoint for every pair.

*Fixed dimension, part 2.* If $d\ge2$, agreement through $d+2$ chains gives
the four-chain hypothesis since any four Euclidean points fit in three dimensions.
The resulting $r$ must equal $d$. A regular $d$-simplex requires at least $d$
dimensions, and a regular $(d+1)$-simplex is excluded by agreement on $d+2$
chains. The walk comparisons detect both facts by closedness.

For $d=1$ we only have triples. In any closed table of positive diameter pick
diameter endpoints $P,Q$ at distance one after scaling. Each triple fits on a
line, so each site $X$ has coordinate $x=PX$ and $QX=1-x$. From the triples
with $P$ and with $Q$, the only alternative to $XY=|x-y|$ is
$x+y=XY=1$ with $0<x,y<1$. By repeated bisection of the segment at the $P$
end obtain a site $Z$ at $z=2^{-k}$ different from $x,y$ and with $QZ=1-z$.
The latter equality follows at each step by the triangle inequality along the
subdivided segment. The alternative is impossible for $X,Z$ and $Y,Z$. Hence
$XZ+ZY=|x-z|+|y-z|<1=XY$, a contradiction. All tables fit the line, and the
midpoint argument starting from a distinct pair gives the whole line's histories.

Finally, flat $(d+1)$-space obeys Halve and agrees through $d+1$ chains,
since that many sites span at most $d$ dimensions. This proves sharpness. $\square$

Two assumptions matter. Proposition 3 shows that Zoom cannot replace Halve,
even given agreement on any fixed number of chains. And in Corollary 2 the
enlarged stationary world with horizons actually **obeys Halve**. No trip
returns between distinct clocks of the extra component, and on a single clock
one can put the new chain there too. Finite delays matter.

Zoom puts a copy near one point. Halve constructs a point relative to **two**
old ones while preserving the rest of the experiment.

[SHARE](SHARE.md) replaces the agreement on $d+2$ chains, which refers to flat space, by one
more law and two finite tests. Any two experiments can share two places, and $d+2$ places
cannot be nearly equally far apart while $d+1$ can.

## Zoom in motion

**Theorem 5.** There is a world of trajectories in flat $d$-space with all signals
arriving, closed under Zoom, that agrees with free motion on **every history having
at most $n$ events on each chain**. Some longer history on just three chains is
missing. In particular even the complete collection of ordinary causal orders,
with the chain partition forgotten, leaves a choice.

*Proof.* Allow all continuous piecewise affine trajectories of speed strictly below
one, at rest outside a bounded time interval, with at most $n$ changes of velocity
including starts and stops. Light meets any such receiver exactly once for each send,
and reversing the construction gives the inverse arrival map. The triangle inequality
gives the relay law. Spatial translation, time translation and simultaneous scaling
preserve the class, so Zoom holds.

For up to $n$ events per chain, interpolate each chain by straight segments between
its events and hold it still before and after. There is at most one velocity change
per mark. Strict timelike separation gives the required speed bound. Every reach
or miss depends only on the two marked spacetime points. This includes arbitrarily
many chains with one event each.

*What a long history forces.* On three fixed chains $A,B,C$ compare the first return
times $E_B(t)$ and $E_C(t)$ of signals sent from $A$ at $t$ and reflected immediately
by $B$ and $C$. To force $E_B(t)<E_C(t)$, use two marks $e<f$ on $A$ with $e$ at
$t$, and one mark each on $B$ and $C$.

| Faster chain $B$ | Slower chain $C$ |
|---|---|
| $e$ reaches $b$, and $b$ reaches $f$ | $e$ misses $c$, and $c$ misses $f$ |

Monotonicity gives $E_B(t)<t_f<E_C(t)$. Swap the roles to force the reverse.
Repeat in order on the **same** chains.

Free motion allows arbitrarily many alternations on a line. Keep $A$ at 0, $B$ at 2.
At flashes $t=10i$ put $C$ alternately at 1 and 3, holding still from $t$ through
$t+4$ and interpolating between holds at speed $1/3$. The returns take 4 versus
2 or 6. Put $f$ at $t+3$ or $t+5$, the faster mark just after receipt and the
slower just before receipt. Complete all unspecified comparisons by the placement,
perturbing marks if needed to avoid ties.

*Why there is a uniform bound.* For fixed $n,d$, describe the three paths by
finitely many real parameters (break times, positions and velocities). Each leg
from $P$ at $t$ to $Q$ at $s$ is described by

$$
s\ge t,\qquad (s-t)^2=\|Q(s)-P(t)\|^2.
$$

On the finitely many choices of pieces these are polynomial conditions.
By [Tarski–Seidenberg, Theorem 2.1](https://www.math.uni-konstanz.de/algebra/WS0910/Notes11.pdf#page=3),
eliminating the reflection and return times in both strict comparisons gives
fixed finite Boolean combinations of polynomial signs in $t$ and the parameters.
After fixing the paths, discard identically zero polynomials. The number of roots
is bounded by the sum of the original degrees in $t$, independently of the paths.
Between roots the comparisons are constant. Even counting the roots separately
gives a uniform bound on alternations. A sufficiently long alternating history
therefore fails. $\square$

For both Zoom examples agreement can also cover any prescribed bound on program
length. For $s$ operations the construction in [HORIZONS, Lemma 6](HORIZONS.md#proofs)
uses $s$ issue events and at most $s$ separating marks plus one per used bit.
Complete the remaining comparisons generically. Taking $n\ge 3s$ suffices.

### Putting a traveller back together

The missing law for the second question at the top has a short statement.

**Regroup.** Given a history, keep the order and allow any partition of its events
into chains of that order.

Free motion in flat space obeys Regroup by the interpolation argument. Company and
Forget already allow splitting any chain into singletons. Thus for a world obeying
the six laws, equality with the free-motion histories of flat $d$-space is equivalent
to two conditions.

1. Its ordinary causal orders are exactly the flat $d$-dimensional ones.
2. It obeys Regroup.

The alternating echoes show that even with Zoom, the first does not imply the
second. This reduces the free-motion question to characterizing ordinary orders.
[LINE](LINE.md) gives a finite answer for one spatial dimension by recording
which pairs a listener can hear. [COUNT](COUNT.md) gives a rule in every dimension
using counts in larger orders. A rule as simple as the one for a line is still missing.

## Checks and scope

Run `.venv/bin/python -B observation/physical-memory/flat_check.py`. It checks

- the five-mark example for time reversal and the six-mark example for the
  [two halves of In between](LAWS.md#the-two-halves-of-in-between),
- the transfer of three marks per clock on all 328 labelled forests with three
  vertices on each side,
- repeated prefixes and all 17,550 four-point subsets of a three-digit example,
- the strict bounds from the two subdivided walks on 268 integral triangles,
- the four-point identity, the squared-distance formula and explicit vectors on
  1,225 pairs of dyadic averages, and
- 32 alternating flashes with all 128 marks checked for ties.

These are exact finite checks of the constructions. They do not find the missing
sign pattern, bound the alternations in Theorem 5 or verify the general proofs.
The sharp bound in Theorem 4 counts chains. The sizes of distinguishing programs
are a separate question. No priority claim is made.
