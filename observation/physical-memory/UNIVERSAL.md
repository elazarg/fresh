# The same local geometry gives the least and the greatest worlds

**Local conformal curvature cannot be recovered even from the complete
list of possible and impossible finite experiments performed anywhere.**
One has to say *where* an experiment must fit.

In each spatial dimension $d\ge2$ there are three smooth spacetimes,
all static products of time with a connected complete Riemannian space.

| Spatial geometry | Local conformal flatness of spacetime | With free motion |
|---|---|---|
| Ordinary hyperbolic space | everywhere | exactly the orders of Minkowski space |
| A particular complete hyperbolic manifold | everywhere | every finite order |
| A metric with varying sectional curvature | fails somewhere | every finite order |

The first two spacetimes are locally **isometric**. Their free histories
are respectively the least among smooth spacetimes of this dimension
and the greatest among [all worlds](LAWS.md#statements). The last two
spacetimes have different local conformal geometry but identical finite
histories. They agree even if every part must stay at rest in the given
static description. In that case they allow everything any symmetric
metric space at rest allows.

The distinction is between the orders that fit inside arbitrarily small
neighborhoods and the orders that fit somewhere, with no bound on size.
[TIDES](TIDES.md) addresses the former. [CYLINDER](CYLINDER.md) gives
a smaller example of the difference, with zero spacetime curvature.

## A hyperbolic surface that contains every finite metric approximately

**Lemma.** There is one connected complete smooth surface $S$ of curvature
$-1$ with the following property. Given any finite metric $D$ and
$\epsilon>0$, there are points $p_i$ in $S$ and $R>0$ such that

$$
\big|d_S(p_i,p_j)/R-D(i,j)\big|<\epsilon
\quad\text{for every }i,j .
$$

For each separate request the surface can even be chosen closed, at
the cost of changing it between requests.

*Proof.* Use copies of one symmetric compact hyperbolic pair of pants, a sphere with three
holes bounded by geodesics of equal length. Double a regular right-angled hexagon across
alternate sides to make it. Gluing matching boundary circles by isometries gives a smooth
hyperbolic metric. See [the construction with right-angled
hexagons](https://www.math.utoronto.ca/~rafi/Teaching/18-MAT1302/Saul-Lectures3-5.pdf#page=3).
One copy with two of its boundaries glued together makes a cap with one boundary. Use
orientable gluings throughout.

Let $a>0$ be the shortest distance from one specified boundary of a
pair of pants to a second one. A corridor consists of $k$ copies in a
row with the third boundary of each capped. Choose the gluings so the
endpoints of the shortest paths coincide at each join. The passage
then has a route of length $ka$.

**No shortcuts.** There is a length-nonincreasing map of this corridor
to $[0,ka]$ taking its two ends to the endpoints. On the first pair of
pants use the distance from its entrance, truncated at $a$.
By symmetry all boundary pairs have distance $a$, so the truncated
function already equals $a$ on the third boundary. Extend it by that
constant over the cap. On successive copies add the preceding lengths.
All functions agree on joins. Their common map does not increase path
length, by subdividing paths crossing the joins, or by approximation
with piecewise geodesic paths transverse to the joins.

**One finite metric.** Make one compact connected piece for each of
its $n$ points, with $n-1$ available boundary circles, one for each
other point. Such pieces are made by gluing a finite tree of pairs of
pants and capping unused boundaries. Give the first piece one extra
boundary for attachment to the rest of the surface. Choose one marked
point in each piece. Bound all their intrinsic diameters by $B_n$,
independent of the desired scale $R$.

For each pair $i,j$ glue in a corridor with
$k_{ij}=\lceil R D(i,j)/a\rceil$ copies. Then

$$
R D(i,j)\ \le\ d_S(p_i,p_j)\ \le\ R D(i,j)+a+2B_n .
$$

For the upper bound take the direct corridor. For the lower bound
collapse the vertex pieces to points, the corridors to edges as above,
and the entire exterior to the first vertex. This gives a
length-nonincreasing map onto the complete graph with edge lengths
$k_{ij}a$. Every walk from $i$ to $j$ has length at least $R D(i,j)$
by the triangle inequality for $D$. This proves the bounds even after
any attachment at the extra boundary. Taking $R$ large and capping that
boundary proves the closed version.

**One surface for all requests.** Enumerate all finite positive integer
metrics. Use the construction for each with $R=a$, and attach its
extra boundary to one free boundary along an infinite row of pairs of
pants. Cap the initial end of the row. Each attached piece is compact.
To leave every compact set one must go arbitrarily far along the row,
at a cost of at least $a$ per full crossing. Thus closed bounded balls
are compact and the surface is complete.

To approximate a real finite metric $D$, the off-diagonal entries
$\lceil mD(i,j)\rceil$ and a zero diagonal give an integer metric
by subadditivity of rounding up. The corresponding block in the
surface has error at most $(1+2B_n/a)/m$ after division by $am$.
Let $m$ grow. $\square$

## From distances to every order

Let $P$ be any finite partial order. Number its vertices in a linear
extension by $h_i=1,\ldots,n$. Make the undirected graph of comparable
pairs, with edge lengths

$$
|h_j-h_i|-\delta,\qquad \delta=1/(2n).
$$

Add edges of length $2n$ between unrelated vertices. Take the shortest
path metric $D$ on this complete weighted graph.

- If $i<j$ then $D(i,j)\le h_j-h_i-\delta$.
- If $i,j$ are unrelated then $D(i,j)>|h_j-h_i|+1$.
  Indeed a path using a long edge already suffices. Otherwise a path
  from lower to higher rank must take at least one downward step,
  since an increasing path would make the endpoints comparable.
  Total variation in rank is at least the rank difference plus two.
  A shortest path is simple and loses less than $1/2$ in discounts.

Approximate $D$ on $S$ to error less than $\delta/2$ after scaling,
and put event $i$ at position $p_i$ and time $R h_i$. Strict comparison
of elapsed time with distance gives exactly $P$. For any desired
partition into chains, travel along shortest paths between successive
events of each chain at speed below one. Extend the paths at rest at
both ends. Hence **one fixed surface realizes every finite order with
every chain partition**, and signals between the chosen paths always
arrive. This also proves the closed-surface assertion for one experiment
in [TRIPLES](TRIPLES.md#proofs).

In fact **any finite list of possible outcomes**, even from different
worlds, can be realized over one closed hyperbolic surface with free
motion. Take the disjoint union of the finite witnessing orders and
use the closed version of the lemma. There is no corresponding claim
about a prescribed list of impossible outcomes.

At rest, the lemma directly gives the comparison with all symmetric
metric spaces by [COMPLETE, Theorem 4](COMPLETE.md#statements).

## Same local geometry, different global results

The static product $-dt^2+h$ with a complete spatial metric is globally
hyperbolic. A future causal path has spatial speed at most one, so
if its time had a finite upper endpoint the spatial path would converge
and the path could be continued. Similarly in the past. Each time slice
is Cauchy.

For $d=2$ use $S$ above. To increase dimension by one replace the
spatial metric $h$ by

$$
dr^2+\cosh^2(r)h,\qquad -\infty<r<\infty .
$$

This is complete since it dominates the product metric and induces the
same topology. The slice $r=0$ preserves distances by projection. It is
locally hyperbolic if $h$ is, as seen from the hyperboloid parametrization
$(\cosh(r)w,\sinh(r))$ for a hyperboloid point $w$. Repeat as needed.
Thus the lemma and all its consequences hold in every dimension $d\ge2$.

These spaces have exactly the local metric of ordinary hyperbolic space.
Time times ordinary hyperbolic space is conformally a Minkowski future
cone via $(t,w)\mapsto e^t w$ and has exactly the finite Minkowski orders
([STILL](STILL.md#different-people-can-be-called-still)). This proves
the first two rows of the table.

## Same global results, different local geometry

In two spatial dimensions change the metric in a small disc of the
initial cap, away from every attached piece, by a nonconstant smooth
conformal factor equal to one outside the disc. For instance choose
a factor equal to two in a smaller disc. The Gaussian curvature is
then different on the inner and outer regions. The lower and upper
distance bounds still hold, since the map to each graph is constant
off its own block and the upper paths stay inside that block.
The metric remains complete.

In higher dimensions take the product of the original $S$ with
$\mathbb R^{d-2}$. Projection again preserves distances on a copy of
$S$, and spatial sectional curvatures include $-1$ and zero.

Neither static spacetime is conformally flat everywhere. In spatial
dimension two the spacetime Schouten tensor has time-time component
$K/2$ for Gaussian curvature $K$, so the Cotton tensor detects its
gradient. In higher dimensions the time-space components of the Weyl
tensor include
$(\operatorname{Ric}_h-\operatorname{Scal}_h h/d)/(d-1)$ up to sign,
nonzero for this product. This proves the third row.

In particular **no criterion applied only to the full set of global
finite outcomes can decide local conformal flatness**, even among
smooth connected globally hyperbolic static spacetimes of fixed dimension.
Localizing the experiments changes the data available to the observer.

## Scope and checks

The surface for all requests is noncompact and has infinite topology. This does not contradict
[rigidity for closed stationary spaces](COMPLETE.md#closed-spaces). It has to be infinite: [no
closed space allows every order](CLOSED.md#the-pattern-of-a-closed-space), and over a closed
space the global outcomes do show whether the spacetime is conformally flat. The argument uses
ordinary hyperbolic surface constructions. Its relation to earlier work on universal metric
spaces has not been assessed. The distance and order arguments are proofs on paper.

Run `.venv/bin/python -B observation/physical-memory/universal_check.py`.
The exact graph construction, including the strict margins for distance
errors, passes on all 5,231 orders through six events numbered in a
linear extension. This check does not model the hyperbolic surface.
