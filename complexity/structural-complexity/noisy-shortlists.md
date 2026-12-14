# How short can the search after noisy sampling be?

[DT122](../FRONTIERS.md) asks for a task on which $k$ noisy sign
samples guide a cheap verification but the replacement still needs
roughly $9k/8$ probes. [Sparse counting](sparse-certificates.md)
leaves open the possibility of an expensive search for a short
certificate. Here we test one such proposal. Hide a valid address
among many records, with every failed submission returning just
a rejection.

With uniform true signs, a single noisy vector needs a list of at
least $M^{7/16-o(1)}$ candidates to guide such a search among $M$
addresses, if unguided search costs a constant fraction of $M$.
This exponent is sharp. Even at the sharp exponent, our example
allows the replacement to find an address cheaply by sampling
a vanishing fraction of the true signs. Thus difficulty without
the guide is only one of the necessary conditions.

[DT132–134](posterior-lists.md) allow the replacement to buy
some perfect signs before searching. That gives a stronger
obstruction at the full limiting price, even for nonuniform signs.

## DT129 · An unguided search bound

Take a hard-input experiment in the [eight-sign model](unattained.md).
The vector $Y$ of $k$ true signs is uniform on the cube. The external
data may depend arbitrarily on $Y$. On the source use independent
uniform minority positions conditional on the signs and external
data. The first sampled sign on each device gives a vector $X$
of independent flips of $Y$ with probability $1/8$, even if the
order and positions were chosen adaptively. One may generate those
first replies in advance as in [DT124](sparse-certificates.md).
Their correlation is $\rho=3/4$.

Let $V$ be a nonempty random subset of $M$ addresses determined
by the true signs and external data, with $M\to\infty$. Say that
unguided search is expensive if there are constants $c,\eta>0$
such that every fixed set of at most $cM$ addresses misses $V$
with probability at least $\eta$. Suppose a list $L(X)$, possibly
using independent coins, intersects $V$ with probability $1-o(1)$.
Then
$$
 \liminf\frac{\log\mathbb E|L(X)|}{\log M}\ge 1-\rho^2=7/16.
 \tag{1}
$$
There is no upper bound on the number of valid addresses per input.

### Discarding easy inputs

There is an event $E$ of probability at least $\eta/2$ such that
$\Pr(E, i\in V)\le D/M$ for each address $i$, for a fixed $D$.
Indeed, while some address covers more than $D/M$ of the remaining
original probability, add it to a fixed search list and remove
the inputs it covers. For $D>1/c$ this takes fewer than $cM$
addresses. The remaining inputs have probability at least $\eta$,
so take them for $E$. We will use the unconditioned law throughout,
since conditioning on this event could destroy the uniform guide.

### A noisy correlation estimate

For every fixed $\xi>\rho^2$ sufficiently close to $\rho^2$,
there are $0<\alpha,\beta<1$ with
$(1-\beta)/\alpha<\xi$ such that for all $0\le f,g\le1$
$$
 \mathbb E[f(X)g(Y)]\le (\mathbb E f)^\alpha (\mathbb E g)^\beta.
 \tag{2}
$$
This is a near-endpoint form of the classical hypercontractive
inequality on the cube. Here is a direct proof of the part we need.

Fix $\rho^2<\lambda<\xi$ and let $s>0$ be sufficiently small.
On one uniform bit write
$F(p,t)=\log\|1\pm t\|_p$ for $0\le t\le1$. For $0\le u\le1$,
$$
 F(1+u,t)=u D(t)+O(u^2t^2),\qquad
 D(t)=\tfrac12\big((1+t)\ln(1+t)+(1-t)\ln(1-t)\big).
$$
Use $0\ln0=0$. Indeed $F(1,t)=0$ and its first derivative in
$p$ there is $D(t)$. The second derivative is uniformly bounded
on the indicated rectangle since $x^p\ln^j x$ extends continuously
to zero for $j=1,2$. For $t\le1/2$ it is $O(t^2)$ by smoothness,
evenness in $t$ and vanishing at zero. Also
$D(t)=\sum_{j\ge1} t^{2j}/(2j(2j-1))$ by integrating the series
of $D''(t)=1/(1-t^2)$ and taking a limit. Hence
$D(\rho t)\le\rho^2 D(t)$ and $D(t)\ge t^2/2$. This proves
$F(1+s,\rho t)\le F(1+\lambda s,t)$ for all $t$.

Normalizing a nonnegative function of one bit by its mean puts it
in the form $1\pm t$ up to relabeling. The noise operator taking
$g$ to $\mathbb E[g(Y)\mid X]$ thus contracts the $1+\lambda s$
norm to the $1+s$ norm. Hölder gives the one-bit product inequality
with norms $\|f\|_{1/\alpha}\|g\|_{1/\beta}$ where
$\alpha=s/(1+s)$ and $\beta=1/(1+\lambda s)$. This inequality
tensorizes by fixing all but one pair and applying it there, then
applying it to the two resulting norm functions on the remaining
pairs. For $[0,1]$-valued functions this implies (2), and
$(1-\beta)/\alpha=\lambda(1+s)/(1+\lambda s)<\xi$ for small $s$.

### Counting successful submissions

Take $f_i(x)=\Pr(i\in L(x))$ over the independent coins and
$g_i(y)=\Pr(E,i\in V\mid Y=y)$. Given $Y$, the noisy samples and
the external data are independent. By (2) and concavity,
$$
 \Pr(E,L(X)\cap V\ne\varnothing)
 \le (D/M)^\beta\sum_i (\mathbb E f_i)^\alpha
 \le D^\beta M^{1-\alpha-\beta}(\mathbb E|L|)^\alpha.
