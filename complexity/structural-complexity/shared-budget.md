# How much of a computation can independent advantages share?

**DT29.** The [review](../REVIEW.md) asks whether splitting a caller's
budget among independent replacements gives the best possible advantage.
Already for a **fixed** pair of devices with 16 and 4 rows, the answer
is no. To get within one hundredth of a query of the full price for
$k$ copies, a joint task needs order $k$ probes. Separate tasks need
order $k^2$. All computations here have zero error.

The devices have independent inputs, and each probe reads one component.
The distinction is in the required output. A joint task can let a
certificate from **any** coordinate discharge work owed by **all**
coordinates. Separate tasks must still be completed one by one.

[DT108–110](pooled-access.md) refine the constants and allow
one audit chosen after seeing all the packets.

## Two budget laws

Use [private coins](private-coins.md) and charge maximum expected
probes over fixed inputs. The answer is a vector of $k$ signs.
For a client $C$ with any independent external input, its advantage
is $R_{B^k}(C)-R_{A^k}(C)$. Both pairs below have price $d=1/8$,
so the supremum of this advantage is $kd$ by [DT23](rate.md).

Write $J$ for the infimum of $R_{A^k}(C)$ achieving advantage at
least $k(d-\delta)$, and $T$ for the infimum when the task must be
a product of $k$ independent single-copy clients with all outputs
required. DT23 gives additivity of both costs for the latter, even
with interleaving and common coins. This allows **arbitrary** budget
splits. The deficit $\delta$ is per copy.

| Source | Parameter $u$ | Joint $J$ | Separate $T$ |
|---|---:|---:|---:|
| [DT21](unattained.md), eight signs with one minority | $0$ | $\Theta(k+1/\delta)$ | $\Theta(k/\delta)$ |
| [DT26](accessibility.md), four groups, $n\ge4$ | $1/F_n$ | $\Theta(k+1/(\delta+u))$ | $\Theta(k/(\delta+u))$ |

The bounds are uniform for $k\ge1$, $0\le\delta\le1/16$.
At $\delta=0$ the first row has both budgets infinite.
Here $F_n$ is Fibonacci and B always stores one sign and one blank.
Taking $\delta=1/(100k)$ gives the opening claim. For the second
row take $\delta=0$ and $k=F_n$ for a linear versus quadratic
separation at **exact** attainment.

### Necessity for arbitrary callers

Both single-copy proofs give, for an absolute constant $a>0$,
source cost $r$ and actual deficit $e=d-(R_B-R_A)$,

$$
   e+u\ \ge\ \frac{a}{1+r}.
$$

Use (3) in DT21 and (4) in DT26. These inequalities also apply
when the replacement makes the task cheaper. For separate clients
sum over copies and use convexity of $1/(1+r)$. This gives
$(\delta+u)(1+T/k)\ge a$.

For a joint client replace the copies one at a time. Each unchanged
device can be treated as part of the external input, including its
answer map in the output relation. Each increase is at most $d$.
Some step has deficit at most $\delta$, and its starting cost is
at most $R_{A^k}+kd$. Thus
$(\delta+u)(1+J+kd)\ge a$.

Finally B can simulate any source tree by buying a coordinate's
true answer at first touch and then supplying a fixed compatible
row for that answer. This costs at most twice the original budget
since each answer takes at most two probes. Therefore both budgets
are at least $k(d-\delta)\ge k/16$. This absorbs the additive
terms in both inequalities. The upper bound for separate clients
follows by using the single-copy constructions with equal deficits.

## One joint task

Set $c=1/8$. One source probe gives a sign with error probability
exactly $c$ on each fixed row. A correct sign can sometimes bear
a certificate. The minimum certificate probability is

$$
 \rho=0 \text{ in DT21},\qquad
 \rho=\frac{3}{32S} \text{ in DT26},\quad S=\sum_{i=1}^n F_i .
$$

Use a uniform probe in DT21 and the Fibonacci law in DT26. For
either device three probes always determine the sign. Put
$\tau=\delta/2$, $P=\tau+(1-\tau)\rho$, and take $P>0$.
Choose the nonnegative integer

