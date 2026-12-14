# What makes a measurement useful to a small memory?

[General results](../../GENERAL.md) · [Checks](check_observation_value.py)

A measurement can be helpful because a typical reply has a tiny bias
or because a rare reply settles the question. Those have different
prices in memory. Here are two tests on the **measurement table**
that do not mention an algorithm.

* For one bit of working memory we can estimate the best worst-case
  bias to within universal constants at **every finite horizon**.
  A single time-independent rule comes within a constant factor
  of every adaptive, clock-dependent strategy.
* For any prescribed sequence of memory limits, a broad class of
  tables is equivalent up to constants to tossing one biased coin
  per observation. The constants do not depend on the sequence of
  limits or the number of observations.

## Interface and scores

There are two nonempty finite sets of items $X_+,X_-$. In each
of $r$ rounds an arbitrary fresh item arrives, all with the same
unknown label $b\in\{+1,-1\}$. Choose an action $a$ from a fixed
finite nonempty menu and receive a reply of law $K_a(\cdot\mid x)$
on a finite alphabet. The item is hidden, the reply is drawn with
fresh randomness, and only one action is allowed on that item.
The item sequence is fixed independently of the machine's coins.
All sequences with the same label are allowed, including repeats.

The observer can choose actions using its state, the clock and fresh
private coins. Only the state persists. All within-round work is free.
A width schedule $W$ bounds the number of states after each round,
including the final decision (allow two there). Our score $V_W$ is
the maximum guaranteed **bias** $2\Pr[\text{correct}]-1$.
Write $V_2(r)$ when the bound is two throughout.

Mix items within each label by arbitrary distributions $\mu_+,\mu_-$.
Write $P_a,Q_a$ for their induced reply laws. The *same pair of
mixtures* must cover all actions, since the item is fixed before
the observer acts. Define the separation at scale $\lambda$ by
$$
 D(\lambda)=\min_{\mu_+,\mu_-}\ \max_{a,E}
     \frac{|P_a(E)-Q_a(E)|}{P_a(E)+Q_a(E)+\lambda},
       \qquad \lambda\ge0.                                      \tag{1}
$$
Here $E$ ranges over reply events. Use zero at $0/0$.
Define also $\Delta=\min_{\mu_+,\mu_-}\max_a\operatorname{TV}(P_a,Q_a)$.
Both are finite optimization problems. Testing $D(\lambda)\le d$
requires only linear inequalities in the mixtures. One can avoid
listing the events by summing the positive parts of
$(1-d)P_a(y)-(1+d)Q_a(y)$ and requiring at most $d\lambda$,
also with the laws interchanged. Use auxiliary nonnegative upper
bounds for these positive parts. Compactness gives minimizers.

## TM39 · One bit prices evidence at frequency one over time

For every such interface and $r\ge1$,
$$
             \frac1{8}D(1/r)\le V_2(r)\le 3D(1/r).              \tag{2}
$$
The denominator in (1) discounts events too rare to see in time.
It treats common events by their relative difference.

**Upper bound.** Fix minimizing mixtures, and draw independent
items from the appropriate mixture in every round. Any worst-case
guarantee applies on this experiment. Set $d=D(1/r)$. In a fixed
incoming state let $p,q$ be the probabilities of moving to state
one under the two labels, and $u=(p+q)/2$. The inequalities in
(1) hold for randomized events and mixtures of actions by linearity.
Using also the complementary event gives
$$
                |p-q|\le d(2\min(u,1-u)+1/r).
$$
For the two incoming states write $u_0,u_1$ and set
$L=|u_1-u_0|$. Both minima are at most $1-L$. If the two
incoming laws have distance $g$ in total variation, their outgoing
distance is at most
$$
                    Lg+2d(1-L)+d/r.
$$
Indeed the mean of the two transition matrices contracts by $L$,
and the difference acts on the average incoming law. Starting at
zero, after $i$ steps the gap is at most $2d+id/r$. Final bias
guaranteed on both labels is at most the equal-prior gap. This
also bounds mixtures of programs with free public randomness.

**Lower bound.** Fix $0<d<D(1/r)$, and set $\lambda=1/r$.
For every pair of mixtures some action, event and sign $\sigma$
give positive payoff
$$
     \sigma(P_a(E)-Q_a(E))-d(P_a(E)+Q_a(E)+\lambda).