$$
The left side is bounded below by a positive constant for large $M$.
Rearrange and let $\xi$ decrease to $\rho^2$ to get (1).

## DT130 · What counts as a submission?

Suppose the target can test any address and produce a correct
output on success for at most $W$ probes per attempt. On the
experiment success is exactly membership in $V$. Suppose it
also has an always correct fallback costing at most $Ck$ on
every input. If $MW=O(k)$ and every correct target algorithm
costs $\Omega(k)$ in expectation on this distribution, unguided
search is expensive. Otherwise one could try a small fixed
fraction of the addresses and use the fallback on the few
remaining inputs. Explicitly if $MW\le Ak$ and the lower bound
is $bk$, use $c=b/(4A)$ and $\eta=b/(4C)$, running fresh fallback
coins when required.

Assume each correct output on the hard distribution names a
valid address or determines one by a fixed rule. The following
restrictions concern the information the source receives beyond
its first sign per device. It need not take all the first samples.

* **Only rejections until success.** With probability $1-o(1)$
  suppose the solver finds a solution in at most $t$ submissions
  using only the sampled signs, private coins and yes/no address
  tests. Follow the all-reject path, including a possible guessed
  final address, and truncate at $t$ tests. This gives a list
  of size at most $t+1$ that must meet $V$ with probability
  $1-o(1)$. Here a positive reply ends the search or is itself
  sufficient. Thus $\liminf\log(t+1)/\log M\ge7/16$.
* **Other binary feedback.** Suppose at most $t$ arbitrary
  additional binary replies suffice with probability $1-o(1)$.
  For fixed coins and sampled signs take all possible outputs
  within this budget. This truncated binary tree has at most
  $2^t$ leaves, so $t\ge(7/16-o(1))\log_2 M$. This includes
  adaptive repeated probes on the eight-sign devices.

The hypotheses matter. In particular the first bound does not
apply to a failed submission revealing *which* comparison failed.
Neither bound excludes a sublinear number of submissions in a
linear menu.

## DT131 · A sharp noisy list can still be easy for the replacement

Let $M=2^n$, $d=2n^4$, $k=Md$, and split the uniform signs into
$M$ blocks of length $d$. Choose the index $J$ of a largest block
sum, breaking ties uniformly. Set $V=\{J\}$. This address is
uniform by symmetry, so unguided search is expensive.

Make this a legitimate experiment by using $M$ external record bits
with a promise of exactly one mark, each the parity of $d$ binary
shares. The task asks for the marked record. The legal domain is
the full product with the devices. Only on our distribution choose
the mark as above, with uniform compatible sharings. Thus there
are $k$ external probes. Searching records alone costs $\Omega(k)$
on this distribution, even adaptively. Defer the first $d-1$ shares
of each parity as independent noise. Each completed record costs
$d$, and until a hit the all-miss order is independent of the
uniform index. The last untested record may be inferred.

Write $S_i$ for the sum of true signs on block $i$, $T_i$ for the
sum of noisy signs, $u=\sqrt{2d\ln M}$ and $\delta=n^{-1/4}$.
With probability $1-o(1)$,
$$
 S_J\ge(1-\delta)u,\qquad
 T_J\ge\rho(1-2\delta)u .
$$
For the first claim put $j=\lceil(1-\delta)u/2\rceil$.
The probability of $S_i=2j$ is at least
$$
 \frac{1}{d+1}\prod_{h=1}^j\frac{d/2-h+1}{d/2+h}
 \ge \frac{1}{d+1}\exp(-2j^2/d-O(j^3/d^2)).
$$
Indeed the central binomial atom is at least $1/(d+1)$ and the
product is the ratio of the two atoms. Expand the logs using
$j/d=o(1)$. Since $j^3/d^2=o(1)$, multiplying this lower bound
by $M$ diverges, and the blocks are independent. For the second
claim condition on all true signs and the tie choice. Then $T_J$
has mean $\rho S_J$ and variance at most $d$. Chebyshev suffices
since $\delta^2\ln M\to\infty$.

List the blocks with $T_i\ge\rho(1-2\delta)u$. Each $T_i$ is
marginally a sum of independent fair signs. The exponential
moment bound gives expected list size at most
$M^{1-\rho^2(1-2\delta)^2}=M^{7/16+o(1)}$. The list succeeds
with probability $1-o(1)$, proving sharpness of (1). It can also
be capped at $n$ times this bound by Markov's inequality.

**The replacement can use a much smaller sample.** In each block
take $l=\lceil d/\sqrt n\rceil$ uniformly chosen distinct positions
and recover their true signs on B. Keep blocks with sample sum
at least $lu/(2d)$. Conditional on the true signs and $J$, the
sample sum on the winning block has mean $lS_J/d$ and variance
at most $l$ by sampling without replacement. Since
$l u^2/d^2\to\infty$, the winning block is retained with
probability $1-o(1)$. Marginally each sampled sum is fair with
variance $l$, so the expected number retained is $o(M)$ by
Chebyshev. Check all retained records, then all remaining records
on failure. This is always correct and costs $o(k)$ in expectation
on the experiment. The target hardness hypothesis of DT130
therefore fails, even though the noisy list bound is tight.

[Finite checks](check_noisy_shortlists.py) verify the correlation
and list bounds on small cubes and the block experiment.
