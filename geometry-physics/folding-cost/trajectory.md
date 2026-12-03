# A rank obstruction for crease schedules

For a finite set $A$ of real marks, write $r(A)$ for its affine
dimension over the rationals, equivalently the dimension of the
rational span of its differences. Each signed sumset on $k$
generators has rank at most $k$. A fold decreases rank by at most
one. There is an exact test for when that decrease is available,
even though the crease can be any real number.

## The rank of one fold

Fix a crease $a$ and split the marks into the two sides of $a$.
A mark at the crease may be assigned to either side. If only one
side is nonempty, the fold is an isometry on $A$. Otherwise let
$W$ be the rational span of all differences between points on
the same side, and let $u,v$ be representatives of the left
and right sides. Then
$$
r(\{|x-a|:x\in A\})
=\dim_{\mathbb Q} W+
 {\bf1}_{\,u+v-2a\notin W},
\qquad
r(A)=\dim_{\mathbb Q}W+{\bf1}_{\,v-u\notin W}.
$$
Within each side the fold either preserves or negates the
differences. The displayed cross difference is the only extra
generator needed. This proof also covers a crease mark.

In particular a rank drop is available at a specified nonempty
cut of the sorted marks if and only if the within-side span
has dimension $r(A)-1$. To realize it, put the crease at the
midpoint of the two successive marks at the cut and use them
as the representatives. The cross difference is then zero.
More generally all creases in the open cut interval giving a
drop are exactly the ones in $(u+v)/2+W$. Equivalently, the cut
indicator is the restriction of a rational affine functional
on the affine span of the marks. This is a test on the ordered
affine relations, even when the available crease values are real.

If a rank-$k$ set collapses in $k+c$ moves, let $z$ and $p$ count
the rank-neutral and rank-increasing moves. Each rank change
is at most one in absolute value by the two formulas. The rank
balance gives $z+2p=c$. In particular a schedule with no excess
over rank can use only rank-lowering cuts.

## Generic full signed sums

Suppose the $k$ positive generators are rationally independent.
There is a first rank-lowering fold of the full signed sumset
if and only if one generator exceeds the sum of the others.
To see this, identify the marks with vertices of the sign cube.
A lowering cut's indicator is affine on the cube, so its linear
part takes exactly two values on the vertices. If two coordinates
had nonzero coefficients, varying those two signs with all
others fixed would yield at least three distinct values. Therefore
it splits a single coordinate. The two classes are numerically
separated precisely by the stated strict dominance condition.
Rational independence excludes equality. Dominance also suffices
directly by folding at zero.

Consequently the full generic cube can be collapsed in exactly
$k$ folds if and only if its generators are superincreasing in
increasing order. Rank balance forces the first fold to split
the dominant coordinate. An issue remains after that split:
a rank-lowering crease can be displaced along $W$, so its two
images can be translated relative to each other. Each image
nevertheless contains an isometric copy of the full remaining
cube. With only $k-1$ folds left, that cube must itself collapse
in its own rank number, giving induction. The zero crease at
each centered stage proves sufficiency.

## Sparse obstructions from prefix sums of a dependency

Let $r+2$ sorted real marks have affine rank $r$ and a unique
rational affine dependence, up to scale, with coefficients
$(\lambda_1,\ldots,\lambda_{r+2})$. At a nonempty cut after $j$
marks, the cut indicator is affine on the marks exactly when
$\sum_{i\le j}\lambda_i=0$. Indeed the evaluation map from
affine functionals on the affine span to vectors of values
on the marks has image the codimension-one subspace
annihilating their dependence. If no proper prefix sum is zero,
no first fold lowers rank. At least $r+1$ folds are needed
and $r+1$ suffice by choosing a pair midpoint at each step.

For example take rationally independent positive generators
$g=(2,3+\sqrt2/100,4+\sqrt3/100)$. Keep only the five marks with
sign rows
$$
(-,-,-),\;(-,-,+),\;(+,+,-),\;(+,-,+),\;(-,+,+).
$$
The rows are listed in increasing numerical order.
Their unique affine dependence is $(1,-2,-1,1,1)$, with proper
prefix sums $1,-1,-2,-1$. The rank is three. Thus $G=3$
while $F=4$, even though the cardinality bound alone would
allow three folds. Four marks cannot furnish this rank-three
obstruction because pair midpoints always suffice in three moves.
The checker verifies the order and dependency and scans all cuts.

The same construction gives sparse examples with $r+2$ marks
and $(G,F)=(r,r+1)$ for every $r\ge3$. Add $r-3$ rationally
independent positive generators, all sufficiently small.
On the original five rows fix every new sign to minus. For
each extra coordinate add one row obtained from the middle
original row by flipping just that coordinate. These rows lie
strictly between the original middle row and its successor.
They add independent affine directions, so the unique relation
persists with a zero coefficient on each new row. The prefix
obstruction survives inserting those zeros. This gives a
certificate in a sparse regime where cardinality is weak.
The rank argument does not decide whether $F/G$ is universally
bounded.

Run `python3 -B geometry-physics/folding-cost/rank_check.py` for an exact scan of
the sparse cut obstructions in ranks three through twelve.

Nearby origami work gives constructions with some-layers simple
folds and other objectives, or considers the feasibility of a
prescribed crease pattern. The rank calculations here use
only the all-mark absolute-value trajectory. Priority for the
rank formulation was not established by the targeted search.
[Asao et al., Folding and Punching Paper](https://www.jstage.jst.go.jp/article/ipsjjip/25/0/25_590/_pdf) ·
[Arkin et al., When Can You Fold a Map?](https://arxiv.org/abs/cs/0011026)
