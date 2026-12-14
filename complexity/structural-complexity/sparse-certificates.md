# Can a short list of probes check a noisy prediction?

[DT122](../FRONTIERS.md) asks whether a linear menu of available
binary probes can exhibit the full limiting advantage at one source
probe per device. Here is an obstruction and a sharp bound for the
[Hamming prediction](hamming-tests.md) approach.

[DT129–131](noisy-shortlists.md) and [DT132–134](posterior-lists.md)
address search for the certificate itself, including correlated inputs
in the second argument.

* With a linear menu, near equality forces almost all hard inputs
  to be solvable by a list of $2^{o(k)}$ certificates. This holds
  for every task on the eight-sign devices.
* On a uniform guide, predicting with at most $k/8+o(k)$ errors forces
  the certificates to carry **$k-o(k)$ bits** if verification costs
  $o(k)$. The entire noisy sample must be recoverable up to $o(k)$
  errors. A linear menu is therefore impossible in this case.
* Put $H=m/k$ for $m$ available external probes. When
  $1\ll\log_2 H\ll k$, the optimal expected number of
  external reads for such a prediction with sublinear extra work is
  $(1+o(1))k/\log_2 H$. A construction attains this constant while
  exhibiting the full limiting price.

A low-entropy certificate family might still be difficult to search.
The unrestricted linear-menu question remains open here.

## DT123 · Counting partial assignments, including their addresses

Use [DT21](unattained.md) and [zero-error private coins](private-coins.md).
The true signs are $y$ on $k$ independent devices. An external input
supplies $m$ binary replies, possibly with promises. Take **any**
distribution on legal pairs of signs and external data, including
correlated ones. On the source choose independent uniform minority
positions given this pair. Fix a correct randomized solver and cache
repeats. Let

* $a$ be the expected number of distinct external probes,
* $b$ be the expected number of devices probed at least twice
  at distinct positions.

A certificate is a partial assignment of true signs and external
replies admitting a single output valid on all legal inputs extending
it. A run produces such a certificate $C$. Record all the external
reads and the true signs of all devices read at least twice.
This is a mathematical record and can include signs the solver
did not learn. It certifies the leaf because each singly read
device allows either true sign and the private rows are independent.
Fix one canonical valid output for every such assignment.

Writing $h$ for binary entropy and $\mathsf H$ for entropy in bits,

$$
 \mathsf H(C)\le m h(a/m)+a+k h(b/k)+b. \tag{1}
$$

Indeed each of the $m+k$ entries is either absent or a bit.
An entry present with probability $p$ contributes at most
$h(p)+p$. Use subadditivity and concavity separately on the
two groups, dropping empty groups. Recording the order of the
queries would give an unnecessary logarithmic factor.

### What the replacement price forces

