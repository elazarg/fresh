# How much does changing the wager buy?

[Plot bounds](critical-curve.html) · [Betting game](wagers.md) · [Scaling theorem](scaling.md) · [Checks](check_smoothing.py)

**ER57.** The critical curve satisfies the explicit bounds

$$
 \frac{a}{1+a^2/6}\ \le F(a)\le\
 \frac{a}{1+\frac{a^2}{4\pi^2}(1-e^{-2\pi^2/a^2})}.
$$

In particular $6/7\le F(1)<0.976$. The lower construction uses
only stakes zero and one. The upper bound covers arbitrary legal
integer stakes. For large $a$ use [ER52 and ER53](scaling.md)
instead. At small $a$ this pins down the order of the deficit,

$$
                         a-F(a)=\Theta(a^3).
$$

The earlier [finite-time dispersion estimate](critical-width.md)
only forced a correction exponentially small in $1/a^2$.

## Randomize when to start

Use unit stakes until absorption at $0$ or $W$, starting from
one. Let $\tau$ be this duration. Write $u_0=1$ and
$u_t=\sum_{j=1}^t\Pr(\tau=j)u_{t-j}$. The $u_t$ are the
probabilities of renewals at time $t$ in a sequence of independent
runs. There is exactly one last renewal before each tick, so

$$
                  \sum_{j=0}^t u_j\Pr(\tau>t-j)=1.
$$

Choose a **single** starting delay $j$ from $0,\ldots,n-1$
with probabilities proportional to $u_j$. No reset is allowed
or needed. The expected stake at every tick is exactly
$1/\sum_{j<n}u_j$.

To bound the denominator let $M=W-1$. For $0<z<1$ set
$z=1/\cosh\theta$ and $G(z)=\mathbb E z^\tau$.
Solving the first-step recurrence with boundary values one gives
$G(z)=\cosh((W/2-1)\theta)/\cosh(W\theta/2)$.
Consequently

$$
 \sum_{t\ge0} u_t z^t=\frac{1}{1-G(z)}
 =\frac12+\frac{1+z}{2M}
             \sum_{j=0}^{M-1}\frac{1}{1-z\cos(2\pi j/M)} .
$$

To check the second equality, the hyperbolic ratio gives
$(1+\coth(\theta/2)\coth(M\theta/2))/2$.
Expand $1/(1-z\cos x)$ as
$\coth\theta\,(1+2\sum_{\ell\ge1}e^{-\ell\theta}\cos(\ell x))$
by geometric summation and average over the $M$ angles.

Write $c_j=\cos(2\pi j/M)$. Summing coefficients through $n-1$
gives

$$
   \sum_{t<n}u_t=1+\frac{n-1}{M}+
    \frac1M\sum_{j=1}^{M-1}
         \frac{1+c_j}{2(1-c_j)}(1-c_j^{n-1}).
$$

Discarding the subtracted powers on positive modes and bounding
the extra terms on negative modes by one in total gives at most
$n/M+M/6+2$. Indeed the sum without powers divided by $M$ is
$(M-1)(M-2)/(6M)$, using
$\sum_{j=1}^{M-1}\csc^2(\pi j/M)=(M^2-1)/3$.
The last identity follows by differentiating the log derivative
of the sine product for $\sin(Mx)$ and sending $x$ to zero.
Taking $W/\sqrt n\to a$ gives the lower bound.

## Making later ticks more expensive

Assume $W\ge5$. Write $d=1-\cos(2\pi/W)$, $\rho=1-d$,
$h(k)=k(W-k)$, $g(k)=(1-\cos(2\pi k/W))/d$.
Use a terminal upper bound $h-g/2$ in the backward game.
This is nonnegative since
$g(k)\le\min(k,W-k)^2\le h(k)$ by the sine addition formula.

Given continuation bound $h-cg$ with $0\le c\le1/2$, assign
the current tick weight $1+c$. The preceding value is at most
$h-\rho c g$. In fact, putting $x=\cos(2\pi k/W)$, the amount
by which this proposed bound exceeds the average continuation
at $k\pm r$ is

$$
            r^2+c(1-x+xg(r)).
$$

For $r=0$ this is nonnegative. For $r=1$ it equals $1+c$.
For $r\ge2$ use $0\le g(r)\le r^2$ to bound it below by
$r^2+c(2-r^2)\ge(1+c)r$. This proves the backward inequality
for every legal stake.

Starting with $c=1/2$ and multiplying by $\rho$ each step,
the weights sum to $n+(1-\rho^n)/(2d)$. The starting value
at one is at most $W-1-\rho^n/2$. The ratio bounds $b(n,W)$
from above. Use $W^2d\to2\pi^2$ for the claimed limit.

## Next question

**ER58.** What is $F(1)$ to two decimal places? Can a sequence
of explicitly weighted strategies and dual functions get there
with moderate finite computations? [ER56](scaling-upper.md)
proves that a terminating method exists.

[ER59](curve-certificate.md) now gives a verified interval
of width 0.001226. It still contains 0.915.
