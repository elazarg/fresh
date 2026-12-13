# What does it cost to hide a deadline?

**DT4.** Fix $z>1$ and two menus on the same $M$ inputs, with
the same required output $f$. Suppose their optimal values of
$\mathbb E z^{\mathrm{time}}$ agree for every prior. In any
[full-return caller](calls.md), one substitution changes worst-case
complexity by at most

$$
\left\lfloor\log_z M\right\rfloor .
$$

This dependence is asymptotically sharp with at most three
replies per query, even for devices agreeing on their ordinary
worst case. Binary replies attain at least half the leading
coefficient along a sequence of growing $z$ and $M$.

## Upper bound

For any nonnegative integer continuation costs $c_y$, use prior
proportional to $z^{c_{f(x)}}$. Clearing the common normalizer,
the menus have the same value of

$$
H=\min_T\sum_x z^{d_T(x)+c_{f(x)}} ,
$$

where $d_T(x)$ here denotes individual input depth. On either
menu the exact worst-case continuation value $F$ satisfies

$$
z^F\le H\le M z^F.
$$

The first inequality keeps one worst input in each tree. For
the second take a tree attaining the minimax value. Taking
logs gives the bound, including the floor by integrality.
The [Lipschitz argument](calls.md#callers-and-the-right-to-speculate)
passes this along the path to the root. When $z>M$, the
measurements determine the full deterministic interface exactly.

The same calculation works for any per-input deadlines. It
also follows that an observed one-call gap of $g$ requires
at least $z^g$ possible inputs to conceal it from these priors.

## Matching the scale

Use [DT3](masked.md). A caller attaching $D$ bit queries only
after answer 1 sees a difference of $D-4=m-2$ on one use.
The number of inputs is

$$
M=16\sum_{i=0}^m\binom Ni .
$$

Since $m\le N$, multiply the sum by $(m/N)^m$ and apply the
binomial theorem to get $M\le16(eN/m)^m$. Choosing
$N=\lceil m(2z^2+2z+1)\rceil$ gives
$\ln M\le 2m\ln z+O(m)$.
Thus the ratio of the gap to $\log_z M$ has lower limit at
least $1/2$ as both $z$ and $m$ grow.

Allowing a ternary reply improves this to one. Replace the
two ordinary questions at each position by a single read with
reply erased, 0 or 1. Keep the shares and the call unchanged.
Take $N=\lceil m(z+1)\rceil$. The ordinary search now takes
at most a geometric number of queries with failure probability
$\delta=m/N$. Its exponential moment is at most

$$
\frac{(1-\delta)z}{1-\delta z}\le z^2
\qquad(\delta\le 1/(z+1)).
$$

Hence the same first-share replacement proof applies. Even
after a share, reading one ordinary position cannot determine
$c$ when $b=1$, and one $c$ query cannot determine $b$.
The same depth lower bounds hold by giving erasures on the
first $m$ distinct positions. Thus the gap is still $m-2$,
now with $\ln M\le m\ln z+O(m)$. The upper bound forces the
ratio to approach one. $\square$

## Open issue

For binary replies, can the factor of two in the exponent of
the input count be closed? A fixed allowed ratio of successive
loss increments is a more stringent test than mean cost alone,
yet leaves an unbounded ambiguity.
