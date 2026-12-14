# When a cheap list beats the replacement price

Can many noisy samples guide a solver to a short certificate that is
expensive to find by reading perfect signs? Here is a barrier for
[DT122](../FRONTIERS.md). It allows **arbitrary** joint distributions
of true signs and external data, and arbitrarily many valid
certificates on the same input.

Suppose the available candidates could all be checked for total
cost $O(k)$ on the replacement. If the first noisy sign from each of
the $k$ source devices gives a list costing $o(k)$ to check that
succeeds with even a fixed positive probability, this distribution
**cannot** witness the full limiting replacement price at unit slope.
In particular a series of yes/no submissions with only rejections
until success cannot achieve it when the submissions have this total
cost bound.

The comparison to [DT129–131](noisy-shortlists.md) matters. Search
without any information at all can be hard, even when a short list
exists. Here the replacement gets some perfect signs before preparing
its list. If that search fails, it can reuse those purchases.

## DT132 · Transferring a list by a posterior calculation

The channel comparison used below is classical. For the less-noisy
order and its divergence characterizations see [Makur and Polyanskiy](https://arxiv.org/abs/1609.06877)
and [Makur and Zheng](https://arxiv.org/abs/1510.01844). We give
the particular form and proof to make the cost calculation explicit.

Let $W$ be a finite random input including $k$ arbitrarily correlated
signs $Y$. Given $W$, form either of two observations independently
across coordinates.

* $X$ flips each sign with probability $(1-\rho)/2$.
* $U$ reveals each sign with probability $p=\rho^2$ and otherwise
  reports a blank.

For any nonnegative weight $f(W)$ and $\tau>0$, let
$a_Z=\mathbb E[f\mid Z]$. Then
$$
 \mathbb E\frac{a_U^2}{a_U+\tau}
 \ \ge\ \mathbb E\frac{a_X^2}{a_X+\tau}.                 \tag{1}
$$

Replace one observation at a time, conditioning on all others.
Write $P$ for the conditional input law and tilt it to $Q$
with density $(f+\tau)/(\mathbb E_P f+\tau)$. For the one-bit
observation $Z$, the output density is
$(a_Z+\tau)/(\mathbb E_P f+\tau)$, now with conditional means.
The identity
$$
 \frac{a^2}{a+\tau}=a-\tau+\frac{\tau^2}{a+\tau}
$$
reduces (1) to comparing $\chi^2(P_Z\Vert Q_Z)$, since one plus
this divergence is $(\mathbb E_P f+\tau)\mathbb E_P[1/(a_Z+\tau)]$.

If the probabilities of a positive input sign under $P,Q$ are
$v,w$, its divergence is $(v-w)^2/(w(1-w))$. Revealing with
probability $p$ multiplies this by exactly $p$. Flipping contracts
it by at least as much, since the numerator picks up $\rho^2$
and the new denominator is at least $w(1-w)$ after moving $w$
towards $1/2$. Deterministic signs give zero on both sides.
Conditioning and summing proves (1).

### A search rule with a price per candidate

On the input distribution let $V(W)$ be the set of valid candidates.
Candidate $i$ costs at most $h_i>0$ to verify. The checks must be safe
on **all** legal inputs and return a solution on success. For now
we count only checking cost, excluding observation acquisition.
Suppose an $X$-dependent randomized list $I$ has
$\mathbb E\sum_{i\in I} h_i\le t$. Define
$$
         b=\mathbb E\frac{\mathbf1\{I\cap V\ne\varnothing\}}{|V|},
$$
taking the ratio as zero for an empty $V$. For $b>0$ there is
a randomized list based on $U$ with

$$
       \Pr(\text{success})\ge b/2,\qquad
       \mathbb E[\text{checking cost}]\le 2t/b.            \tag{2}
$$

Use $f_i=\mathbf1\{i\in V\}/|V|$ with the same convention, and set
$\tau_i=b h_i/(2t)$. Given $U$, include each $i$ independently
with probability $a_{U,i}/(a_{U,i}+\tau_i)$, where $a_{Z,i}$
is its posterior weight. This costs at most
$\sum_i h_i\mathbb E f_i/\tau_i\le 2t/b$. The indicator of at
least one success dominates the sum of included valid weights.
The expected sum equals the left side of (1) summed over $i$
with the respective thresholds. On the right side keep only
members of $I$, using independent list coins. Each retained term
is at least $a_{X,i}-\tau_i$. Their expected sum is at least
$b-b/2$. This proves (2). No method for computing a posterior
efficiently is assumed.

### Large multiplicities

Write $\gamma=\Pr(I\cap V\ne\varnothing)$ and $H=\sum_i h_i$.
Fix any integer $L\ge1$.

* If at least $\gamma/2$ of the probability is success with
  $|V|\le L$, use (2) to get success at least $\gamma/(4L)$
  at expected checking cost at most $4Lt/\gamma$.
* Otherwise at least $\gamma/2$ of inputs have more than $L$
  valid candidates. Independently try each candidate with
  probability $1/L$. This succeeds with probability at least
  $(1-e^{-1})\gamma/2$ at expected cost at most $H/L$.

This dichotomy avoids a bounded-ambiguity assumption. It also
explains why a bound on the sum of verification costs can matter.

## DT133 · Pay for a preview only once

Use the [eight-sign device](unattained.md) and the two-position
erasure target. Take any distribution on the signs and external data
and any conditional distribution of target placements. On the
source use independent uniform minority positions conditional on
these inputs. All algorithms must have zero error on the entire
legal product. The first distinct reply on each source device has
the $X$ law with $\rho=3/4$, even if generated in advance.

Let a source algorithm have expected counts $a$ of external reads
and $d$ of devices queried at least twice on this distribution.
Suppose a search using the $U$ preview succeeds with probability
$\beta$ and costs $v$ in expectation beyond acquiring the preview.
Then a correct target algorithm has distributional expected cost at most
$$
       9k/8-(9/32)\beta k+v+a+3d/2+O(\sqrt k).             \tag{3}
$$

Reveal the preview by buying each sign independently with
probability $p=9/16$. Each purchase uses random order at expected
cost $3/2$ for either placement. Try the search, and stop on
success. On failure extend the preview mask to the mask used by
the [usual simulator](noisy-address.md#strict-upper-bound). For
each missing coordinate independently add it with probability
$$
           (\rho-p)/(1-p)=3/7.
$$
Use fresh coins, paying for a sign only if it was not already
learned. The *potential* extended mask, drawn even on successes
for the analysis, includes each sign independently with probability
$3/4$. Its purchase bill in expectation would be $9k/8$.
On success we save at least the expected additional purchases
with fresh random orders. If $J$ is the preview mask, their
expected bill on success paths, weighted by their probability, is
$$
 \frac32\frac37\,\mathbb E[\mathbf1_{\rm success}(k-|J|)]
     \ \ge\ (9/32)\beta k-O(\sqrt k)
$$
by the binomial variance of $|J|$. This does not require success
to be independent of the preview.

Run the source solver on a simulated input using the extended
mask. On a masked device answer truthfully twice and place the
minority uniformly among the six remaining positions if necessary.
On an unmasked device answer the first request by a fair sign and
the second by its opposite. On a third request buy the sign and
answer truthfully thereafter. This gives the uniform minority law
on the potential full run. Extra reads beyond the mask purchases
cost at most $a+3d/2$ in expectation. Charging them on all potential
runs avoids conditioning their law on search failure. This proves
(3), including when the preview search makes additional checks
of the actual input. The simulator ignores their outcomes except
for stopping and caching true values.

## DT134 · What a hard search would have to reveal

Take any sequence of clients with source cost at most $k+o(k)$
and distributions on which all correct target solvers cost at least
$9k/8-o(k)$ in expectation. By [DT123](sparse-certificates.md),
an optimal source solver has $a+d=o(k)$ on the corresponding
uniform-minority law. Such distributions exist at full limiting
advantage by finite minimax, since repeats can be removed.

Suppose $\sum_i h_i\le Ck$ for a constant $C$. **Every** list
based just on the noisy vector and fresh coins that costs $o(k)$
in expectation to verify has success probability $o(1)$.
Otherwise pass to a subsequence with $\gamma$ bounded below.
Choose a fixed $L$ large enough that
$C/L<(9/32)(1-e^{-1})\gamma/4$. In the high-multiplicity case
of DT132, (3) gives a linear saving even after the cost $H/L$.
In the other case the saving is still linear, while $4Lt/\gamma$
is sublinear. Either contradicts the lower bound.

For example, suppose there are $M$ addresses, each check costs
at most $W$ on the target with $MW=O(k)$, and the source besides
its first noisy reads sees only rejection until it finds a valid
address. Following the all-reject path for $o(M)$ submissions,
including a possible final guess, would yield just such a cheap
list when $M\to\infty$. A constant probability of success on that
path is impossible. The same argument applies if arbitrary binary
feedback leaves a tree of $o(M)$ candidate outputs given the noisy
vector. This strengthens [DT130](noisy-shortlists.md) under the
stronger target price hypothesis and removes the uniform prior
restriction.

**Remaining gap.** A linear number of physical probes need not
give a linear sum of certificate verification costs. Many candidate
checks can use the same probes. A failed check may also guide the
next query, so listing every possibility can cost far more than
one adaptive run. These are still possible routes to [DT122](../FRONTIERS.md).

[DT135–137](shared-verification.md) handle arbitrary sharing
between narrow certificates and give an unconditional logarithmic
bound on extra replies under the same price hypothesis and a linear menu.

[Finite checks](check_posterior_lists.py) · [Resource comparison](../RESOURCES.md)
