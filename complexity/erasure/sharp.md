# The critical coefficient for regularly spaced trits

**ER38.** Use the [two tasks and free random program](envelope.md).
Write $\ell(t)=\ln\ln(e^e+t)$, $F(t)=\sqrt{t\ell(t)}$. Let
$t$ count bits and $k$ the trits seen at the same cut. Suppose

$$
k=A F(t)+O(1)
$$

at all cuts for sufficiently large $t$, with uniform constants. In particular
this covers $K(t)=\lfloor A F(t)\rfloor$ through each bit. Any
additional trits after the last bit can run separately by ER15.
Let $v=p(1-p)\ln^2((1-p)/p)$ and let $a_+>0$ be the singleton
trit drift in [ER39](coefficient.md). Put

$$
A_*=\frac{\sqrt{2v}}{a_+}.
$$

* For $A>A_*$ bounded excess memory suffices.
* For $A<A_*$ the excess grows at least as $\ln\ln n$ by ER39.

Thus the infimum coefficient allowing bounded excess is exactly
$A_*$. At equality [ER40](endpoint.md) proves divergence and
[ER41](integral.md) gives order $(\ln\ln n)^{3/2}$. The upper bound here uses
regular supply. [ER37](envelope.md#a-scale-sum-for-arbitrary-schedules)
allows arbitrary schedules with a loss in constants.

At quarter error on both jobs, $21.640936365<A_*<21.640936366$.
The two trit drifts have different magnitudes. In the upper
bound we can afford to use only the weaker of the two in the
tail estimates. The lower bound explains why the stronger one
cannot replace it.

## Tracking the distance that can still be corrected

Use the construction of the [single-register lemma](bridge.md)
with a different potential. The idea is to measure how likely
a fluctuation is to use up the remaining trit drift. The
Gaussian exponent in that estimate has to retain its coefficient.

Choose constants

$$
0<a<a_+,\qquad w>v,\qquad
r=\frac{(aA)^2}{2w}>1 .
$$

At a cut with $t$ bits and $k$ trits let $b=ak$. For a slot
of mass $m$ write $Z=\ln(m/m_0)$, where $m_0$ is the reference
mass at that cut, the exponential of the remaining linear cost
divided by the main width $\lceil e^{nc+k_{\rm total}d}\rceil$.
Start with the uniform terminal law. All estimates proceed
backwards. Expectations are sums with the active masses.

For each sign $\sigma=\pm1$, put

$$
y_\sigma=\frac{b-\sigma Z}{\sqrt t},\qquad
f(y)=
\begin{cases}
e^{-y^2/(2w)}&y\ge1,\\
e^{(1/2-y)/w}&y<1,
\end{cases}
\qquad V=\mathbb E\sum_\sigma f(y_\sigma).
$$

The exponential continuation permits overshoots on either side.
It has the same value and derivative at the join. A useful
feature of the Gaussian part is

$$
y f'(y)+v f''(y)
=\left(-v/w-(1-v/w)y^2/w\right)f(y),\qquad y>1 .
\tag{1}
$$

The first term on the left comes from reading one bit backwards,
so the denominator decreases from $\sqrt t$ to $\sqrt{t-1}$.
The second comes from the variance of the bit score.

## The rules and estimates to maintain

Use the [ideal steps](bridge.md#ideal-rule-for-one-tick).
At trits give pair sheets to the top quarter of active mass
in order of $Z$ and singleton sheets to the rest. Their
respective mean increments $X$ in $Z$ are $-3a_+$ and $a_+$.
On bits let $y=(b-|Z|)/\sqrt t$. For $y\le2$ prescribe drift

$$
u=-\operatorname{sgn}(Z)\frac{M(1+(-y)_+)}{\sqrt t}
$$

with a large fixed $M$. On $y>2$ use a common compensating
drift so $\mathbb E u=0$. As in the single-register lemma,
choose the binary error $q$ near $p$ with
$\ln 2+q\ln q+(1-q)\ln(1-q)=c+u$.
All ideal increments are bounded by a fixed $H$ by restricting
$q$ to a compact neighborhood of $p$ inside $(0,1/2)$.

Freeze after every backwards step outside $|Z|\le\gamma t$,
where $\gamma>0$ is sufficiently small after $M$ is chosen.
The drift on the outer region is then small enough for $q$ to
exist. We work above a fixed large $t_0$. We maintain active
mass at least $1/2$, absolute unnormalized mean at most $1/2$,
and the estimates below. All constants are independent of the
horizon.

Choose a small $\lambda>0$ with the following exponents

$$
1<r_2=\frac{(aA-2\lambda)^2}{2w}
 <r_1=\frac{(aA-\lambda)^2}{2w}<r ,
\qquad 2\lambda<aA .
$$

Choose $r_2<s<s'<r_1$. We will have

$$
V\le e^{-s\ell(t)},\qquad
\mathbb E Z^2\le 2\delta^2 F(t)^2
\tag{2}
$$

for a small fixed $\delta$ proportional to $\lambda$. Take
$\delta=\lambda/10$. The second bound makes each tail beyond
$\lambda F(t)$ smaller than a quarter of active mass. Thus
on these tails the trit drift points inward with magnitude at
least $a_+$. The first bound makes the mass of $y\le2$ small
and gives, since $(1+(-y)_+)^2\le C f(y)$ there,

$$
|u_{\rm center}|\le C V/\sqrt t,\qquad
\mathbb E u^2\le C V/t.
\tag{3}
$$

The compensation therefore exists. The total excess binary error
at a step is at most $C V/t$ before rounding, by the Taylor
estimate in [the bit rule](bridge.md#ideal-rule-for-one-tick).
We next verify the estimates simultaneously.

## One-step inequalities for the potential

Write primes for the next backwards cut. For some $c_0>0$ the
inequalities are

$$
\begin{aligned}
V'&\le (1-c_0/t)V+C t^{-1}e^{-s'\ell(t)}
  &&\text{on bits},\\
V'&\le V+C t^{-1/2}e^{-s'\ell(t)}
  &&\text{on trits}.
\end{aligned}
\tag{4}
$$

Here and below exponentially small rounding errors are absorbed
in the additive terms. Freezing only decreases the potential.

**Bits.** Fix a sign and write $x=y_\sigma$. The new argument is
$x'=(x\sqrt t-\sigma X)/\sqrt{t-1}$.

* If $x\le2$, then $\sigma Z=|Z|$ and the bit rule pushes
  $x$ up. The logarithm of $f$ is concave, with slope
  $-\max(1,x)/w$. Thus the ratio of the new to old value
  is bounded by the exponential of this slope times $x'-x$.
  The mean change in argument is at least
  $(M-1)(1+(-x)_+)/t$ for large $t$. Its random part is bounded
  by $C H/\sqrt t$. The centered exponential moment contributes
  a factor at most $e^{C_H/t}$, by Taylor expansion. Taking
  $M$ large gives a factor at most $1-c_0/t$.
* If $2<x\le (aA-\lambda)\sqrt{\ell(t)}-1$, the opposite
  argument is larger than two. Thus the drift is the central
  compensation, $o(1/\sqrt t)$. The second moment of $X$ is
  $v+O(|u_{\rm center}|)$. Taylor expansion gives
  $f(x)+(xf'(x)+v f''(x))/(2t)+o(f(x)/t)$ in conditional
  expectation. The error is uniform since derivatives through
  order three divided by $f$ grow at most polynomially in
  $\sqrt{\ell(t)}$ here, and $V\le e^{-s\ell(t)}$.
  Apply (1).
* For larger $x$ the contribution is at most
  $f(x)+C t^{-1} e^{-s'\ell(t)}$ in expectation.
  Indeed $|x'-x|\le C/\sqrt t$ on the active wall, and
  $|\mathbb E(x'-x)|\le C(1+x)/t$ even when the opposite
  argument is in the steering region, by the formula for $u$.
  Taylor's bound uses only a fixed polynomial in $1+x$ times
  $f(x)$, bounded by $C e^{-s'\ell(t)}$ since $s'<r_1$.
  This bound also covers subtracting $c_0 f(x)/t$.

**Trits.** Now $x'=x+(-a-\sigma X)/\sqrt t$. If
$\sigma Z\ge\lambda F(t)$ the mean change is at least
$(a_+-a)/\sqrt t$. Use the tangent to $\ln f$ again.
The absolute slope is between $1/w$ and $C(1+\sqrt{\ell(t)})$.
The negative linear term dominates the centered exponential
moment cost of order slope squared divided by $t$. Hence this
term does not increase in expectation. Otherwise
$x\ge(aA-\lambda)\sqrt{\ell(t)}-O(1/\sqrt t)$, and the
first derivative bound gives the stated additive error.

## Closing the two bounds

First, under the assumptions so far, (4) gives the stronger
$V\le C e^{-s'\ell(t)}$. In reverse from a horizon to bit $t$,
an addition at bit count $u\ge t$ is multiplied by at most
$C(t/u)^{c_0}$ from the intervening bits. On each interval
$[2^j t,2^{j+1}t)$ the sums of $1/u$ over bits and $1/\sqrt u$
over trits are respectively $O(1)$ and $O(\sqrt{\ell(2^{j+1}t)})$.
To allow the latter factor, use (4) with any exponent strictly
between $s'$ and $r_1$, then absorb the square root into the
exponent gap. The resulting geometric series converges.
The terminal value $2f(b/\sqrt n)$ meets the stronger bound too.

It remains to justify using the correct trit drift on both tails.
By monotonicity of $f$, the first bound in (2) implies

$$
\mathbb E[Z^2{\bf1}_{|Z|>2\lambda F(t)}]=o(F(t)^2).
\tag{5}
$$

Indeed up to $|Z|=b$ the ratio of $Z^2/F(t)^2$ to the larger
potential term is at most $C\exp((r_2+o(1))\ell(t))$ there.
Beyond $b$ use the exponential continuation. Now $r_2<s$.

Put $Q=\mathbb E Z^2$. On bits $Q'\le Q+C$. To see the
drift sign in $\mathbb E Zu$, subtract from $Z$ its conditional
mean over $y>2$. The central contribution vanishes and both
outer contributions are nonpositive. On trits,

$$
Q'\le Q-c_2\mathbb E |Z|+C
$$

for some fixed $c_2>0$. Indeed the signed drift times $Z$
averages to a negative constant times the difference of the
top and bottom conditional means, times the active mass.
The difference bounds the conditional mean absolute distance
to the split point, hence at least half the mean absolute
distance to the mean. Use the bound on the active mean.
These estimates include the bounded second moments of $X$.

When $Q\ge\delta^2 F(t)^2/2$, equation (5) implies
$\mathbb E |Z|\ge\delta^2 F(t)/(6\lambda)$ for large $t$.
We detail the induction because one bit alone need not decrease
the variance. Check $Q\le\delta^2 F(t)^2$ just after each
backwards trit step. Between these checkpoints there are
$O(\sqrt{t/\ell(t)})$ bits, by the bounded discrepancy in
$k=A F(t)+O(1)$ and the derivative of $F$. The same bound
holds from the terminal cut to the first checkpoint and for a
truncated final interval above $t_0$. Over such a gap the growth
of $Q$ is $o(F(t))$, and the decrease of the checkpoint bound
is at most $C_A\delta^2 F(t)$, with a constant depending also
on the discrepancy bound. Choose $\lambda$ small enough that
$c_2/(6\lambda)>2C_A$. Thus the next trit restores the bound
if $Q$ is above half the threshold. If it is below half,
bounded growth at this step suffices. Between checkpoints
the factor two in (2) covers the gap. Starting at $Q=0$,
these arguments exclude a first failure of either bound.

## Finite slots, frozen paths and correction

For clarity the construction uses the same [whole-slot
procedure](bridge.md#realizing-the-rule-with-whole-slots).
Here $m_0\le e^{-ct}$, $|Z|\le\gamma t$, and one can take
intervals of length $e^{-ct/8}$, splitting also at each change
of rule. All ratios are uniformly Lipschitz within the pieces.
For sufficiently small $\gamma$ the errors are $O(e^{-c_3 t})$
for some $c_3>0$. This includes the first two moments, the
potential tests and the exponential test below. The former
tests and their Lipschitz constants grow at most as
$\exp(O(\sqrt t))$ on the wall. Use a small fixed exponent
for the last test.

Specifically put $W=\mathbb E\exp(\tau(|Z|-\gamma t))$.
On $|Z|>\gamma t/2$ the inward drift is at least $M\gamma/3$
on bits for large $t$, and at least $a_+$ on trits. The wall
retreats by $\gamma$ on bits and zero on trits. With $M>6$
and small enough $\tau>0$, bounded increments give a multiplier
strictly below one. On the complement the new contribution is
exponentially small. Thus $W'\le(1-\zeta)W+C e^{-c_4t}$ even
before freezing. The newly frozen mass is at most $C'e^{-c_5 t}$
by iteration from the terminal cut. Removing it changes the
unnormalized mean by at most $O(t e^{-c_5 t})$.
The ideal mean change is zero. Rounding and freezing losses
are summable and arbitrarily small for large $t_0$, maintaining
the asserted bounds on mass and mean by induction.

There are $O(t)$ earlier ticks for a newly frozen slot, so
even charging its full error there is summable. By (2)–(3)
the remaining bit excesses have sum at most

$$
C\sum_{t>t_0}\frac{1}{t(\ln t)^s},
$$

whose tail tends to zero since $s>1$. As in the
[single-register lemma](bridge.md#hard-cutoff-and-closure),
one independent exact correction now suffices. Store the bounded
initial segment literally and sample the starting slot law
independently. This proves the upper bound. $\square$
