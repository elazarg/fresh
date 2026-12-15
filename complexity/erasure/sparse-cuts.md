# How often must each list be read?

[Adaptive upper bounds](visit-counts.md) · [The two orders](explicit-orders.md) · [Check](check_sparse_cuts.py)

A typical pair of orders forces a quantitative cost on **each input
list separately**, even when the next address depends on everything
seen so far. Each list has $m$ bits. At sublinear
working space a program getting constant advantage over guessing
needs a budget of at least $(4/3-o(1))m$ visits to either list.
With a total budget below $5n/3$ by any fixed fraction of $n$,
constant advantage also requires linear variation in the read
counts of **both** lists separately. [ER194](visit-counts.md) gives a variation
requirement for the combined lists.

The key is that the interactions of one small group of bits can have
nearly full rank **even after sampling very few of their partners**.
This lets us charge the cost of identifying which bits belong to
the group on just one side.

## The task and bounds

As in [ER191](explicit-orders.md#er191--most-orders-need-nearly-two-visits-with-small-working-memory),
take lists $A,B$ of $m$ bits each and three leading bits. The XOR
$h$ is quadratic over $\mathbb F_2$. Besides the sum of the first
two leading bits and the two cliques of products within each list,
its terms are $A^\top M B$ where
$$
 M_{ij}=[A_i\text{ before }B_j\text{ in order 1}]
       +[B_j\text{ before }A_i\text{ in order 2}].
$$
The first order alternates $A,B$ starting with $A$. In the second
alternate $B,A$ starting with $B$ and independently permute the
two lists uniformly. The following properties hold with probability
$1-o(1)$ over these permutations, for each fixed accuracy slack
$\varepsilon>0$.

A layer may read one bit and update the state arbitrarily or take
an unconditional step. Randomized programs may mix deterministic
ones. Use at most $4m+3$ layers and $o(m)$ bits of working space.
All input probabilities below are uniform. Write $T_A$ for the
number of actual reads of $A$ including repetitions, and
$\chi=(-1)^{h+\mathrm{answer}}$. Both results hold also with
$A,B$ exchanged.

**ER198.** Uniformly over these programs,
$$
 \left|\mathbb E[\chi\, [T_A\le(4/3-\varepsilon)m]]\right|=o(1).
 \tag{1}
$$
Consequently $T_A>(4/3-\varepsilon)m$ on some inputs for any
constant advantage. The same holds **simultaneously** for $T_A,T_B$.
Indeed the estimate allows an additional restriction to any set
of values of $T_B$, so it also bounds correlation on the union of
the two low-cost events. In particular the worst-case total cost
is at least $(4/3-o(1))n$ for $n=2m+3$.

**ER199.** Take a list of at most $2^{\gamma m}$ rules for a
sufficiently small $\gamma=\gamma(\varepsilon)>0$. Each rule predicts
the total number of visits to each $A_i$ by a function of $A_i$
alone. Write $E_A$ for the event that none gets all the counts
right. Then
$$
 \left|\mathbb E[\chi\, [T_A\le(2-\varepsilon)m]]\right|
 \le \Pr(E_A,\ T_A\le(2-\varepsilon)m)+o(1).
 \tag{2}
$$
A different list is allowed for each choice of public coins.
If the total budget is at most $(10/3-\varepsilon)m$, paths
with $T_A>(2-\varepsilon/2)m$ have $T_B<(4/3-\varepsilon/2)m$.
Their signed contribution is negligible by ER198 with the lists
exchanged, retaining the restriction on $T_A$. Apply (2) with
slack $\varepsilon/2$ to the remaining paths.
Thus constant advantage
requires linear Shannon entropy in **each** list's count vector,
conditional on public coins. It even requires linear entropy of
any message allowing each $A_i$ to recover its count together with
its own bit. List the messages of probability at least $2^{-\gamma m}$
for each setting of the coins and use (2). Every remaining message
contributes at least $\gamma m$ bits of surprise. No storage of
a count vector by the program is assumed.

## ER200 · Almost full rank from a sparse sample

Fix $b,\delta\in(0,1)$. For all sufficiently large constant integers
$K$ the typical matrix has the following property. For any
$X\subseteq A$ and $Y_0\subseteq B$ with
$$
 \delta m/K\le x=|X|\le5m/K,\qquad |B\setminus Y_0|\le6m/K ,
$$
sample each column independently with probability
$p=K^{-\alpha}$, for a sufficiently small fixed $\alpha=\alpha(b)>0$.
Writing $D$ for the sample, we have
$$
 \Pr_D[\operatorname{rank} M[X,D\cap Y_0]<(1-b)x]
      \le 2^{-\Omega(x)} . \tag{3}
$$
This is a uniform bound on the failure probability for each pair
of sets. We do not require one sample to work on all pairs.
The property also holds on transposing.

**Proof.** Randomize both orders independently and relabel afterward
to standardize the first. Start with the positions of the $A$ bits.
Choose a small $\theta>0$ and set $L=\lceil K^{2\alpha}\rceil$,
with $\alpha<\theta/16$. In each order group the positions of
$X$ into runs by keeping consecutive selected positions in the
same run when their distance in the $A$ list is at most $L$.
Make a bipartite multigraph whose vertices are the two families
of runs. Each label in $X$ gives an edge joining its two runs.

### Few cycles even when the rows are chosen after the orders

With high probability, simultaneously for all allowed $X$, the
binary incidence map of this graph has kernel dimension at most
$3\theta x$. To see this, first consider any set of $k$ labels with
$\theta\delta m/K\le k\le5m/K$. In one order there are at most
$$
 \binom mj 2^k L^k
$$
possible position sets with $j$ runs, by specifying starts,
lengths and internal gaps. For $j_1+j_2\le(1-\theta)k$, the
expected number of label sets realizing these run counts in
both orders is bounded by
$$
 \frac{\binom m{j_1}\binom m{j_2}4^k L^{2k}}{\binom mk}
 \le \left[C L^2(k/m)^\theta\right]^k .
$$
Indeed the product of the two binomial coefficients is at most
$\binom{2m}{j_1+j_2}$ and $\binom mk\ge(m/k)^k$.
For large $K$ the displayed base is below $1/2$. Summing over
the counts and sizes excludes all such sets with high probability.

Next take a fixed integer $J>2/\theta$. Only $o(m)$ cyclic
components on at most $J$ edges can occur in any one of these
graphs, simultaneously. Each has a cycle of distinct labels
alternately paired at distance at most $JL$ in the first and
second orders, including a possible pair of parallel edges.
For $2j\le J$ labels there are at most $m^{2j}$ ordered choices.
The $j$ disjoint pairs in one order all have the required
distance with probability at most $(2JL/(m-2j))^j$, by revealing
their positions successively. The other order contributes the
same factor independently. Thus the expected total number of
these patterns is $O_{J,L}(1)$, and Markov's inequality suffices.

Keep only the components containing cycles. Their union is a set
of $k$ labels with precisely the inherited runs, since whole
components were kept. If $k<\theta x$ the kernel bound is immediate.
Otherwise its vertex count is at least $(1-\theta)k$ by the first
estimate. Its number of components is at most $x/J+o(m)$. The
kernel dimension is edges minus vertices plus components, by
the spanning forest formula for binary incidence rank. Trees
contribute zero. This proves the asserted bound.

### What the triangular matrices see

Choose coefficients $z\in\mathbb F_2^X$ and consider the row
combinations in the two triangular parts separately, as words
of length $m$ on the $B$ positions of their respective orders.
Each is a prefix or suffix sum of the selected coefficients.
In the long gaps **between** runs the word is constant on at
least $L$ positions per gap.

Call a word close to a constant if its minority count is below
$\lambda x L$, with $\lambda>0$ small. Such a word has at most
$\lambda x$ long gaps disagreeing with that constant. Its vector
of run parities is determined by the constant, the disagreeing
gaps and the total parity, by taking successive differences of
the known gap values, using the empty and full sums at the ends.
Consequently the number of $z$ giving two close words is at most
$$
 2^{3\theta x}
 \left(4\sum_{j\le\lambda x}\binom xj\right)^2 .
$$
The factor in front is the maximum fiber size of the incidence
map. Choose $\theta,\lambda$ so that
$3\theta+2H_2(\lambda)<b/2$. For large $m$ the bound is at most
$2^{bx/2}$.

For every other $z$, randomly identifying the two sets of $B$
positions leaves at least $\lambda x L/4$ ones in their XOR,
simultaneously with high probability. Indeed one word has at
least $\lambda xL$ copies of each bit. Consider its $a\ge\lambda xL$
positions equal to the less frequent bit of the other word.
For $Z$ matches there, $\mathbb E 2^Z\le(3/2)^a$, since any
$j$ specified positions all match with probability at most $2^{-j}$
and we can expand the product of one plus the match indicators.
The probability of at least $3a/4$ matches is exponentially small
in $a$. A union bound over $X,z$ at each size costs at most
$(2em/x)^x$ and succeeds because $L$ grows faster than $\log K$.

Deleting at most $6m/K$ columns leaves at least $\lambda x L/8$
ones for each of these combinations when $K$ is large. The
independent sample misses such a support with probability at
most $\exp(-p\lambda x L/8)$. Since $pL\to\infty$ as $K$ grows,
a union bound over the $2^x$ combinations gives exponentially
small failure probability. Only the at most $2^{bx/2}$ exceptional
combinations can remain in the kernel. This proves (3). $\square$

## Where the factor four thirds comes from

We prove (1) and (2) together using the embedded rectangle method
of [Beame, Saks, Sun and Vee, sections 4.1–4.5](https://homes.cs.washington.edu/~beame/papers/randomts.pdf#page=11)
as in [ER194](visit-counts.md). Two choices of subsets are important.
On one side we sample columns of the quadratic. On the other we
count many small subsets of the addresses private to the selected
time intervals. The normalization for this second choice must be
computable from just **one** side of the rectangle.

### Choose intervals, then choose rows

Fix a deterministic program, with $s=o(m)$ working bits. Pad
with idle steps to $4m+3$. Choose $r\to\infty$ slowly enough that
$r(s+1)=o(m)$. Divide time into $r$ nearly equal intervals. Mark
each independently with probability $1/K$ and call the marked
intervals together the inside. The others form the outside.
This sample is for analysis only.

For each input path let
$$
 X=\{A_i\text{ never read outside}\},\qquad
 x=|X|,\qquad t=\#\{A_i\text{ read inside}\}.
$$
Importantly, $X$ includes any entirely unread $A$ bits. With
probability $1-o(1)$ over the time sample, on every fixed path,
$$
 t\le(T_A+\beta m)/K,\qquad
 x\ge(2m-T_A-\beta m)/K,\qquad
 \text{inside length}\le5m/K
 \tag{4}
$$
for any fixed $\beta>0$ and $K\ge2$. For the first estimate
count selected probes of $A$. For the second, if $w$ bits of
$A$ are unread then at least $2m-2w-T_A$ are read exactly
once. Add $w$ to the number of singly read addresses selected.
Its expectation is at least $(2m-T_A)/K$. The variance of each
weighted sum is $O(m^2/r)$ because every interval has length
$O(m/r)$.

For $T_A\le(4/3-\varepsilon)m$, (4) implies
$$
 x\ge\delta m/K,\qquad x\ge(1/2+\sigma)t
 \tag{5}
$$
for some constants $\delta>0$ and $0<\sigma<1/2$, by taking
$\beta$ small. For $T_A\le(2-\varepsilon)m$ we still have
$x\ge\delta m/K$ after decreasing $\delta$. This second case
will use the prediction rules instead of the ratio bound.

Take a small constant $\nu>0$ and let $k=\lfloor\nu m/K\rfloor$.
In the first case set $t'=\max(t,\lfloor\delta m/K\rfloor)$.
For $\nu$ small enough relative to $\delta,\sigma$ and then
$d\in(0,1/10)$ sufficiently small,
$$
 \frac{\binom{t'}k}{\binom xk}
 \le \left(\frac{t'}{x-k+1}\right)^k
 \le 2^{(1-6d)k}. \tag{6}
$$
Indeed $t'/x\le1/(1/2+\sigma)<2$. In both cases take
$k\le\delta m/(3K)$.

For every path satisfying (4) choose a uniform $k$-subset $P$
of $X$. This gives every choice weight $1/\binom xk$ on that path.
Set $Y_0=\{B_j\text{ never read inside}\}$, again including
entirely unread bits. Use ER200 with $b=d$ and lower size parameter
$\nu/2$ to choose $K$ sufficiently large. Independently sample
$D\subseteq B$ as there and put $Y=D\cap Y_0$. With probability
$1-o(1)$ for each eligible path, time sample and $P$,
$$
 |D|\le2pm,\qquad |D\setminus Y|\le12pm/K,\qquad
 \operatorname{rank} M[P,Y]\ge (1-d)k. \tag{7}
$$
The size bounds follow by concentration of binomial variables
since the inside length is at most $5m/K$. The rank follows
from (3). Thus we can discard failures of (4) and (7) at cost
$o(1)$ in the averaged correlation.

### Rectangles with a known weight

Fix the time and column samples. Group the weighted pairs
(input, $P$) by the following data.

1. The states at all interval boundaries, the reported bit,
   the three leading bits, the numbers of probes of each color
   separately inside and outside, and $x,t$.
2. The sets $P,Y$ and all values off $P\cup Y$.

Every group is an embedded rectangle on $P,Y$. The inside player
simulates marked intervals from the prescribed start states, checks
the end states, inside counts and $t$, and verifies that the
sampled $B$ addresses touched are precisely $D\setminus Y$.
The outside player simulates the remaining intervals, checks
states and outside counts, computes $X$ from these intervals alone
and verifies $|X|=x$ and $P\subseteq X$. Each player can reject
when about to ask for an unavailable bit. All other addresses
are fixed or available. The tests for (4), (5) when applicable,
and (7) use only the listed data. The number of choices of item 1
is $2^{o(m)}$ since $rs=o(m)$.

One more restriction is convenient. Require at most $\eta m$
addresses of $P$ to be unseen inside, for a small constant $\eta$
chosen after $K$. The inside player can check this. The discarded
pairs have exponentially small total correlation. Indeed partition
by the full transcript. Each discarded transcript leaves a
clique of at least $\eta m$ free $A$ bits. Fixing all other bits
leaves pair parity plus affine terms on that clique, of exponentially
small bias by [ER168](two-orders.md#er168--a-cut-argument-when-the-addresses-themselves-are-adaptive).
The available choices of $P$, their weights and the restrictions
so far are fixed on each transcript. We have not restricted to
inputs on which any prediction rule succeeds.

If both legs have relative densities
$$
 \alpha_P\ge2^{-dk},\qquad
 \alpha_Y\ge 2^{-k+4dk},
$$
the absolute mean sign in the rectangle is at most
$$
 2^{-\operatorname{rank} M[P,Y]/2}/\sqrt{\alpha_P\alpha_Y}
 \le 2^{-dk}.
$$
This is the bilinear spectral estimate in ER191. Terms internal
to either side and fixed bits only change row and column signs.
Each rectangle has constant weight $1/\binom xk$. The weights
for a single input sum to at most one. Sum by weighted mass.

### How many small legs can occur?

Fix item 1. Expose the entire outside simulation transcript using
the supplied start states, also exposing the leading bits. This
determines $X$ and gives exactly $\binom xk$ candidate choices of
$P$ on compatible transcripts. The number of possible $Y$ by (7)
is at most
$$
 \sum_{j\le12pm/K}\binom{|D|}j \le 2^{dk/2}
$$
for sufficiently large $K$, since $p\log K\to0$.
For each candidate $P,Y$ expose all remaining values off $P$.
The unexposed $P$ bits are uniform. A leg of density below
$2^{-dk}$ therefore costs at most this much probability per
candidate. Here and below we supply parameters to simulations
without conditioning on their consistency in advance.
The $\binom xk$ choices are canceled by their weight, leaving
weighted mass at most $2^{-dk/2}$ for item 1 fixed.

Conversely expose the inside simulation transcript. This fixes
$Y$. At most $\eta m$ of the $k$ chosen addresses are unseen
inside. In the first case, the number of candidate $P$ is at most
$$
 \sum_{j\le\eta m}\binom mj\binom{t'}{k-j}
 \le 2^{dk/2}\binom{t'}k
 \le 2^{(1-5d)k}\binom xk.
$$
Use $k<t'/2$, small enough $\eta$ and (6). In the second case
count only inputs covered by the rules. A correct rule determines
which of the $t$ observed addresses belong to $X$, by comparing
the predicted total counts to the inside counts. There are at
most $x$ such addresses for a compatible rule. Thus at most
$$
 2^{\gamma m}\sum_{j\le\eta m}\binom mj\binom{x}{k-j}
 \le 2^{(1-5d)k}\binom xk
$$
choices suffice on taking $\gamma,\eta$ small. For each candidate
expose all remaining bits off $Y$. The $Y$ bits are uniform.
Hence legs with $\alpha_Y<2^{-k+4dk}$ account after weighting
for at most $2^{-dk}$ mass for item 1 fixed, in the second case
counting only covered inputs.

Summing over item 1 leaves exponentially small bounds. In the
second case the remaining mass in small rectangles is bounded by
the probability in (2). The dense rectangles were summed whole,
without splitting by prediction success. Averaging over the
samples and public coins proves (1) and (2). $\square$

## What remains of ER196

The gap for typical orders is now between $4/3$ and $3/2$ times
the input length. The ratio in (6) allows arbitrary choices of
which of the addresses seen inside are private to those intervals.
At the threshold, roughly half the touched addresses could be
private and each chosen address can cost a whole bit to identify.
Does computing **both** answers place a stricter constraint on
these choices than computing their XOR?

[ER201–203](marked-visits.md) get three halves for the XOR
itself under a condition on recognizing one visit per address.
They also give a necessary prediction bound at four thirds
without that condition.
