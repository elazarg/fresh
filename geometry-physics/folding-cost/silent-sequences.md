# Optimal folding can require arbitrarily many nonmerging folds

For every integer $r\ge1$ there is a set of $6^r$ distinct
integer marks whose optimal collapse uses $4r$ folds. In **every**
optimal collapse the nonmerging folds occur exactly at steps
$1,5,\ldots,4r-3$. A nonmerging fold here preserves the number
of distinct locations in the full current set.

The mechanism is an oriented fine-scale product. It forces the
small copies to synchronize before the optimal schedule can
continue inside them. This proves an unbounded count of silent
folds in optimal schedules. It leaves open whether forbidding
all such folds incurs an unbounded additive excess in length.

## The seed certificate

Use $A=\{0,8,10,29,34,67\}$ in sorted order. The [finite center
search](centers.md) and exact midpoint calculation give $F(A)=4$,
with the unique optimal first crease $65/2$. It merges nothing.
Each of the last three folds must merge, since six locations
cannot be collapsed in two merging folds. Enumerating the
midpoint suffixes gives exactly three optimal schedules:
\[
\begin{split}
 &(65/2,13,31/2,5),\\
 &(65/2,18,21/2,5),\\
 &(65/2,57/2,31/2,21/2).
\end{split}
\]
None of the six trajectories ever hits a crease in any of these
schedules. Viewed as a function of the initial location in a
small neighborhood of each seed mark, the composed map has
slope $\sigma=(+1,-1,+1,-1,-1,+1)$ in all three schedules.

A trajectory is charged at a fold if it misses the crease.
The additional seed property is that **every collapse with at most
four charges on each trajectory first collapses at step four**.
Its proof is a finite exact linear-real calculation. First, if
the first collapse is at step $L$, two trajectories still distinct
before the last step must have been distinct throughout the
preceding steps. At most one hits a crease at any of the $L$
steps, so $L\le8$ under cap four. Creases may be moved into the
occupied interval by substituting the nearest endpoint and
translating subsequent centers. This does not change any
cardinalities and can only reduce charges. It follows that the
search for $L=5,6,7,8$ may use the fixed box $[0,67]$.

For each of those four lengths the checker introduces real
variables for the centers and all six trajectories. At each fold
it imposes both the nonnegativity of the new location and the
disjunction saying it equals either signed difference from the
center. It imposes equality of all final locations and inequality
of at least one pair immediately before the final step.
For each trajectory and each choice of five steps it requires
at least one of those five outputs to be zero. This is exactly
cap four. All four linear-real queries are unsatisfiable.
The arithmetic is exact and the disjunctions include arbitrary
real centers and crease hits. The proof of this additional seed
property is computer-assisted.

## Why the fine copies have to agree

Let $B$ be any finite set with at least two marks and a unique
optimal first crease. Put $f=F(B)$, and define
\[
 P_\varepsilon(B)=\bigcup_{a\in A}\{a+\varepsilon\sigma_a b:b\in B\}
 \qquad(\varepsilon>0).
\]
For sufficiently small $\varepsilon$, the copies are disjoint.
Any of the three seed schedules, applied literally to this set,
takes each small copy to the same translate of $\varepsilon B$.
Indeed the copy misses all the coarse creases and its net slope
is $\sigma_a$, cancelling its initial orientation. Appending an
optimal schedule for the translated fine set gives $4+f$ folds.

For the lower bound, suppose shorter collapses exist at
arbitrarily small scales. Pad them to $3+f$ folds, normalize
the centers to a common bounded interval, and take a subsequential
limit. The limiting centers collapse $A$. Some coarse trajectory
is charged at least four times. This follows directly from the
seed certificate: if all charges were at most three, its first
collapse would be at step four and the listed four-fold schedules
actually charge every trajectory four times.

At every charged coarse step the selected fine copy lies entirely
on one side of the crease for all sufficiently small scales along
the subsequence. The restrictions of those steps to that copy
are isometries. Deleting them by transporting later creases
leaves at most $f-1$ folds, contrary to the definition of $f$.
Thus the optimum is $4+f$.

Now take optimal schedules of length $4+f$ at scales decreasing
to zero. Any subsequential limit is a collapsing seed schedule.
Each coarse trajectory must have at most four charges. Otherwise
its fine copy could be collapsed in fewer than $f$ retained
folds by the same deletion argument. By the seed certificate the
limiting sequence first collapses the coarse set at step four,
using one of the three listed strict prefixes.