$$
Finite minimax gives one lottery over these triples with positive
expected payoff for every pair of pure items. Let $p(x)$ be the
chance of an event hit and $v(x)=\mathbb E[\sigma\mathbf1_E\mid x]$.
There is a constant $c\in[-1,1]$ between
$\max_{X_-}(v+dp)+d\lambda/2$ and
$\min_{X_+}(v-dp)-d\lambda/2$. Thus
$$
                   b(v(x)-c)\ge d(p(x)+\lambda/2).             \tag{3}
$$

Start with a fair sign. With probability half run the lottery and
overwrite the stored sign by $\sigma$ on a hit. In the other half
overwrite by $-\operatorname{sign}(c)$ with probability $|c|$.
Otherwise retain the old sign. This uses one bit and the same
rule each time, chosen for the horizon.

The replacement probability is $a=(p+|c|)/2$. The signed mean
contributed by replacements, including their probability, is
$u=b(v-c)/2$. By (3), $u\ge dp/2+d\lambda/4$. Also
$|c|\le p+2u$, so $a\le p+u$ and $da\le3u$. Therefore
$u\ge da/6+d\lambda/8$. If the signed mean before round $i$
is at least $(i-1)d/(8r)$, the new mean is at least
$$
              (1-a)(i-1)d/(8r)+da/6+d/(8r)\ge id/(8r).
$$
This proves (2) by taking the limit. If the separation is zero
a fair guess suffices.

### A distinction already missed by one observation

Take just one action and one item per label. A sign with mean
$b\epsilon$ and an experiment revealing $b$ with probability
$\epsilon$ and a blank otherwise have the same $\Delta=\epsilon$
and the same one-round optimal bias. Their separations are
$\epsilon/(1+\lambda)$ and $\epsilon/(\epsilon+\lambda)$,
respectively. With one bit and arbitrarily many rounds, the first
only gives order $\epsilon$ bias. The second achieves bias
$1-(1-\epsilon)^r$ by remembering a reveal, exactly optimal
since on all blanks nothing distinguishes the labels.

## TM40 · Ordered decisions preserve arbitrary width schedules

For a sign coin of mean $b\theta$, let $C_W(\theta)$ be the best
**equal-prior** bias over a width schedule $W$ on independent tosses.
There is an optimal deterministic program whose output is monotone
in every toss. It uses the very same widths.

First fix coins by averaging. For $0<\theta<1$ start with any
optimal program and proceed left to right. Order reachable incoming
states by their likelihood ratio under the two labels. After the
next toss the pair (state, toss) has likelihood ratio equal to the
product of the two ratios, increasing in both arguments. With the
suffix fixed, the expected probability of correct classification
upon routing the pair to state $j$ is an affine function of the
posterior probability of label plus. Choose a maximizing line,
breaking ties by increasing slope and then by a fixed index. Its
slope is nondecreasing in the posterior. Each used state therefore
receives a consecutive interval of posterior values with ties kept
together. The posterior at that state is the average of the routed
posteriors, so the new order also agrees with its likelihood ratio.
No step reduces average success or introduces a state. Finish with
the posterior threshold decision. The composition is monotone.
The endpoints follow by taking limits among finitely many programs.

Two consequences will be useful.

1. If independent input signs have means at least $\theta$ for
   plus and at most $-\theta$ for minus, coordinatewise coupling
   only improves the corresponding successes of this program.
   For a worst-case guarantee let its original output means be
   $a_+,a_-$. Subtract their midpoint and divide by
   $1+|(a_++a_-)/2|$ in the final randomized readout. This
   gives signed means at least $C_W(\theta)/2$ for both labels.
