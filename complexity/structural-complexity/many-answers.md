# The cost of answering many independent questions

[Checks](check_many_answers.py) · [OR and majority](count-boundaries.md) · [Replacing operations](long-computations.md) · [Literature](../LITERATURE.md#recent-query-results)

Fix one finite computation and repeat it on $n$ independently
addressable inputs. The algorithm may interleave its queries
arbitrarily. With a hard limit on the total number of queries,
how much must it spend per input to have any constant chance of
getting **every** answer right?

**The threshold is the expected price of a single exact answer.**
Below it by a constant the chance of complete success is exponentially
small. Above it by a constant the chance of any error is exponentially
small. If only the parity of Boolean answers is required, the same
threshold separates exponentially small advantage from exponentially
small error.

This note gives a proposed resolution of the convergence questions
for (3), (5) and (6) in [Suruga, Theorem 1 and Section 1.4](https://arxiv.org/pdf/2608.04152#page=3).
The expected randomized limit (4) is already proved there. The
main tool is the [discounted score of Ben-David and Blais, Section 4](https://arxiv.org/pdf/2512.08268#page=20).
We give the short argument because support, the order of limits
and the distinction between mean and maximum cost all matter.
DT194 below also determines the exponential rate for all answers.
These are proof drafts. We make no priority claim.

## DT193 · Four limits and a strong converse

Let $X\subseteq\{0,1\}^d$ be nonempty. For each $x\in X$
a nonempty subset $F(x)$ of a finite answer set $Z$ is allowed.
An operation reads one specified bit of one input. This includes
any finite deterministic binary probe menu by taking the vectors
of legal replies as $X$, provided they determine the allowed
answers. Local work is free. Trees can be randomized.
Repeated queries on a path can be removed, so there are only
finitely many relevant deterministic trees for any fixed $n$.

Use one of two conventions throughout.

* Under a fixed prior $\mu$, errors and means average over
  $\mu^{\otimes n}$ and the coins. A hard cap holds on the support
  for every coin outcome. An optimum for success at a fixed cap
  can be deterministic by averaging.
* With a worst-input guarantee, errors and expected costs are
  separately maximized over $X^n$. The cap applies everywhere.
  No independence of adversarial input choices is assumed.

Write $D_\mu$ for the least expected number of queries needed
to succeed surely on $\operatorname{supp}\mu$, and $R_0$ for
the least worst-input expected number to succeed surely on $X$.
Both are single-copy costs. Use $a=D_\mu$ in the first convention
and $a=R_0$ in the second.

For a fixed $0<\varepsilon<1$, require one valid answer per
input with probability of **any** error at most $\varepsilon$.
The optima divided by $n$ have the following limits.

| Guarantee | Hard cap | Expected cost |
|---|---:|---:|
| Prior $\mu^{\otimes n}$ | $D_\mu$ | $(1-\varepsilon)D_\mu$ |
| Every input | $R_0$ | $(1-\varepsilon)R_0$ |

If $F$ is Boolean and single-valued and only the XOR is needed,
the hard-cap column is unchanged for $0<\varepsilon<1/2$.
Replace the factor $1-\varepsilon$ by $1-2\varepsilon$ for
expected costs. At zero error the expected limits still hold,
but the cap may have to cover even the longest possible path.
At the trivial error endpoints ($1$ for all answers, $1/2$ for
XOR) no probes are needed.

### Discounting before taking products

For a prior $\nu$ and $\lambda\ge0$ put

$$
 V_\nu(\lambda)=\max_T \mathbb E_\nu
          [e^{-\lambda N_T}\,[T(x)\in F(x)]] ,
$$

where $T$ ranges over deterministic trees and $N_T$ is the number
of queries. For parity use the signed payoff $(-1)^{T(x)+F(x)}$
in place of the indicator, calling the maximum $W_\nu$.
One may choose the better output separately at every leaf.
Thus the immediate stopping value is the largest posterior mass
of a valid answer for $V$, or the absolute posterior bias for
$W$. Both are nonnegative.

On independent inputs, after fixing the coins, a reached transcript
restricts each input separately. The posterior is still a product.
Stopping now gives the product of the local stopping values.
For parity this uses multiplication of conditional sign means.
One query changes just one posterior. For either value function
$U$, the Bellman inequality for such a query in slot $i$ is

$$
 e^{-\lambda}\mathbb E[U_{\nu_i'}(\lambda)]\le U_{\nu_i}(\lambda).
$$

Multiply by the unchanged nonnegative factors in the other slots.
Induction bounds the discounted value of any interleaving by
$\prod_i U_{\nu_i}(\lambda)$. Independent optimal trees attain
it. In particular at cap $b$ the undiscounted success, or the
correlation $2\Pr[\text{correct}]-1$ for XOR, is at most

$$
                    e^{\lambda b}U_\mu(\lambda)^n .          \tag{1}
$$

For signed payoffs first replace each leaf prediction by the
better one. Removing the discount using the cap is valid for
these nonnegative **conditional** scores.

### What happens at zero discount

Both one-copy scores equal one at zero. For sufficiently small
positive $\lambda$ only trees with score one at zero can maximize,
by finiteness and continuity. Those are exactly the trees that
are always right on the support. The right derivative is the
largest derivative among these trees. Hence

$$
           \ln U_\mu(\lambda)=-\lambda D_\mu+O_\mu(\lambda^2).
$$

If $b\le n(D_\mu-\delta)$ for any fixed $\delta>0$,
choose a sufficiently small **fixed** $\lambda>0$ in (1).
This gives $\exp(-\Omega_{\mu,\delta}(n))$.
For worst inputs apply finite minimax to the cost vectors of
trees exact everywhere. The maximum prior-average minimum cost
among these trees is $R_0$. Mix a maximizing prior with a small
amount of the uniform prior on $X$. The minimum changes continuously
and, since the mixture has full support, now equals $D_\mu$.
This proves the bound below $R_0$ by picking one such prior
**before** sending $n$ to infinity. A boundary prior could
have a much cheaper exact tree on its support.

Above $n(a+\delta)$, run independent exact optimal trees and
truncate. The costs are independent in $[0,d]$, of sum mean
at most $na$, also on every fixed input tuple in the worst-input
case. Hoeffding gives exponentially small overflow. This proves
the hard-cap claims, including the stated exponential bounds.

For an arbitrary variable-cost algorithm, truncate it at
$\lfloor n(a-\delta)\rfloor$. On overflow, give any output
for the relation and an independent fair bit for parity.
The original score exceeds the truncated score by at most
the probability of overflow in either case. Under the prior
above that probability must be at least the requested score
minus an exponentially small term. Multiply by the cap and
let $\delta$ tend to zero. This gives the expected lower
bounds, trivial when $a=0$. For the matching upper bounds,
run exact independent trees with probability $1-\varepsilon$
or $1-2\varepsilon$, respectively, and otherwise answer
without queries, guessing fairly for XOR.

### What is held fixed?

The constants in the exponential bounds need not be uniform
as the inner task varies. For an example where a single cheap
prediction coexists with expensive repeated parity see
[DT195](long-computations.md).

## DT194 · The whole success exponent at a fixed budget

For the relation product, let $S_n(c)$ be optimal success at
cap $\lfloor cn\rfloor$, using prior-average success or minimum
success on every tuple as appropriate. Define

$$
 V(\lambda)=V_\mu(\lambda)\quad\text{or}\quad
 V(\lambda)=\min_\nu V_\nu(\lambda)
$$

respectively. With natural logarithms and fixed $c>0$,

$$
 \ln S_n(c)=n\,I(c)+O_{F,c}(\log(n+1)),\qquad
 I(c)=\inf_{\lambda\ge0}\{\lambda c+\ln V(\lambda)\}.       \tag{2}
$$

The upper bound $\ln S_n(c)\le nI(c)$ follows from (1),
using a minimizing prior at each discount for the worst-input
case. The point of the lower bound is that interleaving
cannot improve the success probability by more than a polynomial
factor over a mixture of independent runs with truncation.

### A policy for a specified histogram

First take the worst-input guarantee. For a distribution $\pi$
over deterministic trees let

$$
 s_x(\pi,\lambda)=\mathbb E_{T\sim\pi}
               [e^{-\lambda N_T(x)}[T(x)\in F(x)]].
$$

Finite minimax gives $\max_\pi\min_x s_x(\pi,\lambda)=V(\lambda)$.
For $n\ge2$ restrict to policies which use an independent uniform
answer without querying with probability $1/n$, running an arbitrary
mixture otherwise. Each $s_x$ is then at least $1/(n|Z|)$.
For any empirical input distribution $p$ with denominator $n$
put

$$
 L(\pi,\lambda)=\lambda c+\sum_x p_x\ln s_x(\pi,\lambda).
$$

For every $\lambda$, the maximum of $L$ over restricted policies
is at least $I(c)+\ln(1-1/n)$ by the single-copy game.
One policy achieves this lower bound for **all** $\lambda$
at once. Indeed $L$ is concave in the policy and convex in
$\lambda$ (log of a sum of exponentials). For completeness,
minimize $\max_\pi L(\pi,\lambda)$ on the half-line. A finite
minimizer exists because of the uniform guess. The left and
right derivatives of this maximum at an interior minimizer are
the smallest and largest derivatives among active policies.
This follows by taking limits of maximizing policies from each
side, using compactness and continuity of the derivative.
The active set is convex by concavity. By continuity there is
an active policy of derivative zero, or of nonnegative right
derivative at the endpoint zero. It has its minimum there too.

Fix this policy and minimizing $\lambda$. Since $L\le0$ at
the minimum, $\lambda\le\ln(n|Z|)/c$. In each slot of input
$x$, tilt the law of the run by giving failed runs zero weight
and successful runs weight $e^{-\lambda N}/s_x$.
Under these independent tilted laws the total mean cost is
at most $cn$ by differentiation, with equality if $\lambda>0$.

### Putting the cost on the correct side of the cap

In each group of $l=np_x>0$ identical inputs, let $q_j$ be the
tilted probability of cost $j\in\{0,\ldots,d\}$. Take counts
$\lfloor l q_j\rfloor$ for all $j>0$ and assign the rest to
zero. This decreases total cost by at most
$|X|d(d+1)/2$ over all groups and gives an integer within
the cap. The tilted probability of these counts is at least
$n^{-O_F(1)}$.

To see this, write $r$ for the rounded frequencies in one group.
The multinomial probability is at least
$(l+1)^{-(d+1)}\exp(-lD(r\|q))$. Indeed these counts are
a mode under $r$ (moving counts away from their integer means
cannot increase the probability), and the likelihood ratio is
the indicated exponential. Only the zero cell can contribute
positively to the divergence. With $u=lq_0\ge1/(n|Z|)$
its contribution after multiplying by $l$ is at most
$(u+d)\ln(1+d/u)=O_F(\log(n+1))$.
There are at most $|X|$ groups.

Undoing the tilt on these successful runs multiplies their
probability by
$\exp(n\sum_x p_x\ln s_x+\lambda\sum_i N_i)$.
By the cost estimate this is at least
$\exp(n L(\pi,\lambda)-O_{F,c}(\log(n+1)))$.
Run the original policy independently with a global cutoff.
No knowledge of the inputs' locations or of the tilted laws
is needed. Guess $p$ uniformly among the at most
$(n+1)^{|X|}$ possible histograms before starting.
Even counting only correct guesses proves the worst-input
lower bound in (2).

For a fixed prior use one group, with the joint law of the input
and the run. Replace every $s_x$ in the policy argument by
$\sum_x\mu_x s_x$ and omit the histogram guess. This gives
the same bound, and fixing the coins can only improve average
success. At $c=0$ use the zero-query optimum directly.
It multiplies exactly, by the same product argument and
minimax on constant answers. Its logarithm is the infimum in
(2) as $\lambda$ tends to infinity.

The lower proof uses nonnegative success probabilities. It
does not assert (2) for minimum XOR correlation. DT193 needs
only the upper bound there.
