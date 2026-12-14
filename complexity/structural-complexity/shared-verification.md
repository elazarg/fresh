# When verification probes can be shared

Can a linear menu conceal many more candidate checks by using the
same bits in different certificates? [DT134](posterior-lists.md)
charged the sum of the individual checking costs. Here **any number
of checks can share the same probes**. The restriction instead
concerns the number of probes in a single successful certificate.

This gives a consequence for [DT122](../FRONTIERS.md) even with
fully adaptive access. On the eight-sign devices, suppose the
source costs at most $k+o(k)$ and the replacement costs at least
$9k/8-o(k)$, with $O(k)$ external binary probes available.
On every distribution witnessing the latter cost, each fixed
positive quantile of the extra binary replies needed by the source
is at least order $\log k$. Extra replies include external reads
and all device reads after the first on each coordinate.
[DT137 below](#dt137--adaptive-access-needs-logarithmically-many-extra-replies)
gives the precise statement. It still permits sublinear verification
and leaves the linear-menu question open.

## DT135 · Transferring the probes that matter often

Use a finite input $W$ with any distribution, including $k$
arbitrarily correlated true signs. Conditional on $W$, the noisy
vector $X$ flips those signs independently with probability $1/8$.
A preview $U$ instead reveals each true sign independently with
probability $16/25$, giving an erasure elsewhere.

Let $I(X)$ be a randomized set of probe indices with expected size
at most $t\ge1$. Suppose a hidden set $H(W)$ has size at most
$K\ge1$ and every $i\in H(W)$ has
$\Pr(i\in I(X)\mid W)\ge\alpha>0$. For $0<\delta<1$ there is
a randomized set $J(U)$ with
$$
 \Pr(H(W)\not\subseteq J(U))\le\delta,
 \qquad \mathbb E|J(U)|\le t\,(K/(\alpha\delta))^{O(1)}
$$
up to an absolute constant factor. The exponent is absolute.
The set $H$ is used in designing the search, and is never supplied
to the solver.

### Amplification from a single observation

Introduce $X'$ with sign correlation $4/5$ with the truth, then
obtain $X$ by independent further flips at correlation $15/16$.
Their product is $3/4$ as required. Fix $W$. For some absolute
$r\in(0,1)$ and any nonnegative functions,
$$
 \mathbb E[f(X)g(X')\mid W]\ge
 \left(\mathbb E[f(X)^r\mid W]\right)^{1/r}
 \left(\mathbb E[g(X')^r\mid W]\right)^{1/r}.          \tag{1}
$$
We give the short product-space proof of this reverse
hypercontractive inequality.

For one pair, both bits have positive marginal masses and all
four joint masses are positive. Normalize both means to one,
omitting zero functions. Write $f=1+aF$, $g=1+bG$ for the
centered, variance-one functions $F,G$ of the respective bits,
choosing either sign convention. Allowable $(a,b)$ form a compact
rectangle. The left side is $1+ab\,\mathbb E[FG]$, where
$|\mathbb E[FG]|<1$ by full support. Near $(0,0)$ the product of
the two power means on the right is
$$
 1-(1-r)(a^2+b^2)/2+O((|a|+|b|)^3).
$$
This expansion is uniform for small $r>0$, by smooth extension
of $r^{-1}\log\mathbb E[(1+aF)^r]$ through $r=0$ near $a=0$,
and likewise for $G$. Hence (1) holds throughout a fixed
neighborhood for all sufficiently small $r$. Elsewhere, as
$r\downarrow0$, the product decreases to the product of geometric
means, strictly below the joint mean of $fg$ by strict Jensen
and full support. If an entry vanishes the limit is zero and
the joint mean remains positive. Continuity at each fixed $r$,
compactness of the remaining region and monotonicity of power
means give a common positive $r$. Reversing the true sign only
relabels the pair. Finally condition on all but one pair, apply
the inequality there, and apply induction to the two resulting
power means on the other coordinates. This proves (1) with the
same exponent for every $k$ and $W$.

For $i\in H(W)$ take $f(x)=\Pr(i\in I(x))$ over the list coins.
Write $q(x')=\mathbb E[f(X)\mid X'=x']$, using just the further
flips. For $p=\Pr(q(X')\le z\mid W)$, apply (1) with the
indicator of this event. Since $f^r\ge f$,
$$
 zp\ge(\alpha p)^{1/r},\qquad
 p\le (z^r/\alpha)^{1/(1-r)} .
$$
Set
$$
 z=\left[\alpha\left(\frac{\delta}{4K}\right)^{1-r}\right]^{1/r},
 \qquad N=\left\lceil\frac{\ln(4K/\delta)}{z}\right\rceil.
$$
Given just one $X'$, generate $N$ further-flip samples and lists
with conditionally independent coins and take their union $I'$.
Each required index is missed, given $W$, with probability at most
$\delta/(4K)+e^{-Nz}\le\delta/(2K)$. Thus
$\mathbb E|H\setminus I'|\le\delta/2$ and
$\mathbb E|I'|\le Nt$.

### A preview can recover the amplified set of required probes

For each index $i$ let $a_{Z,i}=\Pr(i\in H\mid Z)$.
Set $\tau=\delta/(2Nt)$ and include $i$ in $J$ given $U$ with
probability $a_{U,i}/(a_{U,i}+\tau)$. This costs at most
$K/\tau$ in expected size. Apply
[DT132, equation (1)](posterior-lists.md#dt132--transferring-a-list-by-a-posterior-calculation)
with $X'$ and $U$, since $(4/5)^2=16/25$. It gives
$$
 \mathbb E|H\cap J|
 \ge\sum_i\mathbb E\frac{a_{X',i}^2}{a_{X',i}+\tau}
 \ge\mathbb E|H\cap I'|-\tau\mathbb E|I'|.
$$
The second inequality keeps only indices chosen by $I'$ and
uses $a^2/(a+\tau)\ge a-\tau$. Those choices are conditionally
independent of $W$ given $X'$. The expected number missed is now
at most $\delta$. The explicit bound $2KNt/\delta$ proves the
claimed polynomial dependence.

## DT136 · Many candidate checks using the same physical probes

Use the [eight-sign source and two-position target](unattained.md).
On the hard distribution draw independent uniform minority positions
conditional on true signs and external data for the source. Allow
any conditional target placements. Assume
$$
 R_A\le k+o(k),\qquad
 \text{every correct target algorithm costs at least }9k/8-o(k)
 \text{ in expectation on this distribution}.
$$
Here $R_A$ is the worst expected source cost. An optimal source
algorithm has $o(k)$ expected external reads and $o(k)$ expected
devices used twice or more, by [DT123](sparse-certificates.md).

Suppose there are at most $Ck$ physical probes, each accessible
at cost at most two on the target. These may include true signs
as well as external bits. A set of read probes certifies a solution
if the replies admit a common valid output on **all legal inputs**
with those replies. Checking this condition by finite enumeration
is free. Let $I(X)$ choose probes from the first noisy signs and
fresh coins alone, with $\mathbb E|I|\le t$, $1\le t=o(k)$.

**Claim.** For integer widths $1\le w=o(\log(k/t))$, the probability
that $I(X)$ contains a certifying set of size at most $w$ is $o(1)$.
Quantitatively, for every $\gamma>0$ there is a constant
$A=A(C,\gamma)$ such that $t\exp(Aw)=o(k)$ forces this probability
to be less than $\gamma$ for all sufficiently large $k$.

### Transfer frequently used probes and sample the rest

Suppose instead that success has probability at least $\gamma>0$
on a subsequence. For each successful run fix one such certificate
support $S\subseteq I$, for instance the first in a fixed ordering.
Call an input good if its conditional success probability is at
least $\gamma/2$. Good inputs have probability at least $\gamma/2$.

Fix a small constant sampling fraction $0<\lambda<1$ to be set
below. Put
$$
 n=\lceil 2\lambda^{-w}\rceil,\qquad
 c=1/(2nw),\qquad K=w/c .
$$
On good inputs let $H(W)$ contain every probe whose conditional
probability of appearing in $S$, **given the input and success**,
is at least $c$. Elsewhere set $H=\varnothing$. Then $|H|\le K$,
and each member is selected in $I$ given $W$ with probability at
least $\alpha=c\gamma/2$. Use DT135 with $\delta=\gamma/8$.

For a fixed good input, the possible sets $S\setminus H$ include
either the empty set or $n$ pairwise disjoint sets. Indeed after
choosing fewer than $n$ sets, the chance of intersecting their
union on the next conditional draw is at most $nw c=1/2$.
Consequently if the solver reads $J(U)$ and additionally samples
every physical probe independently with probability $\lambda$,
then whenever $H\subseteq J$ on a good input, the fresh sample
completes a certificate with probability at least
$1-(1-\lambda^w)^n\ge1-e^{-2}$. This uses disjointness only
among the chosen remainders for that input. The solver need not
know them. It simply tests whether the accumulated replies
certify a solution.

The success probability is at least
$(\gamma/2-\gamma/8)(1-e^{-2})\ge\gamma/4$.
The expected cost beyond the preview is at most
$$
 2\lambda Ck+4KNt/\delta
 \le 2\lambda Ck+t\exp(O_{\gamma,\lambda}(w)).
$$
Indeed $K=2nw^2$ and $1/\alpha=4nw/\gamma$ both have log
$O_{\gamma,\lambda}(w)$. The explicit $z,N$ of DT135 give the
same bound for $\log N$, including the small-probability tail.
There is only one amplification step, regardless of $w$.

### Accounting for the preview

Use the extension argument of [DT133](posterior-lists.md#dt133--pay-for-a-preview-only-once).
The preview mask now has density $p=16/25$. On failure extend
it to density $3/4$ by adding each missing coordinate independently
with probability $(3/4-p)/(1-p)$. On success, skip this extension
and the fallback. By the same binomial deviation estimate the
expected saving from skipped purchases at success probability
$\beta$ is at least
$$
 \tfrac32(3/4-p)\beta k-O(\sqrt k)=(33/200)\beta k-O(\sqrt k).
$$
The fallback's additional expected cost on all potential runs
is $o(k)$ by the optimal source counts above. Thus choose
$\lambda$ with $2\lambda C<(33/200)\gamma/8$. If
$t\exp(O_{\gamma,\lambda}(w))=o(k)$ with the constant from
the explicit bound above, the target saves a linear amount.
This contradicts hardness and proves the claim.

## DT137 · Adaptive access needs logarithmically many extra replies

Now assume only the same cost hypotheses and at most $Ck$ external
binary probes. Take **any** correct source solver with cached reads.
Give it the first noisy sign on each device for free in advance
for purposes of counting. Let $D$ be its number of extra binary
replies, including external probes and second or later distinct
requests on each device. For each fixed $\gamma>0$ there is a
constant $a=a(C,\gamma)>0$ such that eventually
$$
 \Pr(D\le a\log k)<\gamma .
$$

Indeed, given $X$ and the solver's coins, supply the first signs
as needed and branch on all possible extra replies to depth $s$.
Include in $I(X)$ every external probe encountered and the true
sign of every device with a further request. There are at most
$2^s-1$ branching nodes. Stop before asking for an $(s+1)$-st
extra reply. On a path finishing within the budget, the external
replies and the true signs of repeated devices together certify
the output by [DT123](sparse-certificates.md). Their support
has size at most $s$. The physical menu including true signs
has at most $(C+1)k$ entries. This argument allows arbitrary
adaptive interleaving, including later choices of which first
signs to ask for.

Use the quantitative form of DT136 with $w=s$, $t=2^s$.
Taking $s=\lfloor a\ln k\rfloor$ with
$a(\ln 2+A)<1$ gives the assertion. In particular $\mathbb E D$
is $\Omega_C(\log k)$ by taking $\gamma=1/2$.

For the optimal solver let $L$ be the distributional target lower
bound and $e=R_A+k/8-L$. With $T$ its expected number of touched
devices, DT123 gives
$$
 R_A-k+8e\ge R_A-T\ge\mathbb E D=\Omega_C(\log k).
$$
So even the sum of excess source budget and eight times the
deficit must diverge at least logarithmically. This result
does not exclude heavier sublinear verification.

The same proof tracks larger menus. For $m$ external probes choose
$\lambda$ a sufficiently small constant depending on $\gamma$ times
$1/(1+m/k)$. Then $\log(KN)=O_\gamma(w\log(2+m/k))$ from the
displayed parameters. Thus the quantile bound becomes
$\Omega_\gamma(\log k/\log(2+m/k))$ whenever that ratio diverges.
In particular, a bounded number of additional replies with fixed
positive probability requires a polynomial factor over a linear
menu. Indeed, for fixed $w$ the same cost estimate gives a
contradiction whenever $m\le k^{1+\epsilon}$ along a subsequence
for sufficiently small fixed $\epsilon=\epsilon(w,\gamma)>0$.

[Finite checks](check_shared_verification.py) cover the transfer,
the disjoint-set argument and adaptive probe counting.
