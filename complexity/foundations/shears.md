# When one register can change the coordinates of another

[Deadline model](deadlines.md) · [Theory and scope](README.md) · [Finite checks](check_shears.py)

The [deadline theorem](deadlines.md#a-symmetry-that-obstructs-identification)
gives a sufficient test for uniqueness of the finest independent
split. The symmetries of a square show that a common central period
alone need not create a second split. Here we settle the exact
ambiguity question for **all** the finite transitive actions in
that model. There is a count under an extra hypothesis satisfied by
two families in [algebra](../../algebra/word-equation-counts/NOTES.md)
and [gauge theory](../../geometry-physics/gauge-orders/NOTES.md).

## Exact ambiguity criterion

Use the assumptions of FC13. The nested deadline sets $C_t$ contain
idle, compose within the sum of their deadlines and $C_1$ generates
the transitive permutation group $G$. Fix a state with stabilizer $H$.
Start from **any one** split admitting no further refinement.
It gives a product $G=\prod_i A_i$, in which $H$ and every $C_t$
are products of their respective intersections with the factors.
Conversely these conditions recover the state split by cosets.

Let $P_i$ project onto factor $A_i$. Write

$$
 H_i=H\cap A_i,\qquad
 K_i=A_i\cap\{z\in Z(G):zC_t=C_t\text{ for all }t\ge1\},\qquad
 D_i=A_i/([A_i,A_i]H_i).
$$

The denominator is normal since it contains the commutator subgroup.
The quotient is the largest abelian image of the moves of this
register in which all moves fixing its reference value vanish.
The common period group is the product of the $K_i$ by the product
description of the tables.

**Criterion.** A different fully refined split exists if and only
if for some $i\ne j$ there is a nonzero homomorphism
$D_i\to K_j$. Equivalently, $|D_i|$ and $|K_j|$ share a prime.
Indeed, a nontrivial image has order dividing both. Conversely
a common prime gives a quotient of order that prime on one side
and a subgroup of that order on the other by finite abelian group
decomposition.

**Producing a second split.** Given such a map $f$, lift it to
$A_i$ and apply the shear $x_j\mapsto x_j f(x_i)$, leaving all
other coordinates of a move unchanged. It is a group automorphism
by centrality, inverted by multiplying by $f(x_i)^{-1}$. It fixes $H$
pointwise and preserves every deadline set since the multiplier
is a period. Thus it induces a bijection on $G/H$ and carries
the given split to another fully refined one. The new $i$th
subgroup is a nontrivial graph over $A_i$, distinct from every
old factor. The independent state coordinates have changed on
the same underlying state set.

**Necessity.** Let $Q_b$ be the group projections of a second
fully refined split. [The mixing argument in FC13](deadlines.md#why-different-projections-must-commute)
gives $P_j Q_b(A_i)\subseteq K_j$ for $i\ne j$, using generation
by one-tick moves. Also $P_j Q_b(H_i)\subseteq H_j$. But a central
permutation fixing a point fixes its whole orbit, so
$K_j\cap H_j=1$. Hence each off-diagonal map factors through
$D_i$. If all vanish, the projections commute and the splits have
a common refinement by FC13. As both are fully refined they agree.

For instance, take $C_2\times S_3$ with every move available in one
tick. On the regular action the sign of the second component can
toggle the first. On the six points of a two-by-three rectangle
with independent row and column permutations, the column stabilizer
contains a transposition. The sign no longer descends to $D_i$ and
the split is unique. The **abstract move group and all time tables**
agree. The action on physical states decides whether the symmetry
changes the registers.

## Counting the splits when periods cannot pass through two maps

Suppose $K_i\subseteq[A_i,A_i]H_i$ for every $i$. In particular
this holds if every central period is a commutator product within
its register. Then the number of fully refined splits on the given
state set, ignoring order and names of values, is

$$
                      \prod_{i\ne j}|\operatorname{Hom}(D_i,K_j)|.
$$

**Proof.** Every off-diagonal map above kills $K_i$. Thus any family
of such maps $f_{ji}:A_i\to K_j$ gives a simultaneous shear $T$ with

$$
                     T(x)_j=x_j\prod_{i\ne j} f_{ji}(x_i).
$$

The inverse uses the pointwise inverses, since corrections cannot
feed back through the maps. As before this preserves all tables
and the stabilizer. Its image factors are graphs over their own
coordinates. The source of each graph can be recovered from its
projection onto the corresponding whole group. Indeed $K_i$ is a
proper subgroup of $A_i$, since $K_i=A_i$ would make $A_i$
abelian and force $A_i=H_i$, impossible for a nontrivial factor.
So distinct choices give distinct splits.

For exhaustiveness consider an arbitrary second fully refined
split with factors $B_b$ and projections $Q_b$. For each $i$
put $E_{ib}=P_i Q_b|_{A_i}$. In a composite of two projections,
any contribution going from $i$ to another factor and back is
trivial by the hypothesis. Thus $E_{ib}^2=E_{ib}$ and
$E_{ib}E_{ic}$ is the trivial map for $b\ne c$. Their images
commute across $b$ and their pointwise product is the identity
map on $A_i$. This gives a direct product decomposition of $A_i$.

It also respects the required sets. Each projection preserves $H_i$
and $C_t\cap A_i$. To assemble arbitrary available pieces from the
images of the $E_{ib}$, apply $Q_b$ to their separate preimages
in $C_t\cap A_i$, combine the results using the $B$ split, and
project by $P_i$. This realizes the chosen tuple in $C_t\cap A_i$.
The stabilizer follows in the same way. Irreducibility of $A_i$
therefore leaves exactly one $b=b(i)$ with $E_{ib}$ the identity.
The others are trivial.

Write $L_{ji}^b=P_j Q_b|_{A_i}$ for $j\ne i$ and temporarily use
additive notation in the central target. The $ji$ entry of
$Q_b^2=Q_b$ says

$$
        L_{ji}^b =
        (\mathbf 1_{b=b(i)}+\mathbf 1_{b=b(j)}) L_{ji}^b.
$$

All paths through a third factor vanish. Thus entries occur only
between the block assigned to $b$ and its complement. Since the
pointwise product of the $Q_b$ is the identity, entries from the
two possible blocks cancel. Set $f_{ji}=L_{ji}^{b(i)}$ when
$b(i)\ne b(j)$, zero otherwise. Direct substitution now gives

$$
           Q_b=T\left(\prod_{i:\ b(i)=b}P_i\right)T^{-1},
$$

where the middle product means the map retaining those coordinates
together. The conjugated projection has the same diagonal, the
outgoing entries $f_{ji}$ and incoming entries $-f_{ji}$.
Consequently each $B_b$ is a shear of a union of original factors.
Full refinement makes each union a singleton. This proves the count.

## Two older constructions give exact numbers

In both examples take $r$ independent copies acting by regular
translations with all moves allowed in one tick. In each group
the center equals the derived subgroup. If the horizontal quotient
has dimension $v$ and the center dimension $w$ over $\mathbb F_p$,
and the group is directly indecomposable, the count becomes

$$
                              p^{vw r(r-1)}.
$$

* [The surface gauge groups](../../geometry-physics/gauge-orders/NOTES.md#1-objects-and-theorem)
  have $v=2d,w=2$. Every noncentral element has commutators filling
  the center, ruling out a nontrivial direct product. Thus their
  counts are $p^{4d r(r-1)}$ regardless of the partition parameter
  that surface motions can recover. Even the full sequence of
  counts as $r$ varies misses that distinction.
* [The word-equation groups](../../algebra/word-equation-counts/NOTES.md#building-the-group-from-the-relations-between-commutators)
  have $p=3$, $v=D$, $w=\binom D2-s$, with $D>2$ in the examples.
  Every nonzero element of the relation space has rank $D$.
  A wedge of independent vectors has rank two, so elements with
  independent horizontal images never commute. This proves that
  the center is precisely the vertical space, generated by
  commutators since wedges span. Two noncentral direct factors
  are impossible, and a central direct factor cannot be contained
  in the derived group. In particular both order-$3^{34}$ examples
  give $3^{416}$ splits on two copies, despite different counts
  for two equations on eight variables.

These are exact coincidences of one computational statistic.
They do not make the underlying move groups interchangeable.
[Walks on the same gauge groups](class-readers.md) give a different
failure of identification when moves are hidden.

### Scope

This is an application of central changes of coordinates to the
deadline and stabilizer conditions, related to the group factorization
literature discussed in [FC13](deadlines.md#scope-and-comparison).
It solves exact uniqueness given one fully refined split. It gives
no fast method for finding that first split. [FC21–23](noisy-registers.md)
give a tolerance for errors on a known action and algorithms for
hidden switch pairs. The count assumes periods vanish in the indicated quotients.
Free binary translations illustrate why the distinction matters,
since simultaneous corrections there can feed back into one another.
