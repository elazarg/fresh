# When do the unresolved answers still matter?

[Product limits](many-answers.md) · [Checks](check_count_boundaries.py) · [Literature](../LITERATURE.md#recent-query-results)

Take a fixed nonconstant Boolean computation $f$ on a finite
set $X\subseteq\{0,1\}^d$. There are $n$ inputs from $X$, in
arbitrary combination. Pay for each queried bit of one input,
with arbitrary interleaving and free local computation. The
required answer is a function of the number of positive inputs.

The difference between **one positive is enough** and **a
growing number of positives is needed** persists even when
both thresholds are a vanishing proportion of the list.
The first prices detection with misses. The second can force
the full cost of exact decisions on negative inputs.

These proof drafts address OR with two-sided error and majority,
raised in [Suruga, Section 1.4](https://arxiv.org/pdf/2608.04152#page=6).
The one-sided OR theorem and its single-copy optimization are
from [Suruga, Section 7](https://arxiv.org/pdf/2608.04152#page=16).
All costs below are randomized, with the error and the cost
bound each required for **every tuple**. A cap is a maximum
also over coins. A mean is a maximum over tuples of the
expectation over coins. Prune repeated queries on the same bit.

## DT196 · Two-sided OR

For $0\le b\le1$ let $c_b$ be the minimum, over randomized
one-input tests having no false positives and miss probability
at most $b$ on **each** positive, of

$$
                    \max_{x:f(x)=0}\mathbb E N(x).
$$

There is no cost constraint on positives in this objective.
Only finitely many pruned deterministic trees need be mixed.
The optimum is continuous in $b$ by compactness and mixing
with an exact test to reduce a positive miss allowance.

Allow false positives at most $\alpha$ and false negatives
at most $\beta$, with $\alpha+\beta<1$. Put $b=\beta/(1-\alpha)$.
The limits of the optimum costs divided by $n$ are

$$
 \begin{array}{ll}
    c_b & \text{for a cap, if }\alpha+\beta>0,\\
    (1-\alpha)c_b & \text{for a mean}.
 \end{array}
$$

At $\alpha+\beta\ge1$ a random constant answer suffices.
At $\alpha=\beta=0$ the cap is an exact decision-tree question,
which can differ from the mean.

### Achieving the limits

Say yes immediately with probability $\alpha$. Otherwise run
independent one-sided tests with allowance $b$ until a yes
or exhaustion. The negative inputs together cost at most $nc_b$
in expectation. The expected number of positive inputs attempted
is at most $1/(1-b)$, and each costs at most $d$. This proves
the mean upper bound.

For a cap run with allowance $b'<b$ when $\beta>0$. On
overflow return no. With cap $n(c_{b'}+\delta)$ the overflow
probability tends to zero uniformly. Presample all the negative
test costs and apply Hoeffding to their sum. The probability of
attempting more than $\lfloor n\delta/(2d)\rfloor$ positives
is at most $(b')^{\lfloor n\delta/(2d)\rfloor}$. The slack in
$\beta$ absorbs the additional error. Let $\delta\downarrow0$
and $b'\uparrow b$. If $\beta=0<\alpha$, omit the initial
guess, use exact tests and return yes on overflow. The same
concentration on negatives pays for this in $\alpha$.

### How a global answer defines a one-input test

Fix a full-support distribution $\mu$ on the negative inputs.
Run an arbitrary legal algorithm on $n$ independent draws from
$\mu$. Let $E$ denote its final no answer and $p=\Pr(E)\ge1-\alpha$.

For a local history $h$ of distinct queried positions and replies,
let $C_h$ be the cell of consistent inputs in $X$, of negative
mass $\mu_h=\mu(C_h)$. For each history of positive mass,
count slots reaching it, slots ending their local history there,
and slots asking each possible next query there. Take the
conditional expectation of each count given $E$ and divide by
$n$. Denote these numbers by $u_h,s_h,a_{hj}$ respectively.
The root has $u_\varnothing=1$ and

$$
             u_h=s_h+\sum_j a_{hj}.
$$

For any child $h'=h(j,v)$ of positive mass,

$$
               u_{h'}=a_{hj}\frac{\mu_{h'}}{\mu_h}+o(1).
                                                       \tag{1}
$$

The conditioning in this assertion needs care. Before conditioning,
every query of $j$ in local history $h$ has probability
$\mu_{h'}/\mu_h$ of reply $v$, even given the global past and
the program coins. The difference between the child count and
that fraction times the query count is a sum of bounded martingale
differences over at most $dn$ steps. Its expected absolute value
is at most $\sqrt{dn}$ by orthogonality. Conditioning on $E$
costs at most a factor $1/p$ in that estimate. This proves
(1) even if the global answer depends on every slot.

Pass to a subsequence on which the finitely many frequencies
converge. In the limit run a test that stops and says no with
probability $s_h/u_h$ and asks $j$ with probability $a_{hj}/u_h$.
At the first child of zero negative mass say yes. At zero
flow with positive mass one can say no. By (1) the reaching
and ending probabilities under $\mu$ are exactly $u_h,s_h$.
The test never accepts a negative input. Its mean cost under
$\mu$ is the limit of the conditional mean total cost per slot.

Fix a positive name $y$. Plant it in a uniformly chosen slot,
drawing all others independently from $\mu$. With coins fixed,
a terminal transcript on the negative experiment has likelihood
ratio under planting

$$
                 \frac1n\sum_i
                    \frac{[y\in C_{h_i}]}{\mu_{h_i}},
$$

where $h_i$ is its last local history in slot $i$. This follows
from the product of the cells. A planted run may also have
transcripts impossible on negatives. Counting just the common
transcripts ending in no therefore gives, before taking limits,

$$
               p\sum_h s_h\frac{[y\in C_h]}{\mu_h}\le\beta .
$$

In the limit the sum is exactly the local test's miss probability
on $y$. Each stopping path has the same query-choice probabilities
as on $\mu$, with its factor of $\mu_h$ replaced by the consistency
indicator. The bound holds simultaneously for all positive names,
so the local test has miss probability at most $b$.

The conditional mean cost per slot cannot exceed the cap per slot.
The unconditional mean per slot is at least $1-\alpha$ times the
conditional one. Taking subsequences attaining the respective lower
limits, we thus get the desired bounds with the best feasible
$\mu$-average cost in place of $c_b$. Finally maximize over $\mu$.
The feasible local tests form a compact convex set independent
of $\mu$. Finite minimax gives $c_b$, and full-support priors
approximate the maximum by continuity. This proves DT196.

## DT197 · Majority and moving count boundaries

For $0\le p\le1$ define the exact one-input cost

$$
 C(p)=\min_{\pi\ \mathrm{exact}}
  \left\{(1-p)\max_{f(x)=0}\mathbb E_\pi N(x)
           +p\max_{f(x)=1}\mathbb E_\pi N(x)\right\}.
$$

The same randomized exact tree is used on both signs.
The function is concave and $d$-Lipschitz. By finite minimax
it is the largest, over laws with $\Pr[f=1]=p$, of the least average
cost of a tree correct on **all** inputs. In particular
$C(0)=c_0$.

Let the desired output on $n$ slots be a known nonconstant bit
$g_n(w)$ of the number $w$ of positives. Define its boundaries by

$$
 K_n=\{j:0\le j<n,\ g_n(j)\ne g_n(j+1)\},\qquad
 A_n=\max_{j\in K_n} C((j+1)/(n+1)).
$$

Suppose $\min_{j\in K_n}\min(j+1,n-j)\to\infty$. For fixed
worst-input error $0<\varepsilon<1/2$, the optimal costs are

$$
 \begin{aligned}
  \text{cap}  &= nA_n+o(n),\\
  \text{mean} &= (1-2\varepsilon)nA_n+o(n).
 \end{aligned}
$$

Thus majority costs $C(1/2)$ per slot under a cap. The formula
allows arbitrarily many boundaries and does not require their
locations to converge. In particular the threshold of at least
$k_n$ positives, with $k_n\to\infty$ and $k_n=o(n)$, costs
$c_0$ per slot under a cap, even with two-sided error.

### Upper bound by locating a nearby boundary

Estimate $w/n$ by evaluating $\lceil n^{2/3}\rceil$ uniform
random slots with replacement exactly. With probability
$1-o(1)$ the estimate is within $n^{-1/6}$, uniformly on all
tuples. If no boundary fraction $(j+1)/(n+1)$ is within
$2n^{-1/6}$ of the estimate, use $g_n$ at the nearest
estimated integer count.
 This is correct on the stated event
since each boundary fraction is between $j/n$ and $(j+1)/n$.
Otherwise take a nearby boundary fraction and use its optimal
exact policy independently on every slot with fresh coins.
The mean cost on that fixed tuple is at most $n(A_n+3dn^{-1/6})$
on the event, by the linear cost bound for this policy.
A further $n^{2/3}$ queries of slack and Hoeffding make overflow
negligible. Including the estimate gives a cap $nA_n+o(n)$
with uniform error $e_n=o(1)$. For the mean upper bound run
this algorithm with probability $(1-2\varepsilon)/(1-2e_n)$
for large $n$, otherwise guessing fairly.

### A uniform bound on premature resolution

Fix a constant $\Delta>0$ and choose a maximizing boundary $j$.
Write $p=(j+1)/(n+1)$. Take a law $\mu$ with this class
proportion and with exact average cost at least $A_n-\Delta/4$.
We can require that all individual names have probability
bounded below **within their sign** by a constant depending
only on $f,\Delta$, by mixing the conditional laws of a
maximizer with small fixed amounts of the respective uniforms.

Run the algorithm under the product prior $\mu^{\otimes n}$.
Call a local cell resolved when all its consistent inputs in
$X$ have the same sign. Write $B=\lfloor n(A_n-\Delta)\rfloor$,
assuming this is nonnegative. With exponentially high probability
any run ending within $B$ leaves at least $\delta n$ unresolved
slots for a sufficiently small constant $\delta>0$.

Here is a uniform version of the discount proof of
[DT193](many-answers.md). Give a leaf reward one if the local
cell is resolved and zero otherwise. The best discounted
reward can use an everywhere exact tree since it can complete
every unresolved leaf for a nonnegative gain. For any such
pruned tree the reward is bounded above by

$$
           1-\lambda(A_n-\Delta/4)+\lambda^2 d^2/2 .
$$

The product argument works verbatim for this stopping reward.
If the run ended within $B$ with fewer than $\delta n$ unresolved
slots, reading them all would resolve everything at cost at most
$B+d\delta n$. Stop at the budget on other paths. Choosing
$d\delta<\Delta/4$ and then sufficiently small fixed $\lambda>0$
proves the exponential estimate, uniformly even as $p$ tends
to an endpoint.

### Adjacent layers have the same cheap transcripts asymptotically

Under the product prior the count $W$ has law $\mathrm{Bin}(n,p)$.
At this choice of $p$ the two modes $j,j+1$ have the **same**
probability $r$. Put $\sigma^2=np(1-p)$, which tends to infinity
by the hypothesis on boundaries. Then $r=\Omega(1/\sigma)$,
for instance by Chebyshev on an interval of length $4\sigma$
and maximality of the modes.

Fix the coins and a stopped transcript. Conditional on it,
the slot signs are independent Bernoulli variables. Any unresolved
cell has conditional probability of each sign at least a fixed
positive multiple of its original class proportion. A cell
contains at least one name of each sign and its prior mass is
at most one. Thus on the cheap transcripts with at least $\delta n$
unresolved slots the posterior variance of $W$ is at least
a constant times $\sigma^2$.

For a sum of independent Bernoulli variables with variance $v$,
the difference of probabilities at any two adjacent integers
has magnitude at most $O(1/v)$ for $v\ge1$. Indeed, for a
summand of parameter $u$ the squared modulus of its characteristic
function is $1-4u(1-u)\sin^2(t/2)$. Fourier inversion bounds the
difference by

$$
 \frac1{2\pi}\int_{-\pi}^{\pi}|1-e^{it}|
              e^{-2v\sin^2(t/2)}\,dt=O(1/v).
$$

For any event of transcripts ending within $B$, its probabilities
conditioned on $W=j$ and on $W=j+1$ therefore differ by at most

$$
             \big(O(1/\sigma^2)+e^{-\Omega(n)}\big)/r=o(1).
$$

This follows by weighting the posterior difference by the
unconditional probabilities of transcripts and averaging the coins.
It applies to the event of giving a particular answer cheaply.
The two layers require opposite answers. On the layer requiring
yes the probability of a cheap yes is at most $\varepsilon+o(1)$
by the other layer. Thus at least $1-2\varepsilon-o(1)$ of
runs on the yes layer must exceed $B$. This excludes that cap
and lower bounds the worst-input mean by multiplying by $B$.
Letting $\Delta$ decrease proves DT197.

## DT198 · A discontinuity even for a one-bit slot

For $f(x)=x$ on one bit we have $c_b=1-b$ since any accepting
test has to read the bit and the decision to read precedes it.
Also $C(p)=1$ everywhere. At symmetric error $\varepsilon$,
the optimal costs per slot tend to

| Outer task | Cap | Mean |
|---|---:|---:|
| At least one yes | $(1-2\varepsilon)/(1-\varepsilon)$ | $1-2\varepsilon$ |
| At least $k_n$ yes, $1\ll k_n\ll n$ | $1$ | $1-2\varepsilon$ |

The cap distinguishes tasks whose thresholds both converge to
zero as **fractions**. Their means in this example agree.

For OR on single bits the finite cap at symmetric error is
exactly $\lceil n(1-2\varepsilon)/(1-\varepsilon)\rceil$.
On the all-zero input the probability of saying no is
$q\ge1-\varepsilon$. For every position, runs that say no
without reading it would miss a unique one there. Their
probability is at most $\varepsilon$. Conditional on no, at
least $n(1-\varepsilon/q)$ positions are read in expectation,
which proves the lower bound. For the upper bound say yes
with probability $\varepsilon$, otherwise check a uniform
subset of the stated size and answer according to it.
Randomizing the size between the two adjacent integers
to attain the unrounded mean gives the exact worst-input
expected cost $n(1-2\varepsilon)$.

**DT199.** For a fixed threshold $k\ge2$, how does the answer
depend on the inner task? With several positives, a search can
change its later tests after discovering one of them. A single
local flow conditioned on the final answer may miss this change.
