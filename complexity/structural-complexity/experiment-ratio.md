# Which experiment sets the price of a noisy sign?

**DT32.** The [eight-sign reversal](noisy-address.md) has an exact
generalization. In a class of binary devices, a **single-copy**
optimization gives the sharp relative cost over **every number of
copies and every total search task on their answers**.

Let A be a finite device with binary answer, unit probes, finite
replies and exact recovery by reading all probes. Assume that for
each answer the hidden rows form one orbit under symmetries of
the device preserving the answer. A symmetry can permute rows,
rename probes and bijectively rename their replies. The group
must act on the whole table. A uniform random symmetry then
makes the row uniform within its answer on **every fixed input**.
No symmetry exchanging the two answers is required.

Let B be the [erasure device](erasures.md) with $h$ unknown blanks
among $N$ slots and all other positions containing the answer.
Write $\mu=(N+1)/(N-h+1)$ for its expected exact read cost.
Use private coins, zero error, independent devices and no external
inputs. For a deterministic experiment $t$ on one A, start with a
probe, ask any further distinct probes adaptively, and stop at will.
Let $P_i^t$ denote its transcript law and $c_i^t$ its expected probe
count on a uniform row of answer $i$. Define

$$
 \alpha=\max_t \frac{\operatorname{TV}(P_0^t,P_1^t)}
                        {\min(c_0^t,c_1^t)},\qquad
 \operatorname{TV}(P,Q)=1-\sum_z\min(P(z),Q(z)).
$$

Then, omitting zero-cost tasks,

$$
 \boxed{\displaystyle
 \sup_{k,C}\frac{R_{B^k}(C)}{R_{A^k}(C)}=\mu\alpha .}
$$

All quantities on the right are computable by finite enumeration.
The denominator takes the **cheaper** of the two conditional
costs. The task on the left charges the worst expected cost
over all fixed inputs. Reconciling these two facts is the main
point of the lower bound.

## Upper bound · pay only when the two laws separate

In a virtual simulation of A, maintain for every local history $z$
a branch of probability $\min(P_0(z),P_1(z))$ on which the sign has
not been purchased. Here the probabilities are for the questions
actually prescribed along the path, computed by counting compatible
rows of each answer. The total mass of the history for sign $i$
must be $P_i(z)$.

When a new question arrives, reserve common mass
$\min(P_0(zr),P_1(zr))$ for each child reply $r$. These masses
sum to at most the old common mass. In the unpaid branch allocate
them proportionally to the old unpaid mass and purchase the sign
on the remaining part. Pool every paid path reaching this node
and distribute it over the children in proportion to their residual
masses for the known sign. Ignore zero-probability branches.
The invariants hold for every next question, without knowing
the rest of the experiment.

At the leaves of any stopping tree the probability of purchase is
exactly its transcript total variation. Buying on B in random order
costs $\mu$ in expectation on either sign and every placement.
Thus the expected charge for a fixed experiment is at most
$\mu\alpha$ times its expected virtual probe count for either sign.
An empty experiment costs zero. For an interleaved client condition
on the caller's tree and every other simulator's tapes to get such
an experiment for each coordinate. The virtual law equals that of
independent uniform compatible rows by multiplication along paths.
Sum the bounds and average over the client coins.

**Corollary.** Allowing arbitrary independent external probes
in addition to any number of copies gives supremum
$\max(1,\mu\alpha)$. The simulation leaves external reads unchanged.
A task only on external data gives one, and the constructions below
use no external input at all. Thus whenever a relative reversal is
possible, allowing an external input buys no further factor.

## Lower bound · turn an experiment into a task

Fix an experiment of positive total variation. Mark a transcript
by $r=1$ if its probability is larger under answer one, and by
$r=0$ otherwise. Let $u_i=\Pr(r=1\mid i)$, so $g=u_1-u_0$ is
the total variation. Use a uniform random symmetry before running
the experiment. These probabilities and expected costs $c_i$
now hold on each fixed row of answer $i$.

Choose a fixed rational $0<\pi<1$ and put

$$
 a=\frac{g}{(1-\pi)c_0+\pi c_1},\qquad
 t_*=u_0+(1-\pi)a c_0=u_1-\pi a c_1 .
$$

Use the following additive score for a proposed address, allowing
an inactive symbol $*$ with score zero.

$$
 f(1,r)=(r-t_*)/\pi,\qquad
 f(0,r)=(t_*-r)/(1-\pi)\qquad(r=0,1).
$$

Three identities explain the choice.

1. On every fixed guide bit $i$, the experiment earns mean score
   $a c_i$. Thus the expected score per unit of expected work is
   the same on both answers.
