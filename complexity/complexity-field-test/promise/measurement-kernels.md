# What can cross a boundary of a given width?

[General results](../../GENERAL.md) · [Measurement model](observation-value.md) · [Checks](check_observation_value.py)

Suppose a measurement has a thousand possible replies but only one
bit can pass to the next step. Which changes to the measurement are
invisible to every such machine?

## TM42 · The set of possible next-state laws

For a finite menu $A$ of stochastic measurements on a finite hidden
domain $X$, define
$$
 \mathcal K_k(A)=\operatorname{conv}\{K_a D:
       a\in A,\ D\text{ a deterministic map of replies to }[k]\}.
$$
Rows correspond to inputs, columns to next states. This is exactly
the set of conditional laws of a $k$-valued message after one
action. Sample a deterministic plan using private coins before
the action. Any randomized postprocessing can be sampled this way.

Define the directed deficiency at width $k$ by
$$
 e_k(A,B)=\max_{P\in\mathcal K_k(A)}\min_{Q\in\mathcal K_k(B)}
                 \max_x\operatorname{TV}(P_x,Q_x).
$$
It is computable by linear programs on the generators, since
distance to a convex set is convex. It is nondecreasing in $k$
by padding and merging columns. It obeys the directed triangle
inequality by composing approximations. At $k$ at least the
largest reply alphabet of $A$ it stabilizes. Approximate each
original reply law, then apply the same postprocessing.

**Operational meaning.** This number is the largest drop in
optimal expected payoff on replacing $A$ by $B$, over all priors
and all reward tables $g(x,j)\in[0,1]$ with $k$ choices. It is
also the worst loss over finite computations with one such slot,
provided the reply can affect the future only through a message
of size $k$ and payoffs are in $[0,1]$. The incoming state, past
observations and later computation may be arbitrary. All actions
are fresh conditional on the item and choice. Local work is free.

For the lower bound take a maximizing $P$. Write the row distance
as the maximum of $\langle P-Q,U\rangle$ over nonnegative matrices
with $\sum_x\max_j U(x,j)\le1$. One can concentrate the whole
budget on an event in one row. Such matrices are precisely
$\pi(x)g(x,j)$ for priors $\pi$ and bounded rewards, padding unused
mass as needed. Finite convex minimax interchanges the minimum over
$Q$ and the maximum over $U$. The resulting game witnesses at least
the stated drop, since $A$ can use $P$.

Conversely for each incoming state approximate its kernel separately.
Conditional on the same past and item, couple the message to agree
except with probability at most $e_k$. On agreement share the
remaining random choices. This proves the upper bound for any
single use, including when unchanged data accompany the message.

**Composition.** For slots $i$ with bounds $k_i$ and deficiencies
$e_i$, the total loss is at most
$$
                          1-\prod_i(1-e_i).
$$
Induct on agreement so far. Inputs can be correlated, reused or
supplied by an environment responding to the public history,
provided the same history gives the same environment law and the
private actions and unused replies are not externally visible.
The coupling is pointwise in the original input, so it also
transfers worst-case success. For equal kernel sets this gives
exact equivalence for every horizon and every such continuation.
A hidden device that evolves in response to the chosen action
needs that evolution included in the comparison.

This is the finite [Le Cam randomization principle and restricted
decision order](https://www.mdpi.com/1099-4300/27/1/29) applied to
controlled experiments. The converse uses arbitrary rewards.
No necessity is claimed for a single prediction task.

## TM43 · All small consumers can agree while larger ones separate

For every fixed $k\ge2$ there are two menus with equal
$\mathcal K_k$, equal [separation curves](observation-value.md)
at every scale, and equal performance for all width-$k$
computations at every horizon. Yet on the same binary prediction
task at a suitable horizon, one menu has constant bias and the
other has vanishing bias even with unlimited memory.

Use one measurement $A$ and let $B$ offer every partition of its
replies into at most $k$ names. The kernel sets agree by TM42.
Every reply event can be selected as a binary partition, and every
event after a partition is an original event. This holds for each
pair of mixtures before taking the minimum in the definition of
the curve. The difference is that $B$ must choose the partition
**before** reading the reply.

### A separation over many frequencies

The statistical loss from quantizing samples is established in
[Pensia, Jog and Loh](https://arxiv.org/abs/2206.02765).
Here is a direct version to make the width comparison explicit.
Use one item per label $b=\pm1$. For $i=1,\ldots,L$ set
$p_i=4^{-i}$ and $\theta_i=2^{i-L-1}$. Measurement $A$ draws
index $i$ with probability $p_i$, or returns a blank with the
remaining probability. At index $i$ return $(i,Z)$ where the
sign $Z$ has mean $b\theta_i$. Put $\rho=4^{-L-1}$.
Each index contributes $p_i\theta_i^2=\rho$.

Over $r=\lceil4/(L\rho)\rceil$ rounds the sum of
$\theta_i Z$ (zero on a blank) has signed mean $rL\rho$
and variance at most $rL\rho$. Its sign has error at most
$1/4$ under either label by Chebyshev. All arithmetic can
use finite integers after rescaling.

Consider one cell of any partition. Let $m$ be its midpoint
mass under the two labels and $v$ its half-difference. If
it contains an indexed reply let $j$ be the smallest represented
index. Then
$$
 m\ge p_j/2,\qquad
 |v|\le\sum_{i\ge j}p_i\theta_i\le2p_j\theta_j,\qquad
 v^2/m\le8\rho .
$$
A blank alone contributes zero. The loss of affinity of one
partition is at most $8k\rho$, since
$m-\sqrt{m^2-v^2}\le v^2/m$. Here affinity is the sum of square
roots of matching probabilities. Conditional on every common
history the same estimate holds even for adaptive actions.
Expanding the sum over transcript prefixes gives affinity at
least $(1-8k\rho)^r$ for large $L$ (fix private coins first).
Total variation is at most the square root of twice the loss
of affinity by Cauchy–Schwarz. Thus even the best worst-case
bias on $B$ is $O(\sqrt{k/L})$.

This works for growing $k=o(L)$ too. All the bounded-width
tests together forget whether several informative events can be
observed together. In particular the scalar curve in TM39 cannot
characterize arbitrary memory schedules.

[Finite checks](check_observation_value.py) · [Resource comparison](../../RESOURCES.md)
