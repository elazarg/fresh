# Feedback arriving in stages

[Explore 101 schedules](stages.html) · [Model](feedback.md) · [One bit](delay.md) · [Small games](check_stages.py) · [Schedule construction](check_loads.py)

**IS6.** A controller sends a fixed number $k\ge1$ of instruction
bits to select a batch of tests. A test issued early must serve
several possible instructions. The number of available testing
slots across all instructions gives one bound. A second bound
comes from the instructions still indistinguishable from the
one sent when the entire first batch misses. Both are needed,
even to get the term linear in adaptive depth right.

## Two schedules with equal total capacity

Take two bits and no archive. Compare the following schedules
for large adaptive depth $d$ divisible by six.

* Wait $d/3$ slots for both bits.
* Get one bit immediately and wait $d/2$ slots for the other.

In both cases a second batch of length $t$ has $4t-d$ distinct
test slots across all instructions. The first schedule saves

$$
        \frac{d}{4}\left(\frac13-\frac1{\sqrt2}+\frac12\right)
        +O(1) = 0.03155\ldots\,d+O(1).
$$

An early slot common to all four instructions can be paired
with any one of three nondefault instructions. A slot issued
after the first bit can pair the default only with its sibling.
The latter runs out of room. A single test in the construction
does useful work for two instructions. We do not need to make
one test carry four independent answers.

## The formula

Keep the [IS1 independent-set search experiment](feedback.md).
One first batch of $q$ tests determines the instruction and one
of $B\ge1$ labels for the decoder alone. There are $\ell_j$ slots
with exactly $j$ bits available for $0\le j<k$, in that order.
The remaining slots have the entire instruction. Tests may depend
only on the available prefix, never on answers in this second
batch. The decoder gets the instruction, label and second answers.
Waiting slots count, including empty ones. As before one batch
without feedback remains an option.

Write $W=2^k$, $T=d(d+1)/2$, $\ell=\sum_j\ell_j$ and

$$
 E=\sum_{j<k}2^j\ell_j,\qquad L=W\ell-E,\qquad
 R=d(1-1/\sqrt W).
$$

For each prefix length $j=0,\ldots,k$ put

$$
 S_j=d(2^{-j/2}-W^{-1/2})+
       (W-W/2^j)B+\sum_{i<j}\ell_i,
 \qquad S=\min_{0\le j\le k} S_j .
$$

For fixed $k$ and fixed $C$, uniformly over $B$ and $\ell\le Cd$,
the worst optimal total for graphs of adaptive depth at most $d$ is

$$
             \boxed{\displaystyle
            \frac{T+L-S}{W}+R+O_{k,C}(1).} \tag{1}
$$

If the first tests on the extremal graph must concern whole
parts, replace $S$ by $\min(R,(W-1)B)$. Thus the extra saving
from partial first tests is known up to a bounded error as well.