2. For $0<\theta\le\theta'\le1$,
   $C_W(\theta')\le\lceil 2\theta'/\theta\rceil C_W(\theta)$.
   For $\theta'>1/2$ use $C_W(\theta)\ge\theta$ from the last
   toss alone. Otherwise divide the interval of means
   $[-\theta',\theta']$ into $k=\lceil2\theta'/\theta\rceil$
   equal subintervals. For each adjacent pair with midpoint $m$
   and half-length $a$, map a toss $Z$ to a random sign of
   conditional mean $m+(a/\theta)Z$. This is legal since
   $|m|+a/\theta\le1$. Each pair of product laws thus comes
   from coins of means $\pm\theta$ by independent postprocessing
   without extra states. Telescope the differences in acceptance
   probability of an optimal program for $\theta'$.

## TM41 · A comparison valid at all widths

For all schedules $W$ and all horizons,
$$
     \tfrac12 C_W(\Delta/2)\le V_W
              \le \min\{C_W(D(0)),\,1-(1-\Delta)^r\}.          \tag{4}
$$
In particular if $D(0)\le K\Delta$ with $K$ fixed, then
$V_W=\Theta_K(C_W(\Delta))$ **uniformly in the memory and time
budgets**. This includes every family with a uniform positive
lower bound $\eta$ on every reply probability across items,
since then $D(0)\le\Delta/(2\eta)$ by considering nonempty events
at the minimizing mixtures for $\Delta$. Common impossible
outcomes may be deleted.

**Lower bound.** The finite game for $\Delta$ allows an action
and event to earn $P_a(E)-Q_a(E)$, using complements for either
orientation. A lottery guarantees a difference of at least
$\Delta$ for every pair of items. Its hit probability minus the
midpoint of the smallest plus and largest minus probabilities
lies in $[-1,1]$. Turn this into a random sign of that mean.
Fresh repetitions on a fixed legal stream give independent signs
on the correct sides of $\pm\Delta/2$. Apply TM40.

**Upper bound.** Use independent items drawn from the mixtures
minimizing $D(0)$, conditional on the label. If $\theta=D(0)>0$,
for every action the two conditional laws can be generated by
taking one coin of mean $b\theta$ and on sign $z$ sampling from
$$
                 (P_a+Q_a)/2+z(P_a-Q_a)/(2\theta).
$$
These are probability distributions by the singleton inequalities
in (1). If $\theta=0$ the laws agree. This simulation works after
every history and preserves the state spaces. For the other bound
take mixtures minimizing $\Delta$. For each action the two laws
share mass at least $1-\Delta$. Generate this common part on a
blank, and sample the respective remainder on a reveal. This
simulates every strategy with one reveal experiment per round.
Together with TM40 these comparisons prove (4).

The upper simulations also work for any consumer of the replies
under the respective hard product law. The lower comparison uses
a binary terminal decision. In particular (4) does not identify
experiments for all possible downstream tasks.

### Which assumption carries the theorem?

Independent variation of the items is essential. Consider two
hidden signs $u,v$ with label $uv$, and actions reading either
sign, even with independent flip probability $1/4$. Mixing uniformly
within each label gives identical one-action laws, so $\Delta=0$.
If the same item must recur, two reads predict the product with
bias $1/4$. This is why the theorem specifies all legal sequences.

The fixed action menu also matters. One may apply (4) to a fixed
subset. When a random restriction is shared across the whole run,
the hardest item mixtures for each subset can disagree. Averaging
such upper bounds need not work. See the [cosine
problem](menu-entropy.md) for a model that must handle this issue.

### From a scalar to a family of resource bounds

For $\Delta\to0$ and $D(0)=O(\Delta)$, put $q=1/\Delta$.
The memory costs in [TM38](counter-deadline.md) for attaining
a fixed positive order of bias now hold across this whole family.
For example, at $r=\lfloor q^\alpha\rfloor$, $2\le\alpha<3$,
the cost is $(3-\alpha)\log_2 q+O_\alpha(1)$ bits with constants
also depending on the comparison bound and the attained bias.
Here the claim is existence of a constant positive bias and
necessity for any such bias. To see the coin upper construction,
use the counters of TM36–38 with identical means $\pm 1/q$,
diluted by a small constant times $\min(1,q/G)$ for total gain
$G$. The same absolute coefficient bound controls the error.
For necessity the [TM33 coin lower bound](menu-entropy.md#tm33--memory-at-the-turning-point)
gives $rw=\Omega(q^3)$ when all layers have width at most $w$.
Above cubic time the leading bit cost is $\log_2\log_2 q$ by the
same construction and the [TM35 fixed-width argument](menu-memory.md#tm35--fixed-memory-at-every-horizon).
At cubic time the gap remains.

[TM42–43](measurement-kernels.md) compare all possible next-state
laws and show that even the entire curve $D(\lambda)$ can miss
an unbounded performance ratio for wider machines.

[Checks](check_observation_value.py) · [Literature](../../LITERATURE.md#streams-and-promises)
