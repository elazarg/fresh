# Finite crease search, and why pair midpoints miss the optimum

For a nonempty finite set $A$, let $F(A)$ minimize the number
of folds $x\mapsto |x-a|$ needed for a collapse. Let $M(A)$
minimize over sequences in which every fold strictly reduces the
number of occupied locations. There is an exact finite crease
search for $F(A)$, with $2^{O(m^2)}$ arithmetic operations
to test a budget of $m$ folds once $|A|\le 2^m$. Nevertheless
no search using only midpoints of currently distinct marks can
compute $F$ in general. Six marks already suffice to witness
this failure, and the failure survives replication at finer
scales.

## A rational linear normal form

Normalize the smallest mark to zero, and write $D=\max A$.
It suffices to use creases in $[0,D]$. At any step, a crease
outside the range of the current marks may be replaced by the
nearest endpoint of the range. The outputs differ by a common
translation, which can be absorbed into the next crease without
further changes. The diameter never increases, and after each
such internal crease the output lies in $[0,D]$. Pad a collapse
with folds centered at its singleton if needed.

For $m\ge1$, let $a$ be the first crease, let $g_j$ for
$j<m$ be crease $j+1$, and let $g_m$ be the terminal location.
For each mark $x$ assign signs $t_1,\ldots,t_m\in\{-1,1\}$.
An exact collapse of length $m$ is equivalent to the linear
conditions
$$
 x=a+\sum_{j=1}^m t_jg_j,\qquad
 g_\ell+\sum_{j>\ell} t_\ell t_jg_j\ge0
 \quad(1\le\ell\le m)
$$
for every assigned sign word, and the box
$0\le a,g_j\le D$. In one direction, unroll
$x_{\ell-1}=a_\ell+s_\ell x_\ell$ from the terminal value and
take $t_j=\prod_{h\le j}s_h$. A zero permits either sign.
In the other direction the displayed inequalities give all
intermediate locations
$x_\ell=g_\ell+\sum_{j>\ell}t_\ell t_jg_j$ nonnegative, and
they satisfy $x_\ell=|x_{\ell-1}-a_\ell|$. Thus merger-free
folds and hits at the crease are included.

Each fixed assignment yields a bounded polytope, so if it is
nonempty it has a vertex determined by $m+1$ independent active
rows. Produce the pool of every possible row without assigning
all the words together. It has $|A|2^m$ initial equalities,
at most $2^m-1$ distinct signed-tail inequality rows, and the
box rows. Enumerate each independent set of $m+1$ rows, solve
its square system, and try the resulting creases on the marks
by direct simulation. A feasible vertex must occur among these
candidates. Reject $|A|>2^m$ first by the two-preimage bound.
The pool then has $O(4^m)$ rows, giving the stated bound.
For a singleton $F=0$. Repeated pair-midpoint folds give a
finite upper bound of $|A|-1$ for the exact minimization.

All row coefficients have absolute value at most one. For
rational marks with common denominator $Q$, Cramer's rule
gives a common denominator $Q|\det R|$ for a witnessed
solution, where $R$ is an $(m+1)$-square active matrix.
In particular $|\det R|\le(m+1)!$, and the rational decision
problem has polynomial-bit certificates when $m\le |A|-1$.
In the real-arithmetic model the algorithm uses only exact
arithmetic and comparisons on input reals. It does not assert
Turing computability from arbitrary approximation oracles for
uncomputable or unspecified real numbers.

There is also an explicit scale cutoff. For fixed integer sets
$U,V$, both normalized to minimum zero, consider
$U+\varepsilon V$ and a fixed budget $m$, with
$D_V=\operatorname{diam}(V)>0$. Use an input row for each
original pair even if locations coincide. Each right-hand side
is affine in $\varepsilon$, with constant and slope integers
and slope bounded by $D_V$ in absolute value. For $d=m+1$,
Cramer numerators have slope at most $d!D_V$ by determinant
expansion. On clearing each active determinant with positive
sign, every feasibility test on a candidate vertex is affine
with integer constant and slope at most $(d+1)d!D_V$ in
absolute value. A nonzero constant therefore fixes its sign for
$$
 0<\varepsilon<\frac1{(d+1)d!D_V}.
$$
With zero constant the sign is fixed for all positive scales.
The feasibility of each sign assignment and hence the existence
of an $m$-fold collapse is constant on this interval.
Combined with a scale-separation limit proof, this supplies
explicit integer scale factors instead of just eventual
existence. In particular it applies at the two consecutive
budgets establishing $F(U+\varepsilon V)$ in [the original
construction](../../sources/tool-proposals/pilots-03/pilot-fold.md). For
that recursive example, one can take
$q=1+(4r+6)(4r+5)!\,\operatorname{diam}(A_r)$ in
$A_{r+1}=qS+A_r$ using the larger budget $m=4r+4$.

## Six marks force the first fold to merge nothing

Use $A=\{0,8,10,29,34,67\}$. Four creases give
$$
\begin{array}{c|l}
 65/2 & \{3/2,7/2,45/2,49/2,65/2,69/2\}\\
 18   & \{9/2,13/2,29/2,33/2\}\\
 21/2 & \{4,6\}\\
 5 & \{1\}.
\end{array}
$$
The independently executable exact recursion in
`centers_check.py` gives $M(A)=5$. A merging crease is
exactly a midpoint of current distinct marks, so this recursion
is exhaustive, with strictly decreasing cardinalities.
At least three cardinality-reducing moves are necessary for
six marks. A length-three collapse would consequently be
entirely merging and is impossible. Thus $F(A)=4$.

