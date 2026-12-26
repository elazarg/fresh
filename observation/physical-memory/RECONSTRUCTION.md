# When would reconstruction be complete?

Fix the question before adding examples. Take **connected closed Riemannian
spaces with ordinary time**, freely moving parts and the strict finite
outcomes of [CLOSED](CLOSED.md#setting). Scale each diameter to one. Does
equality of the outcomes imply isometry?

**It does.** This note reduces the question to whether finite placements can
collapse an open region in the limit. [COLLAPSE](COLLAPSE.md) shows that they
cannot, unless the curvature is constant, and that case is settled in
[SPACEFORMS](SPACEFORMS.md). A time-dependent universe, an
infinite space or a restriction on the travelers is a change of problem.

| What we can recover in this class | Argument |
|---|---|
| Spatial dimension | [A small sphere in a chart](WINDINGS.md#dimension-and-the-cost-of-a-second-route) |
| Which tests work locally, hence whether curvature is constant | [Repeated copies](CLOSED.md#many-copies-beside-one-event) and TIDES |
| Infimum elapsed time between marked events of any experiment, in diameter units | [Alternate with its time reverse](WINDINGS.md#a-duration-for-any-closed-space) |
| The full metric if either space has constant curvature | [Identify all loops and their lengths together](WINDINGS.md) for flat and hyperbolic spaces, and [recover rotation multiplicities](SPACEFORMS.md) for spherical quotients |
| The full metric from inclusion of the outcomes of $X$ in those of $Y$, for equal dimensions and **variable curvature in $X$** | [No region of variable curvature collapses](COLLAPSE.md). Variable curvature in $Y$ alone [does not suffice](EQUATOR.md) |
| The full metric given the order on all events at once | [CLOSED, Theorem 6](CLOSED.md#with-all-events-the-shape-is-determined) |

The following criterion
isolates the difference between success on every finite set and success on a
single countable set. In particular **surjectivity, continuity and smooth
geometry do not need separate reconstruction arguments** once the
countable problem is solved.

## One countable experiment would suffice

Take spaces $X,Y$ of the same dimension $d\ge2$. A dense countable set
$E$ in $\mathbb R\times X$ suffices. For each member of a countable basis
of open sets, put a short vertical pair $a_i\ll b_i$ inside it and include
the pairs in $E$. For example use a dense set of places and rational
times. Only strict comparisons will be required. For a target placement
write
$$
 m(a,b)=t'_b-t'_a-d_Y(x'_a,x'_b).
$$
A positive margin means a strict reach. A vertical pair in the source
may be placed anywhere in the target.

**Theorem.** The following are equivalent.

1. $X,Y$ are isometric after diameter normalization.
2. One placement in $\mathbb R\times Y$ of all of $E$ preserves strict
   reaches and strict spacelike pairs.
3. There are numbers $c_i>0$ such that every finite subset of $E$ has a
   placement preserving its strict comparisons with $m(a_i,b_i)\ge c_i$
   for every included pair of the chosen list.
4. For every finite subset, one can keep at least half the original
   elapsed time as margin on all its chosen pairs simultaneously.

The half can be replaced by any fixed fraction in $(0,1]$. In statement
3 the bounds may go to zero arbitrarily fast. They have to be chosen
**before** enlarging the experiment. Finite outcomes alone give positive
margins **after** choosing the experiment. Margins are a tool for analyzing
placements, not an additional observation given to the program.

### From finite placements to strict comparisons everywhere

Clearly 1 gives 4 and 2, each of which gives 3. Assume 3. Place increasing
finite prefixes, set one sample time to zero and take a diagonal limit.
The time of each sample stays bounded because a finite chain of
successive spacelike pairs connects it to the fixed sample, with less
than one time unit per step. Use the [two one-sided limits](WINDINGS.md#passing-to-a-limit-without-assuming-an-embedding)
$F^-(p),F^+(p)$ at each event, approaching from the strict past and
future. That construction uses only compactness, the product distance
formula and density. Let $f$ be the limit on $E$.

We have $F^-(p)\le F^+(p)$, with $f(p)$ between them for samples. If
$p\ll q$, place a chosen pair in the open interval between them. Then
$$
 F^+(p)\le f(a_i)\ll f(b_i)\le F^-(q).
$$
Thus every strict reach stays strict for either choice of sides.
Every strict spacelike pair stays strictly spacelike too. If an image
of $p$ could reach an image of $q$ even weakly, move $p$ a little into
its past, keeping the source pair spacelike. Its new image would strictly
reach the image of $q$, impossible under weak preservation of misses.
Swap the pair to exclude the other direction. On a light contact,
same-sided images are null or equal by approximation from both signs.

### No jumps

A jump at $p$ means $a=F^-(p)\ne F^+(p)=b$. Consider nearby points on
the future light cone of $p$. At any one without a jump the common image
$c$ satisfies $a\le b\le c$ and $a,c$ are null or equal. If $a\ll b$
there is no such point. Otherwise all such $c$ lie on **one** forward
light ray from $b$, possibly at $b$. Indeed a fixed shortest path from
$a$ to $b$ would have to continue without a corner to $c$.

Consequently the nonjump points on this small cone lie on at most one
generator. Two points on different generators are strictly spacelike
in a sufficiently small normal neighborhood, whereas their images would
be comparable.

On any fixed vertical line the jumps are countable, because their open
target time intervals are disjoint. In fact all jumps are countable.
Choose a countable dense set of places. For a jump $(t,x)$ select $d+1$
nearby places $z_j$ from this set off the possible exceptional generator,
in affinely independent unit directions from $x$. This is possible for
$d\ge2$. All $t+d_X(x,z_j)$ are jump times at those places. The map
$$
 (u,w)\mapsto (u+d_X(w,z_j))_{j=0}^d
$$
has invertible derivative there, with rows one followed by the negative
unit directions. Thus the choices of places and jump times give at most
countably many isolated solutions, as in [WINDINGS](WINDINGS.md#only-countably-many-points-can-cost-a-choice-of-lift).

But any one jump would force jumps on a whole small future cone except
possibly one generator, uncountably many. Hence there are none.

### Nothing is missing from the target

The common value $F$ is continuous, by squeezing between past and future
samples whose images approach the same event. It is injective. Only a
light contact could collapse, and two distinct events have different
strict pasts. More explicitly, for a contact $p$ to $q$, moving $p$
slightly forward at its own place gives an event strictly after $p$ and
spacelike to $q$. Thus $F$ preserves and reflects chronology.

For every $t$, spatial projection of $F$ on the slice at $t$ is a
continuous injection $X\to Y$ by strict spacelike separation. It is
onto by compactness and invariance of domain
([Hatcher, Theorem 2B.3](https://pi.math.cornell.edu/~Hatcher/AT/ATch2.pdf)).
So each image slice is the graph of a time function on all of $Y$.

The times on any fixed source vertical line tend to infinity in the
future. Otherwise that increasing function would have a finite limit.
The entire image slice at $t$ lies between the images on this line at
$t-2$ and $t+2$. Their time gap would tend to zero, trapping the spatial
projection in a ball of radius tending to zero, contrary to surjectivity.
The same holds backwards. These bounds are uniform across the slices.
At each fixed target place the graph time varies continuously with $t$
(by compactness and uniqueness of the source point), and runs from minus
to plus infinity. Hence $F$ is onto. Now apply
[CLOSED, Theorem 6](CLOSED.md#with-all-events-the-shape-is-determined).
This proves 1. $\square$

## A precise failure mode

A nonsimilar pair with identical finite results would have to collapse as
follows. In **every**
subsequential limit of normalized finite placements along an exhaustion
of $E$, some open source diamond must collapse onto a point or a single
null geodesic segment. Indeed, if all chosen pairs kept positive limiting
margins, half of each limit would give statement 3 by taking sufficiently
late placements. So one pair has zero limiting margin. Every interior
sample lies in its closed target interval. If there are several shortest
routes, choose a smaller open source diamond. If all interior samples
went to the two endpoints, one can find a constant subdiamond by taking
three strictly ordered interior samples and two with the same image.
Otherwise bracket an interior sample with image strictly between the
endpoints using a proper subinterval ending there. A proper subsegment
of a shortest route is unique, by the corner argument. This gives the
assertion on samples, and then on both envelopes in the open subdiamond.

Thus the question is whether equal finite results always allow
**one sequence avoiding that collapse on every open region at once**.
[COLLAPSE](COLLAPSE.md) shows that for a space without constant curvature
**no** sequence has a limit with such a collapse.