Suppose the source algorithm is optimal, of budget $R$. On the
same distribution of signs and external inputs, choose any legal
conditional law of target placements. Let $L$ lower-bound the
expected cost of every correct target algorithm under this law,
and put $e=R+k/8-L$. By the
[DT31 simulation](noisy-address.md#strict-upper-bound), with $T$
the expected number of devices touched,
$$
 e\ge(k-T)/8+b/2,\qquad
 a+b\le R-T\le R-k+8e .
$$
Indeed the simulation on each fixed target input has exactly
the uniform minority trace law and saves at least half a probe
conditional on continuing after a first request. This argument
also works with any budgeted source strategy in place of the
optimum, using its own budget for $R$.

Consequently when $R\le k+o(k)$ and $e=o(k)$, both $a,b=o(k)$.
For $m=O(k)$, (1) gives $\mathsf H(C)=o(k)$. This implies a
fixed list of $2^{o(k)}$ certificates covering probability $1-o(1)$.
Keep those whose surprisal $-\log_2\Pr(C)$ is at most
$\sqrt{k(1+\mathsf H(C))}$ and apply Markov's inequality. The
list may depend on the hard distribution. No algorithm for finding
a member of the list is assumed.

## DT124 · Why recovering the prediction costs a whole bit per sign

Suppose now that $y$ is uniform on the cube and on the support of
this distribution **every** valid output determines a prediction
$r$ with $d_H(r,y)\le k/8+o(k)$ by a fixed decoding rule. The rule
uses only the output. Assume $a+b=o(k)$. We claim that
$$
 \mathsf H(C)\ge k-o(k),\qquad
 a\log_2(m/k)\ge k-o(k) \quad(m>0). \tag{2}
$$

To see the first inequality, draw the first reply vector $X$ in
advance. On each device independently, the first fresh position is
wrong with probability $1/8$. If correct, place the minority uniformly
among the other positions. This deferred procedure realizes the
adaptive uniform-row law. Unvisited coordinates also receive a
virtual first reply. Thus $X$ is uniform and, conditional on $X$
and the solver's coins, $y$ is obtained by flipping its bits
independently with probability $1/8$.

With probability $1-o(1)$ there are at most $t=o(k)$ external
reads and further device reads combined, by Markov's inequality
since their expectation is at most $a+7b$. For example take
$t=\lceil\sqrt{k(1+a+7b)}\rceil$. Fix the coins and $X$.
All subsequent branching on these short paths is determined by
at most $t$ additional binary replies. Recording the true signs
for devices read twice needs at most $t$ more bits. Hence there
are at most $2^{2t+2}$ candidates for the prediction decoded from
the **canonical** output of $C$, before seeing any further data.

For a fixed candidate at distance $j$ from $X$, its distance
from $y$ has conditional mean $k/8+3j/4$, a sum of independent
bits. If $j\ge\eta k$ for any fixed $\eta>0$, its probability
of meeting the required radius is at most $\exp(-\Omega_\eta(k))$.
Here and below the one-sided deviation bound at distance $s$ for
$n$ independent bits is $\exp(-2s^2/n)$. Indeed the log moment
generating function of a centered bit has second derivative at
most $1/4$ under every exponential tilt. Integrate twice, multiply
the bounds for independent bits and optimize the exponential moment.

Union bound over all candidates **without conditioning on the short
path event**. The decoded prediction must differ from $X$ in $o(k)$
positions in expectation. If its mean error fraction is $p$, the
error vector has entropy at most $kh(p)=o(k)$. Since the prediction
is a function of $C$, this gives $\mathsf H(X\mid C)=o(k)$ and
proves the first claim. Merely counting the volume of a Hamming
ball would give a smaller leading constant.

For the second claim use (1) and
$m h(a/m)\le a\log_2(m/a)+a\log_2 e_{\rm nat}$, where
$e_{\rm nat}=\exp(1)$. Both $a\log_2(k/a)$ and the contribution
of repeated devices are $o(k)$. In particular (2) excludes every
fixed linear menu in this setting, even with arbitrary external
promises and adaptive interleaving.

## DT125 · Matching the count with one test per block

Let $H=m/k$, $d=\lfloor\log_2 H\rfloor\to\infty$ with
$d=o(k)$. Split $N=\lfloor k/d\rfloor$ blocks of $d$
devices each, ignoring the remainder. Use external signs $s$
on the covered coordinates, each available as the parity of two
separate binary shares. In each block provide one **single binary
probe** for each vector $r$ of length $d$, answering whether
$$
 d_H(s_{\rm block},r)\le M,\qquad
 M=\left\lfloor d/8+\sqrt{2d\ln d}+d/\sqrt N\right\rfloor .
$$
Allow all compatible shares. For sufficiently large $d$ this
uses $N(2^d+2d)\le m$ external probes.

Accept either an actual discrepancy $(i,y_i,s_i)$ with
$y_i\ne s_i$, or predictions passing all block tests. On the
hard distribution take $y$ uniform, $s=y$ on the covered coordinates,
uniform compatible shares and independent uniform blank placements.
Only predictions are possible. Fill uncovered positions arbitrarily
to obtain distance at most $NM+d\le k/8+o(k)$.

### The source can stop searching after the first genuine discrepancy

In every block take one uniform sign per device, then test that
vector. If it fails, check the block in a fresh random order,
reading each external sign and learning its true sign by two
further device probes. Stop everything at the first discrepancy.
If the whole block agrees, use $s$ as this block's prediction.

Suppose $j$ signs in a block disagree with their true signs. When
$j<d/\sqrt N$, the mean distance is $d/8+3j/4$, so the test fails
with probability at most $d^{-4}$ by the deviation bound above.
Each failure takes at most $d$ coordinate checks. For
$j\ge d/\sqrt N$, a failure ends the whole task. Only one such
failure can be processed. Even conditional on that failure, each
new check before success hits a discrepancy with probability at
least $j/d$ by the fresh random order. This takes at most $\sqrt N$
checks in expectation. Hence the expected total number of checks
is at most $B=Nd^{-3}+\sqrt N=o(N)$ on **every** input, so
$$
 R_A\le Nd+N+4B,\qquad
 a\le N+2B=(1+o(1))k/\log_2 H .
$$
The repeated-device count is also $o(k)$. This meets (2) with
leading constant one for **external reads**. The argument does
not assert a sharp second term for the optimal total budget.

### Why cheap tests do not erase the target cost

On the hard distribution restrict attention to a single block,
fixing other blocks' inputs and coins. No legal discrepancy exists.
Every correct tree must produce an accepted prediction for this
block. Treat a direct external sign as costing two by deferring
its first share. Stop the relaxed experiment at the first successful
test, counting the final output prediction itself as a free trial
if necessary. Also stop after $d^2$ paid tests if reached earlier.

Let $U$ be the unresolved count at stopping, counting only hits
on the target or direct purchases of external signs as resolutions.
As in [DT116](hamming-tests.md#replacement-lower-bound), the expected
cost outside tests is at least $3(d-\mathbb E U)/2$. The first B
probe before resolution hits half the time, independently of all
earlier tests. Any second B probe requires a prior miss.

Put $J=2M+2\sqrt{3d\ln d}$. Force every test reply to be false
as in DT116. Before each trial on that path the unresolved signs
are still fair and independent. With $u>J$ unresolved, even
perfect predictions on the other signs leave a chance at most
$d^{-6}$ of success. Union bounding over at most $d^2+1$ trials
bounds the probability of actual success with $U>J$. At the cutoff
with no success, the $d^2$ test expense already covers $3U/2$
for $d\ge2$. Hence the expected block cost is at least
$$
 \tfrac32\left(d-J-d(d^2+1)d^{-6}\right)=9d/8-o(d).
$$
This proof permits arbitrary guesses inferred from previously
failed tests. The same estimate holds after averaging over the
other blocks and the coins. Summing forces $9k/8-o(k)$, so this
family exhibits the full limiting price at source budget $k+o(k)$.

[Exact checks](check_sparse_certificates.py) test the counting
bound, adaptive source predictions and the block estimates.
