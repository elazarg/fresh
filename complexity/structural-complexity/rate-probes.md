# How much work does the last bit of compression cost?

[Game and earlier bound](expectation.md#dt154--the-cost-of-computing-the-message) · [Checks](check_rate_probes.py) · [Research priorities](../FRONTIERS.md)

Consider any $m$ deterministic algorithms for parity of $n$ bits,
each using at most $n-1$ adaptive input queries. The encoder can run
any of them on any input, seeing only the final answer. Call one
such experiment a **probe**. After arbitrary interleaving it sends
one message. The decoder must name an input for each algorithm so
that a $1-o(1)$ fraction of the answers are wrong in expectation.
Independent shared randomness is free. The decoder sees no probes.

Every algorithm is wrong on exactly half the cube, so finding one
failure costs two probes on average. [DT153](expectation.md#dt153--when-many-messages-can-share-a-budget)
gives the optimal message rate of one bit per algorithm. We ask
how hard it is to achieve both savings together.

Put $N=2^n$. Take $m\to\infty$ **first** with $n$ and the rate
fixed. Assume $n\ge2$. The following are bounds on the worst-case expected probes
per algorithm, averaged over the block.

| Message bits per algorithm | Lower bound | Upper bound |
|---|---:|---:|
| $1+o(1)$ | $\Omega(N/\sqrt n)$ | $N$ |
| $1+\epsilon+o(1)$, $0<\epsilon\le1$ | $\Omega(\min(n,1/\epsilon))$ | $O(\min(N,1/\epsilon))$ |

For example, at one percent excess the cost is bounded independently
of $n$. At zero excess even subexponential cost fails. The first
lower bound uses only constant algorithms and algorithms that reverse
a constant answer on **one edge** of the cube. All can be implemented
by reading a fixed set of $n-1$ bits. The set may differ among
algorithms.

## DT155 · Exact rate requires exponentially many probes

Here is the hard product distribution. Each row (algorithm)
independently takes a fair constant answer $b$. With probability
$1/2$ keep it everywhere. Otherwise reverse the answer at both
endpoints of a uniformly random cube edge. The algorithm can ignore
the direction of that edge. Write $\mu$ for this law and $L(a,x)$
for the failure bit of row $a$ on input $x$. Every fixed $x$ has
failure probability $1/2$ by complementation.

The key constraint below holds when the message has $m+o(m)$ bits.
Select a uniform row. At a local history $h$ of probes and answers
include the **choice of the next probe**, before its reply. Write
$X$ for the decoder's eventual input for this row. If the replies
so far are all $b$, the following restriction holds in every
subsequential limit of the local laws as $m$ grows.

**Uniformity within a component.** Conditional on the constant row
$b$, the history, and the next probe, all vertices of parity
$1-b$ in a connected component of the unprobed graph have equal
selection probabilities. No vertex of parity $b$ can be selected.
At the end of all probes, an unprobed vertex with an unprobed
neighbor cannot be selected on this constant row.

To see this, apply DT156 below. Given a prefix and the next probe,
there are nonnegative weights $w_x$ such that
$$
     \Pr[X=x\mid a,h,\text{next}]=w_x L(a,x)
$$
for every row consistent with that prefix. Hence
$\sum_x w_x L(a,x)=1$ for each such row. Compare the constant
row and its modification on an unprobed edge. The two failure
bits exchange, forcing $w_x=w_y$. Equality propagates along paths.
At the end, even with the whole transcript known, any selected
point must be wrong under every compatible row. Reversing its
edge would change that answer.

**The separator argument.** Write $D$ for the set of probed
vertices. Until $|D|>cN/\sqrt n$, there is a unique connected
component of the remaining cube with more than $7N/8$ vertices,
for an absolute $c>0$ proved below. These components shrink by
inclusion. Before each probe, the conditional probability on the
constant row of selecting any particular point in the current
large component is at most $8/(3N)$, since it contains at least
$3N/8$ vertices of either parity.

For the first $\lfloor cN/\sqrt n\rfloor$ probes, charge the
points lost from that component at each deletion. The loss set
is known when choosing the next probe. Its probability of containing
$X$ is bounded by its size times $8/(3N)$. Summing in expectation
costs at most $1/3$, since the lost sets are disjoint along each
path and together have fewer than $N/8$ points. A row that stops
within that many probes must have lost $X$, by the terminal
condition. Thus on constant rows, with probability at least $2/3$
in the limit, more probes are needed. Constant rows have total
mass $1/2$.

Caching allows at most $N$ probes per row. All local variables
used above take finitely many values for fixed $n$. Passing to a
convergent subsequence realizing the lower limit of the mean cost
therefore proves the bound. Reading every truth table and applying
DT153 supplies the upper bound.

### The cube estimate

For a set of density $t$ in the $n$-cube, the fraction of points
outside it adjacent to it is at least $t(1-t)/\sqrt n$. This weak
form of vertex isoperimetry has a short induction. The assertion
holds for $n=1$. Split into halves of densities $t\pm d$ with
$d\ge0$. The crossing edges alone give at least $d$ as a fraction
of the whole cube. The two internal boundaries give at least
$(t(1-t)-d^2)/\sqrt{n-1}$. If $d<t(1-t)/\sqrt n$, then
$d^2\le t(1-t)/(4n)$ and the second bound suffices.

Take $c=1/32$. If no component exceeds $7N/8$, either some
component has density in $[1/8,7/8]$ or one can accumulate smaller
components until their union first reaches $1/8$. Its external
boundary is contained in $D$, contradicting the estimate.

## DT156 · What optimal compression forces at every probe

The argument works for any finite distribution $\mu$ of rows
with $\Pr_{a\sim\mu}[L(a,x)=1]=1/2$ for every possible decoder
choice $x$. Allow any finite deterministic probes of one row
at a time, adaptively interleaved. Cache identical probes.
Assume independent rows and independent random coins $C$ of both
parties, a message $Z$ with at most $m+o(m)$ bits and $m-o(m)$
expected failures. Let $X_i$ be the decoded choice for row $i$.

**Claim.** In the limiting law of a uniform row, let $h$ be any
local prefix and $y$ the chosen next probe. At every positive-mass
event $(h,y)$ there are weights $w_x\ge0$ such that for every
consistent row $a$ in the support,
$$
       \Pr[X=x\mid a,h,y]=w_x L(a,x).
$$
At termination the decoded choice must fail on all rows in the
support consistent with the complete local transcript.

**Proof.** Let $P$ be the actual law. Fix $1/2<u<1$. Draw $C,Z$
as under $P$ and under a comparison law $Q$ draw the rows independently
given them, each from
$$
  \nu_{x,u}(a)=2\mu(a)\,[u L(a,x)+(1-u)(1-L(a,x))],\qquad x=X_i .
$$
Replay the probing rule with the same coins, without supplying
$Z$ to the encoder. As in [DT154](expectation.md#dt154--the-cost-of-computing-the-message),
$D(P\Vert Q)/m\le-\log_2 u+o(1)$ in bits. This uses the message
entropy upper bound and the expected fraction of failures.

Here is the step needed for interleaving. Start with $C,Z$ exposed,
then expose the transcript in global order, finally revealing all
rows one at a time. Let $d_i$ be the sum of expected conditional
relative entropies for replies from row $i$ and its final reveal.
The chain rule gives $\sum_i d_i=D(P\Vert Q)$.
At any stopping time before those final reveals, the expected
divergence between the two posteriors of row $i$ is at most $d_i$.
Indeed, on revealing information about another row the $Q$ posterior
of row $i$ is unchanged by conditional independence, so the expected
posterior divergence can only increase by convexity. On exposing a
reply of row $i$ the expected decrease equals the conditional
divergence charged for that reply, by the chain rule. Telescope
from the stopping time to the end, when both posteriors are point
masses on the same row.

Stop immediately before the $j$th probe of that row, or at the
end if there is no such probe. Average over a uniform index.
On histories reaching probe $j$ the $Q$ posterior is
$\nu_{X,u}$ conditioned on the local history $h$. Forgetting
everything except $(h,y,X)$ can only reduce the mean divergence
to that posterior by convexity. Let $m$ grow on the chosen
subsequence, then take $u$ to one. At every positive-mass
$(h,y,x)$ the posterior thus becomes
$$
                \mu(\cdot\mid h,\ L(a,x)=1).
$$
The conditioning event has positive mass because the actual
selected row fails with probability tending to one. The argument
is on finite alphabets, or one may first pass from divergence
to total variation by Pinsker's inequality.

Under $P$, forgetting $X$ gives exactly $\mu(\cdot\mid h)$
even with $y$ known. For any fixed other rows and coins, replacing
row $i$ by any compatible row gives the identical run up to this
choice, including all interleaving. Bayes' rule now proves the claim
with $w_x=\Pr[X=x\mid h,y]/\Pr_\mu[L(a,x)=1\mid h]$ when the
denominator is positive, and zero otherwise. At the end even
conditioning on $X$ leaves the actual posterior $\mu(\cdot\mid h)$
by the same replacement argument, since the message is computed
from the transcript and coins. This proves the terminal condition.

The equalities are necessary conditions for implementability.
They do not assume independent encoding, a fixed probe schedule,
or one message per row.

**Extension to every fixed target above chance.** If the expected
failure fraction is at least $q-o(1)$ with $1/2<q<1$ and the rate
is $d(q\Vert1/2)+o(1)$, take $u=q$ directly. The divergence is
$o(m)$ by DT154. The same proof replaces $L(a,x)$ in the claim
by $qL(a,x)+(1-q)(1-L(a,x))$. The selected test at termination
must have a constant failure bit on the compatible rows, since its
tilt must leave the posterior unchanged. Comparing the two rows
on an unprobed edge again gives equal weights, now by canceling
$2q-1$. Within the large component a vertex's selection probability
is still at most $8/(3N)$ since neither parity class is smaller than
$3N/8$ and each class has constant probability per point. Thus
DT155's exponential lower bound holds at the optimal rate for
every such fixed target.

## DT157 · Paying a little extra for the message

**Upper bound.** For each row, run independent blocks of $k$ uniform
probes from shared randomness until the first block with a failure.
Tell the decoder which block. The index is geometric with chance
$2^{-k}$ of continuing, so its entropy is
$h_2(2^{-k})/(1-2^{-k})=O(k2^{-k})$ bits, where $h_2$ denotes
binary entropy. Across $m$ rows a fixed-length code at this rate
plus $o(1)$ bits per row loses probability $o(1)$. For example,
enumerate index strings with negative log probability at most the
mean plus $m^{2/3}$. Chebyshev applies for fixed $k$.

In the chosen block let $T$ be the number of failures. It has
law $\mathrm{Bin}(k,1/2)$ conditioned on being positive, independently
across rows for every fixed tuple of algorithms. Generate a shared
random list of tuples of positions in the chosen blocks. Each tuple
hits failures everywhere with probability $\prod_i(T_i/k)$.
Thus a list of size $2^{m\mathbb E\log_2(k/T)+2m^{2/3}}$ rounded
up suffices with probability $1-o(1)$, by the same concentration
argument and independent trials. Send the index of a hit.
On either exceptional event use a default message.

Now $\mathbb E\log_2(k/T)=1+O(1/k)$. On $T\ge k/4$ expand
$-\log_2(T/k)$ about $1/2$ with bounded second derivative. The
variance is $O(1/k)$ after scaling, and truncation changes the
linear term exponentially little by the binomial tail bound.
The omitted positive tail costs at most $\log_2 k$ per outcome.
Choose $k$ of order $1/\epsilon$. The mean probes are
$k/(1-2^{-k})$. All codebook work is free in this model.

**Lower bound.** Use the independent hidden-coordinate distribution
and notation of [DT154](expectation.md#dt154--the-cost-of-computing-the-message).
Write $K$ for a limiting average probe count per row. At rate
$1+\epsilon$ the change of law gives
$D(P\Vert Q)/m\le\epsilon-\log_2 u+o(1)$.
For the centered sum $Y=T-(u-1/2)\sum_i H_i$ of that proof
(here $T$ is the centered probe sum), let $R$ count fresh
pairs probed. Iterating the conditional exponential moment bound
gives $\mathbb E_Q\exp(sY-s^2R/8)\le1$ for either sign of $s$.
Jensen and optimization give
$$
          |\mathbb E_P Y|\le
          \sqrt{D(P\Vert Q)\ln(2)\,\mathbb E_P R/2}.
$$
Under $P$ the centered probe sum has mean zero. Only $o(m)$
selected pairs can be unprobed in expectation, since those have
fair answers. At most $2Km/(n+1)+o(m)$ partners are probed first
in expectation by the direction count of DT154. Divide by $m$,
then take $u$ to one to get
$$
       \max(0,1-4K/(n+1))^2\le 2\ln(2)\,\epsilon K .
$$
This proves the stated lower bound and gives order $1/\epsilon$
when $n\ge1/\epsilon$.

**The leading constant.** Let $\epsilon\to0$ with $n\epsilon\to\infty$, still taking the block limit first. In this regime the
optimal expected probe count per row is
$$
                 K_*=\frac{1+o(1)}{2\ln(2)\,\epsilon}.
$$
Indeed, on $T\ge k/4$ the third derivative of the scaled logarithm
is bounded. The third absolute centered moment of $T/k$ is
$O(k^{-3/2})$ by the fourth moment of a sum of independent signs
(expansion leaves only even multiplicities). Since the variance
before conditioning is $1/(4k)$, the quadratic Taylor term gives
message excess $1/(2k\ln 2)+O(k^{-3/2})$, including the geometric
index cost. Taking $k$ just above $1/(2\ln(2)\epsilon)$ by a relative
$\epsilon^{1/4}$ suffices. Hence $K_*/n\to0$ and the preceding
lower bound matches.

## DT158 · How small a saving forces exponential work?

[The exponential scale is resolved](rare-changes.md). Exponential
work occurs exactly for exponentially small excess, leaving the
polynomial cost curve open. The original question follows.

Between $\epsilon=1/n$ and the exact limiting rate, what is the
probe curve? In particular does inverse-polynomial overhead always
require order $1/\epsilon$ probes? Can the component constraint
of DT156 be made quantitatively robust using a distribution with
many simultaneous edge changes? The proof of DT155 uses positive
mass of individual edge changes and takes the block limit first.
