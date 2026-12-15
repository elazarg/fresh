# Which visit does the work?

[Adaptive algorithms](visit-counts.md) · [The four-thirds lower bound](sparse-cuts.md) · [Check](check_marked_visits.py)

The algorithm of ER192 reads every bit once in a designated role.
It takes extra looks only where a coefficient requires them.
**Three half-passes are optimal for this entire class**, even when
the identity of a designated visit can depend on the data. A
faster algorithm would have to make the distinction between
designated and extra reads harder to recover.

At the opposite end of the gap, a hypothetical exact algorithm
using just four thirds of a pass must conceal even whether a bit
seen during a small sample of time was read elsewhere. For a
typical such bit the best prediction approaches a fair coin, even
with almost the entire input revealed to the predictor.

## Setup

Use [ER198](sparse-cuts.md#the-task-and-bounds). On two lists $A,B$
of $m$ bits apiece and three leading bits, the Boolean target $h$
consists of two cliques of products, a linear term, and the bilinear
term $A^\top M B$ given by two alternating orders. The first visits
$A,B$ in standard order starting with $A$. The second starts with
$B$ and independently permutes the two lists uniformly.
The matrix entry $M_{ij}$ is the XOR of $[A_i\text{ before }B_j]$
in the first order and $[B_j\text{ before }A_i]$ in the second.
The results also apply to computing both original answers, by
taking their XOR.

As there, the statements hold with probability $1-o(1)$ over
the orders for each choice of fixed slacks. Work on uniform inputs
with any adaptive program of at most $4m+3$ layers and $o(m)$
working bits. A layer can query one bit or make an unconditional
move. Transitions and local computation are unrestricted. Coins
select a deterministic program. Write $T_A$ for the total reads
of $A$ and $\chi=(-1)^{h+\mathrm{answer}}$. All statements are
symmetric in the two lists.

## ER201 · A sharp bound when visits have designated roles

A marking rule labels a read using the layer number, state before
the read, address and reply. It can depend on the program and
public coins. It has no extra memory. Require that on every path
all but $o(m)$ of the distinct $A$ addresses visited have at least
one marked visit. Let $H_A$ be the number of marked visits to $A$,
including repetitions. This designation is separate from the
word “marked” in the definition of the original tasks.

For any fixed $\varepsilon>0$,
$$
  \left|\mathbb E\left[\chi\,[2T_A+H_A\le(4-\varepsilon)m]\right]\right|
      =o(1). \tag{1}
$$
The same estimate allows an additional restriction to any set of
values of the four counts $T_A,T_B,H_A,H_B$ when both lists have
marking rules. Consequently a constant advantage requires some
paths with $2T_A+H_A$ and $2T_B+H_B$ **simultaneously** above
$(4-\varepsilon)m$. Apply (1) to the union of the two failure
events by splitting off their intersection.

* Marking everything gives back four thirds.
* If each visited address has just one designated visit, then
  $H_A,H_B\le m$. At least $(3-o(1))m$ probes in total are
  necessary for constant advantage. [ER192](visit-counts.md#er192--the-parity-that-cancels-half-the-visits)
  is exact in $3m+3$ layers with sublinear memory for every pair.
  Mark its mandatory visits. Thus this leading constant is sharp.
* For an exact algorithm with at most $(8/3+o(1))m$ layers, any
  admissible rule must mark all but $o(m)$ reads with probability
  tending to one, in the sense that the unmarked fraction tends
  to zero in probability. Add the two inequalities and use
  $H_A+H_B\le T_A+T_B$. A time-dependent choice of addresses
  alone does not suffice to evade the bound.

The same proof permits a separate observer to make any fixed
number of forward or backward scans of the transcript with
$o(m)$ state bits, emitting marks on the last scan. Include its
boundary states for each scan below. Within an interval the
simulation recovers the whole local transcript and checks each
scan against those states. Thus even the distinction between
designated and extra visits can be retrospective. Simply declaring
the first occurrence of each address to be designated does not
give a lower bound unless that choice is implementable at this cost.

### Proof

We give the changes to the [weighted subset argument in ER198](sparse-cuts.md#where-the-factor-four-thirds-comes-from).
Pad to $4m+3$ layers, divide time into $r$ nearly equal intervals
with $r\to\infty$ so slowly that all boundary states together
take $o(m)$ bits, and independently select each interval with
probability $1/K$. Write $N=m/K$. Call selected intervals the
inside and all others the outside. Define
$$
 X=\{A_i\text{ unseen outside}\},\quad x=|X|,\quad
 U=\{A_i\text{ marked at least once inside}\},\quad t=|U|.
$$
For any fixed input path and fixed $\beta>0$, with probability
$1-o(1)$ over the sample,
$$
 x\ge(2-T_A/m-\beta)N,\qquad
 t\le(H_A/m+\beta)N,\qquad
 \text{inside length}\le5N .
$$
The first estimate is unchanged from ER198, counting unvisited
addresses plus selected singletons. For the second count all
selected marks. The weighted sums have variance $O(m^2/r)$.

On the event in (1) we therefore have $x\ge\delta N$ and
$x\ge(1/2+\sigma)t$ for some $\delta,\sigma>0$, taking $\beta$
small enough. Choose a uniform $k$-subset $P$ of $X$ as in ER198,
where $k=\lfloor\nu N\rfloor$ with sufficiently small fixed $\nu$.
Impose the inside check $|P\setminus U|\le\eta m$ for a small
constant $\eta$. A failed check implies at least $\eta m-o(m)$
entirely unread $A$ bits, since none of $P$ occurs outside.
Discarding such weighted pairs has exponentially small signed
cost by partitioning into whole transcripts and using the free
clique of unread bits.

Now all the rectangle estimates in ER198 apply. Record both
counts of each list separately inside and outside, a polynomial
factor. The inside simulation knows $U$ and $t$ in place of the
old set and count of touched addresses. Thus its candidate count
for $P$ is at most
$$
 \sum_{j\le\eta m}\binom mj\binom{t'}{k-j},
 \qquad t'=\max(t,\lfloor\delta N\rfloor),
$$
and the weight is still $1/\binom xk$. The ratio
$\binom{t'}k/\binom xk$ is at most $2^{(1-\Omega(1))k}$ as
before. The outside determines $X$ without any marking data. The
column sample, rank estimate and spectral bound are unchanged,
giving (1). $\square$

## ER202 · How much can a local view predict?

Here there is no marking requirement. Consider **exact** programs.
Sample the same intervals. Let $T$ be the set of $A$ addresses
read inside and put $t=|T|$, now counting all distinct visits.
For each $i\in T$ the observer wants to predict the indicator
$$
 u_i=[i\in X]=[A_i\text{ was never read outside}].
$$
Give the observer the following information.

* The time sample, every interval boundary state, the full
  inside transcripts, both lists' total probe counts and $x$.
* The entire list $A$, the three leading bits and the public coins.
* All $B$ bits except those in an independent sample $D$, with
  each address hidden with probability $p$. The observer knows
  $D$ and still sees any of its bits queried inside.

For each fixed $\epsilon>0$ choose a sufficiently large constant
$K$ and $p=K^{-\alpha}<\epsilon$ as in ER203 below. For **any**
estimates $w_i\in[0,1]$ computed from this view, with probability
$1-o(1)$ over inputs and samples,
$$
 \sum_{i\in T}(w_i-u_i)^2
 \ \ge\ \frac{x}{2}-\epsilon N . \tag{2}
$$
Here and below $N=m/K$. In particular write $\mu_i$ for the
conditional probability that $u_i=1$ given the view. Optimal
prediction in squared error gives
$$
 \mathbb E\sum_{i\in T}(\mu_i-\tfrac12)^2
 \ \le\ \frac{3\mathbb E T_A-4m}{4K}+\epsilon N+o(N).
 \tag{3}
$$
Indeed the conditional error of $\mu_i$ is
$\mu_i(1-\mu_i)$. Also $\mathbb E t\le\mathbb E T_A/K$ and
$\mathbb E x\ge (2m-\mathbb E T_A)/K$. For fixed $K$, the rare
event in (2) costs $o(N)$ in expectation.

For a hypothetical exact algorithm at $(8/3+o(1))m$ layers,
ER198 and boundedness imply $\mathbb E T_A=(4/3+o(1))m$ and
the same for $B$. Hence the right side of (3) is at most
$(\epsilon+o(1))N$, whereas $\mathbb E t\ge(2/3-o(1))N$.
Sampling uniformly among all observed address occurrences
(counting each distinct address once per view, so a view is
weighted by $t$), the best average classification advantage
over a fair guess is at most $\sqrt{3\epsilon/2}+o(1)$ by
Cauchy–Schwarz. This is a statement about individual predictions.
It does not establish joint independence of the indicators.

## ER203 · A weighted estimate on the sampled addresses

For any fixed $\zeta>0$, take $K$ sufficiently large and the
column sample probability $p$ from ER200 with parameters as
below. For each choice of $w$ in ER202, with probability $1-o(1)$,
$$
 S:=\sum_{i\in T\cap X}w_i
 \ \le\ \sqrt{\frac{x Q}{2}}+\zeta N,\qquad
 Q:=\sum_{i\in T}w_i^2 . \tag{4}
$$
Equation (2) follows by taking $2\zeta<\epsilon$. The squared error
is $Q-2S+|X\cap T|$, and $Q-\sqrt{2xQ}+x\ge x/2$.
At most one $A$ bit can be entirely unread on an exact path,
since two would leave a free quadratic edge. Thus $|X\cap T|\ge x-1$.

### Proof of the weighted estimate

It suffices to work with a deterministic exact program. Except
with probability $o(1)$ the inside length is at most $5N$, so
$t\le5N$ and $x\le5N+1$ by exactness. We can restrict to $x\ge\zeta N$,
else (4) is immediate. Choose $k=\lfloor\nu N\rfloor$ with
$0<\nu<\zeta/8$. Choose small $d,\lambda>0$ depending on
$\zeta$. Round $Q$ up to a multiple $Q'$ of $\lambda N$.
Take $K$ large after these choices.

Sum over all $k$-subsets $P$ of $T\cap X$ with weight
$w_P=\prod_{i\in P}w_i$. The weights can be computed by the
inside simulation for a fixed rectangle. Define
$Y=D\cap\{B_j\text{ unseen inside}\}$. Keep the size checks
$|D|\le2pm$ and $|D\setminus Y|\le12pm/K$, and require
$\operatorname{rank} M[P,Y]\ge(1-d)k$. The size checks fail
with probability $o(1)$ by binomial concentration. By
[ER200](sparse-cuts.md#er200--almost-full-rank-from-a-sparse-sample)
with lower size parameter $\nu/2$ and rank slack $d$, any fixed
$P$ on a fixed path and time sample fails the rank check with
probability at most $2^{-Ck}$ over $D$. We can take $C$ as large
a fixed constant as needed by increasing $K$. Indeed the final
union bound there is $2^k\exp(-p\lambda_0 k L/8)$ with
$\lambda_0>0$ fixed and $pL$ growing with $K$.

Consequently with probability $1-o(1)$ the number of discarded
$P$ for rank failure is at most $2^{-Ck/2}\binom xk$, by
Markov. This uses no independence of the weights and the column
sample. Each weight is at most one. Before discards the weight
sum is at least $(S-k)^k/k!$ when $S\ge k$, since in choosing
an ordered tuple the remaining weight at each step is at least
$S-k$. In particular, whenever
$$
 S\ge \sqrt{xQ/2}+\zeta N ,
$$
the retained weight, off the exceptional events above, is at least
$$
 \frac{(\sqrt{xQ'/2}+\zeta N/2)^k}{k!}. \tag{5}
$$
For example choose $\lambda$ with $\sqrt{3\lambda}<\zeta/8$
so the square root increases by at most $\zeta N/8$. Then
$S-k\ge\sqrt{xQ'/2}+3\zeta N/4$. Choose $C$ so
$6\cdot2^{-C/2}<\zeta/8$ and use $x\le6N$ to absorb the discarded
weight.

### Two sums of squares

Fix both samples and the boundary data, meaning all interval
boundary states, leading bits, answer, counts of each color
inside and outside, $x,t$ and $Q'$. There are $2^{o(m)}$
possibilities. For each $P,Y$ and values off $P\cup Y$, make
the same rectangle as in ER198. The inside test requires the
probes of $A$ to include $P$, and the outside test requires
$P\subseteq X$. The inside simulation knows all $A$ bits and
all $B$ bits off $D$ on its side of this rectangle. Hence it
can check $Q'$ and compute the weights. The condition on $S$
in (5) is **not** imposed in constructing rectangles.

Write $I(a),J(b)$ for the two leg indicators on the cubes of
$P,Y$. Since the algorithm is exact and its answer is fixed,
the target sign is constant on this rectangle. The bilinear
spectral bound of ER191, applied to weighted vectors, gives
$$
 \mathbb E_{a,b} I(a)J(b)w_P(a)
 \le 2^{-(1-d)k/2}
   \sqrt{\mathbb E_a I(a)w_P(a)^2\;\mathbb E_b J(b)}.
$$
Sum over the retained $P,Y$ and average over the fixed off-cube
values. By Cauchy–Schwarz the same prefactor multiplies the
square root of the product of the following two sums.

* **Inside.** Simulate all inside intervals on a uniform input
  from their supplied start states. Their transcript determines
  $T,Y$. The full input is available for computing the weights
  using the stated view. On passing the inside tests the sum
  over $k$-subsets of $T$ of $w_P^2$ is at most $(Q')^k/k!$
  by expanding the power. This bounds the first sum.
* **Outside.** The simulations of the other intervals determine
  $X$ and thus at most $\binom xk$ candidate sets $P$. By the
  size checks at most $\sum_{j\le12pm/K}\binom{|D|}j\le 2^{dk}$
  choices of $Y$ remain for large $K$, since $p\log K\to0$.
  Thus the second sum is at most $2^{dk}x^k/k!$.

For either bound, averaging one leg over the off-cube values
and its own variables is the same as averaging the corresponding
simulation test on a full uniform input. The unused leg variables
do not enter that test. This is why the count of possible sets
on each side suffices.

Combining the bounds, the expected retained weight for the
specified boundary data is at most
$$
 \frac{(2^d\sqrt{xQ'/2})^k}{k!}.
$$
Since $\sqrt{xQ'/2}\le 6N$, take $d$ with
$6(2^d-1)<\zeta/4$. Dividing by (5) now gives an exponentially
small probability bound for the specified data outside the rare
events. Summing over the $2^{o(m)}$ choices and averaging over
both samples proves (4). $\square$

## What remains of ER196 and ER197

These arguments allow arbitrary overwrites. The marked visit
bound handles any program able to identify a designated read
with small extra state. It leaves open whether a more entangled
choice of which addresses to revisit can beat three half-passes,
and whether exact reversible computation can realize that time
in sublinear working space.
