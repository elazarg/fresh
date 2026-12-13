# One frozen input for many paths

[DT60](helper-cube.md#remaining-question) · [Previous sparse case](graph-helper.md) · [Checks](check_projection_rank.py)

**DT71.** Polynomial transfer of standalone Boolean functions
with polynomial B address length implies polynomial transfer of
every unique joint task when the helper reply strings form an
**arbitrary affine subspace** of the Boolean cube. There is no
condition on the dimension, generator supports, check weights,
or access to coordinates of a hidden parametrization.

The replacement only uses standalone tests of source cost at
most the original joint depth $t$. It never needs the vector
of alternative answers used in [DT69](patches.md). After the
algorithm buys a few observations, **one** legal helper input
can realize many selected paths at once.

## The precise hypothesis

A and B have binary probes, hidden representations and a common
label set. Every representation is legal with every helper input.
The source returns one required value depending only on the label
and helper. Local computation and all strategy searches are free.
Assume all sizes are finite and $t\ge1$.

We prove a slightly more general statement. The helper has
coordinates from a common alphabet of size $q\ge2$. It is enough
to recover any one full symbol in $c$ probes. Each elementary
source probe of the helper is a function of one symbol. At most
$t$ distinct symbols appear on a source path. We count leaves
of a binary source tree, so encoded symbols or questions about
them need no change to the leaf bound. The binary affine case
has $q=2,c=1$.

Let $Z$ be the nonempty set of legal symbol words. Suppose for
every coordinate subset $S$ the projection has size
$q^{r(S)}$ with integer $r(S)$. This is an
[almost affine code](https://arxiv.org/pdf/1601.01504#page=4).
Only the coordinates used by the source matter. In the affine
case the exponent is the dimension after projecting.

Adding one coordinate increases $r$ by zero or one. With zero
increase every current word has one possible extension. With
increase one every word has all $q$ extensions by counting.
Iterating, every fiber from a larger projection onto a smaller
one has the same size, given by the ratio of projection sizes.
Thus $r(S)$ probes of full symbols determine all of $S$ by
skipping the forced steps.

For coordinate sets $U,V,H$, write $r(U\mid H)=r(U\cup H)-r(H)$
and define

$$
 I(U,V\mid H)=r(U\mid H)+r(V\mid H)-r(U\cup V\mid H).
$$

In **every** fiber over a fixed legal answer on $H$, the joint
projection is contained in the product of its two marginals.
Hence $I\ge0$. Equality is exactly full product support in each
fiber. If any combination is missing, the deficit is at least
one by integrality. This is the only property of linear
dependence that we need.

## Finding what the paths have in common

Keep the [projected source leaves](rectangle-transfer.md), with
their original answer colors. Retain those whose device label
set meets the B labels still possible and whose helper conditions
are consistent with the observed helper transcript. These
tests may be expensive in local computation. At least one retained leaf
covers the true input. Stop if all colors agree.

Use the [two sides of the pair count](patches.md#termination-and-limits)
with each side receiving mass $1/2$, uniform over its leaves.
Let $S$ be the random set of helper coordinates mentioned in one
such leaf. The distribution is over leaves, independent of any
distribution on inputs. No prior on the actual helper is assumed.

Let $p$ bound the B cost of all standalone Boolean tests of A
cost at most $t$, and let the B menu have size at most $2^L$.
Put $D=1+p(L+1)$, $m=16(D+1)$ and $\alpha=1/(4m^2 t)$.
Choose $H$ minimizing

$$
                   \mathbb E r(S\mid H)+\alpha r(H).
$$

Comparison with the empty set gives $r(H)\le t/\alpha$.
Comparison with $H\cup V$, for **every** fixed $V$, gives

$$
           \mathbb E I(S,V\mid H)\le\alpha r(V\mid H). \tag{1}
$$

Read the actual helper on $H$ for at most $ct/\alpha$ probes,
keeping the individual replies. Discard impossible leaves. If at
least $1/8$ of the original mass disappears the round is done.

## A common extension and one Boolean test

Draw $m$ independent leaves from the **original** distribution.
For draw $j$, take $V$ to be the union of the preceding sets.
Conditioned on those draws, (1) bounds the probability that the
new deficit is positive by $\alpha(j-1)t$. Summing gives failure
probability at most $\alpha t m(m-1)/2<1/8$.

On success, in the fiber of the measured values on $H$, all
sampled projections have full product support by induction.
For each sampled leaf still alive choose any compatible helper
word and take its projection onto that leaf's coordinates. For
each discarded draw take the projection of the actual word,
or any word extending the measured answers. Consequently a
**single legal word** realizes the requirements of all sampled
surviving leaves. It need not reproduce the actual helper's
other answers. The choices can all be made by finite search.

We also require that for every B transcript of at most $p$
probes, on either side, the following set is hit if its original
mass is at least $1/4$. Take the surviving leaves on that side
whose label sets meet the labels compatible with the transcript
alone. There are fewer than $2^D$ transcripts including addresses,
even across different algorithms. Failure has probability at most
$2^{D+1}(3/4)^m<1/8$. Thus both requirements hold together.

Freeze the common word in the source and ask only which side
contains its output color. This is a standalone Boolean function
on labels because the word is legal and the output unique.
It costs at most $t$ on A and at most $p$ on B. On the side
opposite the returned bit no sampled survivor can meet the new
transcript's labels. Otherwise pair a private A witness for the
intersecting label with the common word. The source would follow
that leaf and contradict the transferred bit. The hitting
property therefore leaves less than $1/4$ of original mass on
that side. It started with $1/2$.

Each round discards at least $1/8$ of total mass. The number
of pairs of different colors decreases by a constant factor,
as in DT69. There are at most $2^t$ leaves, giving total cost

$$
                O\big(t(p+c m^2 t^2)\big).
$$

The common word need only be found on the sampled projections.
The algorithm never reconstructs a full actual input.

## Why the average alone is insufficient

Consider a uniform word among the $N$ binary strings of weight
one. Distinct positive-coordinate requirements cannot be met
together, even though the mutual information between two
locations tends to zero. A small average information bound would
miss these conflicts. Here the integral deficit in (1) buys a
bound on their **probability**. The weight-one promise is handled
separately by [DT64](helper-size.md).

The argument also works when an almost affine code is a relaxation
on which the completed source still defines a function, by the
[DT68 pair test](conflict-core.md). For a general promise the
remaining issue is whether rare incompatible requirements can
always be dealt with by inexpensive standalone functions.

## Adding independent nonlinear blocks

An independent [DT69 product](patches.md) can coexist with the
almost affine helper. For this extension use the larger DT69
vector budget $b$ and sample size $m$ there. Keep expanded records
for the nonlinear part as in DT69, with each record carrying its
leaf's original symbol set on the code part. Perform any balanced
literal step first. Otherwise prepare the locally legal baseline
and overwritten alternatives for the nonlinear part.

Apply the rank minimization to the current distribution of records.
Buy the rank basis. If at least $1/8$ of the mass disappears, end
the round. Otherwise draw from the original distribution. Require
simultaneously the rank success above and the two DT69 sampling
conditions on base paths and surviving records. These events
hold together by the same union bound. In particular, the bound
on changed positions on the nonlinear side must hold for **every**
possible base path, before choosing the common code word. There
are only $2^t$ paths. Discarded records can use the unchanged
baseline on that side.

Freeze the single common code word in the base and in all
alternatives. Every sampled surviving alternative now realizes
its record's helper requirements. Only the nonlinear side can
change between the base and an alternative. The DT69 vector
proof applies unchanged. This recovers the mixed result of
[DT70](graph-helper.md#mixing-the-two-kinds-of-helper) without
the sparsity hypothesis. The stronger original-depth conclusion
of DT71 above is for the code part alone.

[DT72](relational-helper.md) obtains further extensions for
relational observations. Incomplete comparison menus can require
changes to the hidden structure between two simulated calls.
