# A fractional memory exponent for every number of copies

[The two orders](fractional.md) · [Binomial thresholds](fork-products.md) · [Checks](check_fractional.py)

## ER124 · The last jump before exact computation

For every fixed $g\ge2$ copies in ER119, at simultaneous success
$1-2^{-g}$ the minimum width is
$$
                       \Theta_g(n^{g+1/2}).
$$
In particular at three copies, raising success from just below $7/8$
to exactly $7/8$ and then just above changes the coefficient of
$\log_2 n$ from 3 to $7/2$ to 4. The outer values are for fixed
success sufficiently close to the threshold.

**Upper bound.** Extend [ER123](fractional.md#er123--a-small-chance-of-saving-both-exceptions).
Take $h=\lceil\sqrt{2^g n}\rceil$ for sufficiently large $n$.
Keep a default sum modulo $h$ per ordinary copy and a full positive
count per exception, with the order of exceptions. Only the $g$-th
exception uses the special-tick rule and a count up to $h$. With
$j<g$ exceptions there are $O_g(n^j h^{g-j})=O_g(n^{g-1/2})$
records. With all exceptions there are $O_g(n^{g-1}h)$.
The same partial injection and one failure counter give the claimed
width. If all copies open on the valid prefix, only one of the $2^g$
default assignments needs the sampled last entry. Otherwise all
assignments work through that prefix. Subtracting $1/h$ for the
first violation still leaves $1-2^{-g}$ success since
$h/(2^g n)\ge 1/h$.

### Lifting a two-copy lower bound

Take $m=\lfloor n/(2g+3)\rfloor$. Prepend $g-2$ phases of $m$
slots each to **both** orders of [ER122](fractional.md#er122--a-collision-in-one-order-costs-success-in-the-other).
Each addresses a different additional copy, using either arm at
any launch slot. All these copies end closed. Write $p=m^{g-2}$.
There are $2^{g-2}p$ possible prefixes.

For a fixed deterministic program select just $p$ prefixes, **one
per tuple of slots**. Do this before choosing either test. At each
slot choice extend the selected history on a good fresh arm if
possible, using freshness over all good incoming prefixes. If there
is no such arm, choose an already incorrect extension. This is
possible by the at-most-one-nonfresh rule. After a failure take
arbitrary arms. Thus any selected prefix still good can be decoded
from its state by reversing every fresh launch. In particular these
good states are distinct.

The selection depends on the program, but the number of failures
on the selected words never exceeds the number on **all** words
for that program. For each fixed cut the expected number of failures
on the full test is at most $2^{-g}$ times its size. This is exactly
one quarter of the selected test size. So the expected counts on
the selected words satisfy the same three-quarters constraint as
before, summed over $p$ starting histories. We need no conditional
success guarantee on any chosen prefix.

### Counting across histories

Use the notation and proof of ER122, with freshness now measured
across all good selected histories. In each test count the selected
history as part of a launch. Thus $N_t\le pt$, and $M_t$ still counts
missed completions of good nonfresh first launches. The bound for
two fresh launches stays **$2W$**, since reversing the two launches
also recovers the selected prefix's state. Failed selected prefixes
contribute no good words. Consequently
$$
 \mathbb E[(pt-N_t)m^2+M_t]\le2W,\qquad
 \mathbb E[(pm-N_*)m^2+M_*]\le W .
$$
At the full cut keep nonfresh launches with at least $3m^2/2$ good
completions. As before $\mathbb E K\ge pm-4W/m^2$. There are at
most $4W/m^2$ groups by A arm and end state, since one representative
per group still suffices. Within one group the launch slot fixes
the starting history by inversion and unique prefix decoding.
Thus every pair in a group has distinct slots $i<j$ and
$$
               Z\ge K^2m^2/(8W)-K/2 .
$$

**Where a factor of $p$ could be lost.** In a collision the earlier
history with launch $i$ matches the **later history** waiting on
blanks until $j$. Use the reverse test for that later history.
There are $D$ bad triples (selected history, B slot, A slot) with
$mD\le(pm-N_*)m^2+M_*$. Each collision pair charges a failure at
cut $j$ for every one of the $m^2$ choices except bad triples for
its later history. Two multiplicity bounds are needed.

* A charged conflict word determines the earlier history, arm, $i$
  and cut $j$. Following the earlier run to the full cut fixes its
  group, with at most one member launching at $j$.
* A bad triple has at most $m^2$ uses. Its later history is fixed
  and for each $j$ that history has at most one kept nonfresh arm.
  The group contains at most one earlier member for each $i$.

Therefore $Zm^2\le\sum_t M_t+m^2D$ and $\mathbb E Z\le3W/m$.
Either $W\ge pm^3/8$, or the lower count gives
$$
                  3W/m+pm/2\ge p^2m^4/(32W).
$$
Dividing by $p$ gives $W/p=\Omega(m^{5/2})$, as required.

## ER125 · The remaining interior thresholds

At success $F_r$ strictly between $1/2$ and $1-2^{-g}$, what is
the cost of attaining the supremum? The first such case is four
copies at $11/16$. The prefix selection above spends the entire
error allowance on a single difficult choice of arms per slot tuple.
At lower success one has to account for multiple choices. The sampled
counter would also have to coexist with unused default sums.

[Register](../RESULTS.md#er124) · [Research priorities](../FRONTIERS.md)
