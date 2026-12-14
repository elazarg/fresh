# How many histories can remain hidden?

[Observation times](observation-times.md) · [General results](../GENERAL.md) · [Checks](check_hidden_histories.py)

[Correlated letters and cleanup](correlated-streams.md)
extend the predecessor account of ER94 to an auditor with
a specified number of future letters. [Successive widths](compatible-cuts.md)
ask when a single machine can attain all individual optima.

Two observations at times of the observer's choice can limit **which
input positions the machine ever uses**, across all inputs at once.
There is no assumption of a mask, a linear representation, a particular
state transition, or reversibility in this statement.

Suppose a machine uses a hidden random choice with $M$ possible values.
If the joint law of any two individual state bits at different times
is independent of the input word, the machine can respond to the
arriving letter at **at most $M-1$ different positions**. The set of positions
is fixed before either the input or the hidden choice is drawn.
If the initial state can be observed too, there is a sharper bound
attained at powers of two.

With more observations we can bound the number of distinct entire
trajectories, even if one only wants to predict the most recent bit.
In particular [ER91](observation-times.md#er90--the-cost-of-waiting-between-observations)
has a positive answer at the level of orders. Waiting costs
logarithmically many extra bits even for a specialized reversible
predictor. The leading coefficient remains open.

## ER92 · The observation family and the rank of its moments

Take finite input words $x$, and a random seed $R$ independent
of the input with support size $M$. Fix any public program.
Every possible run determines a binary vector $Y(x,R)$ indexed
by a finite set of potential observations. These could be physical
bits at particular times, or predicates of an arbitrary computation.
Let $\mathcal O$ be a downward-closed family of sets of indices.
Require the joint law on each member to be independent of $x$.
This also hides adaptive transcripts whose realized index sets
belong to $\mathcal O$, by considering each transcript separately.

For any family $\mathcal F$ with $A\cup B\in\mathcal O$ for all
$A,B\in\mathcal F$, use the features
$\phi_A(y)=\prod_{j\in A} y_j$ in zero-one notation. Put
$S=\bigcup_x\operatorname{supp}Y(x,R)$.

**Rank principle.** The dimension of the span of the features
restricted to $S$ is exactly their dimension on the support at
**any one input**, hence at most $M$.

Indeed the matrix $\mathbb E_R\phi(Y)\phi(Y)^\top$ is the same
for all inputs by the union condition. Its kernel consists of the
linear combinations vanishing on that input's entire support,
since a mean square vanishes exactly then. These are therefore
the relations on the union of the supports. This proof also works
for real functions whose pairwise products are observable in
expectation. It needs neither causality nor uniform observations.

### A causal consequence for two reads

Now take arbitrary finite state updates $S_t=F_t(S_{t-1},x_t)$
with $S_0$ a function of $R$. At each time a family of binary
predicates separates states. Assume every pair of reads at distinct
times is allowed. Call time $t$ **responsive** if, at some reachable
state just before $t$, two legal current letters produce different
states. Use a product input domain.

For each responsive time pick a single predicate separating a
witness pair. These columns together with the constant are linearly
independent on the union of the runs. In any purported dependence
take the last time with a nonzero coefficient. Use its witness,
holding the earlier inputs and seed fixed. The two evaluations
differ in precisely the last relevant column. This is impossible.
ER92 applied to the constant and singleton features proves
$$
                   \#\{\text{responsive times}\}\le M-1 .
$$
Consequently every run factors through a common projection of
the input to at most $M-1$ letters. At other positions substitute
an arbitrary fixed letter and induct on time. If the predicates
observe only an output stream, the same argument bounds positions
of immediate visible response, but an unobserved state can retain
other letters for later use.

### Counting the initial state as well

Suppose one may additionally use an initial predicate paired with
a later one, and the initial state has $M$ distinct values. The
initial predicates together with the constant have rank at least
$1+\lceil\log_2 M\rceil$. Indeed a basis containing the constant
must separate the initial states. This time the products of two
initial columns need not be readable together. Their moments are
automatically fixed since the input has yet to arrive. Adjoining
the responsive columns preserves independence by the same argument.
Thus there are at most $M-1-\lceil\log_2 M\rceil$ responsive times.

For equality with $M=2^m$, $m\ge2$, keep $R$ uniform on $m$ bits
and a bit $z$, initially $R_1$. Let $v_0$ be the first unit vector
and list all nonzero **nonunit** vectors as $v_1,\ldots,v_n$.
At tick $t$ use the permutation
$$
                z\gets z\oplus x_t\oplus(v_t+v_{t-1})\cdot R .
$$
Now $z_t$ is the prefix parity masked with $v_t\cdot R$. Every
later mask is independent of every individual base bit and every
previous mask. All physical bits are visible one at a time, including
at time zero. Every position responds. The example records prefix
parity, so responsiveness alone does not guarantee good prediction
of the most recent letter.

## ER93 · From more observations to a bound on histories

Assume every set of at most $2h$ entries of a binary list is
observable. Write $S$ now for the set of distinct lists over all
inputs and seeds. For $h\ge1$,
$$
             \log_2 |S|\le L_h(M)
             :=\log_2\!\left(M+\exp((h!M)^{1/h})\right). \tag{1}
$$
For $h=1$ one can use $M-1$ instead by a separating basis.
The classical [extremal Hilbert function theorem of Golovnev,
Guo, Hatami, Nagargoje and Yan](https://zeyuguo.bitbucket.io/papers/hilbert.pdf)
gives sharper bounds on the underlying rank. Here is a short
self-contained estimate sufficient for our application.

Apply ER92 to all monomials through degree $h$. Order all squarefree
monomials by increasing degree then lexicographically, and keep each
one independent of the preceding columns on $S$. The kept sets
form a down-set. If a set was discarded, multiply its dependence by
a disjoint extra monomial. Any overlap in the other terms lowers
degree since $y_i^2=y_i$. The other ties retain their lexicographic
order. Thus every superset is also discarded.

Let $a_j$ count kept sets of size $j$. All monomials span every
point indicator, hence $\sum_j a_j=|S|$, and
$\sum_{j\le h} a_j\le M$. For $j>h$ take a uniform ordered version
of a uniform kept $j$-set when one exists. Its entropy in bits is
$\log_2(j!a_j)$. Each projection onto $h$ positions has entropy
at most $\log_2(h!a_h)$ by downward closure. Averaging these
entropies gives at least $h/j$ times the full entropy, by the
chain rule and conditioning on fewer earlier positions. Thus
$j!a_j\le(h!M)^{j/h}$. Sum the exponential series to obtain (1).

**Observation schedules.** A list here can be any set of potential
reads for which every $2h$ or fewer are jointly permitted. Cover all
the coordinates of the run with such lists, giving list $i$ a
nonnegative weight $\lambda_i$ and covering every coordinate to
weight at least one. Then the log of the number of histories is at
most $\sum_i\lambda_i L_h(M)$ by the same entropy chain rule on
a uniform history. This fractional cover lets the measurement
rules enter separately from the update algorithm. In particular
for $w$ physical bits and selectable times, use one list per
coordinate over the whole run. The cost is $wL_h(M)$. No joint
read of different bits at the same time is needed.

## ER94 · A resource inequality for arbitrary state updates

Consider any deterministic updates of a finite state given fresh
independent fair bits $X_t$. All hidden randomness is in $S_0$.
Fix the public program for now. All entropies below are in bits.
Two useful quantities are
$$
 A=H(S_1,\ldots,S_n\mid S_0),\qquad
 E=\sum_{t=1}^n H(S_{t-1}\mid S_t,X_t).
$$
$A$ counts how much the input changes the complete trajectory once
the start is fixed. $E$ counts information about predecessors lost
even knowing the arriving bit. They add across time intervals under
the actual boundary distributions, by the Markov property.
$E=0$ for injective updates.

Let $b_t$ be the optimal bias $2\Pr[\text{correct}]-1$ for guessing
$X_t$ from $S_t$. Then
$$
      \left(\sum_t b_t\right)^2
      \le 2\ln(2)\, A \big[ H(S_n)-H(S_0)+2E \big].       \tag{2}
$$
No observation restriction is required. With the convention of zero
for inactive steps, a stronger version bounds
$\sum_t b_t^2/p_t$ by $2\ln(2)$ times the expression in brackets,
where $p_t$ is the probability the two updates differ at the
current predecessor. In particular $A=\sum_t p_t$, by expanding
the trajectory entropy one step at a time.

To prove it let $J_t$ indicate that difference. A reader also
given $J_t$ has zero bias on $J_t=0$. On $J_t=1$ the input bit
is still fair before seeing $S_t$. A fair bit with posterior mean
$z$ in sign notation contributes at least $z^2/(2\ln 2)$ bits
of divergence from fair, by twice differentiating binary entropy.
By Cauchy–Schwarz on this event,
$$
  b_t^2\le 2\ln(2)\,p_t I(X_t;S_t,J_t).
$$
Deterministic updates and independence give exactly
$$
 I(X_t;S_t)=H(S_t)-H(S_{t-1})+H(S_{t-1}\mid S_t,X_t).
$$
We also have
$$
 I(X_t;J_t\mid S_t)\le H(J_t\mid S_t,X_t)
 \le H(S_{t-1}\mid S_t,X_t).
$$
For the first inequality fix a destination. Let $a$ be its mass from
inactive predecessors conditional on either letter, the same for both,
and $b,c$ the two additional masses from active predecessors.
Write $f(u)=(a+u)h_2(u/(a+u))$ with zero at zero total mass.
This is nonnegative and increasing. The contributions to
$H(J_t\mid S_t)$ and $H(J_t\mid S_t,X_t)$ are
$f((b+c)/2)$ and $(f(b)+f(c))/2$, respectively.
The former is at most twice the latter. Subtract the latter and sum.
The weighted bound follows by telescoping, then (2) by Cauchy–Schwarz.
The same proof works conditional on an independent public program,
averaging $A,E$, state entropies and biases over that program and
using Cauchy–Schwarz again.

## ER98 · Arbitrary letters and arbitrary decisions

Let the arriving letters have **any** independent finite laws,
independent also of $S_0$. Updates are still deterministic given
the state and letter. Keep the definitions $A,E$ of ER94 and put
$G=H(S_n)-H(S_0)$. The following identities describe what part
of the trajectory is immediately informative.
$$
 \begin{aligned}
 R&=\sum_t I(X_t;S_t)=G+E,\\
 C&=\sum_t I(X_t;S_{t-1}\mid S_t)=A-R,\\
 H(S_0,\ldots,S_{n-1}\mid S_n)&=E+C.
 \end{aligned}
$$
Indeed $A=\sum_t H(S_t\mid S_{t-1})$ by the Markov property.
Each term equals $I(X_t;S_{t-1},S_t)$ by independence and
determinism. Expand in the other order for the second identity.
The first follows by the same entropy difference as in ER94.
The last follows from the chain rule on the entire history.
For a parity accumulator, for example, most of the trajectory
information needs the predecessor as well as the current state
to identify the arriving letter.

At each step allow **any** finite decision about $X_t$ with reward
in $[0,1]$. Let $g_t$ be the improvement in optimal expected reward
from seeing $S_t$ compared with using just the prior. Then
$$
                  \left(\sum_t g_t\right)^2
                 \le \ln(2)\, A (G+2E).                       \tag{3}
$$
The bound holds even if $g_t$ is the total variation distance
between the joint law of $(X_t,S_t)$ and the product of its
marginals. This distance upper-bounds the reward improvement,
since under the product law even the state-dependent decision
cannot beat the prior optimum.

**Proof by random binary experiments.** At each tick take two
independent candidate letters $x,y$ from that tick's prior.
In the one-step calculation use the actual preceding state law
and a fresh fair bit to choose between these letters. Write
$P_x,P_y$ for the resulting conditional destination laws. The
binary prediction bias is $\operatorname{TV}(P_x,P_y)$. Its
expectation dominates $g_t$ by convexity of total variation in
the second argument.

The average entropy growth in this binary experiment is at most
the original growth by concavity of entropy. The average loss of
predecessor information equals the original loss, since we give
the chosen letter when calculating it. The average activation
probability at a fixed predecessor is
$1-\sum_j p_j^2$, where $p$ is the original distribution on
destinations given that predecessor. This is at most $H(p)/2$.
To see why $h_2(u)\ge4u(1-u)$, set $z=2u-1$. The power series
for $1-h_2((1+z)/2)$ has nonnegative even coefficients starting
at degree two and summing to one at $z=1$, by integrating the
series for $1/(1-z^2)$ twice and normalizing. Hence it is at
most $z^2$. Merge any two atoms of total mass $v$ and proportions
$u,1-u$. The entropy falls by $v h_2(u)$, at least the fall
$4v^2u(1-u)$ in twice the collision failure probability. Merge
to a single atom to prove the assertion.

Apply the one-step ER94 inequality to each binary experiment.
Cauchy–Schwarz over ticks and candidate pairs gives (3), since
the sum of average activations is at most $A/2$. No lower bound
on the probability of an individual letter is required.

**Scope.** The state is the whole persistent state. A fresh random
transition is a different model unless its randomness is accounted
for. One can fix independent public coins and average the resulting
bounds. Correlated arriving letters need a different baseline because
a machine that ignores a letter can still predict it from the past.

## ER91 · Waiting costs space even for specialized prediction

In the [one known bit experiment](one-clean-bit.md), take $w$
physical bits, start uniformly on half the cube, and update by
arbitrary permutations. The program is public and independent.
Let $\beta$ be the bias guaranteed for every word and tick,
averaging over program and initial state. Suppose a single
observation at each of any $d$ distinct times has joint law
independent of the word, conditional on the program. Each read
can choose any physical coordinate. Even without marginal
uniformity, putting $h=\lfloor d/2\rfloor\ge1$ gives
$$
 \frac{n^2\beta^2}{2\ln 2}
 \ \le\ A\ \le\
 \min\{n,\ 2^{w-1}-1,\ wL_h(2^{w-1})\}.                 \tag{3}
$$
Indeed under independent fair inputs the sum of optimal biases
is at least $n\beta$. The initial entropy is $w-1$, the final
entropy is at most $w$ and $E=0$. Apply ER94, the responsive-time
bound and ER93 to each program. If time zero is observable as
well one may subtract another $w-1$ from the middle upper bound.

For fixed $d$ and $\beta\ge c/\sqrt n$ with constant $c>0$,
(3) forces
$$
              w\ge h\log_2 n-h\log_2\log_2 n-O_{d,c}(1).
$$
Indeed $L_h(M)=O_h(M^{1/h})$, and one need only consider
$w=O_d(\log n)$. For two or three times, ER92 alone gives
$w\ge\log_2 n-O_c(1)$.

Compare **the same task** with $s$ reads at the first time and
one at each of $d-1$ later times, for fixed $s,d$. By
[ER65](one-clean-bit.md) and [ER89](observation-times.md),
consecutive times permit any fixed $0<c<\sqrt{2/\pi}$ at width
$\tfrac12\log_2 n+O_{s,d,c}(1)$. To see that a constant multiple
of $\sqrt n$ labels suffices, otherwise one could choose a sequence
of failing horizons with this multiple diverging, contradicting
ER65. For selectable times [ER90](observation-times.md) gives
width $(h+\tfrac12)\log_2 n+O_{s,d,c}(\log\log n)$.
Hence choosing when to look forces **order $\log n$ additional
bits** even when the predictor may be redesigned completely.

**ER95.** Is the leading coefficient $h$ or $h+1/2$, or between
them? The lower bound counts possible histories. The upper bound
pays separately for the evolving logical label. It is unknown how
much of that storage can simultaneously protect observations.

[ER96–97](approximate-observations.md) treat the same question
when transcript laws can differ slightly.

[Finite checks](check_hidden_histories.py) · [Resource guide](../RESOURCES.md)