In a neighborhood of any such prefix all the fine copies remain
on the prescribed sides of all four creases. After those four
steps the copy from $a$ is therefore a translate
$c_a+\varepsilon B$. Here $c_a$ is the image of the coarse point
$a$ under the first four actual creases. There are exactly $f$
remaining steps, which collapse every one of these translates.
Thus their common next crease must be the unique optimal first
crease of each translate. Those required creases differ by
$c_a-c_b$, so all the $c_a$ are equal. The first four actual
centers have thus collapsed the seed itself and are **exactly**
one of its three optimal prefixes. The fine copies are already
identical when the fifth fold starts.

These statements hold at all sufficiently small positive scales:
a sequence of exceptions would admit the same compact
subsequence argument, and the strict signs at the limiting
prefix would enforce the conclusions on that subsequence.
For an optimal sequence the centers are automatically bounded,
since any fold outside the current interval is a removable
isometry.

Each seed prefix is silent only at its first step. This property
also holds on the entire product. If two seed trajectories meet
during the prefix they have the same ensuing slopes. The fine
copies already have the same local orientation at that meeting
because each has net orientation $+1$ at the end. Thus the copies
meet exactly, while distinct coarse images stay separated for
sufficiently small scales. The suffix acts on one common
translated fine copy. In particular every product optimum
starts at $65/2$, and all optimal schedules consist of one
of the three seed prefixes followed by a translated and
scaled optimum for $B$.

## Iteration on integer marks

Start at $B_1=A$ and use
\[
 B_{r+1}=\bigcup_{a\in A}\{q_r a+\sigma_a b:b\in B_r\},
\]
with a sufficiently large integer $q_r$. This is just the
preceding product at $\varepsilon=1/q_r$, scaled by $q_r$.
The induction preserves the unique optimal first crease and
adds one silent step at the beginning of each consecutive
four-fold block. The suffix directions match on all copies,
so no other copy can disguise a silent fold as a merger.
The three independent choices at each block give $3^r$
optimal crease lists.

For a concrete scale prescription, with $B=B_r$ put
$R=\max(1,\max_{b\in B}|b|)$ and $d=4(r+1)+2$. It suffices
to choose
\[
 q_r=1+(2d+2)d!2^d R .
\]
Here is a conservative exact justification. For any budget at
most $4(r+1)$, the reverse signs and bounds used in the
[center normal form](centers.md) give finitely many linear
branches in the center and terminal-location variables.
Normalize the initial coordinates by adding the fixed number
$R$, so a fixed bounding box works for $0<\varepsilon<1$.
Insist on any particular pattern of equalities or strict
inequalities between trajectory positions by adding linear
conditions. This can determine which steps merge. Comparisons
against the three optimal seed prefixes can use twice the
crease coordinates, so their constants remain integral.
Encode a strict inequality using a slack $t\in[0,1]$ with
$t>0$, and test positivity of its maximum over the closed
polytope. After assigning reverse signs, the active row
coefficients have absolute value at most 2, with integral
affine right-hand sides whose slopes are at most $2R$.
The dimension is at most $d$. Cramer's rule and the determinant
expansion bound the slope of each cleared-denominator
feasibility test by $(2d+2)d!2^dR$. Its constant is an integer.
Each test, including the sign of the candidate slack, is
therefore constant for positive $\varepsilon$ smaller than
the reciprocal of this bound. Apply this to the existence of
a shorter schedule and to counterexamples to the required
prefix or silent indices at optimal length. The qualitative
proof above settles these predicates at sufficiently small
positive scales, and the explicit $q_r$ is in the same
constant regime. It also keeps the input copies disjoint. Along all three
seed schedules every nonzero crease distance and every gap
between distinct occupied locations is at least $1/2$,
since the centers and locations are half-integral. The
scale bound gives $2\varepsilon R<1/2$, so the listed
prefixes have the required sides and gaps at this explicit scale.

For reproduction, run

    .venv/bin/python -B geometry-physics/folding-cost/silent_sequences_check.py

This reruns the exact seed midpoint search, the four
unsatisfiable linear-real queries, and explicit optimal-length
collapses of the 36- and 216-mark examples at the prescribed
integer scales. The latter simulations are upper-bound
witnesses. Their universal lower bounds follow from the
scale argument and the exact small seed certificate.

Asao et al. study a wider planar model with some-layer folds
and no extra points landing in the final punch. Those
operations have different merger and feasibility constraints.
The present amplification uses only all-location absolute-value
folds and the verified first-arrival rigidity of the six marks.
[Asao et al., Folding and Punching Paper](https://erikdemaine.org/papers/FoldPunch_JCDCGGG2016/paper.pdf)
