# One feedback bit has an exact solution

**IS2.** Use the [feedback and recall experiment](feedback.md)
with two possible instructions and $B\ge1$ archive labels per
instruction. Write $T_j=j(j+1)/2$. The worst optimal cost among
graphs of adaptive depth at most $d$ is exactly

$$
\min_{0\le m\le\lfloor d/2\rfloor}
\left[
m+\max\left(T_{d-m},
\left\lceil\frac{T_d-\min(m,B)}2\right\rceil\right)
\right].
\tag{1}
$$

On the extremal graph $T_d$ of the earlier notes (here called
$G_d$ to distinguish it from the triangular number), there is
always an optimal first batch of whole-part tests. The only
positive feedback needed is that **some** test succeeded.
The archive identifies which test in the case of a zero
second response, to the extent that the label budget permits.

## A 16-vertex experiment

Take the complete multipartite graph with parts $8,4,2,1,1$.
Without feedback ten tests are necessary. With one feedback bit
and no archive seven suffice and are necessary. With one more
bit saved only for the decoder, six suffice and are necessary.

Ask whether the vertex is in the eight or the two, separately.

* If neither test succeeds, the four and two singletons remain.
  Use three bits for the four, avoiding the zero word, one bit
  for a singleton and the all-zero response for the other.
* If one succeeds, use three bits in the eight and one in the
  two. Each part can use its zero code. When all four responses
  vanish, the saved bit says which of the two parts was hit.

Exactly the same four tests in the positive branch run for
either value of the saved bit. The decoder only needs to
consult it on the ambiguous outcome. Equation (1) gives
the matching lower bounds.

## Why partial tests cannot help

By the [embedding](NOTES.md#why-the-same-graph-is-always-worst)
it suffices to solve $G_d$. Count **all** $d+1$ parts including
the additional singleton. Their weights, the numbers of tests
needed for nonzero codes, are $1,1,2,\ldots,d$. Their sum is
$T_d+1$. Write $q,t$ for the first cost and maximum second cost.
Call the instruction for the zero first transcript the default,
extending the rule if that transcript does not occur.

Set aside all parts with at most one first test whose vertices
all receive the default. Let $m$ count the remaining parts.
Each needs at least one first test. Write $q=m+r$. Unused
queries can be omitted. Then

$$
t+r\ge T_{\max(d-m,0)} .
\tag{2}
$$

Indeed the set-aside parts can be searched in one batch by
concatenating their own first tests (at most $r$) with the
default second batch. The other first answers are known to
be zero. The $d+1-m$ smallest parts alone would require the
right side in one batch.

Next concatenate the first batch with both second batches.
This gives $q+2t\ge T_d$. The following complementary bound
captures the archive limit.

$$
2q+2t\ge T_d+2m-B .
\tag{3}
$$

To verify it, in a part of weight $i$ write $x$ for its first
tests and $y$ for its tests across both second batches. The
concatenation has $x+y\ge i$, with one unit of slack allowed
on the part containing a globally zero transcript. Thus
$2x+y\ge i$ on the set-aside parts and $2x+y\ge i+2$
on every part with $x\ge2$, up to that single exception.

For a remaining part with $x=1$, we want $y\ge i$.
The first yes goes to the nondefault instruction. A first no,
if present, goes to the default. If both second codes avoid
zero, the number of distinct vertices served by $u$ and
$y-u$ second tests is at most
$(2^u-1)+(2^{y-u}-1)\le2^y-1$. A default zero is a globally
zero transcript, already allowed. A nondefault zero costs
at most one further unit since $x+y\ge i$ up to the global
exception. At most $B$ vertices can have a nondefault zero
as they must have distinct archive labels. Summing, the one
global exception cancels the extra unit in the weight sum.
This proves (3).

Substituting $q=m+r$ gives $2(t+r)\ge T_d-B$ and also
$2(t+r)\ge T_d-m$ by concatenation. Together with (2) this
proves the lower bound if we allow $0\le m\le d+1$.
At $m=\lfloor d/2\rfloor$ the ceiling term is at least
$T_{d-m}$ by substitution. Beyond this point $m$ plus the
ceiling term is nondecreasing. Hence the restriction in (1)
does not increase the minimum.

## Construction for every term

Leave the extra singleton and $h=d-m$ ordinary parts in the
default group. The sum $S$ of their ordinary weights can be
any integer between $T_h$ and $T_d-T_m$. Start at $1,\ldots,h$
and distribute the required increase evenly, larger increments
last. Since $h\ge m$, the upper endpoint is at least
$\lceil T_d/2\rceil$. We can therefore take $S$ equal to
the maximum in (1). For $d=0$ the graph has at most one vertex and needs no tests.

Test the other $m$ parts individually. When all miss, zero for
the extra singleton and nonzero codes for the default ordinary
parts cost $S$ tests. For a hit, give $\min(B,m)$ tested parts
distinct labels and let each use zero. The rest avoid zero.
This costs $T_d-S-\min(B,m)\le S$ tests. The bound follows.
$\square$

## Independent finite calculation

[The solver](check_feedback.py) also enumerates strategies
without requiring whole-part tests. With $x$ first tests in
one part there are up to $2^x-1$ private nonzero first patterns,
plus the common zero. Each may select an instruction and archive
label. A pair with $y$ second tests inside this part can serve
$2^y-1$ vertices plus one when it owns that pair's zero code.
Nonzero second codes are disjoint between parts. These capacities
suffice because arbitrary subsets inside one part are allowed.
First patterns selecting the same pair can be merged. The common
pair (default, label zero) is available in every part, and the
other labels are symmetric within each instruction. Thus only
the numbers of claimed zero codes in each class need tracking
across parts. The program minimizes the test budget by combining
these resource counts and compares the result to (1).
