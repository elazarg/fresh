# Which schedules beat logarithmic excess?

**ER33.** Use a free random program and any public interleaving of
the [two tasks](order.md). Let $K(t)$ count trits through bit $t$,
$J=\lfloor\log_4 n\rfloor$, and let $D$ be the minimum log width
minus the linear cost $nc+kd$. Consider any family of schedules
with $n\to\infty$. The following conditions are equivalent.

1. $D=o(\ln n)$.
2. For every fixed $A>0$, only $o(J)$ indices $0\le j\le J$
   have $K(4^j)\le A\,2^j$.

Equivalently, choose a scale uniformly from $0,\ldots,J$.
The ratio of the trits already available to the square root of
the bit count must tend to infinity in probability. No regularity
or consistency between different horizons is assumed.

This separates two questions. One prefix can force a large
excess if there are far too few trits. [Many scales together](squares.md)
can force it even when every single prefix passes that test.

## Lower bound

For fixed $A$, let $N_A$ count the indices in condition 2.
At each such index the radius $R_j$ of [ER32](squares.md#a-lower-bound-from-several-scales)
is bounded by $R_*+8CA$. Thus all but a bounded number of those
indices contribute at least a fixed positive amount in that
estimate. In particular $D\ge c_A N_A-O_A(1)$ with $c_A>0$.

## Upper bound

Fix any integer $q\ge1$. Call index $j$ good if
$K(4^j)\ge2^{j+q}$. We will prove, with a constant independent of
$q$,

$$
D\le C'\left(1+\frac{J}{q}+N_{2^q}\right).
\tag{1}
$$

Choose the first good index. After each choice $j$ choose the
next good index at least $j+q$, stopping if there is none.
Use $J+1$ as a sentinel after the last choice. There are at
most $1+J/q$ real choices.

* For the bits strictly before the first chosen bit $4^j$,
  use the [standalone binary machine](quota.md). If there are
  no choices, take all bits. The excess is at most a constant
  plus $\ln 2$ times the number of indices before the first
  choice, all of which are bad.
* From a real choice $j$ until just before the next choice
  $l$ or the end, form a job of the bits starting at $4^j$
  and **exactly** $2^{j+q-1}$ preceding trits. Assign previously
  unused trits from those through bit $4^j$. The sum of these
  allocations up to and including $j$ is less than $2^{j+q}$
  by the geometric series, so there are enough. There are at
  most $4^l$ bits in this job. The [trits-first order of ER30](order.md)
  bounds the excess by
  $O(1)+\ln 2\,[l-j-q]_+$. Every index from $j+q$ through
  $l-1$ is bad. These charged ranges are disjoint.
* Run all leftover trits as one job with constant excess
  by [ER15](transport.md).

Take the product of these registers. Each updates only at its
assigned times. Within a component all assigned trits really
precede all its bits. Components may overlap in real time.
The product counts even the final states of completed jobs.
Its linear costs sum to the original one, and the excesses
give (1).

Under condition 2, divide (1) by $J$ and take a limit superior
with $q$ fixed. The result is at most $C'/q$ for every $q$,
which proves condition 1. $\square$

## Examples and a remaining gap

* A trit before every square-numbered bit costs logarithmic
  excess. A schedule with $K(t)/\sqrt t\to\infty$, however
  slowly, achieves sublogarithmic excess.
* The ratio can return to one infinitely often. Start with one
  trit and, just after bit $4^{m^2}$, bring the cumulative
  trit count up to $2^{(m+1)^2}$ for $m=0,1,\ldots$. At
  $j=m^2$ the ratio is one. For each fixed $A\ge1$ only
  $O_A(\sqrt J+1)$ indices have ratio at most $A$, since they
  must lie within $\log_2 A$ of the next square or be squares.
  Thus the excess is still sublogarithmic. In fact it has order
  $\sqrt{\ln n}$ by the construction below.
* For $K(t)\ge a t^{1/2+\eta}$ with fixed $a,\eta>0$, the
  same construction gives $D=O(1+\ln\ln(n+2))$. Start at a
  sufficiently large fixed index $j$, take
  $q_j=\lfloor\eta j\rfloor$ and advance by $q_j$ each time.
  Every choice meets the threshold, the trit allocations still
  grow at least geometrically, and each job has bounded excess.
  Only logarithmically many choices in $J$ are needed.

**ER34.** Does $K(t)=\lfloor t^{3/4}\rfloor$ suffice for
bounded excess? The product construction pays for a new register
each time it starts a job. It may be possible to share the
unused space across those jobs. ER32 alone gives only a constant
bound on the sum of its scale contributions in this example.

**Update.** [ER34 is solved](envelope.md). The three-quarter
power suffices, and the transition for regular schedules occurs
much earlier. The [construction](bridge.md) uses the same slots
across many epochs.

## Programming the excess by timing alone

**ER35.** For $n=4^J$ bits and $k=2^J$ trits, choose any sequence
of integer milestones $0=j_0<j_1<\dots<j_m=J$. Start with a
trit and a bit. Just after bit $4^{j_{i-1}}$ deliver a batch of
$2^{j_i}-2^{j_{i-1}}$ trits, then continue the bits through
$4^{j_i}$. For absolute constants depending only on the fixed
tasks, the minimum excess satisfies

$$
c_1 m-C_1\le D\le C_2(m+1),\qquad c_1>0 .
$$

At every milestone $K(4^{j_i})=2^{j_i}$. The lower bound is
the scale estimate with $A=1$. Each batch has at least
$2^{j_i-1}$ trits and precedes at most $4^{j_i}$ bits in its
own block. ER30 gives a bounded excess for that block. Run
the blocks in separate registers for the upper bound. $\square$

So even **holding both lengths fixed**, the number of batches
can set the order of the extra memory anywhere from bounded to
logarithmic. Throughout, $K(t)\ge\sqrt t$. The rearranged cost
of each prefix separately would have bounded excess.

The same proof works for an infinite increasing sequence of
milestones, stopped at an arbitrary bit. Count the completed
batches for the lower bound and add at most one incomplete
block for the upper bound. A final batch with no bits yet
uses ER15. For example, starting each sequence at zero and
omitting any repeated indices gives the following growth rates.

| Positive milestone indices | Extra memory in bits |
|---|---|
| $1,2,3,\ldots$ | $\Theta(\log n)$ |
| $1,4,9,16,\ldots$ | $\Theta(\sqrt{\log n})$ |
| $1,2,4,8,\ldots$ | $\Theta(\log\log n)$ |
| $1,2,4,16,65536,\ldots$ with $j_{i+1}=2^{j_i}$ | $\Theta(\log^* n)$ |

The constant-width factors in the constructions can be very
large. These are asymptotic results about memory. They give
no bound on program size or the work required to update a slot.
