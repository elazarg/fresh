# One probe per device suffices in the limit

[DT115](../FRONTIERS.md) asks how cheap a task can be while still
exhibiting the full limiting advantage on the [eight-sign device](unattained.md).
**The optimal slope is one.** One noisy sample per coordinate, plus
sublinear work, suffices. The replacement needs at least $9/8$ as
many probes asymptotically. The same conclusion holds for the
[Fibonacci devices](accessibility.md).

The [earlier client](pooled-access.md#one-follow-up-probe-for-all-eight-sign-devices)
paid for a packet at each proposed sign. Here a caller only needs
to check whether its *whole vector* is close to a hidden vector.
A noisy sample already achieves the desired accuracy. To match that
accuracy using perfect signs and fair guesses, one must learn about
three quarters of the signs. Discovering each one on the replacement
costs $3/2$ on average. The proof must allow repeated attempts and
adaptive choices of which signs to learn.

## DT116 · A finite bound with binary external probes

Use the [zero-error model](private-coins.md) with private coins.
Let $A$ be either source above and $B$ the two-position erasure
device. On $k\ge1$ independent copies put $W=\lceil\sqrt{k}\rceil$.
There is a finite task with
$$
 R_{A^k}\le k+22W,\qquad R_{B^k}\ge 9k/8-9W/4 .
$$
The error terms concern **cost**. Every output must be correct.

### The task

The external input has a vector $s$ of $k$ signs, each available
as the parity of two binary probes. There is also one test for
each vector $r$ of $k$ signs and integer $0\le h\le W$.
It asks whether
$$
 d_H(r,s)\le k/8+hW.
$$
The answer bit is the parity of $1+q_h$ binary probes where
$q_h=(1+3h)W$. Every parity uses separate bits. Allow all bit
assignments consistent with these parities, independently of
all device rows.

Either of the following is a legal output.

* Exhibit a discrepancy by giving an index $i$ and the two different
  signs $y_i,s_i$, where $y_i$ is the true device answer.
* Give the address of a true test and **all its bits**.

A sufficiently large radius always works. The bit requirement
charges a solver for its final choice even if it can deduce that
the test is true. The menu has
$2k+2^k\sum_{h=0}^W(1+q_h)=O(2^k k^{3/2})$ external probes.
[DT117 below](#dt117--the-whole-limiting-budget-curve) reduces
this substantially.

### Source strategy

Take one noisy sample per coordinate independently, producing $r$.
On each fixed row the sign is wrong with probability $1/8$ by
[uniform sampling](unattained.md) or
[Fibonacci sampling](accessibility.md#two-ways-to-sample-the-table).
Independently audit each coordinate with probability $1/W$.
Two more source probes suffice to recover $y_i$ using the sample,
and two external bits recover $s_i$. In the Fibonacci case take
the other two probes in two further groups. Output any discrepancy
found. Otherwise buy the tests for $r$ in increasing order of $h$
through the first success.

On a fixed input let $j=d_H(y,s)$. The expected audit cost is at
most $4k/W\le4W$. The event of missing all discrepancies is
independent of $r$ and has probability at most $e^{-j/W}$.
For $D=d_H(r,s)$,
$$
 \mathbb E D=k/8+3j/4,\qquad \operatorname{Var}(D)=7k/64 .
$$
Write $X=(D-k/8)_+/W$. The first true test has $H=\lceil X\rceil\le W$.
The price through this test satisfies
$$
 \sum_{h=0}^H(1+q_h)\le2W(H+1)^2\le W(16+4X^2).
$$
Using $\mathbb E X^2\le7/64+9(j/W)^2/16$, the expected cost of
testing is at most
$$
 W\left(16+7/16+9/e^2\right)<18W,
$$
since $x^2e^{-x}\le4/e^2$ for $x\ge0$. This proves the source bound.

### Replacement lower bound

Use independent fair $y_i$, set $s=y$, place each blank uniformly
and independently, and draw all shares uniformly given their parities.
A discrepancy output is impossible on this distribution. The solver
must succeed at a test.

We may give the solver whole signs $s_i$ at cost two and whole test
answers at cost $q_h$. For a sign, simulate the first bit as fair
noise and buy the sign at the second. For a test, simulate the first
$q_h-1$ distinct bits as independent noise. Buy the answer at the
$q_h$-th, choose the next bit fairly and fill in the last bit by
parity. The total costs only decrease. Any reported test must
reach this purchase, since two unseen bits could be flipped together
without changing any other data. Stop the relaxed solver at the first
true test it purchases. For the lower bound we can cache repeats,
fix a correct tree and average over any simulation coins.

Call a coordinate resolved if we have bought its external sign or
hit its nonblank B position. This definition counts direct reads
only, even when earlier failed tests imply information. Let $U$ be
the number unresolved just before the first successful test.

The expected cost outside tests is at least $(3/2)\mathbb E(k-U)$.
Indeed, for one coordinate let $a$ be the probability of starting
with a B probe before resolution and stopping, $b$ that of following
a blank with the second position before resolution and stopping,
and $c$ that of resolving by a direct external read. The first
position is a hit with probability half when tried, as the placement
is independent of all tests. Then $b\le a/2$ and
$$
 a+b+2c\ge(3/2)(a/2+b+c).
$$
The right side charges exactly the probability of resolution times
$3/2$.

Write $Q$ for total test expenditure up to success. We claim
$$
 \mathbb E[(3U/2-3k/8-Q)_+]\le (9/4)W. \tag{1}
$$
It would be incorrect to assume that the remaining signs are
independent after observing failed tests. Instead run the solver
on the same randomness and direct replies, **forcing every test
reply to be false**. End this experiment if the tree terminates
or an undefined history is reached. Up to the choice of the first
truly successful test this follows the real run exactly. In this
experiment, given the history at any test, all unresolved signs
are still independent and fair.

Consider test number $\ell\ge1$ on this path. Write $u$ for its
unresolved count, $h$ for its level, and $Q_\ell$ for cumulative
test expenditure including it. For $x\ge0$, if
$$
 3u/2-3k/8-Q_\ell>xW,
$$
then $Q_\ell\ge(\ell+3h)W$ implies
$$
 u/2-(k/8+hW)>(x+\ell)W/3.
$$
Even with perfect predictions on all resolved coordinates, the
conditional probability of a true test is therefore at most
$\exp(-2(x+\ell)^2/9)$. Indeed mismatches on unresolved positions
are $\mathrm{Bin}(u,1/2)$ and $W^2\ge u$. For completeness, the
lower tail at distance $t>0$ from the mean is bounded by
$\inf_{z>0} e^{-zt}\cosh(z/2)^u\le e^{-2t^2/u}$ for $u>0$,
using $\cosh v\le e^{v^2/2}$ by power series. At $u=0$ the
displayed condition is impossible.

Take a union bound over the attempted tests on the forced path,
without conditioning on whether earlier tests were actually false.
The integral of the resulting tail bound in units of $W$ satisfies
$$
 \int_0^\infty\sum_{\ell\ge1} e^{-2(x+\ell)^2/9}\,dx
 \le \int_0^\infty\int_0^\infty e^{-2(x+y)^2/9}\,dy\,dx
 =9/4 .
$$
This proves (1). Adding the direct-read bound cancels $U$, leaving
$9k/8-9W/4$ as claimed.

## DT117 · The whole limiting budget curve

Let $g_{k,m}(r)$ be the supremum of the replacement advantage over
finite clients with source budget at most $r$ and at most $m$
external probes, each binary. For **any** allowance $m_k$ with
$m_k/k\to\infty$, and every fixed $\rho\ge0$,
$$
 \boxed{\displaystyle
 \lim_{k\to\infty} \frac{g_{k,m_k}(\rho k)}{k}
   =\frac18\min(\rho,1).}
$$
The upper bound holds with unrestricted menus and alphabets.
[DT108](pooled-access.md#dt108--necessary-budgets) charges at most
$1/8$ per touched device and hence at most $1/8$ per source probe.
In particular **at budget $k$ itself** one already reaches the
limiting price.

For the lower bound choose a block size $b=b(k)\le\sqrt k$ tending
to infinity slowly enough that the explicit menu count of DT116
for a block is at most $b m_k/k$. Taking the largest such integer
works eventually because every fixed size eventually fits.
Write $w=\lceil\sqrt b\rceil$. Use independent tasks on
$$
 N=\min\left(\lfloor k/b\rfloor,
       \left\lfloor\frac{\rho k}{b+22w}\right\rfloor\right)
$$
blocks and ignore all unused signs. Unused devices are independent
and can be fixed and simulated for free. Both bills add exactly
by [DT23](rate.md#dt23--independent-prices-still-add). The total
menu fits, the budget is at most $\rho k$, and the advantage is
at least $N(b/8-97w/4)$. Since $Nb/k\to\min(1,\rho)$, the claimed
limit follows.

This answers the slope question for a deficit $o(k)$. The best
slope for a **bounded total** deficit remains open here. So does
the same limiting curve under a strictly linear external menu.
[DT123–125](sparse-certificates.md) now rule out a linear menu
for the uniform Hamming prediction approach at unit slope and
give a sharp count of the necessary external reads.
The [single audit](pooled-access.md#one-follow-up-probe-for-all-eight-sign-devices)
has both of those properties at a larger source cost.

[Finite checks](check_hamming_tests.py) compare exact source
costs, adaptive test strategies and the forced-reply tail calculation.
