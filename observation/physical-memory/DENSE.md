# Parallel motion from a dense set of observers

In [STILL, Theorem 4](STILL.md#who-finds-flat-space), the conclusion
about parallel motion can be proved directly. **The observers can be
countable. Their paths and clocks need only be continuous.** They must
still have unlimited clock time in both directions.

Use physical Minkowski space of spatial dimension $d\ge2$, with
continuous future timelike paths, one for each observer. Here timelike
means that every two points of a path have strict timelike separation
in the correct order. Use continuous clock parametrizations by the
whole real line. Light travels in the ambient space and all directed
delays are finite constants on these clocks.

**Theorem.** Suppose the events occupied by the observers are dense
in some open region. Then the following are equivalent.

1. The observers have exactly the histories of stationary flat $d$-space.
2. They move in parallel on straight lines.

In the forward direction, after the individual clock offsets are removed,
the entire family of parametrized lines is the image of stationary lines
by **one** time-oriented Minkowski similarity. It also suffices for the
density assumption to hold in the inferred spatial coordinates of part 1.

The statement about histories uses the unrestricted range of available
observers for placements. It does not require any one experiment to fill
a region. A countable dense set of parallel lines is one example.

## Two descriptions of an occupied event

Under 1 the directed delays become symmetric by clock offsets. To see
this, first reset each clock to split its round trip to a fixed observer
equally between the two legs. All delays remain nonnegative by the
triangle inequality. Any remaining asymmetry would give an
[unequal loop](LOOP.md) around a triangle through that observer.
The resulting distances embed in $\mathbb R^d$. Indeed [COMPLETE,
Theorem 4](COMPLETE.md#statements) gives every finite distance table as
a limit of rescaled Euclidean tables, and fixed-dimensional Euclidean
tables are closed. To put all points in one space, place a simplex of
maximal affine dimension. Distances to its vertices determine every other
position in its span. Any two positions so obtained have the right mutual
distance by embedding both with the simplex. Zero-distance duplicates
have the same events and can be identified.

Write $S\subseteq\mathbb R^d$ for the inferred positions. The map

$$
F:\mathbb R\times S\longrightarrow \text{occupied physical events}
$$

takes $(t,x)$ to the event on observer $x$ at shifted time $t$.
It is a bijection preserving in both directions the three possibilities
timelike, null and spacelike, and the time direction for related pairs.
Indeed a light signal issued at $t$ from $x$ reaches observer $y$ at
shifted reading $t+\|x-y\|$ in both descriptions. Coincident events in the image
would give zero round trip. Both descriptions have continuous timelike
paths and every signal arrives.

## Filling the gaps

Here is the extension argument for either direction of this bijection.
Call the domain and range the source and target. Suppose the source
events are dense in an open set $U$ of their ambient spacetime.

At $z\in U$ approach from the strict past along an increasing sequence
of occupied events, and from the strict future along a decreasing one.
The images have limits $p^-,p^+$ with $p^-\preceq p^+$, where
$\preceq$ includes light rays and equality. Indeed both sequences are
bounded in a compact causal interval, and on a causal chain spatial
increments are bounded by time increments. Interleaving sequences shows
the limits on each side do not depend on the choice.

**Two contacts with light.** There are occupied points $w_1,w_2$ on
distinct future light rays from $z$. To see this, move $z$ to the origin.
Take any occupied event $s$ sufficiently near a point $(0,x)$ with
$x\ne0$ small. It is spacelike to the origin. Its path eventually enters
the strict future of the origin, since it receives news from an occupied
event strictly above the origin. It therefore crosses the future cone
at some $w=(r,rn)$, $r>0$, $\|n\|=1$.

These crossings cannot all be on the same ray. If $n$ were common,
$s\ll w$ would imply $s_t<n\cdot s_x$ by projection along $n$.
Take $s$ arbitrarily near $(0,-\varepsilon n)$ inside $U$ to contradict
that inequality. Hence two crossings can be chosen. The crossings
themselves need not lie inside $U$.

For either approximating sequence the future light contact with each
of these two paths tends to its contact at $z$. Bracket the contact
by nearby path marks just before and just after. The former is
spacelike to $z$ and the latter is strictly in its future. Both facts
persist for nearby inputs. Continuity along the target path now gives

$$
p^-\preceq p^+\preceq F(w_i),\qquad (F(w_i)-p^-)^2=0
\quad(i=1,2).
$$

Here $F$ denotes the map in the chosen direction. If $p^-\ne p^+$, both
$F(w_i)$ must be on the same null line through those two points by
equality in the causal triangle inequality. But $w_1,w_2$ are spacelike
to each other. Their images must be spacelike too. Thus $p^-=p^+$.

The common limit extends the map continuously to $U$ by squeezing between
nearby occupied past and future marks. It agrees with the old map at
each occupied event. It still preserves and reflects strict chronology.
For a strict pair put two occupied events between them, using small
neighborhoods at the two ends if necessary. For a pair that is not
strictly ordered, approximate it by occupied pairs without that strict
order, using spacelike perturbations at a null pair. Openness of strict
chronology excludes a new strict comparison. It is injective, since any
two distinct points of an open set have different chronological pasts
or futures inside it, even if they are null related.

By [invariance of domain](https://www.maths.gla.ac.uk/~mpowell/Topological-manifolds-lecture-notes-after-seminar.pdf#page=25)
the extension is a homeomorphism onto an open set. Apply this first to
the inverse if density is known in the physical picture. The closure of
$\mathbb R\times S$ then contains an open set. Thus $S$ is dense in a
spatial ball $B$. In either case we can apply the forward argument on
the **whole tube** $\mathbb R\times B$.

## Why unlimited time matters

The extended map on this tube is smooth and conformal by the
[chronology theorem, Malament, Proposition 15](https://sites.socsci.uci.edu/~dmalamen/bio/papers/GRSurvey.pdf#page=45).
Apply the theorem locally on small open diamonds. The order used here
is ambient chronology, which agrees locally with intrinsic chronology.
More explicitly, the continuous map and its inverse take a timelike
curve to a continuous path whose sufficiently short successive endpoints
are timelike. Cover its image by convex neighborhoods and join successive
endpoints by straight timelike segments inside them. Thus intrinsic
chronology is preserved both ways. Both open domains are strongly causal.
The spacetime dimension is at least three.

For completeness, the flat conformal calculation also takes care of the
case of a null pole. Write $F^*\eta=\psi^{-2}\eta$ with $\psi>0$, where
$\eta$ is the Minkowski metric and $D=d+1$. Flatness gives

$$
0=(D-2)\psi^{-1}\partial_i\partial_j\psi+
\big(\psi^{-1}\Box\psi-(D-1)\psi^{-2}(\partial\psi)^2\big)\eta_{ij}.
$$

This is the Ricci tensor, obtained by substituting
$\Gamma^k_{ij}=-(\delta_i^k\psi_j+\delta_j^k\psi_i-\eta_{ij}\psi^k)/\psi$
in the curvature formula. Thus the Hessian is a multiple of $\eta$.
Equality of mixed third derivatives makes the multiplier constant.
Consequently

$$
\psi(X)=aX^2+b\cdot X+c,\qquad b^2=4ac.
$$

For $a\ne0$ the zero set is the light cone of $-b/(2a)$. For $a=0$ and
$b\ne0$ it is a null hyperplane. **Each meets every complete vertical
line.** Neither is possible in the tube. The factor is constant, so the
Christoffel symbols vanish and $F$ is affine, a Minkowski similarity.

## The other observers

Undo this one similarity. Every occupied observer in the ball now has
events $(s,y)$ at its own shifted readings $s$. For an observer anywhere
else, write its physical event at $t$ as $(T,X)$. The two light contacts
with observer $y$ are at

$$
T\pm\|X-y\|=t\pm\|x-y\|,
$$

with matching signs, where $x$ is its inferred position. Adding gives
$T=t$. Subtracting gives the distances to all $y\in S\cap B$, hence
$X=x$. This proves the forward direction globally.

Conversely parallel straight lines with finite constant delays and full
arrival have the histories of stationary points in their common rest
frame. To see completeness of the lines, their time domains in that frame
are open intervals. Sending to a distinct line and back maps each such
interval onto itself by translation through twice the positive distance.
Thus these intervals are the whole real line. Density in a region gives
dense positions in a ball. Any finite stationary experiment can be
scaled into that ball and its positions perturbed to occupied ones.
Strictness preserves its history. $\square$

This proves the parallel-motion conclusion without the curvature
classification in [FLOW](FLOW.md). That proof uses the extension
argument here, applied to clock shifts and reversals instead of a map
from inferred to physical spacetime. Neither proof settles the case
where neither set has interior in its closure. The proof is geometric.
It has no numerical regularity test.