$$
 M=\max\left(0,\left\lceil\frac{9}{4P}-3c(k-1)\right\rceil\right).
$$

Each coordinate has its own external sign $s_i$ and four addresses
indexed by a sign and a flag. An address returns $s_i$ and a fresh
tag bit at cost three. Use three additive shares of that pair of bits
per address, with every compatible sharing allowed. There are also
$M+3k$ independent ordinary bits. All signs, tags and ordinary bits
are free inputs.

Choose one address per coordinate and report the addresses and their
packets. A flagged address requires its sign $r_i$ to equal the
true device answer $y_i$. Put $D=\#\{i:r_i\ne s_i\}$. Also report
the first $M+3D$ ordinary bits, **unless some flagged sign disagrees
with its external sign**. In that event report no ordinary bits.
The task depends on $k,M$ alone. Only the choice of $M$ uses the
source parameters.

### Source strategy

Independently on each coordinate, with probability $\tau$ determine
the sign in three probes and flag it. Otherwise use the single probe
and its certificate flag. Read those packets and the required bits.

Fix the entire input. Suppose $h$ external signs differ from their
true answers. Each of those $h$ coordinates can cancel the ordinary
reads with probability at least $P$. Write $q=1-P$ and $L=M+3ck$.
For $h=0$ the expected ordinary cost is at most $L$. For $h\ge1$
it is bounded by

$$
 q^h(M+3c(k-h))+3(1-c)h q^{h-1}
 = q^h L+3(1-c-cq)h q^{h-1}.
$$

Indeed a disagreement on an aligned coordinate has probability
at most $c$ and still needs all $h$ cancellations to fail.
A disagreement on a misaligned coordinate that does **not** cancel
has probability at most $1-c$ and needs the other $h-1$ to fail.
Since $hPq^{h-1}\le 1-q^h$ and
$LP\ge9/4+3cP=3(1-c-cq)$, this is again at most $L$. Thus

$$
 R_{A^k}\le 3k+M+k(1+3c+2\tau).
$$

### Replacement lower bound

For a hard distribution take independent fair $y_i$, put $s_i=y_i$,
use independent uniform blank positions and choose all tags, sharings
and ordinary bits uniformly subject to the packet sums. Correctness
is still required on **all** inputs. No legal cancellation can happen
in this distribution.

Work with complete packets by [deferred shares](private-coins.md#the-client).
Before its third distinct share an address gives independent noise.
The third completes the packet and incurs the three reads. A reported
packet has to be completed because its tag is independent. At least
one packet per coordinate and $M$ ordinary bits are mandatory.

Let $H_i$ be finding the sign on B before completing the first packet
of coordinate $i$. The [stopping calculation](erasures.md#the-stopping-calculation)
charges at least $(3/2)\Pr(H_i)$ in expected device probes. Until
that packet or a hit, the sign is fair even given the entire interleaved
history. In particular on $H_i^c$ the first packet's chosen sign
disagrees with $s_i$ half the time. Then keeping that address costs
three additional ordinary reads and changing it requires at least
one additional packet. An illegal first flag also forces a change.
These charges add because each retained disagreement increases the
required length by three and switches use distinct packets. Thus

$$
 R_{B^k}\ge 3k+M+\sum_i
 \left(\tfrac32\Pr(H_i)+\tfrac32\Pr(H_i^c)\right)=3k+M+3k/2 .
$$

The difference is at least $k(d-\delta)$, proving both joint bounds.
At exact attainment in DT26 this also gives

$$
 24S-3\le J \le 4k+\tfrac38 k+
 \max(0,\lceil24S-\tfrac38(k-1)\rceil).
$$

The lower bound uses [DT27](forced-law.md) at the **first**
replacement, since every step must attain the full price.
For $k\ge64S+1$, $M=0$. Only disagreement checks can be
cancelled. One can even give each coordinate three local bits
to report on disagreement instead of using a common prefix.
The same proof charges distinct triples. The sole coupling
left in the output rule is the right to waive these reports.

[Exact checks](check_shared_budget.py) enumerate small joint laws,
test the large-copy threshold and optimize the replacement's
interleaved search on small hard distributions.
