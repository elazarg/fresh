# The cost comes from the end of the game

[Betting model](wagers.md) · [Unit walks](unit-starts.md) · [Numerical interval](long-horizon.md) · [Finite checks](check_terminal.py)

**ER61.** Let $W\ge2$ be the number of states. In the reversible
last-bit model with a free random program, define the extra time by

$$
 b(n,W)=\frac{W-1}{n+\theta(n,W)W^2}.
$$

There is a constant $\kappa\in[0.092604,0.094328]$ such that

$$
 \theta(n,W)\to\kappa
 \quad\text{whenever}\quad W\to\infty,\quad n/W^2\to\infty .
$$

In particular the [critical curve](scaling.md) satisfies

$$
                  F(a)=a-\kappa a^3+O(a^5)\quad(a\downarrow0).
$$

The proof identifies a finite-width optimization that explains
the constant. Price only the **last** part of a game, but require
the price schedule to be affordable from every possible capital.
Such schedules can be used after any length of ordinary play.
A schedule affordable only from the actual starting coin can do
better at a finite horizon. We bound its advantage by stopping
a unit walk at the capital where that schedule is most expensive.

## A price schedule that can follow any prefix

Write $Q(k)=k(W-k)$. For nonnegative prices on $n$ ticks,
$V_j(k)$ denotes the maximum expected weighted sum of stakes
starting after $j$ ticks with capital $k$. The terminal value
is zero. Each $V_j$ is concave and symmetric by [ER55](wagers.md).
By minimax and rescaling, the maximum total price under
$V_0(1)\le W-1$ is $(W-1)/b(n,W)$. Write

$$
 E_n=W^2\theta(n,W)=\max\left(\sum_i\lambda_i-n\right)
 \quad\text{under that constraint}.
$$

Price one always works since the expected drop in $Q$ is $r^2$
for stake $r$. Also [ER57](unit-starts.md#randomize-when-to-start)
bounds $E_n$ by $(W-1)^2/6+2(W-1)\le W^2$.

Let $K_W$ be the supremum of the same excess over all finite
lengths with the stronger constraint $V_0(k)\le Q(k)$ for every
$k$. Prepending any number of ticks priced at one preserves that
constraint. Hence $0\le K_W\le\liminf_n E_n\le W^2$.

## Two estimates at a cut

Take an optimal schedule for $E_{m+L}$. Write $S$ for its first
$m$ prices summed, $H$ for the remaining sum and $V=V_m$.
Both parts separately are affordable from one, by stopping or
waiting. Thus $S\le m+W^2$ and $H\ge L-W^2$ since $E_{m+L}\ge0$.

**The final part cannot be too cheap anywhere.** Define
$G_j(k)=V_j(k)-(V_j(k-1)+V_j(k+1))/2$ at interior capitals.
The unit wager gives

$$
 \sum_{j=m}^{m+L-1}G_{j+1}(k)\ge H-V(k)\ge L-2W^2 .
$$

Here $V(k)\le kV(1)\le W^2$ by concavity. The discrete
curvature of $Q$ is one. Subtract $(L-2W^2)Q$ from
$\sum_{j=m}^{m+L-1}V_{j+1}$. The result is concave and vanishes
at both ends, so is nonnegative. By waiting, $V$ dominates
each summand. Consequently

$$
 D=\max_k(Q(k)-V(k))\le W^4/(2L). \tag{1}
$$

**If the final part is expensive somewhere, the prefix pays for it.**
Put $\delta=\max(0,\max_{0<k<W} V(k)/Q(k)-1)$. We claim, for
$m\ge W^2$,

$$
                 S-m\le D-\delta(m-W^2). \tag{2}
$$

Run a unit walk from one until it hits zero or a chosen level
$k\in[2,W]$, then wait. Use the [ER57 random delay](unit-starts.md#randomize-when-to-start)
for cap $k$ and horizon $m$. With $R$ the sum of renewal weights,
the probability of betting is exactly $1/R$ on every prefix tick.
Thus $m/R\le k-1$ by the expected absorption time. If $X$ is
capital after the prefix, then

$$
 \mathbb E X=1,\qquad \mathbb E Q(X)=W-1-m/R,\qquad
 \Pr(0<X<k)\le1/R .
$$

The last bound holds because every unfinished walk bet on the
last prefix tick. Following with optimal play gives
$S/R+\mathbb E V(X)\le W-1$, or
$S-m\le R\,\mathbb E[Q(X)-V(X)]$.

For $\delta=0$ take $k=W$. Otherwise take a maximizing $k\le W/2$
by symmetry. It is at least two since $V(1)\le W-1$.
The unfinished walks contribute at most $D$ after multiplying
by $R$. Also $k\Pr(X=k)\ge1-(k-1)/R$ by the mean identity.
So in the positive case the stopped walks subtract at least

$$
 \delta(R-k+1)(W-k)
 \ \ge\ \delta(m-W^2).
$$

Here $R\ge m/(k-1)$ and $(W-k)/(k-1)\ge1$. This proves (2).

## Cancellation and the limit

Divide the last $L$ prices by $1+\delta$. They are now affordable
from every capital under $Q$. Therefore

$$
 H\le(1+\delta)(L+\min(K_W,E_L)).
$$

Combine with (1) and (2). Whenever $m\ge L+2W^2$, the entire
cost of this rescaling is covered, giving

$$
         E_{m+L}\le\min(K_W,E_L)+W^4/(2L). \tag{3}
$$

At fixed $W$, let $m$ tend to infinity and then $L$ tend to
infinity. Together with the prepending argument this gives
$E_n\to K_W$. Holding $L=n$ fixed in (3) and sending $m$ to
infinity gives $K_W\le E_n+W^4/(2n)$. Conversely for total
length $n\ge4W^2$ take $L=\lfloor n/4\rfloor\ge n/8$.
Thus, writing $\kappa_W=K_W/W^2$,

$$
 -\frac{W^2}{2n}\le\theta(n,W)-\kappa_W\le\frac{4W^2}{n}.
 \tag{4}
$$

For any fixed $T\ge4$ set $n=\lceil TW^2\rceil$. By
[ER53](scaling.md), $\theta(n,W)$ then tends to
$g(T)=\sqrt T/F(1/\sqrt T)-T$. By (4) the limsup and liminf of
$\kappa_W$ differ by at most $4.5/T$ for every such $T$.
They coincide. Call the limit $\kappa$. Now (4) proves the
joint limit, and [ER60](long-horizon.md) gives the numerical
interval. Finally $g(T)=\kappa+O(1/T)$ gives the expansion by
inverting $F(a)=a/(1+a^2g(1/a^2))$.

In particular [ER56](scaling-upper.md) can approximate $\kappa$
to arbitrary accuracy in principle. First choose $T$ to control
(4), then approximate the positive value $F(1/\sqrt T)$ with
certified upper and lower bounds.

## What remains

For each width, is $K_W$ attained at some finite length?
A sharper question asks whether some absolute $C$ suffices
for all $W$ with length at most $CW^2$. That would give a
one-sided bound on $g(T)$ for all $T>C$ by prepending.
