# How many computations can share the cost of a rare check?

[DT29](shared-budget.md) already proves the budget laws below.
Here we sharpen the constants and change **when** a certificate
is bought. The caller can first inspect all $k$ external signs,
then spend one probe auditing just one disagreement. On the
[eight-sign device](unattained.md) that single check brings the
total gap within one probe of $k/8$, at source cost at most
$35k/8+1$. [Skip to the audit](#one-follow-up-probe-for-all-eight-sign-devices).

DT108 records a bound in terms of coordinates actually used.
DT109 recalls the shared task and the target calculation from DT29,
since the calculation must survive this change in the rules.
DT110 also improves the sufficient prefix length for exact
attainment in the [Fibonacci family](accessibility.md).

## Model and result

Use [finite clients with private coins and zero error](private-coins.md).
Write $A_n$ for DT26 at $n\ge4$ and $A_\infty$ for DT21.
The latter is a **fixed finite** table. Both have sign answer $y$.
The target B contains $y$ once and a blank once, in hidden order.
Put $F_1=F_2=1$, use the Fibonacci recurrence, and set $1/F_\infty=0$.
In both families the single replacement price is $d=1/8$.

Let $P_{n,k}(\varepsilon)$ be the infimum source budget
$R_{A_n^{\otimes k}}(C)$ over finite clients with
$R_{B^{\otimes k}}(C)-R_{A_n^{\otimes k}}(C)\ge kd-\varepsilon$.
The budget counts **all** probes, in worst expectation. Define
$D_{n,k}$ by restricting to products of $k$ independent single-device
clients requiring all outputs. Each may use a different budget.
For $k\ge1$ and $0\le\varepsilon\le k/16$, put
$L=(\varepsilon/k+1/F_n)^{-1}$. Then uniformly,

$$
\boxed{P_{n,k}(\varepsilon)=\Theta(k+L),\qquad
       D_{n,k}(\varepsilon)=\Theta(kL).}
$$

At $n=\infty$, $\varepsilon=0$ both infima are infinite.
The restriction in $D$ concerns the **task**. The solver can always
interleave probes or correlate its coins.

## DT108 · Necessary budgets

For either single-device pair and every finite client with source
budget $R$, the deficit from $d$ is nonnegative and at least

$$
\frac{a}{1+R}-\frac{b}{F_n},\qquad
 a=1/241,\quad b=3/64.
$$

This follows from (3) of [DT21](unattained.md) and (4) of
[DT26](accessibility.md), respectively for infinite and finite index.

A second bound controls the number of useful calls. Run the
[uniform minority simulation](unattained.md#upper-bound-and-the-cost-of-approaching-it)
or the [balanced simulation](accessibility.md#simulating-all-continuations)
independently at each coordinate. For any fixed target input and
external data, the entire virtual run has the law of the source
algorithm on independent sampled rows. Indeed each simulator realizes
its fixed row law against every adaptive policy. Fixing all other
coins gives such a policy, so one can replace the simulators by
actual sampled rows successively. With those same other coins fixed,
the expected excess for coordinate $i$ is at most $d$ if ever called,
zero otherwise. Whether it is called is determined before its first
reply. Thus for any joint client of source budget $R$,

$$
 R_{B^{\otimes k}}-R\le d\sum_i\Pr(i\text{ called})\le d\min(k,R)
$$

where the probabilities are evaluated at a worst input of this
simulating algorithm. Every qualifying client therefore has $R\ge k/2$.

Replace one coordinate at a time. All other devices count as
external data in that comparison, so each step costs at most $d$
and every intermediate budget is at most $R+kd$. The deficits
telescope, giving

$$
 \varepsilon/k+b/F_n\ge a/(1+R+kd).
$$

Together these bounds force $R=\Omega(k+L)$. For a product client
with component budgets $R_i$, the two bills are each additive by
[DT23](rate.md#dt23--independent-prices-still-add). Jensen's
inequality for $1/(1+x)$ now gives

$$
 \varepsilon/k+b/F_n\ge \frac1k\sum_i\frac{a}{1+R_i}
 \ge \frac{a}{1+R/k}.
$$

Hence $R=\Omega(kL)$. Both arguments exclude finite attainment
at infinite index. For **exact** attainment at finite index each
individual step must be tight, so [DT27](forced-law.md) applied to
the first step already forces $R\ge24S-3$ where $S=F_{n+2}-1$.
For product clients it forces $R\ge k(24S-3)$.

## DT109 · One ordinary prefix suffices

Fix an integer $M\ge0$. For each coordinate $i$ the external data
contain a sign $s_i$ and four packets indexed by a sign $r_i$ and an
ordinary or certified flag. Each packet contains $s_i$ and a private
tag bit free to vary independently. Reading it costs three. Realize
this by three unit probes for additive shares in the two-bit group,
allowing all sharings with the specified sum, as in
[DT19](private-coins.md#the-client). Supply **one** string of $M+3k$
independent ordinary bits. The external menu has $M+15k$ probes.

The output chooses one address per coordinate and reports each
chosen packet. Certified choices require $r_i=y_i$. If any certified
choice has $r_i\ne s_i$, no ordinary bits are due. Otherwise report
the first

$$
 M+3\#\{i:r_i\ne s_i\}
$$

ordinary bits. All combinations of external signs and device rows
are legal.

### Target cost

The exact target budget is $M+3k+3k/2$. For sufficiency search for
each sign in random order, choose all certified addresses correctly,
then read at most $M$ ordinary bits.

For necessity take independent fair $y_i$, set $s_i=y_i$, hide each
blank uniformly and independently, and use independent fair tags
and ordinary bits with uniform compatible shares. We can work with
whole packets. Simulate the first two distinct shares of each packet
as independent uniform group elements, buying the packet when the
third is requested. This preserves the law and only drops costs.
Unseen tag bits force one packet read per coordinate. No legal
certificate waives the ordinary prefix on this distribution.

Let $H_i$ denote a hit on target $i$ before the first whole packet
of that coordinate. The expected cost of target probes there up to
that time is at least $(3/2)\Pr(H_i)$ by the
[stopping calculation](erasures.md#the-stopping-calculation).
On a miss, the first address sign disagrees with $s_i$ with
probability half. All other coordinates are independent and even a
blank reveals nothing about this sign. On disagreement, either
the solver reports this address and owes three additional ordinary
bits or it must read an extra packet. This includes illegal first
certificates. The charges add over coordinates because the prefix
length counts **all** reported disagreements. Thus each coordinate
contributes at least another $(3/2)\Pr(\neg H_i)$ in expectation.
This proves the target bill.

### Source cost

Each source can compute the answer in three probes or take a single
random sample whose sign error on every fixed row is $c=1/8$.
The sample may certify its sign, always correctly, with probability
at least

$$
 p_n=3/(32S),\qquad p_\infty=0.
$$

Use the [Fibonacci sampling law](accessibility.md#two-ways-to-sample-the-table)
or a uniform sign on the eight-sign device. Independently at each
coordinate, with probability $\tau$ compute the answer and choose
its certified address. Otherwise use the address given by the sample.
The probability of a certified choice is at least
$q=\tau+(1-\tau)p_n$.

Fix any input and let $j$ count the coordinates with $s_i\ne y_i$.
With probability at most $(1-q)^j$ no waiver occurs. Conditional
on this event the other $k-j$ coordinates are unaffected by
independence, so the expected prefix length is bounded overall by

$$
 (1-q)^j\big[M+3ck+3(1-c)j\big]\le M+3ck
 \quad\text{if }q(M+3ck)\ge3.
$$

Indeed $(1-q)^{-j}\ge1+jq$ for $0\le q<1$.
Thus the source budget is at most $M+35k/8+2k\tau$ and the
gap is at least $kd-2k\tau$. Choose $\tau=\varepsilon/(2k)$ and
$M=\lceil3/q\rceil$ whenever $q>0$. Since $S=\Theta(F_n)$ this
gives $P=O(k+L)$. Repeating the one-coordinate construction at
deficit $\varepsilon/k$ gives $D=O(kL)$.

## DT110 · When can the fixed prefix disappear?

At finite index take $\tau=0$ and let $p=p_n$. For a discrepant
coordinate with actual certificate probability $u\ge p$, a certified
sample waives the prefix, an error agrees with $s_i$, and an ordinary
correct sample adds three bits. Thus conditional on no waiver its
mismatch probability is $(1-c-u)/(1-u)\le(1-c-p)/(1-p)$.
Write $T=M+3ck$. The mean prefix length is at most

$$
 (1-p)^j\left[T+3j\left(\frac{1-c-p}{1-p}-c\right)\right].
$$

Using $(1-p)^{-j}\ge 1+jp/(1-p)$, this is at most $T$ for
$T\ge3(1-2c)/p-3(1-c)=24S-21/8$. Hence

$$
 24S-3\le P_{n,k}(0)\le
 \frac{35k}{8}+\max\{0,\lceil24S-21/8-3k/8\rceil\}.
$$

For $k=1$ this recovers the DT27 interval. For $k\ge64S-7$
one can set $M=0$. The source budget of this client is then
**exactly** $35k/8$ by the target bill and the price upper bound.

### One follow-up probe for all eight-sign devices

The eight-sign device has no certificates in a single sample.
Here we can inspect **one** disagreement after all packets are read.
Drop the flag from each packet address. Allow an extra output naming
one coordinate with $r_i\ne s_i$ and asserting $r_i=y_i$. Doing so
waives the entire ordinary prefix and requires the assertion to be
true. The same target bill $M+9k/2$ holds. No assertion is possible
on the DT109 hard distribution, so the lower bound still applies.
For the upper bound find every target sign first and use it for
its packet. If any packet disagrees, assert that sign. Otherwise
only $M$ ordinary bits are due.

On the source sample one uniformly random sign per device, independently.
Read those $k$ packets. Let $t$ be the number of disagreements with
the packet signs and let $D$ be the number of those disagreements
where the sampled sign is actually correct. The algorithm sees $t$
and need never learn $D$. On any fixed input with $j$ coordinates
where $s_i\ne y_i$,

$$
 \mathbb E t=k/8+3j/4,\qquad \mathbb E D=7j/8.
$$

First take $M=0$. When $t>0$ pick a uniformly random disagreement
and ask one uniformly chosen **different** sign on that device.
If both signs coincide, they certify the majority, so assert it
and stop. Otherwise pay all $3t$ ordinary bits. The conditional
chance of success given the initial samples is $(6/7)D/t$.
The expected saving in bits is exactly

$$
 \mathbb E\big[3t\cdot(6/7)D/t\big]=9j/4
$$

with zero contribution at $t=0$. This cancels every bit of the
extra mean prefix length caused by the $j$ discrepancies.
**One** extra device query suffices for the entire vector, giving
source budget at most $35k/8+1$ and gap at least $k/8-1$.
The chance of detecting a true discrepancy can be small. The
saving on detection is proportional to the number of candidates
from which the algorithm selected its check.

For $M>1$ make that extra probe with probability
$3t/(M-1+3t)$. Including the probe itself, the conditional expected
remaining cost is
$$
 M+3t-\frac{18D}{7}
 +\frac{3t-18D/7}{M-1+3t}.
$$
The numerator in the last term is nonnegative and has expectation
$3k/8$. The absolute deficit is therefore at most $3k/(8(M-1))$.
For any $\varepsilon>0$ take $M=1+\lceil3k/(8\varepsilon)\rceil$.
This variant uses only $M+9k$ external probes.

Thus on a fixed finite pair a bounded average cost attains the
full limiting **per-device** price. At any fixed linear budget,
DT108 still forces a positive absolute deficit independent of $k$.
For separate clients it forces a deficit growing linearly with $k$.

[Exact checks](check_pooled_access.py) test the shared prefix,
the target lower bound and the thresholds. [DT116–117](hamming-tests.md) settle the minimum limiting cost at
one probe per device, allowing a sublinear total deficit and a
superlinear external menu. The single audit here works with a
bounded total deficit and a linear menu.
