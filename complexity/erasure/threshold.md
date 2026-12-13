# How much memory goes into maintaining a prediction?

[ER51](small-width.md) · [Index](../RESULTS.md#er52) · [Exact checks](check_threshold.py)

Let $b(n,W)$ be the best guaranteed bias $2\Pr[\text{correct}]-1$
for reporting the latest bit after any of $n$ binary inputs. We use
the [free random program](order.md) throughout. Time is public.
Each input acts by a permutation, possibly different at every
tick. The program is drawn independently of the word and knows the
initial state. We count $W$ states including garbage. Every fixed
prefix and request time must meet the guarantee.

**ER52.** Let $L=\ln(W/\sqrt n)$. If $L\to\infty$ and $L=o(n)$,
then

$$
                  b(n,W)\sim\sqrt{2L/n}.
$$

This holds even if $W/\sqrt n$ tends to infinity arbitrarily
slowly. With $W=\sqrt n\ln n$ the numerator inside the square
root is $2\ln\ln n$. Charging just the information in the
predictions would allow $2\ln W$ instead.

Combining this result with [ER51](small-width.md) gives the
following picture. Logarithms in this note are natural.

| States | Guaranteed bias |
|---|---|
| $2\le W=o(\sqrt n)$ | $(1+o(1))(W-1)/n$ |
| $W=\Theta(\sqrt n)$ | $\Theta(1/\sqrt n)$ |
| $\ln(W/\sqrt n)\to\infty$ and $\ln W=o(n)$ | $(1+o(1))\sqrt{2\ln(W/\sqrt n)/n}$ |
| $\ln W/n\to c\in(0,\ln 2)$ | Tends to the solution of $I(b)=c$ by [ER31](quota.md) and the entropy bound |

Here $I(x)=((1+x)\ln(1+x)+(1-x)\ln(1-x))/2$, with $0\ln0=0$.
The middle order bound follows already from ER51 with $k$ a
large constant times $n$. [ER53](scaling.md) now identifies the limit at
$W\sim a\sqrt n$ by a variational formula. A fixed-error estimate with constants depending on
the error cannot by itself settle ER52.

## A finite calibration with three states

For $W=3$ the exact answer is $b(n,3)=2/(n+1)$. To see why
timing matters, fix the program and feed it independent fair bits.
The law starts at $(1,0,0)$ and always has the form $(x,y,y)$ up
to order. Let $d=|x-y|$. If the two conditional permutations put
the exceptional entry at the same position, no bias is available
and $d$ stays unchanged. Otherwise the best bias is $d$ and the
new law has two copies of $(x+y)/2$ and one copy of $y$. Thus the
gap halves. Call this second kind of tick active.

The sum of the available biases **plus the final tick's bias
again** is at most two. With $j\ge1$ activations the sum is
$2-2^{1-j}$ before the extra charge, and the last tick can
contribute at most $2^{1-j}$. Averaging over programs proves
the upper bound $(n+1)b\le2$.

Start on tick one with probability $2/(n+1)$ and on each later
tick with probability $1/(n+1)$. Activate at every tick starting
then, using the two permutations that put the exceptional entry
in different positions. Use the more likely bit at each state
and fair guesses before activation. Under uniform input the first
bias is $2/(n+1)$ and each next bias is half its predecessor
plus $1/(n+1)$. Mask and unmask as in [ER51](small-width.md)
to cover every fixed prefix. The start distribution exactly
compensates for the decline after activation.

## Two accounts for one update

For any integer $1\le K\le W$ we prove

$$
n I\big((b(n,W)-4K/n)_+\big)\le 1+\ln(W/K). \tag{1}
$$

Fix the program. On independent uniform inputs write $p$ for
the law just before a tick, $a,b$ for the two permutations of
$p$ given the input, and $q=(a+b)/2$ for the next law.
The best bias is $\frac12\sum_i|a_i-b_i|$. Split each probability
$x$ at $\delta=1/K$ into $h(x)=(x-\delta)_+$ and
$l(x)=\min(x,\delta)$. Their two contributions to the bias add
exactly since both functions are monotone.

**Large probabilities.** Write $h(p)^\downarrow$ for the decreasing
rearrangement. Use the potential

$$
F(p)=\sum_{i=1}^{\min(W,K)}(4K+1-2i)h(p)^\downarrow_i .
$$

It lies between zero and $4K$. The union of the positive supports
of $h(a)$ and $h(b)$ fits in $2K$ positions. Restrict to this union
and pad with zeros to length $4K$. There $F(p)$ is the sum of
pairwise distances of $h(a)$, since at most $K$ entries are
positive. The [ER51 dispersion inequality](small-width.md#where-the-upper-bound-comes-from)
applied to $h(a),h(b)$ gives a drop at least
$\frac12\sum_i|h(a_i)-h(b_i)|$ upon averaging. The inequality
is homogeneous. Finally,
$h(q)\le (h(a)+h(b))/2$ entrywise. On vectors with at most
$2K$ positive entries the dispersion on $4K$ positions is
nondecreasing in every entry, by its sorted formula with
positive coefficients through rank $2K$. This is why we padded
to twice the bound on the union. Thus $F(p)-F(q)$ pays the
whole large-probability contribution. These drops telescope.

**Small probabilities.** Use $G(p)=\sum_i\phi(p_i)$, where

$$
\phi(x)=l(x)\ln(l(x)/\delta)-l(x).
$$

This is convex and nonpositive. Jensen at the uniform law gives
$G(p)\ge-1-\ln(W/K)$. The drop $G(p)-G(q)$ is a sum of midpoint
Jensen gaps. Clipping both arguments to $\delta$ can only decrease
each gap because moving the larger argument toward the smaller
decreases a convex midpoint gap. With $s_i=(l(a_i)+l(b_i))/2$ and
$d_i=|l(a_i)-l(b_i)|/2$, the clipped gap is $s_i I(d_i/s_i)$
with a zero term when $s_i=0$. Since $\sum_i s_i\le1$, Jensen
with the remaining mass at zero gives a drop of at least
$I(\sum_i d_i)$.

Sum over ticks and average over programs. The average bias on
uniform words is at least the guarantee. At most $4K/n$ of it
comes from the large part. Jensen for the remaining part proves
(1). Taking $K=\lfloor\sqrt n\rfloor$ and using $I(x)\ge x^2/2$
gives the upper half of ER52.

## A walk on a path of increasing width

For the lower bound arrange the states in levels $0,\ldots,J$.
Between levels $i$ and $i+1$ put $c_i$ parallel edges. Each
endpoint of each edge is one state. Write $c_{-1}=c_J=0$ and
$D_i=c_{i-1}+c_i$. Begin at level zero. We design a permutation
update whose level, for **any fixed word**, moves right with
probability $c_i/D_i$ and left with probability $c_{i-1}/D_i$.

At each tick freshly shuffle the states within each departure
level uniformly and cross to the other endpoint. At arrival
level $j$ match the incoming states from below to those from
above in pairs, as many as possible. On input zero leave the
arrival states alone. On input one swap the two members of each
matched pair. These operations are permutations and the swap
preserves the arrival level.

Give the pairs at $j$ a total weight $w_j$ between zero and
$\min(c_{j-1},c_j)$, at most one per pair. With probability equal
to its weight, a pair predicts zero on the endpoint from below
and one on the other. Otherwise give a fair guess, also on
unmatched states. All choices are part of the free program.
Conditional on departure level $i$, going up contributes positively
and going down negatively, for **either input**. The bias is

$$
                  (w_{i+1}-w_{i-1})/D_i, \tag{2}
$$

using zeros outside. The arrival location tells us how to answer.
The next shuffle makes only the level matter for future movement.

## Keeping the walk away from the far end

Fix $0<\epsilon<1/4$ and set

$$
\lambda=(1-\epsilon)\sqrt{2L/n},\quad R=\lceil L\rceil,\quad
J=\lceil(1+\epsilon)n\lambda/2\rceil,\quad
c_i=\lceil R e^{\lambda i}\rceil\quad(0\le i<J).
$$

The state count $2\sum_i c_i=O(R e^{\lambda J}/\lambda)$
fits within $W=\sqrt n e^L$ for large $n$ because
$\lambda J=(1+\epsilon)(1-\epsilon)^2 L+o(1)$ and
$\ln(R/(\lambda\sqrt n))=o(L)$.

Set $w_0=0$ and use

$$
w_j=R e^{\lambda(j-1)}\min(1,\lambda(J-j)),\qquad 1\le j\le J.
$$

Up to $H=J-\lceil1/\lambda\rceil-1$, formula (2) gives at least
$(1-e^{-\lambda})/(1+1/R)$ by subtracting the exponentials.
At levels zero and one the missing negative term only helps.
Past $H$ the bias is at least $-2\lambda$, since the multiplier
in the minimum decreases by at most $2\lambda$ over two indices
and the exponential increases. This also holds at $J$. Tapering
the weights means we need only an $o(1)$ chance of reaching the
last part, even when $\lambda$ is extremely small.

Rounding the edge counts directly in the drift could introduce
errors larger than the drift itself. Change the distance between
levels instead. Put $v_0=0$, $d=\tanh(\lambda/2)$ and take

$$
 v_{i+1}-v_i=\frac{d}{c_i}\sum_{r=0}^i D_r \qquad(0\le i<J).
$$

Before hitting $J$ the expected change of $v$ is exactly $d$,
by subtraction of successive partial sums. For the unrounded
exponential counts the increment equals
$1-2e^{-\lambda i}/(e^\lambda+1)$. Rounding changes it by a
factor between $(1+1/R)^{-1}$ and $1+1/R$. Thus all increments
are bounded by two and

$$
v_H\ge(H-O(1/\lambda))/(1+1/R),\qquad
v_H-nd\ge\epsilon n\lambda/4
$$

eventually, since $n\lambda^2\to\infty$. Stop the walk when
it first hits $H$ or at tick $n$. Its corrected position minus
$d$ times elapsed steps is a martingale with second moment at
most $9n$ by orthogonality of the bounded differences. On hitting
$H$ this martingale is at least $v_H-nd$. The hit probability
is $O(1/(\epsilon^2 n\lambda^2))=o(1)$.

Every tick now has bias at least $(1-o(1))\lambda$. First let
$n$ grow with $\epsilon$ fixed, then send $\epsilon$ to zero.
This proves the claimed asymptotic uniformly over the choice of
fixed input and tick. Free probabilities are convenient notation.
For fixed $n,W$ a finite mixture with real weights can be
approximated to arbitrary accuracy by dyadic weights.

## Inverting the result

Let $b\to0$ and $nb^2\to\infty$. The minimum width satisfies

$$
      \ln W_{\min}(n,b)=\tfrac12\ln n+(1+o(1))\,nb^2/2.
$$

Indeed apply ER52 to widths with $L=(1\pm\epsilon)nb^2/2$ and
use monotonicity. At $b=\sqrt{\ln\ln n/n}$ the information in
the individual answers requires only order $\ln\ln n$ bits.
Maintaining them reversibly costs about half a logarithm of $n$
in addition. This is a statement about states. It gives no
lower bound on the size of the random program or update circuits.

**ER53.** At $W=\lfloor a\sqrt n\rfloor$ for fixed $a>0$, does
$\sqrt n\, b(n,W)$ converge? [ER54](critical-width.md) proves that even the upper limit
is strictly below $a$ for every fixed $a>0$. [ER53](scaling.md) proves convergence and gives an exact
variational formula. [ER57](unit-starts.md) gives elementary bounds.

The [checks](check_threshold.py) enumerate weighted layers and
instantiate the actual state permutations. They also verify the
drift correction and the finite estimates used before taking
limits. See [related work](../LITERATURE.md#reversibility-and-noise).
