# Can finite games certify the limiting curve?

[ER53](scaling.md) · [Exact finite games](wagers.md) · [Arithmetic checks](check_smoothing.py)

**ER56.** Yes. Below is a family of explicit upper bounds on
$F(a)$ that converges from above along suitable parameters.
Combined with [the lower bounds](scaling.md#identifying-the-limit),
it gives a terminating approximation algorithm for positive
rational $a$. The estimates are deliberately conservative. The
cost of using them for even two decimals can be prohibitive.

## Finite inequality

Take a coarse game of $n$ ticks and width $W$. Choose positive
integers $h,R,K$ and nonnegative integer $d$. Write

$$
 \begin{aligned}
 H&=h+R,\qquad U=W-2H>K,\qquad T=n+d,\qquad L=n/(d+1),\\
 C&=\max\{L/R,\ (2LW/h^2)(1+R/3)\}.
 \end{aligned}
$$

Then

$$
 F(U/\sqrt T)\ \le\
 \frac{\sqrt T}{n}
 \left[(1+H/K)n b(n,W)+2KL+CU\right]. \tag{1}
$$

The proof compares the dual cost at width $W$ to every betting
policy at width $mU$ and length $m^2T$, for any positive integer
$m$. There are three losses. We spread out the dual weights in
time, smooth the capital value functions in space, and allow a
short initial climb away from the lower boundary.

## Spreading the weights

Use optimal dual weights of sum $n$ from [ER55](wagers.md).
Insert them in a length-$T$ schedule with zeros outside, starting
at offsets $0,\ldots,d$, then average these schedules. The new
weights $\lambda_j$ sum to $n$ and are bounded by $L$. For each
offset the maximum weighted payoff at capital one is $n b(n,W)$.
Indeed trailing zeros have no value and leading zeros cannot
improve a concave continuation value because zero is a legal
stake. Concavity follows from the decreasing slopes in ER55.
Averaging the objectives before maximizing gives a value at
most $n b(n,W)$.

Let $V_j(x)$ be the coarse continuation value just before tick
$j$, linearly interpolated between integer capitals on $[0,W]$,
and $V_{T+1}=0$. It is concave, nonnegative and zero at the
endpoints. It is $LW$-Lipschitz since
$V_j(k)\le L k(W-k)$. To see the latter, the expected sum of
squared stakes equals the increase in expected squared capital.
Final capital squared is at most $W$ times final capital, and
integer stakes obey $r\le r^2$.

For every real $x$ where the integer stake $r$ fits,

$$
 V_j(x)\ge \lambda_j r+
       \tfrac12(V_{j+1}(x-r)+V_{j+1}(x+r)).
$$

Interpolation preserves this inequality since all shifts are
integers. Also $0\le V_j-V_{j+1}\le LW$ by the zero stake and
concavity of the continuation.

## Smoothing in space

Average every $V_j$ against the triangular probability density
$(h-|z|)_+/h^2$, obtaining $\phi_j$ on $[h,W-h]$.
The preceding stake inequality holds for $\phi$ throughout
$[H,W-H]$ for $r\le R$. Put $B=2LW/h^2$.

* The second derivative $\phi_j''$ is $B$-Lipschitz. It is a sum
  of translates of the triangular density weighted by the jumps
  in slope of $V_j$. The absolute jumps sum to at most $2LW$.
* $|\phi_j''-\phi_{j+1}''|\le 2B$. Indeed the second derivative
  of a triangular average is the centered second difference of
  the original function with spacing $h$, divided by $h^2$.
  Use $|V_j-V_{j+1}|\le LW$ at the three points.

Derivatives at the edges of the smoothed interval can be taken
one-sided. The estimates apply up to those edges.

## Paying for a fine step

At fine capital $y$ use $x=H+y/m$. Split coarse tick $j$ into
$m^2$ ticks of the **same** weight $\lambda_j$. At the start of
subtick $\ell=0,\ldots,m^2-1$ put

$$
 P=m^2\psi(x),\qquad
 \psi=(1-\ell/m^2)\phi_j+(\ell/m^2)\phi_{j+1}.
$$

Write $\psi_+$ for the next interpolation, including the
coarse boundary. At unchanged capital the potential drops by
$D=\phi_j(x)-\phi_{j+1}(x)\ge0$. After a fair stake $r$ it drops
in expectation by at least

$$
 D-\frac{r^2}2\psi_+''(x)-\frac{Br^3}{6m}.
$$

This is Taylor's inequality for the symmetric average, using
the Lipschitz bound on the second derivative. For $r\le R$,
the smoothed coarse inequality and the same Taylor bound give

$$
 D\ge\lambda_j r+\frac{r^2}2\phi_{j+1}''(x)-\frac{Br^3}6 .
$$

Combining, the expected fine drop is at least $\lambda_j r-Cr^2$.
For $r>R$ the drop is nonnegative by concavity and $D\ge0$,
and $\lambda_j r\le (L/R)r^2$. Thus the same inequality holds
for **every** stake. The error is charged to squared stakes,
whose total expectation is at most $mU$ from starting capital
one. A per-tick constant error would grow too fast.

## Removing the boundary offset

The shift by $H$ would make the potential at capital one too
large. Wait until the fine game first reaches capital at least
$mK$, or ends, whichever comes first. Let $Y$ be capital then.
We have $\mathbb E Y=1$ by bounded stopping and $Y\le2mK$
since no stake can exceed current capital. Up to that stop
the expected weighted reward is bounded by
$L(\mathbb E Y^2-1)\le2LmK$. This includes the crossing tick.

The probability of reaching the threshold is at most $1/(mK)$.
Upon reaching it the remaining potential is at most
$m^2 V_1(1)(H+Y/m)$, since all coarse values decrease with
time and the initial slope bounds $V_1$ from above. The
smoothing kernel has mean zero. Taking expectations, the entry
cost is at most $m V_1(1)(1+H/K)$. The potential is nonnegative
at the end.

Fine weights sum to $m^2n$. Summing the three costs and dividing
by $m$ gives

$$
 mn\, b(m^2T,mU)
 \le 2LK+(1+H/K)n b(n,W)+CU .
$$

Let $m$ grow and apply ER53 to get (1).

## A terminating pair of bounds

For fixed $a>0$ take large integers $W$ and

$$
 h=\lceil W^{3/4}\rceil,\quad R=\lceil W^{1/5}\rceil,\quad
 K=\lceil W^{7/8}\rceil,\quad T=\lfloor U^2/a^2\rfloor,\quad
 d=\lceil T W^{-1/16}\rceil,\quad n=T-d.
$$

Eventually all constraints hold. Since $U/\sqrt T\ge a$,
monotonicity makes (1) an upper bound at $a$. We have
$H/K=o(1)$, $L=O(W^{1/16})$, $KL=o(W)$ and $C=o(1)$.
Also $W/\sqrt n\to a$ and $T/n\to1$, so the right side tends
to $F(a)$ by the common limit theorem.

For a lower bound take the same $W$, choose
$\delta=1/\lceil\sqrt W\rceil$ and
$n_-=\lfloor W^2/(a^2(1-\delta))\rfloor+1$.
The corresponding term of [ER53 equation (1)](scaling.md)
tends to $F(a)$ as well. For rational $a$, all integer choices
can be made with integer powers and comparisons. Rational linear
programming and outward bounds on square roots suffice to check
a desired interval width. This is an effective existence result.
Finding much faster bounds is an open computational problem.