2. Under a Bernoulli $\pi$ guide bit, every uninformed symbol has
   mean score zero.
3. Knowing the bit gives maximum score $v(i)=f(i,i)$, with
   $\mathbb E_\pi v=1$. Also $v(i)\ge a c_i\ge a$.

### Making score a zero-error obligation

Use $n$ guide bits for powers of two $n$ tending to infinity.
As in [DT31](noisy-address.md), give each ternary address a flag
and a tree. Use $W=\lceil n^{1/3}\rceil$ fresh answer bits per
logical bit by XOR. Require either an accepting flag or a path
refuting a rejection. A rejection claims total score at most
$K=a n-2n^{2/3}$, rounding $K$ down to an integer. Only large
$n$ with $K>0$ matter.

Here are the precise changes to the tree. Take a fixed integer
$M>\max f$ and a fixed common denominator $L$ for the scores.
Leaf $j$ has capacity $L(M-f(y_j,r_j))$. Start with positive
integer demand $L(nM-K)$. Split as in DT31 with fields large
enough to store any demand up to the root demand. An invalid
split or a leaf demand exceeding its capacity refutes the claim.
A truthful tree exists whenever total capacity meets the demand,
by distributing units among leaves up to capacity. And the
address equal to the full guide always scores at least $an$,
so the relation is total even on arbitrary malformed records.

A random descent proportional to demands reaches a sound leaf
with probability at most total capacity divided by root demand.
Consequently a score of at least $K+n^{2/3}$ gives success
probability $\Omega(n^{-1/3})$ per walk on any rejecting record.

### What A does

Run fresh symmetrized experiments on consecutive guide devices
until the probe count first reaches or exceeds $n$. This takes
at most $n$ experiments with bounded overshoot. Use their marks
and put $*$ in the remaining positions. The score minus $a$
times the actual work is a sum of bounded conditionally centered
increments, padding stopped trials with zeros. Its second moment
is $O(n)$ because distinct increments have zero cross moment.
On every input the probability of score below $K+n^{2/3}$
is $O(n^{-1/3})$ by the second moment bound.

Read the flag, then on rejection try up to
$\lceil n^{1/3}\log^2 n\rceil$ walks. Each costs
$O(W\log^2 n)$ probes since a device answer costs a bounded
number of probes. The total is $o(n)$ even at the cap. Exhaustion
has probability $o(1)$ by the previous two estimates. Then learn
the whole guide and use its address. On rejection a deterministic
descent works: at a node whose demand exceeds the total capacity
of its subtree, at least one child has the same property or the
split is invalid. All capacities for that address can be computed
from the known guide. Thus the fallback costs $O(n)$ and
$R_{A^k}\le n+o(n)$.

### What B must spend

Choose independent Bernoulli $\pi$ guide bits. Accept precisely
the addresses scoring above $K$, and supply truthful rejecting
trees elsewhere. Fix a deterministic convention for every field.
Use independent uniform parity sharings and uniform independent
blank placements. A correct output always scores above $K$.

