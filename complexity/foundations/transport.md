# When collective motion can be replaced by moving bits

[Theory and scope](README.md) · [Ring model](../erasure/one-record.md) · [Finite checks](check_transport.py)

## A prediction from the geometry of a record

**Answer to [ER175](../erasure/one-record.md#er175--must-a-fast-return-move-identifiable-bits), proof draft.**
For the three-arc family, **yes**, up to a constant factor in depth.
The replacement circuit can send each borrowed bit to a fixed
destination, irrespective of the data. An arbitrary successful
circuit need not itself act that way.

Let $n=3L$ with $L=2m$. Each site has one data bit and one auxiliary
bit. The three consecutive arcs of the auxiliary strip are $X,Y,Z$.
Form triples $T_i=\{X_i,Y_{\pi(i)},Z_i\}$ for *any* permutation
$\pi$ of $0,\ldots,L-1$. The note $R$ is the XOR of their
majorities. A circuit of arbitrary reversible one-site and adjacent
two-site gates must shift the data one position clockwise and preserve
$R$ at the end on **all** inputs. One layer has disjoint supports.

Here is a finite test using the geometry alone. Try bijections of the
auxiliary sites that send whole triples to whole triples, allowing any
reordering within a triple. Trace each bit by its short signed displacement,
positive clockwise. Use only bijections with maximum displacement
in absolute value less than $n/2$. The sum of displacements divided by
$n$ is the **winding**, equivalently the signed number of crossings of
any one cut. Indeed the net count is the same at every cut by flow
conservation, and summing over cuts counts all signed steps.

Let $b$ be the least maximum displacement among these bijections
of winding $-1$, with fallback $b=n$ if none exists. Then the
minimum exact circuit depth satisfies

$$
                         d_*=\Theta(b).
$$

In particular, a depth-$d$ circuit with $L\ge 60d$ implies a
triple permutation with displacements at most $5d$ and winding $-1$.
The constants are conservative. The test can be expensive. Gates
are charged here, designing the circuit is free.

**Why this is a test of the proposal.** The four readings of
[ER171](../erasure/one-record.md#what-experiment-reveals-the-arrangement)
recover the triples. Combined with physical adjacency they predict
the order of the optimum, even against circuits that temporarily
destroy the record, mix both strips and compute nonlinear functions.
This statement requires knowing the family of notes. Mixed differences
alone would miss arbitrary linear terms added to the note.

## From a permutation to a circuit

For $b$ a fixed positive fraction of $n$ or larger, use the direct
$n-1$ layer data shift, leaving the auxiliary strip fixed. Otherwise
first implement opposite shifts of the two strips in two layers
as in ER171. To complete the desired permutation on the auxiliary
strip, apply its composition with the clockwise shift. This correction
has winding zero and moves bits by at most $r=b+1$, since the short
paths concatenate without ambiguity for $n>8r$. For $n\le 8r$ the
direct shift suffices as well.

Partition into consecutive blocks of lengths $2r$ to $4r$ by appending
the remainder to the last block. At each boundary equally many bits
must cross in each direction. Exchange these two sets within the $r$
sites on either side, in parallel over all boundaries. Every bit now
lies in its target block. Permute within each block. Each stage
takes $O(r)$ depth, for example by the linear-depth construction of
[Kutin, Moulton and Smithline](https://cjtcs.cs.uchicago.edu/articles/2007/1/contents.html)
for invertible binary linear maps on a line. Both stages realize fixed
permutations. No auxiliary input has to be clean.

## From an arbitrary circuit to a matrix on triples

Assume $L\ge 60d$, $d\ge1$. The other case has $b\le n<180d$.
Write $F$ for the entire reversible circuit and $G=F^{-1}$.
Both have radius at most $d$, preserve the note, and act on the
data by prescribed, opposite shifts. Work over $\mathbb F_2$.

For a physical position $p$ let $C(p)$ be the two *other* positions
in its triple. Write $N_d(p)$ for the closed radius-$d$ interval.
For auxiliary bits, write $y_p$ for the corresponding bit of a
configuration $y$, and $G_p$ for an auxiliary output of $G$.

### A local change has a fixed response far from its partners

Assume that $C(p)$ lies outside $N_{4d}(p)$ and that for every
$q\in N_d(p)$ both partners of $q$ lie outside $N_{3d}(p)$.
Toggle the input auxiliary bit at $p$. For $y=F(x)$ let
$\Delta_q(y)$ be the resulting change of
the auxiliary output at $q$. It vanishes outside $N_d(p)$ and
depends only on $y$ within $3d$ of $p$ by applying $G$ then $F$.

No two changing outputs are in one triple. A single toggle changes
a majority by the XOR of the two partners. Computing the change of
the same note at input and output gives

$$
 \sum_{a\in C(p)} G_a(y)
   =\sum_{q\in N_d(p)} \Delta_q(y)\sum_{c\in C(q)} y_c . \tag{1}
$$

Since $C(p)$ lies outside $N_{4d}(p)$, the left side depends
only on the exterior of $N_{3d}(p)$. Every $y$ is possible. Compare
two settings of the interior for all fixed exterior words. On the
right the coefficient of each $\Delta_q$ uses its own disjoint
pair of exterior bits. Thus every $\Delta_q$ is constant. The same
argument for a data toggle has zero on the left and shows **no**
auxiliary change. These statements hold for $G$ too.

Write $F[q,p]$ for the constant response. Equation (1) implies

$$
       F[q,p]=1 \quad\Longrightarrow\quad
       C(q)\subseteq \bigcup_{a\in C(p)}N_d(a).                 \tag{2}
$$

Otherwise some exterior bit occurs on the right but cannot affect
the left. Notice the direction. Both partners on the right of the
move might be close to just one partner on the left.

### Use only one representative of each triple

Set $h=L/2$. For $i<h$ use representative $p_i=X_i$, and for
$i\ge h$ use $p_i=Z_i$. In physical order these form one interval

```text
Z_h ... Z_(L−1) | X_0 ... X_(h−1)
```

around the cut from $Z$ to $X$. The above distance hypotheses
hold throughout this interval extended by $2d$ sites at each end.
Indeed a site there or within another $d$ steps is at least
$h-3d$ from $Y$ and distance $L$ from its other $X$ or $Z$ partner.
This avoids assuming that partners near either end of $Y$ are far
apart.

Make an $L$ by $L$ matrix $M$ by placing in column $i$ the responses
$F[p_i+s,p_i]$ in rows $i+s\bmod L$ for $-d\le s\le d$, zeros
elsewhere. Physical addition in the first argument is modulo $n$.
Use $G$ in the same way to define $N$.

At the artificial join near $i=h$, either representative gives
the same column. For $|i-h|\le 2d$, use (1) once at $X_i$ and
once at $Z_i$. Toggle $y_{Y_{\pi(j)}}$ in each identity, where
$|j-i|\le d$. On the left the change comes only from
$G_{Y_{\pi(i)}}$ in both identities, by distance from $Y$.
On the right the changes are respectively $F[X_j,X_i]$ and
$F[Z_j,Z_i]$. Hence they agree. This also works for $G$.

Consequently $NM=I$. In detail, a single input toggle at $p_i$
produces the indicated set of auxiliary toggles and no data change.
For each resulting position the inverse response is constant,
so the responses add, even for several toggles at once. Near $h$
use the equal columns just proved to stay on the same physical arc.
Near $0$ the interval actually runs across the physical cut.
Reading the result modulo $L$ gives the original toggle.

## The cut forces one unit of motion

Mark any matrix entry taking a step across the cut $L-1\to0$
by multiplying it by an indeterminate $t$, and a reverse crossing
by $t^{-1}$. Use a tilde for this operation. For these short steps
marking respects multiplication. Two successive steps of length
at most $d$ have total length less than $L/2$, so their signed
crossing counts add to the count for the resulting step.
In particular $\widetilde N\widetilde M=I$.

We show $\det\widetilde M=t^{-1}$ directly, without assuming that
the gates inside the circuit are linear. On the $L$-cycle form
$H=S\oplus M$, with $S$ the clockwise data shift. Use the $2d$
central input sites around the marked cut, $d$ on each side.
Their $4d$ columns in $H$ have the true physical responses of $F$.
All varying outputs are within the central $4d$ sites.

Freeze the other input bits. The projection of these columns
on each side of the cut has rank **exactly $2d$**. To see this,
truncate the actual circuit to the $6d$-site window of
[ER172](../erasure/one-record.md#one-window).
All affected outputs agree with the original. The right $3d$
output sites determine by inverse locality the $2d$ frozen input
sites at the far right. Under a uniform output of this truncated
permutation those $4d$ frozen bits are uniform. Thus at most
$2^{6d-4d}=2^{2d}$ right strings can occur. The left side has
the same bound. The columns are independent and the two ranks
sum to at least $4d$, proving equality.

The image of the central input space therefore splits as the
direct sum of its two projections. Change basis on the central
inputs alone, assigning to the left $2d$ columns a basis mapping
purely left and likewise on the right. Call the basis change $K$.
Then $HK$ has no crossing entries. All noncentral columns were
already unable to cross. Marking $K$ just conjugates its central
block by a diagonal matrix with entries $1$ on the left and $t$
on the right. Thus $\det\widetilde K=1$. Steps of $K$ have length
less than $2d$, still short enough to add their markings to those
of $H$. It follows that

$$
 1=\det(HK)=\det(\widetilde H\widetilde K)
   =\det\widetilde S\det\widetilde M=t\det\widetilde M .
$$

This finite cut argument is related to the use of determinant
winding for translation-invariant quantum walks in
[Gross et al., Proposition 5](https://arxiv.org/pdf/0910.3675#page=17).
Here the matrix comes from responses on part of a classical device.

## Two partners must be matched separately

For an entry $M_{ji}=1$ use source $p_i$ and target $q=p_i+s$
as in its definition. Let $a_i$ be the cyclic distance between
the two partners of $p_i$. At the artificial join $q$ may differ
from $p_j$ and the partners of the two representatives need not
have the same separation. There, however, both separations exceed
$4d$, and the two partners of $q$ are far apart. By (2) they must
use distinct source partners, so that entry already gives a matching
of the two triples within distance $d$.

Away from that join $q=p_j$. If $a_i\le 4d$, (2) lets us match
the partners in either order within $5d$. If $a_j>2d$, (2) gives a
matching within $d$ since no single radius-$d$ neighborhood can
contain both targets. We must deal with entries from $a_i>4d$ to
$a_j\le2d$. Call the matrix of just those entries $B$.

**Deleting all of $B$ preserves the marked determinant.** Indeed
$\widetilde N\widetilde B$ can act only on columns with $a_i>4d$.
It has image supported on rows with $a_k\le4d$, by applying (2)
to the inverse from a triple with $a_j\le2d$. No artificial join
is involved for such an input since its partners are close.
Ordering by these two classes gives a strictly triangular block.
Thus

$$
 \det(\widetilde M-\widetilde B)
 =\det\widetilde M\,\det(I-\widetilde N\widetilde B)=t^{-1}.
$$

The determinant expansion therefore has at least one nonzero
permutation term of exponent $-1$. For each selected entry use
the corresponding matching of three sites just proved. This gives
one permutation of all auxiliary sites preserving the triples.
Only the representative step can cross the physical cut between
$Z$ and $X$, because all partners of our representatives lie far
from it. This step crosses precisely when the marked entry does,
with the same sign. Thus the physical winding is $-1$ and every
displacement is at most $5d$, as claimed.

## Finite checks

[Replay](check_transport.py) compares a search assigning whole
triples to a direct enumeration of all triple-preserving bijections
for every middle permutation at six and twelve sites. It exercises
the deletion argument on small invertible binary matrices satisfying
the partner separation inequalities, including cases with nonempty
deletions. Those are algebra tests, with no claim that every such
matrix comes from a circuit. A 960-site example combines an even-site
rotation, orthogonal mixing on groups of four aligned positions and
a conditional swap of close partners. The check extracts columns
by toggling inputs and verifies both inverse and marked determinant
identities. None of these checks exhausts general circuits.

## What the proof leaves open

The theorem concerns *existence* of an alternative implementation.
It neither identifies the actual paths inside the given circuit
nor licenses using it in a context that observes intermediate states.
Near the cut it derives a linear response from reversibility,
locality and a quadratic observation. The common ordering of $X$
and $Z$ lets us continue that response around a whole cycle.

Try independently permuting both $Y$ and $Z$. Does bounded exact
depth still imply a bounded-displacement triple permutation of
winding $-1$? Also, must bounded depth for success $2/3$ imply
bounded exact depth for these records? The argument above uses
every input in (1). [ER172](../erasure/one-record.md#er172--a-lower-bound-from-incompatible-motions)
settles the error comparison for one reflected family only.
