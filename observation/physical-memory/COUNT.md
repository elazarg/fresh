# Free motion from counts between events

**No choice of still people is needed in any dimension.** The data are finite
orders. Between two related marks, count the other marks actually
present in a larger experiment. The counts can be tested on short chains, even when the experiment
is large.

This answers the question after [STILL, Theorem 1](STILL.md#free-motion-in-every-dimension) if arithmetic
on finite orders is allowed. In three spatial dimensions the rule takes square
roots of counts and checks matrices from chains of at most seven marks. It
never picks a family of stationary histories. It does use more arithmetic
than the [three pair tests on a line](LINE.md).

There are two ideas.

- **Check compatibility on chains.** One earlier chain fixes a common frame
  for a calculation. At two different marks on that chain, the intervals
  ahead to two unrelated signals can have opposite orders of size.
- **Make room for every experiment.** Bisect time intervals repeatedly.
  A sufficiently rich chain generates a solid simplex in the limit. A
  scaled copy of any finite experiment fits inside.

The counts concern a larger experiment that the family **allows**. There is
no assumption that the events of an arbitrary run are uniformly distributed,
and no intrinsic duration is assigned to a given pair of marks.

For example, suppose two earlier marks $u<v$ see the following counts
in a single experiment.

| Earlier mark | Between it and $x$ | Between it and $y$ |
|---|---:|---:|
| $u$ | 60 | 49 |
| $v$ | 29 | 36 |

If $x$ came before $y$, the first row would be impossible by inclusion
of intervals. If $y$ came before $x$, the second would be impossible.
Once the counts have been fitted to geometry the same reasoning rules
out even a light ray between $x$ and $y$. These counts occur on a
spatial line. In the grid of Lemma 3 take $u=(0,0)$, $v=(1,1)$,
$x=(2,30)$ and $y=(7,7)$. The four counts are rectangle areas.

## The rule on finite orders

Use $D=d+1\ge2$ for spacetime dimension. Use the [orders of
STILL](STILL.md#free-motion-in-every-dimension), with one mark per chain.
In a finite order $Q$, for $a<b$ put

$$
N(a,b)=\#\{z\in Q:a<z<b\},\qquad
q(a,b)=\operatorname{round}\big(N(a,b)^{2/D}\big).
$$

Use the same value in the reverse order of the arguments and put $q(a,a)=0$.
Leave unrelated pairs blank. The rounding can be done with integers by
comparing $2^D N^2$ with consecutive odd $D$-th powers.

For a chain $c_0<\cdots<c_m$ form the symmetric matrix

$$
G_{ij}=\tfrac12\big(q(c_0,c_i)+q(c_0,c_j)-q(c_i,c_j)\big),
\qquad 1\le i,j\le m.
$$

**Count.** For each allowed order $P$ and each nonnegative integer $k$,
there is an allowed finite order $Q$ containing $P$ as an induced suborder
and having the following marks. All
counts use this **same** $Q$, including the extra marks outside the tests.

1. **Subdivision.** Choose nested sets of marks
   $P\subseteq S_0\subseteq\cdots\subseteq S_k$. Whenever $x<y$ in $S_i$
   and $i<k$, some $m$ in $S_{i+1}$ satisfies
   $x<m<y$ and $4q(x,m)=4q(m,y)=q(x,y)$.
   In $S_0$ require a chain $b_0<\cdots<b_D$ with
   $$
   |\det G(b)|\ \ge\ \big(q(b_0,b_D)/D^4\big)^D.
   $$
2. **One earlier chain.** Add a chain $a_0<\cdots<a_r$ below all of $S_k$,
   with $r\ge D$ and $\det G(a_0,\ldots,a_D)\ne0$. For every unrelated pair
   $x,y$ in $S_k$, the two lists of counts, after rounding, must cross.
   At some marks $u,v$ of this chain require
   $$
   q(u,x)<q(u,y),\qquad q(v,x)>q(v,y).
   $$
3. **Short chains.** On $S_k$ and the earlier chain together, require
   positive $q$ on all related pairs. On every chain of at most $D+3$ of
   these marks, $G$ has rank at most $D$ and at most one positive eigenvalue.

These are finite checks on a proposed extension. In step 3 one can instead
just test the first $D+1$ marks of the earlier chain and their continuations
by one or two marks.
For the full-rank matrix of the past chain one needs one positive eigenvalue.
For the continuations the rank test then suffices.

**Theorem 1.** A nonempty family of finite histories has exactly the histories
of flat $d$-space with free motion if and only if it obeys
[Order and Forget](LAWS.md#the-laws), [Regroup](FLAT.md#putting-a-traveller-back-together)
and Count.

Regroup allows any partition into chains, including splitting into single
marks. The proof below actually uses $k=0$ to exclude extra orders and
only needs unbounded $k$ starting with a *single mark* to obtain all the
flat orders.

The rule has a fixed form for each dimension. The number of marks in $Q$
has no fixed bound. This is consistent with [the absence of a finite list
of forbidden histories](FLAT.md#sparse-obstructions). The rule does not
answer the more restrictive question of whether just Share events and a
few permitted and forbidden orders suffice as in LINE. A law with unlimited
extensions exists for [every world whose orders can be listed](AXIOMS.md#a-law-that-may-count).
The point here is that the counts are volumes.

## Why no extra orders fit

Write $\langle X,Y\rangle=t_Xt_Y-x_X\cdot x_Y$ and $X^2=\langle X,X\rangle$.
This form has one positive and $D-1$ negative squares.

**Lemma 2.** Steps 2 and 3 put $S_k$ in flat spacetime with exactly the
given order and squared proper times $q$ for related pairs.

*Proof.* The matrix $A=G(a_0,\ldots,a_D)$ is invertible, with a positive diagonal entry
and at most one positive eigenvalue. It is therefore the Gram matrix of
a basis $A_1,\ldots,A_D$ for this form. Put $a_0$ at zero and $a_i$ at
$A_i$. Choose the future to contain $A_1$.

For any tested mark $x$ after $a_D$, including the remaining marks of the
earlier chain, the column

$$
h_i(x)=\tfrac12\big(q(a_0,a_i)+q(a_0,x)-q(a_i,x)\big)
$$

determines a unique vector $X$ by $\langle A_i,X\rangle=h_i(x)$.
Its basis coordinates are $A^{-1}h(x)$. The rank test on the chain
$a_0<\cdots<a_D<x$ forces

$$
X^2=h(x)^T A^{-1}h(x)=q(a_0,x)>0.
$$

Indeed, eliminating the invertible block $A$ must leave a zero block.
The same elimination with $x<y$ appended forces
$(Y-X)^2=q(x,y)>0$. This is the only step needing $D+3$ marks.

All these vectors are future timelike. Their inner product with $A_1$
is positive by inclusion of intervals, since $q(a_0,x)\ge q(a_1,x)$.
If $x<y$ the vector $Y-X$ is future pointing as well. Otherwise adding
the future timelike $X-Y$ to $Y$ would give $X^2>Y^2$, whereas interval
inclusion gives the reverse weak inequality.

Now let $x,y$ be unrelated. If $Y-X$ were future causal, including zero,
then $(Y-U)^2\ge(X-U)^2$ for **every** common past mark $u$. One of the
two witnesses contradicts this. The other excludes the reverse direction.
Thus they are strictly spacelike. This proves the lemma. $\square$

Taking $k=0$ and restricting to $P$ gives the upper inclusion. The rank
calculation has needed no distance on an unrelated pair. Its value, if
wanted, is recovered from the two columns.

**A shorter earlier chain.** There is an equivalent rule for families
if we allow a calculation on two unrelated marks together. Keep just
$a_0,\ldots,a_D$. Replace the crossing requirement by

$$
q(a_0,x)+q(a_0,y)-2h(x)^T A^{-1} h(y)<0
\qquad(x,y\text{ unrelated in }S_k).
$$

This is exactly the sign of $(Y-X)^2$ in the proof. In the construction
below simply omit the witnesses for unrelated pairs. Thus in three
spatial dimensions **five** earlier marks suffice, with two further
marks at a time. The longer version has the advantage that the matrix
tests use only chains. In either version counting the intervals still
uses the whole order.

## Why every flat experiment fits

Apply Count to a single mark with $k$ tending to infinity. By Lemma 2 all
of $S_k$ has a flat realization. In it each subdivision mark is the
ordinary arithmetic midpoint. In the rest frame of its two endpoints,
two legs each of half the total proper time use up the whole available
coordinate time. There is no room for spatial motion.

Translate, boost and rescale so $b_0=0$ and $b_D=(1,0,\ldots,0)$. The other
vertices lie in the compact closed interval between those endpoints. Pass
to a subsequence on which all vertices converge. The determinant bound
becomes $|\det G(b)|\ge D^{-4D}$ in this normalization. Hence the limiting
simplex has nonempty interior even as the number of subdivisions grows.

To see what is filled, start with the segment $[b_0,b_1]$. Repeated
midpoints give any desired dyadic parameter there. Every point so
obtained is strictly before $b_2$, since the future timelike cone is
convex. Bisect towards $b_2$, then towards $b_3$, and so on. In the
finite realizations all these bisections are legal. Parameters with
denominator $2^m$ at each step require at most $Dm$ rounds. Their limits
are dense in the limiting simplex, by successive convex combination
with the next vertex.

Put a scaled translate of any finite strict flat placement in the interior
of that simplex. Approximate its finitely many points by these combinations,
then use the same finite recipes sufficiently far along the subsequence.
Strictness preserves every reach and miss. Forget leaves the desired order,
and Regroup supplies the chain partition. $\square$

## Why flat spacetime passes the counting rule

First make the finite picture on which the counts are wanted.

- Start with a strict realization of $P$. Add the chain $b$ with the
  determinant inequality strict. For example take its $D$ successive
  increments to be $(1,e_i-\bar e)$, where $e_i$ are the coordinate
  vectors in $\mathbb R^D$, $\bar e$ is their mean, and the spatial
  vectors lie in the $(D-1)$-dimensional zero-sum subspace. The Gram
  matrix of the increments is $(1+1/D)\mathbf1\mathbf1^T-I$, with
  determinant of absolute value $D$. Taking cumulative sums preserves
  that determinant, and the total squared time is $D^2$.
- Choose the initial positions generically and rationally within the open
  constraints. Up to depth $k$ there are only finitely many possible
  dyadic combinations. For any two distinct coefficient lists, null
  separation is the zero set of a nonzero polynomial in the initial
  positions. Avoid all those sets at once. Identical lists can use the
  same mark. Add midpoints of the related pairs at each round.
- For an unrelated pair use a frame where the two are simultaneous.
  Earlier marks directly behind each, far enough back to reach both,
  give the two strict comparisons in opposite directions. Choose them
  one at a time, going so far back that each is strictly before **all**
  already chosen marks, including witnesses for other pairs. Perturb to
  rational positions. Finally prepend a rational, affinely independent
  chain far enough in the past. All the witnesses lie on one possible
  traveller's itinerary. No fixed velocity is required.

The remaining point is to get **exact integer data** from a finite order.
An arbitrary random sample would give no reason for a determinant to
vanish exactly.

**Lemma 3 (counting intervals).** Given any finite strict picture at
rational coordinates in $D\ge2$, one can add finitely many marks so
that on every original related pair the rounded count $q$ is exactly a
common positive multiple of its squared proper time.

*Proof.* For a pair of proper time $s$, the open spacetime interval has
volume $c_D s^D$ for a constant $c_D>0$. A translation and a Lorentz
transformation put the ends on one time axis, preserving volume. Dilation
then gives the formula.

Cut the bounded union of the finitely many intervals into regions by
membership in each of them. Their boundaries have volume zero. For each
region of positive volume $V$, add the nearest integer to $L^D V/c_D$
marks in its interior, avoiding all ties. The regions are fixed before
choosing $L$. Thus on every original pair

$$
N=L^D s^D+O(1).
$$

The error is bounded by the number of regions plus the number of original
marks, independently of $L$. Choose $L$ an arbitrarily large multiple of
a common coordinate denominator. Then $L^2s^2$ is an integer, and

$$
N^{2/D}=L^2 s^2+O(L^{2-D}).
$$

The error tends to zero for $D\ge3$, so one rounding recovers the exact
integer on every pair simultaneously.

For $D=2$ use the two null coordinates $t-x,t+x$. Strictness means
the marks have distinct coordinates on each axis.
Scale both coordinates by a common integer so all
original marks are grid vertices. Intervals are open rectangles, and
their areas in these coordinates are exactly the scaled squared proper
times. In a bounding box put one mark inside each unit grid square.
To include an original vertex, replace the interior mark of the square
immediately southeast of that vertex by the vertex itself. These squares
are distinct. This preserves every original interval count. If the
vertex is an endpoint it is the southwest or northeast corner of the
rectangle, so neither mark is inside. For any other
rectangle neither coordinate of the vertex is on its boundary lines, so
membership is unchanged. Choose the remaining interior marks with all
coordinates distinct on each axis, avoiding ties. $\square$

Consequently all ratios, midpoints, ranks and signatures in the rule
are exact. The chosen finite extension passes, completing Theorem 1.

## Scope

The starting idea in causal set theory is to infer proper time from
interval cardinalities. See [Embedding Causal Sets into Minkowski
Spacetime](https://arxiv.org/abs/2111.09331) and [Simpler Embeddings of
Causal Sets into Minkowski Spacetime](https://arxiv.org/abs/2502.09701)
for numerical reconstruction via inner products. Here we get to ask
which finite extensions a family admits. This permits deliberate sampling
of membership regions, exact rounding and a converse by subdivision.
There is no claim that counts in an arbitrary finite trace have this
meaning, or that one can tell who was actually still.

[LINE](LINE.md) handles one spatial dimension with smaller tests. No priority
or minimality claim is made.

## Checks

Run `.venv/bin/python -B observation/physical-memory/count_check.py` from
the repository root. It expands all 248 marks of the introductory
example. In each of $D=2,3,4$ the checker also constructs two
finite orders. One has unrelated marks and two earlier marks witnessing
opposite comparisons. The other has a full round of subdivisions. It
counts the intervals, recovers all squared separations by exact rational
arithmetic, and detects a unit error in one rounded measurement.

All six orders actually fit on a **spatial line**. Place each group of
additional marks in a small rectangle of the two null coordinates,
recording its multiplicity once. The largest example has over 52 billion
marks in total. Only the 14 named marks and the 90 groups need to be
stored. In these examples a line can imitate a higher-dimensional
measurement. The theorem uses the ability to extend **every** starting
order and subdivide to **arbitrary** depth. The examples check neither
universal quantifier.