For $k=1$ this recovers [IS5](delay.md#how-long-is-waiting-almost-free).
For $k=2$ write $a=\ell_0,b=\ell_1$. Then $L=3a+2b$ and

$$
 S=\min\{d/2,\ (1/\sqrt2-1/2)d+2B+a,\ 3B+a+b\}.
$$

These give the two schedules above with $B=1$. When the first
bit is immediate and $B=1$, the cost of delaying the second
initially grows by one test per four slots up to bounded error.
After about $0.2071d$ slots it grows by one per two.

## Lower bound by counting parts

Use the [extremal complete multipartite graph](NOTES.md#why-the-same-graph-is-always-worst)
with ordinary weights $1,\ldots,d$, part sizes $2^{i-1}$, and
one extra singleton of weight one. Every admissible graph embeds.
By waiting and then using [IS1](feedback.md) the optimum is at
most $T/W+O_{k,C}(d)$. The same upper estimate holds for whole
parts by its construction. Thus we may assume a second batch of
length $t\le T/W+O_{k,C}(d)$, and ignore the one-batch alternative
for sufficiently large $d$.

Call the instruction for the zero first transcript the default,
and name it the all-zero string. Assign it arbitrarily if absent.
Concatenate the first batch with one copy of every node's tests
in the instruction tree. Each vertex has a distinct signature,
since the actual transcript can be recovered from it. Hence
$q+Wt-L\ge T$. In conjunction with the upper estimate for $q+t$
this also gives $q=O_{k,C}(d)$.

Set aside parts with at most one first test whose vertices
all get the default. Let $m$ count all other parts. Each uses
at least one first test. The set-aside parts are distinguished
by concatenating the first tests with the default branch. As
the smallest $h$ parts alone require $h(h-1)/2$ slots, there
are at most $d/\sqrt W+O_{k,C}(1)$ set-aside parts. Thus
$m\ge R-O_{k,C}(1)$.

For a part of weight $i$ let $x,y$ count first and second tests
on it in the concatenation. Then $x+y\ge i$ with at most one
unit of global loss for a zero signature. To sum $Wx+y$ we charge
$i$ on set-aside parts and $i+W$ on others. For $x\ge2$ this
works since $2(W-1)\ge W$. For a remaining part with $x=1$,
a unit may be saved in either of two ways.

* The part owns an all-zero second answer under a nondefault
  instruction. At most $B$ parts per such instruction can do so.
* Both first outcomes occur, and a second slot on the part is
  shared by its nondefault instruction and the default. This
  slot lies on the default path **before the two diverge**.

Indeed the first hit must go to one nondefault instruction.
If the whole part hits and no zero is available it needs $i$
second tests. If both outcomes occur without any shared slot,
the two nonzero capacities sum to at most
$(2^u-1)+(2^v-1)\le2^{u+v}-1$ for disjoint slot counts $u,v$.
One zero under the default may add a vertex, costing at most one
exceptional unit over the entire graph since the zero first
transcript fixes the archive too. In all cases the concatenation
bound limits the saving to one per part up to that constant.

Let $A$ count parts using either saving. Fix a prefix length $j$.
Outside the default prefix of that length, savings require
a zero label among $(W-W/2^j)B$ possibilities or a shared slot
among the first $\sum_{i<j}\ell_i$ on the default path.
Inside that prefix, all vertices in the saving parts and all
set-aside parts are identified by the first batch and the
$W/2^j$ full branches with that prefix. This uses at most
$q+(W/2^j)t\le T/2^j+O_{k,C}(d)$ slots. Thus there are at most
$d\,2^{-j/2}+O_{k,C}(1)$ such parts together. Subtract the
$d+1-m$ set-aside parts. For every $j$ this proves

$$
              A\le m-R+S_j+O_{k,C}(1).
$$

Summing the charges gives
$W(q+t)-L\ge T+Wm-A-O(1)$. Taking the best prefix bound and
using $m\ge R-O(1)$ proves (1) from below. For whole parts
one has directly $A\le\min(m,(W-1)B)$.

## Allocating savings to instructions

Order the $J=W-1$ nondefault leaves with longest common prefix
with the default first. The default subtree at depth $j$ contains
the first $r_j=W/2^j-1$ such leaves. The default group will
receive about $d/\sqrt W$ ordinary parts. To plan the rest use
real counts first. Put

$$
 f(r)=d(\sqrt{(r+1)/W}-1/\sqrt W),\qquad
 B'=\min(B,R/J),\qquad
 N(r)=\min(f(r),R-(J-r)B').
$$

Give nondefault leaf $i$ the target count $n_i=N(i)-N(i-1)$.
Counts sum to $R$ and each is at least $B'$ by concavity and
$N(J)=R$. Assign $B'$ zero savings to each. The remaining
capacities $n_i-B'$ accept savings from splitting parts.

At depth $j$ the $\ell_j$ slots on the default path can serve
any of the first $r_j$ leaves. Fill unused capacity in the
smallest prefix first, proceeding from $j=k-1$ down to zero.
At each step the cumulative number filled becomes the lesser
of the available prefix capacity and the previous total plus
$\ell_j$. Unrolling this recursion and adding $JB'$ gives

$$
 \min_j\left\{N(r_j)+(J-r_j)B'+\sum_{i<j}\ell_i\right\}=S.
$$

The $j=k$ term covers the bound from total slots. Replacing
$B$ by $B'$ has no effect when the archive saturates, since then
$S=R$ by concavity of $f$. For whole parts skip all splitting.

Assign every early slot to a descendant leaf. The slots just
used for splitting belong to the corresponding nondefault leaf.
Any other early slot may be assigned to any descendant. Round
the zero savings and each split allocation down to integers
before assigning slots, losing only $O_k(1)$. Write $s_i$ for
planned savings, $e_i$ for early slots assigned to leaf $i$,
including the default $i=0$ with $s_0=0$. Target weight sums

$$
       U_i=(T-\sum_i s_i-E)/W +e_i+s_i .
$$

They sum to $T$ and are each $d^2/(2W)+O_{k,C}(d)$.

## Rounding the groups without losing a linear term

We need actual groups from the weights $1,\ldots,d$ with the
target counts up to $O_{k,C}(1)$ **and** sums within $O_{k,C}(1)$
of $U_i$. Simply rounding a boundary to the nearest weight can
lose order $d$.

Here is a construction. At scale $[0,d]$ first allocate the
interval $[0,d/\sqrt W]$ to default. For the initial segment
where $N(r)=f(r)$ allocate consecutive intervals ending at
$d\sqrt{(r+1)/W}$. Each interval has integral of $x$ equal to
$d^2/(2W)$. If any nondefault groups remain, the next count
(the crossing of the two curves) is at most the next interval
length by $N(r)\le f(r)$,
and at least the average since all later counts equal $B'$ and
the crossing count is at least $B'$.

For that crossing group take a lower tail and an upper tail of
the remaining interval of the specified combined length. Taking
only the lower tail gives integral at most $d^2/(2W)$, while
taking only the upper tail gives at least that integral by
comparison to the average. Slide continuously to equality.
What remains is one interval for equally sized groups. Remove
equal lengths at its two ends for each successive group so that
every group has the same mean. The last group takes the remainder.
All planned lengths are bounded below by a positive constant
times $d$ for fixed $W$ (in the linear segment with later groups,
$B'$ is at least the final increment of $f$).

Implement each removal on the remaining sorted integer weights.
Inductively they are an interval with $O_{k,C}(1)$ missing
values and endpoints within $O_{k,C}(1)$ of the continuous plan.
Before the last group, round its count and adjust by $O_{k,C}(1)$
until the target sum lies between the sums of that many smallest
and largest weights. To justify the adjustment, at the initial
rounded count the two extremes bracket the target to within
$O_{k,C}(d)$ by the interval approximation. Changing a count by
one moves either extreme by order $d$ since both the removed and
remaining lengths are order $d$. The gap between extremes is
order $d^2$, so the adjustment cannot overshoot the other bound.

For the adjusted count move from smallest to largest sum by
replacing one low weight at a time by the next high weight.
Two consecutive sums differ in only one element. At the step
bracketing the target, keep the common tails and select a single
intermediate element to within the largest gap, $O_{k,C}(1)$.
At the planned tail counts the sum error was only $O_{k,C}(d)$,
and each full swap changes it by order $d$ (the remaining length).
Thus the new tail counts differ by only $O_{k,C}(1)$ from the plan.
The remaining interval acquires at most one more hole. Induct
over the fixed number of groups. The last sum and count follow
by subtraction.

## Realizing the tests

Put the extra singleton in the default group. Use one first
test per nondefault part. In each group realize its planned
zero savings on whole parts with distinct archive labels.
For a split saving on weight $i\ge2$ test all but one vertex
first. Give the $2^{i-1}-1$ hit vertices nonzero names of length
$i-1$. Use the assigned shared slot for one name bit, including
the omitted vertex in that same test. On the default branch
it identifies the omitted vertex. On the hit branch it is part
of the code. All other parts use ordinary nonzero names of
length $i$, with zero for the extra singleton.

A count shortfall or a weight-one part can require cancelling
$O_{k,C}(1)$ planned savings. A cancelled shared slot can still
be used for its owner's ordinary tests. Each group has order
$d^2$ tests and only $O_{k,C}(d)$ assigned early slots. Run its
other assigned early tests in those slots and ignore irrelevant
replies on every other descendant. After the last arrival each
branch needs $(T-S-E)/W+O_{k,C}(1)$ slots, padding as necessary.
Adding $\ell$ and the $R+O_{k,C}(1)$ first tests gives (1).

## An exact comparison at depth 600

**IS7.** Set $d=600$, $B=1$, $k=2$ and $3a+2b=600$. There
are 101 schedules in nonnegative integers. The following are
**exact** optima, including the cost of the first batch.

| First bit arrives after | Second bit arrives after | Whole parts only | Unrestricted |
|---:|---:|---:|---:|
| 0 | 300 | 45,525 | 45,495 |
| 118 | 241 | 45,525 | **45,465** |
| 200 | 200 | 45,525 | 45,476 |

The middle schedule is the unique minimizer among all 101.
All schedules tie under the whole-part restriction. In the
large-$d$ formula along $3a+2b=d$ with $B=1$, the two active
linear terms of $S$ cross at $a/d=(2-\sqrt2)/3+O(1/d)$.
Both slopes are nonzero and opposite, pinning the optimal
first arrival to $(2-\sqrt2)d/3+O(1)$.

### Finite lower certificate

For proposed cost $c<T$ put $z=d+1-m$. There must be an integer
$m$ with $0\le m\le\min(d+1,c-\ell)$ meeting the following tests.
Let $A$ count the saving parts as above. The possible unit lost
to a zero signature in the charge proof is exactly covered by
the extra singleton in the weight sum $T+1$. A default zero after
a first miss can occur on only one vertex, which covers both
the globally zero case and the disjoint-slot exception. Thus

$$
 Wc-L\ge T+Wm-A,\qquad 0\le A\le m.
$$

The set-aside parts require at least $z(z-1)/2$ slots. Use only
their first tests (at most $q-m$) and the default branch.
Every saving beyond $(W-1)B$ needs a distinct shared slot
on that branch in a different part. Hence

$$
 c-m\ge z(z-1)/2,\quad
 A\le(W-1)B+\min\{\ell,c-m-z(z-1)/2\}.
$$

For whole parts drop the minimum term. For prefix $j$ write
$M=W/2^j$ and $D_j=\sum_{i<k}(M-2^{\max(0,i-j)})\ell_i$.
This counts the duplicate slots among those $M$ branches.
Their union with the first batch has at most
$q+Mt-D_j\le m+M(c-m)-D_j$ slots. Thus for $H(x)$ the
largest integer $h$ with $h(h-1)/2\le x$,

$$
 A\le H(m+M(c-m)-D_j)-z+(W-M)B+\sum_{i<j}\ell_i.
$$

[The checker](check_loads.py) searches these necessary
inequalities with integer arithmetic. Feasibility is monotone
in $c$ by inspection. It constructs the actual groups, slot
allocations and name counts using the upper bound procedure.
The weight partitions cover exactly $1,\ldots,600$. Zero and
split savings are capped by the available parts. Every one
of the 202 restricted or unrestricted games has matching bounds.
The checker also compares the 101 plotted costs with its calculations.
The broader set of 375 comparisons checks feasibility and ordering
only. The largest observed gap there was 375 tests. The bounded
error in (1) can depend on the number of bits and on $C$.
A small numerical error at all depths is a separate question.

### Independent small games

[The small solver](check_stages.py) uses no large-depth formula.
For $B=1$, $x$ first tests within a part permit the default and
at most $2^x-1$ other instructions. For each selected instruction
the path length within the part supplies $2^p-1$ nonzero names
and optionally one zero. An instruction can give its zero to
only one part. These capacities add, even with shared slots,
since each vertex uses only one path and each slot may ask any
subset within its part. It suffices to keep the largest eligible
capacities. The solver combines minimal resource vectors across
parts, tracking each node's remaining slots and each zero owner.
On the tested two-bit schedules through $d=5$ whole parts tied
unrestricted tests. These small cases alone would miss IS7.

## What remains

[IS8–10](wide.md) now handle a growing instruction alphabet with
enough final branches. They give an exact solution for one common
delay and a sufficient condition for discarding the archive with
multiple stages. The intermediate widths remain of interest.

The proof uses fixed $k$ and a linear bound on waiting time.
What replaces the formula when there are enough instruction bits
to give nearly every part its own branch? The errors from rounding
groups can then compete with the entire saving.
