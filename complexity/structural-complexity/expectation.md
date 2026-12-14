# What kind of quantifier is expectation?

[General guide](../GENERAL.md) · [Replay](../erasure/reuse.md) · [Context](../LITERATURE.md#expectation-and-information) · [Checks](check_expectation.py)

Suppose nature flips a fair bit and we have to name it. The best
constant guess succeeds half the time. If we choose the guess
*after* seeing the bit we always win. The coin law is identical.

For a finite game with score $u(a,r)\in[0,1]$, universal and
existential choice take the minimum and maximum. Chance takes
the weighted mean. On Boolean scores this returns the probability
of truth. A threshold such as $2/3$ is another operation. It loses
information needed for the next step of a game.

**Why that mean?** Require a rule $T$ evaluating scores over worlds
to preserve constants and commute with an independent lottery between
two scoring rules. Then
$$
 T(\lambda f+(1-\lambda)g)=\lambda T(f)+(1-\lambda)T(g).
$$
On a finite cube this forces $T(f)=\sum_r p_r f(r)$ with
$p_r=T(1_{\{r\}})$. Indeed $T(0)=0$ gives scaling, and evaluating
$(f+g)/2$ two ways gives additivity whenever $f+g\le1$.
The weights are nonnegative and sum to one. Every expectation
satisfies the rule. In particular $T(1-f)=1-T(f)$, so negation
leaves this modality self-dual. Negation interchanges min and max.

One can regroup draws by conditioning and averaging again. In
contrast, knowing the probability of each of two tests does not
tell us the probability of their conjunction on the same draw.
Two fair guesses can be identical, independent or complementary.
This is one reason to keep track of whether two continuations use
the same random choices.

**What does quantifier order buy?** For any fixed law,
$$
 \max_a \mathbb E_R u(a,R) \le \mathbb E_R\max_a u(a,R).
$$
Equality requires and suffices that a single action maximize the score
in every positive-mass world. Subtract the two scores for an optimal
fixed action and average the nonnegative regrets. An intermediate
signal $S$ gives $\mathbb E_S\max_a \mathbb E[u(a,R)\mid S]$.
The inner maximizer is free to use only what the signal reveals.
With unlimited dependence on $R$, choosing a different algorithm
in each world can hide the entire cost of finding one.

For randomized computation the coins usually belong to the
**algorithm**. So turn the game around and ask how much the input
chooser learns about those coins. This gives a quantitative way
to move the choice of input through the expectation.

## DT151 · The information needed to change the error

Fix any finite collection of deterministic programs $a$ at a resource
bound and a finite set of inputs $x$. Write $L(a,x)\in\{0,1\}$ for
failure. A randomized program is any mixture $p$. Its optimal error is
$$
 v=\min_p\max_x\mathbb E_{A\sim p}L(A,x)
  =\max_\mu\min_a\mathbb E_{X\sim\mu}L(a,X).
$$
This is finite minimax. The input may depend on the announced law
$p$, but ordinarily it cannot depend on the draw $A$.

Now allow nature to choose a channel $W(x\mid a)$ with
$I_p(A;X)\le b$ bits. An intermediate observation with this budget
is equivalent, by data processing in one direction and sending $X$
itself in the other. This allows a randomized channel with a large
alphabet. We charge information alone, with no restriction on the
work needed to implement it.

**Theorem.** For $0<v<1$ and $v\le q\le1$, the least budget letting
nature force error at least $q$ against every mixture is exactly
$$
 d(q\Vert v)=q\log_2(q/v)+(1-q)\log_2((1-q)/(1-v)).
$$
One channel suffices for every mixture, even if the budget bounds
its capacity $\sup_p I_p(A;X)$. An original minimizing mixture
stays optimal at every budget. For $v=0$ a perfect row is available.
For $v=1$ failure is already certain in the worst case.

**Converse.** Use a minimizing mixture. Under the product of the
actual marginals the error $t$ is at most $v$. If the joint law
has error $s\ge q$, grouping its relative entropy against that product
by the failure bit gives
$$
 I_p(A;X)\ge d(s\Vert t)\ge d(q\Vert v).
$$

**Attainment.** Fix a maximizing input law $\mu$. For every program
$a$ its failure set $F_a$ has mass $t_a=\mu(F_a)\ge v$. Keep $\mu$
if $t_a\ge q$. Otherwise draw from $\mu$ conditioned on $F_a$
with probability $q$ and from its complement with probability $1-q$.
This row $W_a$ has divergence $d(q\Vert t_a)\le d(q\Vert v)$
from $\mu$. For **any** mixture,
$$
 \sum_a p_a D(W_a\Vert\mu)=I_p(A;X)+D(P_X\Vert\mu).
$$
Thus the channel fits the budget and makes even the conditional
error on every row at least $q$. The equations follow by grouping
the log ratios or inserting $P_X$ into them.

In particular $\log_2(1/v)$ bits force certain failure. Reading
the whole seed can cost much more. With $v=1/2$, raising the error
to $3/4$ costs about $0.189$ bits. If $L$ can take intermediate
values the same converse follows by sampling a bit of mean $L$.
Equality can fail even for a constant score of $1/2$.

## DT152 · A bit of information and a binary message

Give nature a deterministic message of $b$ bits about the program
before it chooses the input. The message function may depend on
the announced mixture. This is the strong model of
[Alon, Emek, Feldman and Tennenholtz](https://doi.org/10.1137/110858021).
The worst error for a given mixture is
$$
 \max_{|S|\le 2^b}\Pr_A[\exists x\in S\colon L(A,x)=1].
$$
The decoder has a list of possible inputs. The encoder can name
a failing one whenever available. Randomizing the pair cannot help,
since one can fix its coins. This is exactly failure on a list
in [ER135](../erasure/reuse.md), although only one input is run.
The smallest list forcing certainty against an optimal defender
hits the failure set of **every** program. For necessity take a
full-support mixture.

**Total parity.** Compute parity of $n\ge1$ bits with at most
$n-1$ adaptive bit queries. Put $N=2^n$. Every deterministic
tree fails on exactly half the cube, since each leaf leaves a
bit free. A fair constant guess gives $v=1/2$. The following
values allow the algorithm to optimize its mixture separately.

| Nature's observation | Forced error |
|---|---:|
| Independent of the sampled tree | $1/2$ |
| One binary message | $(3N-2)/(4(N-1))$ |
| One bit of mutual information | $1$ |

For the middle row, sample two distinct inputs uniformly. The chance
both are correct for any tree is $\binom{N/2}{2}/\binom N2$, giving
the lower bound by averaging. To attain it, pick a uniform nonempty
set $S$ of coordinates and an independent fair bit $c$. Return
the parity outside $S$ XOR $c$. Both answers on distinct $x,y$ are
correct iff $S$ has equal parity on them and $c$ matches it. Of
the $N-1$ nonempty masks, $N/2-1$ have equal parity, giving the
same probability. For the last row just sample uniformly from
the wrong half for each tree. Its divergence from
the uniform reference is one bit for every tree. This uses the
channel budget from DT151, even though $X$ itself has $n$ bits.

Certain failure requires **exactly** $\lceil\log_2(n+1)\rceil$
message bits. The origin and its $n$ neighbors suffice because
some neighbor follows the origin's path. Conversely any $k\le n$
distinct inputs can be solved together. Split on a nonconstant
coordinate and recurse on the two smaller lists, using depth at
most $k-1$. A full-support mixture therefore defeats every smaller
list with positive probability.

## DT153 · When many messages can share a budget

Use $m$ copies of the game. The defender may draw **any correlated
tuple** of programs. Each program handles only its own input.
An encoder sees the tuple and sends one of $M$ messages selecting
an input tuple. Let $B$ be any increasing event in the $m$ failure
bits and let $t$ be its probability on independent Bernoulli($v$)
bits. The optimal forced probability is between
$$
                 1-(1-t)^M \quad\text{and}\quad \min(1,Mt).
$$
For the upper bound draw independent minimizing programs. For
each fixed input tuple the failure bits are independent with
probabilities at most $v$. Take a union bound over the list.
For the lower bound draw $M$ independent input tuples from
$\mu^{\otimes m}$ using the hard law in DT151. For every fixed
program tuple, each list entry meets $B$ with probability at least
$t$ by coordinatewise domination. Average over the defender to
fix the list. With $M=1$ this proves the exact value $t$.

For at least $qm$ failures, $0<v<q<1$, the binomial tail has
$$
       -\log_2 t=m\,d(q\Vert v)+\tfrac12\log_2 m+O_{v,q}(1).
$$
Stirling gives the first mass at $\lceil qm\rceil$ and successive
ratios are bounded away from one. Thus to force this event with
any fixed probability strictly between zero and one, the minimum
number of message bits equals the right side up to $O(1)$.
At $q=1$ the tail is $v^m$ and the logarithmic correction disappears.

Even if one fixed list has to work on **every** program tuple,
$M>(m\ln|\mathcal A|+1)/t$ suffices by a union bound over the
tuples of programs from $\mathcal A$. The exponential rate stays
the same. So the mutual-information price in DT151 emerges from
ordinary messages with a shared budget, with a finite-size penalty.
This proof concerns tuples. A single computation redistributing
queries among instances is outside the theorem.

## DT154 · The cost of computing the message

The encoder in DT153 knows the programs. Suppose instead it can
only probe them on inputs of its choice, seeing one final answer
at a time. It still sends a message to a decoder who sees none
of the probes. We charge both the message length and the encoder's
number of probes. Allow arbitrary interleaving and adaptivity.

Return to parity, $n-1$ queries per deterministic tree. Each tree
is wrong on exactly half the cube. Two independent uniform probes
already find a wrong answer with probability $3/4$. If the encoder
can return the input freely, the mean cost until a failure is two.

**Theorem.** Fix $n$ and $1/2<q\le1$. For $m$ separate trees,
suppose the message has at most $m\,d(q\Vert1/2)+o(m)$ bits and
the decoder's input tuple causes at least $qm-o(m)$ failures **in
expectation**. There is a product distribution of trees under which
this requires at least
$$
                 \left(\frac{n+1}{4}-o(1)\right)m
$$
expected probes. Here the success hypothesis need only hold under
that distribution. Shared randomness independent of the trees is
free. By DT153 the rate is achievable with full access, taking a
list of size $\lceil m/t\rceil$ with chance of missing the target
at most $e^{-m}$. Reading every truth table gives an upper bound of
$2^n$ probes per tree.

**The hard distribution.** Independently for each tree choose a
uniform hidden coordinate $J$ and pair the inputs along it. Mark
one endpoint of each pair wrong by an independent fair coin.
This is a legal tree. Read every other coordinate and use a lookup
table for the answer, which agrees on the two endpoints since
parity flips. Probing an answer reveals the failure bit.

The proof uses two facts. At the optimal message rate, the transcript
must behave nearly as if the decoder's inputs had been designated
in advance and their failure probabilities raised to $q$. But in
a real run the first probe of a new pair is always fair. Reconciling
these statements forces the encoder to find many hidden directions.

### A change of law

Write $P$ for the joint law of the trees, independent coins $C$
of both parties and message $Z$. Given $C,Z$, let $x_i$ be the
input selected for tree $i$. Define $Q$ to have the same marginal
on $C,Z$ but draw fresh trees from the product law, biasing the
coin of the pair containing $x_i$ so that $x_i$ is wrong with
probability $q$. The hidden coordinates remain uniform. Let $S$
be the number of selected failures. For $q<1$ the divergence in bits is
$$
 D(P\Vert Q)=I_P(\text{trees};Z\mid C)
 - m\,d(q\Vert1/2) - (\mathbb E_P S-qm)\log_2(q/(1-q))=o(m).
$$
This follows by taking the log likelihood against the untilted
product law first. Indeed the density of $Q$ relative to independent
trees and $(C,Z)$ is $(2q)^S(2(1-q))^{m-S}$. The information is bounded by the message length
and divergence is nonnegative. For $q=1$ use any fixed tilt
$1/2<u<1$ in place of $q$ in $Q$. The same identity gives
$D(P\Vert Q)/m\le-\log_2 u+o(1)$.

Replay the encoder under either law using the trees and $C$,
ignoring any discrepancy between the replayed message and $Z$.
One may assume no repeated probes to the same input by caching,
and complete the rule arbitrarily on impossible histories. For
analysis reveal all hidden coordinates at the start, without
giving them to the encoder. In tree $i$ put $H_i=+1$ if the first
probe of the selected pair is $x_i$, $-1$ if it is the partner,
and zero if neither is probed. Let $T$ be the sum, over **first**
probes of pairs, of the observed failure bit minus $1/2$.

Under $P$, $\mathbb E T=0$ because the encoder never sees $Z$
as advice and unprobed pairs are fair. Under $Q$, conditioning
on $C,Z$ and the directions, use tilt $u=q$ for $q<1$.
Subtracting the conditional drift at each new pair shows that
$$
                       T-(u-1/2)\sum_i H_i
$$
is a sum of bounded martingale differences. For the number $U$ of
selected pairs left unprobed, the sum of their failure bits minus
$uU$ has the same property by revealing those coins after the transcript.

Each such sum $Y$ has $|\mathbb E_P Y|=o(m)$ for $q<1$.
Indeed the conditional exponential moment bound for centered
increments of range one gives $\ln\mathbb E_Q e^{sY}\le m2^n s^2/8$
by iteration with zero padding. Jensen applied to the likelihood
ratio gives $s\mathbb E_P Y\le D(P\Vert Q)\ln 2+m2^n s^2/8$.
Use both signs and optimize. For $q=1$ the resulting bound on
$|\mathbb E_P Y|/m$ vanishes as $u$ tends to one after $m$ grows.

Under $P$ each unprobed selected pair is still fair conditional
on the transcript, directions and coins, since the actual message
is determined there. Consequently $\mathbb E_P U=o(m)$ and
$\mathbb E_P\sum_i H_i=o(m)$. Thus in expectation $m/2-o(m)$
trees have the **partner** probed first.

### How long can the direction stay hidden?

For one tree fix the other trees and coins. Run with a fictitious
table of independent fair failure bits at distinct points in this
tree. Append the decoder's choice as a final point. If there are
$k$ probes, at most $k$ different coordinate directions occur as
differences of two points on the resulting list. Distinct unit
vectors are linearly independent and the points have affine
dimension at most $k$.

Couple the actual tree to this run by answering the first probe
of each pair with the fictitious bit and enforcing the opposite
bit at its partner. The uniform direction is independent of the
fictitious run. The two runs coincide until a pair in that direction
is completed, possibly only by the appended point. If no such pair
occurs the partner cannot have been probed first. Here and below
the partner is the other endpoint of the decoder's selected pair.

Let $d$ directions occur. The $j$th new direction needs at least
$j$ actual probes before or at its first completed pair, since
appending the free point is allowed. For all $n-d$ absent directions
the actual cost is $k$. Conditional on the fictitious run the
expected cost is therefore at least
$$
 \frac{d(d+1)/2+(n-d)k}{n}\ \ge\ \frac{n+1}{2}\frac dn .
$$
The probability of probing the partner first is at most $d/n$.
Sum over trees to conclude. The bound measures the cost of
**describing** a failed test under a tight message budget even
when finding one without that budget is easy.

## DT155 · How many probes make the rate attainable?

**Resolved up to a factor of order $\sqrt n$.** [The probe bound](rate-probes.md)
is exponential at the exact rate. Any fixed positive rate excess
allows a bounded number of probes independent of input size.

The original question follows.

For parity and $q=1$, can the encoder achieve one bit per tree
asymptotically with polynomially many probes per tree, uniformly
over all tuples of depth-$(n-1)$ trees? The initial gap was linear versus
exponential in $n$. A distribution supported on the particular
hidden-coordinate trees in DT154 may be easier. Discovering one
global pairing does not handle trees that omit a different coordinate
on different paths.