As in DT31 reduce to direct guide queries and completed logical
bits, fixing all noise tapes. Write $q$ for the number of guide
queries and $h'$ for the number of completed logical bits, costing
at least $q+Wh'$ direct answer reads. Compare the true experiment
with a reference execution that supplies independent fair coins
in place of the logical bits. Extend the algorithm arbitrarily
to unrealizable histories with a finite horizon and some address.
Cache repeats. Given the guide, each true path has reference
probability $2^{-h'}$. This remains so under adaptive queries.

In the reference execution let $S$ be the score of the final
address. Each queried guide bit contributes at most $v(y_j)$.
At the moment it is read, $v(y_j)-1$ has conditional mean zero.
After the address is fixed, unqueried bits still have their
independent prior law. Reveal them last and count their actual
scores, each conditionally centered. Thus $S-q$ is bounded above
by a sum of $n$ bounded, conditionally centered increments.
For $0<\theta\le1$, their conditional exponential moments are
at most $\exp(C\theta^2)$ by Taylor expansion with bounded remainder.
Here $C$ depends only on the fixed experiment and $\pi$.
Iterating gives

$$
 \mathbb E_{\rm true} \exp(\theta(K-q)-h'\log 2)
 \le \mathbb E_{\rm ref} \exp(\theta(S-q))
 \le \exp(Cn\theta^2).
$$

Take $\theta=1/W$ and use convexity. This forces
$\mathbb E[q+Wh']\ge K-Cn/W$. The stopping bound for independent
blank placements now gives $R_{B^k}\ge\mu(an-o(n))$.

First let $n$ tend to infinity at fixed $\pi$. Then take rational
$\pi$ approaching the endpoint favoring the cheaper sign. The
resulting lower bound is $\mu g/\min(c_0,c_1)$. Maximizing over
experiments finishes the proof. $\square$

## DT33 · A threshold and a genuinely adaptive optimum

For a word of length $m\ge3$ containing **one minority sign**,
the coefficient is

$$
 \alpha_3=2/5,\qquad \alpha_m=1-2/m\quad(m\ge4).
$$

For $m\ge4$ a single sign gives the lower bound. To bound the
variation of any experiment, buy the sign on the first request
with probability $1-2/m$ and report it twice. In the other branch
report a fair sign and then its opposite, buying only upon a third
request. In the paid branch choose the minority uniformly among
the last $m-2$ positions in query order. This simulates a uniform
row. The probability of purchase bounds transcript variation
because the unpaid paths are common to both signs. In addition
to the first purchase probability, any later purchase requires
two further requests. Thus each unit of expected cost beyond
the first adds at most $1/2\le1-2/m$ to variation.

At three, stop on a first zero and otherwise read until the sign
is known. Mark one exactly when one has been certified. The
variation is $2/3$, and at true zero the expected cost is $5/3$.
The [finite checker](check_experiment_ratio.py) exhausts every
stopping policy for the upper bound. It computes the maximum of
$\operatorname{TV}-\lambda c_i$ separately for each sign.
At each node stopping contributes the positive part of the
difference of its two unconditional masses. Continuing sums
child values and subtracts $\lambda$ times the mass under $i$.
The root may stop for value zero, so an optimum of zero certifies
the proposed bound. Starting at zero, each positive optimum
raises $\lambda$ to that tree's ratio. There are finitely many
policies. For the two-position B,
the sharp ratio is $3/5$. Buying the exact sign on A would give
only $(3/2)/(8/3)=9/16$, and one noisy probe gives only $1/2$.
The best experiment sometimes stops without learning the answer.

For this B the reversal begins at **seven** positions. At six
the ratio supremum is exactly one, and at eight it is $9/8$.
The calculation concerns search relations with unrestricted
numbers of copies. The synthesis can use exponentially many
devices and does not bound the smallest witnessing task.

## Where symmetry enters

The upper bound works with **any** pair of laws on compatible
rows, if their transcript laws and costs are used consistently.
The lower bound uses symmetry to realize the same test performance
on each fixed row. Without it we can isolate a specific minimax question.

**DT34.** Let $\lambda=(\lambda_0,\lambda_1)$ be two laws supported
on the respective answer classes. Compute transcript laws and
costs under these laws and put

$$
 H(\pi,\lambda)=\max_t
 \frac{\operatorname{TV}(P_0^t,P_1^t)}
 {(1-\pi)c_0^t+\pi c_1^t}.
$$

Write $\rho$ for the intrinsic ratio supremum divided by $\mu$.
Then

$$
 \max_\pi\min_\lambda H(\pi,\lambda)
 \ \le\ \rho\ \le\
 \min_\lambda\max_\pi H(\pi,\lambda).
$$

The right side follows from the simulation. To prove the left
side fix a rational interior $\pi$ and a rational $a>0$ strictly
below $\min_\lambda H(\pi,\lambda)$. In a finite game let one
player choose an experiment with binary marking of its leaves
and the other a pair of rows $x_0,x_1$ of opposite answers.
Pay the first player

$$
 r(x_1)-r(x_0)-a((1-\pi)c(x_0)+\pi c(x_1)).
$$

Only the opponent's two marginals matter. Against every mixture
the best payoff is positive by choosing the maximizing experiment
and marking its positive probability differences. Finite minimax
therefore supplies a randomized marked experiment with positive
mean payoff on **every pair**. With $u(x)$ its probability of
mark one and $c(x)$ its mean cost, we have

$$
 \max_{x_0}(u(x_0)+(1-\pi)a c(x_0))
 <\ \min_{x_1}(u(x_1)-\pi a c(x_1)).
$$

Choose a rational $t_*$ between them. The score now has mean
**at least** $a c(x)$ on every row. The budget argument still
works by subtracting each trial's actual conditional mean before
taking second moments. The hard-input lower bound is unchanged.
Continuity on the compact domains (all costs are at least one)
includes the endpoint priors by a limit.

Does the left or right expression always give equality?
[A six-row table](prior-gap.md) separates them. The smaller
expression already bounds all tasks admitting a hard distribution
with independent answer signs. The correlated case remains open.