Every pair sum of distinct input marks occurs once. If the
first fold merged, it would leave five marks. The three
remaining folds would then all have to merge, since two
merging folds can collapse at most four marks. Hence every
optimal sequence starts with a nonmerging fold. No smaller set
has a gap: with $n\le5$ a strict improvement on the merge-only
upper bound $n-1$ would use at most $n-2$ folds. If one
fold merged nothing, at most $n-3$ merging folds would have to
collapse $n$ marks, which is impossible for $3\le n\le5$.
The cases $n=1,2$ are immediate.

The first crease is in fact uniquely $65/2$. A first crease
outside the initial hull is a global isometry and can be
removed. Within an initial gap, each first-fold distance is
affine in the crease. The second fold must leave at most four
marks, so two disjoint pairs of the first-fold distances have
equal sums. Checking every such equation in every gap gives
41 distinct possible roots, with no identically zero equations.
Adding the six input endpoints of the gaps gives 47 candidates.
Checking their midpoint-only suffixes of length at most three
leaves just $65/2$, neither a mark nor a pair midpoint. A second compact
six-mark example is in [the companion note](first-fold-examples.md).

This seed does not improve the signed-sumset ratio. Six labels
chosen from a three-generator sign cube necessarily include
two antipodal pairs, which would yield a repeated pair sum.
Thus $G(A)\ge4$; the four-fold collapse and the reverse
expansion give $G(A)=4$.

## The nonmerger survives fine-scale replication

Charge a trajectory one unit when its current mark is distinct
from the crease. In a collapsing sequence, a set of distinct
trajectories with at most $k$ remaining charges each has at
most $2^k$ current locations. One proof traces backward from
the final location and sends half the weight to each preimage
of a nonzero output. The output zero has a unique, uncharged
preimage and sends it the whole weight. Every original
location then has weight at least $2^{-k}$.

For the six-mark seed, *every* collapse has some trajectory
charged at least four times. The first crease can either hit a
mark or merge a pair, with the two events mutually exclusive
here, since no sum of two distinct marks is twice an input
mark. Also it cannot merge two pairs. Thus the first fold
leaves at least five distinct successors of charged marks.
They cannot collapse with two further charges each.

Call a coarse fold eligible if it merges two occupied
locations or its crease is itself occupied. A second exact
recursion certifies that every collapse of $A$ using only
eligible folds has a trajectory charged at least *five* times.
To see why this is a finite proof, start each location with
charge budget four, try all marked positions and pair midpoints,
decrement every budget except those at the crease, and on a
merge retain the smaller remaining budget. Reject negative
budgets. Until a singleton forms, at least one budget drops
and no new locations are created. Equivalently any charged-cap
$q$ collapse reaches the singleton within at most $2q$
steps, since two trajectories still distinct before the last
fold were distinct at every preceding step and cannot both
avoid charge at the same step. The supplied recursion performs
11,009 exact normalized state checks at cap four.

Consequently for any fixed nonempty finite $B=-B$, at all
sufficiently small positive scales,
$$
 F(A+\varepsilon B)=4+F(B),\qquad
 M(A+\varepsilon B)\ge 5+F(B).
$$
For the upper bound, run the four coarse folds with the same
centers. At a coarse site away from a crease the fine offsets
stay the same or all reverse. At a crease hit they become
their absolute values, which are still in $B$ by symmetry.
After the coarse collapse they all lie in a translate of
$\varepsilon B$.

For the lower bounds, suppose shorter protocols exist along
a sequence of scales decreasing to zero. Normalize their
creases into a common bounded interval, pad at singletons, and
pass to a convergent subsequence. The limiting coarse protocol
collapses $A$. In the merging-only case, at every actual
merger select a pair of original trajectories at distinct
locations just before the fold. By finiteness the pair can be
fixed at each step along a further subsequence. If the two
locations have distinct limits, the step merges them coarsely.
If their limits coincide, their midpoint converges to that
occupied coarse location. A padded step also has an occupied
limiting crease. Thus the coarse protocol consists only of
eligible folds.

Choose a coarse trajectory with at least four charges for the
unrestricted bound or five for the merging-only bound. At each
such step the entire fine copy of $B$ around it lies on one
side of the actual crease at sufficiently small scales. Those
steps are isometries *on that copy* and can be deleted while
transporting later creases, leaving at least $F(B)$ other
folds. This proves both inequalities. In particular a small
copy's isometry at a step says nothing about mergers elsewhere,
and a globally nonmerging fold can still change distances
between marks on opposite sides. The argument gives a robust
one-fold penalty for excluding global nonmergers. It gives no
unbounded count of nonmerging folds or growing worst-case
$F/G$ ratio. A global merger constraint need not survive
restriction to the particular fine copy used in the proof.

## Reproduction and scope

Run `python3 -B geometry-physics/folding-cost/centers_check.py` for the
standard-library exact certificates. The independent forward
solver uses rational Z3 linear arithmetic and accepts integer
or fractional marks. For example run
`.venv/bin/python -B geometry-physics/folding-cost/centers_decide.py 0 8 10 29 34 67`.

The primary folding-and-punching work uses broader planar
folds and additionally excludes unmarked preimages.
The primary segment-folding work optimizes prescribed crease
segments. These are nearby models, without a direct
midpoint-only claim or exact finite search for this one found
in the targeted check.
[Asao et al., §3](https://www.jstage.jst.go.jp/article/ipsjjip/25/0/25_590/_pdf) ·
[Horiyama et al.](https://orbit.dtu.dk/en/publications/efficient-segment-folding-is-hard/)
