# Attaining the integral cost

This proves the upper half of [ER41 and ER42](integral.md).
Assume throughout

$$
b=a_+ k=\sqrt{2vt L(t)}+O(h(t)),\qquad
L(t)=\ell(t)+\alpha\ln\ell(t),\qquad
h(t)=\sqrt{t/\ell(t)},\quad F(t)=\sqrt{t\ell(t)} .
$$

Here $\ell(t)=\ln\ln(e^e+t)$ and $\alpha$ is fixed.
We construct a reversible machine with excess $O(1+I_n)$,
where $I_n=\int_{t_0}^n\sqrt{\ell(t)}e^{-L(t)}\,dt/t$.

The proof uses three estimates for the same slot distribution.
A coarse tail estimate keeps steering feasible. A bound on the
central part locates where the trit rule changes direction.
A final Gaussian tail integral pays for all the steering.

## The register

Use [the ER38 register](sharp.md#the-rules-and-estimates-to-maintain)
with the following choices. As there, $Z$ is the logarithm of the ratio
of slot mass to reference mass, and $\mathbb E$ sums over active slots weighted by
their masses. Normalize the two distances by

$$
y_\sigma=(b-\sigma Z)/\sqrt{vt},\qquad
y=\min_{\sigma=\pm1} y_\sigma .
$$

Give the heaviest quarter of active mass the pair sheets,
the rest singletons. Their mean increments in $Z$ under the
ideal trit step are $-3a_+$ and $a_+$. On bits prescribe
mean increment
$u=-\operatorname{sgn}(Z) M(1+(-y)_+)/\sqrt t$ when $y\le2$.
Use one compensating value $u_c$ on the remaining central
region so that $\mathbb E u=0$. Choose the binary error via
[the inverse rate rule](bridge.md#ideal-rule-for-one-tick).
Fix $M$ large enough below and freeze beyond $|Z|=\gamma t$
for sufficiently small $\gamma$.

We work backwards above a fixed sufficiently large $t_0$
from the uniform terminal law. As before we maintain active
mass at least $1/2$ and absolute unnormalized mean at most
$1/2$. All ideal estimates below allow an additional
$O(e^{-c t})$ rounding error at each tick with some $c>0$.
The [whole-slot construction](sharp.md#finite-slots-frozen-paths-and-correction)
applies directly. The exponential tests below and their
Lipschitz constants grow at most as $e^{O(\sqrt t)}$ on
the wall. Clipping introduces only corners. Freezing reduces
the nonnegative moments in the estimates.

We use two spacing consequences of the schedule. The number
of trits at any one bit count is $O(h(t))$, and every gap
between consecutive trits has $O(h(t))$ bits. The same gap
bound holds at the ends of the treated range. Indeed the
derivative of $\sqrt{2vtL(t)}$ is comparable to $1/h(t)$
and changing $t$ by a sufficiently large constant times $h(t)$
increases the main term by more than the two discrepancy bounds.
The total number of trits up to bit count $t$ is $O(F(t))$.

## First estimate · the rare states

Set $w=11/10$ and let $f_0$ be $e^{-x^2/(2w)}$ for $x\ge1$,
continued for $x<1$ by the exponential $e^{(1/2-x)/w}$.
For **any** sufficiently small fixed $\varepsilon>0$ we have,
with a constant $\rho>0$ depending on $\varepsilon$,

$$
V_0=\mathbb E\sum_\sigma f_0(y_\sigma)\le e^{-s\ell(t)},
\quad s>1/2,\qquad
\mathbb E\left[(1+|Z|/F(t))^2
{\bf1}_{|Z|>\varepsilon F(t)}\right]\le C e^{-\rho\ell(t)}.
\tag{1}
$$

Here are the details of adapting the [ER38 induction](sharp.md#closing-the-two-bounds).
Write $z=\sqrt{2v}$ and take $\lambda>0$ sufficiently small
with $2\lambda<\varepsilon$. Use
$r_i=(z-i\lambda)^2/(2vw)$ for $i=1,2$ and choose
$1/2<r_2<s<s'<r_1$. Assume the $V_0$ bound and
$\mathbb E Z^2\le2(\lambda/10)^2 F(t)^2$ up to the current
tick. These hypotheses give the two tail directions outside
$\lambda F(t)$ and
$|u_c|\le C V_0/\sqrt t$ since
$(1+(-y)_+)^2\le C f_0(y)$ on $y\le2$.

On bits the proof of [the one-step inequalities](sharp.md#one-step-inequalities-for-the-potential)
gives
$V_0'\le(1-c/t)V_0+C e^{-s'\ell}/t$.
In these normalized coordinates the Gaussian generator is
$xf_0'+f_0''=(-1/w-(1-1/w)x^2/w)f_0$.
On $x\le2$ use the concave log tangent and take $M$
sufficiently large, as there. Central arguments with
$\sigma Z<\lambda F$ are at least
$((z-\lambda)/\sqrt v+o(1))\sqrt\ell$, sufficient for
the stated error with any exponent below $r_1$.

On a trit the beneficial drift of the distance on either
outer tail is now only **nonnegative**, since we use $a_+$
itself. For $\sigma Z\ge\lambda F$ bounded increments and
Taylor give an increase at most
$C(1+\ell)f_0(y_\sigma)/t$ in conditional expectation.
In fact $y_\sigma\le C\sqrt\ell$ there, the first derivative
term is nonpositive, and the second derivative relative to
$f_0$ is bounded by $C(1+\ell)$ on the step interval. For
$\sigma Z<\lambda F$ use the first derivative bound. Thus

$$
V_0'\le(1+C(1+\ell)/t)V_0+C e^{-s'\ell}/\sqrt t .
$$

The extra multipliers have bounded product since
$\sum_{\rm trits}(1+\ell)/t<\infty$ by dyadic grouping.
As in ER38 the bit contraction sums the additions to
$O(e^{-s''\ell})$ for any $s<s''<s'$, absorbing factors of
$\sqrt\ell$ from counting trits. This gives the first bound
strictly and the second follows already beyond $2\lambda F$
by the exponential gap $s-r_2$ and the continuation of $f_0$.

For clarity, the variance induction in ER38 uses only the
sign of $\mathbb E Zu$ on bits and the rank split on trits.
They still give $Q'\le Q+C$ on bits and
$Q'\le Q-c_2\mathbb E|Z|+C$ on trits for $Q=\mathbb E Z^2$.
When $Q\ge(\lambda/10)^2 F^2/2$, the bound beyond $2\lambda F$
gives $\mathbb E|Z|\ge(\lambda/10)^2F/(6\lambda)$.
The bound $Q\le(\lambda/10)^2 F^2$ immediately after a
backwards trit step is therefore restored at the next one.
Over the intervening $O(h)$ bits the bound decreases by at
most $C(\lambda/10)^2 F$, and $Q$ grows by $O(h)=o(F)$.
Choose $\lambda$ small enough, using the fixed spacing constant,
then $t_0$ large. This proves the induction with the factor
two between checkpoints. The [freezing estimate of ER38](sharp.md#finite-slots-frozen-paths-and-correction)
is unchanged because it uses drift of $Z$ itself, rather than
drift of the distance to $b$. It gives exponentially small new
frozen mass and closes the active mass and mean assumptions.

## Second estimate · the position of the trit split

We need the trit rule to point inward already beyond $C h(t)$.
Let $R=\varepsilon F(t)$ and $\theta=\xi/h(t)$ with small
constants chosen below. Put $Z_R=\max(-R,\min(Z,R))$ and

$$
U=\mathbb E\cosh(\theta Z_R).
$$

We claim $U=O(1)$. In choosing constants, first take
$\varepsilon$ small for the spacing estimates below, then
apply (1) for that choice, then take $\xi$ small enough
that $\xi\varepsilon<\rho/2$. The conditional mean of
$\theta Z_R$ has magnitude at most one for large $t$, by
(1) and the active mean bound, since $\theta F=\xi\ell$.

On each trit the [rank contraction](transport.md#contraction-for-the-ideal-split)
applies to $Z_R$ with slope $\theta$. Its proof only needs
the scaled conditional mean to have magnitude at most one.
The ordering is preserved, breaking clipping ties by the
original order. Starting inside the clip, clipping after the
step can only lower the test. Starting outside, the difference
between stepping from the actual and clipped points and testing
after clipping is at most $C\theta\cosh(\theta R)$ per unit
mass, since the increments are bounded. By (1) this contributes
$O(\theta)$ in total. Thus for a fixed $\kappa>0$

$$
U'\le (1-\kappa\theta)U+C\theta .
\tag{2}
$$

On bits outside the old clip the new test cannot exceed the
old one because $\theta R=\xi\varepsilon\ell$ decreases
backwards. Inside the clip the drift is $u_c$ and the new
slope increases by at most $C\theta/t$. Ignoring the new
clip for this upper bound, Taylor expansion gives

$$
U'\le U\exp\left(C(\theta^2+\theta|u_c|+\theta R/t)\right)
       +O(e^{-ct}).
\tag{3}
$$

Across a gap of at most $C_0 h$ bits this exponent sums to
at most $C_1(\xi+\varepsilon+o(1))\theta$ since $Fh=t$.
Take $C_1(\xi+\varepsilon)<\kappa/4$. The slopes at both ends
of a gap have ratio $1+o(1)$. Iterating (2)–(3) from $U=1$
now proves the claim by induction using a sufficiently large
constant upper bound at the trit checkpoints. Consequently
each tail past $C_2h$ has less than a quarter of active mass
for large fixed $C_2$, since $\theta h=\xi$. The trit drift
therefore points inward on both these tails.

## Third estimate · pay only for steering

For $x\ge0$ let $f(x)=\int_x^\infty e^{-u^2/2}\,du$.
Continue it by $f(0)e^{-x/f(0)}$ for $x<0$. Put

$$
V=\mathbb E\sum_\sigma f(y_\sigma),\qquad
P_t=\mathbb E\left[(1+(-y)_+)^2{\bf1}_{y\le2}\right].
$$

We have $f\le C f_0$, since $1/f(0)=\sqrt{2/\pi}<1/w$.
On $x\ge0$, $xf'(x)+f''(x)=0$. The logarithm is concave
because $x f(x)\le e^{-x^2/2}$ by integrating $u e^{-u^2/2}$
on the tail. The continuation preserves the tangent at zero.

**Bits.** We claim

$$
V'\le V-cP_t/t+C V_0^2/t+C(1+\ell)^C/t^{3/2}.
\tag{4}
$$

For $x=y_\sigma\le2$ use the log tangent exactly as in ER38.
The magnitude of the slope is bounded above and bounded away
from zero on this region. The inward drift gives a multiplier
at most $1-c/t$ by choosing $M$ large. Since $f$ dominates
a constant times $(1+(-x)_+)^2$ there, this pays the negative
term in (4).

For $2<x\le 3b/\sqrt{vt}$ with the opposite argument above
two, use the generator identity. More explicitly, for
$x'=(x\sqrt t-\sigma X/\sqrt v)/\sqrt{t-1}$, the mean shift
is $x/(2t)+O((1+x)/t^2+|u_c|/\sqrt t)$ and the second
moment is $1/t+O((1+x^2)/t^2+|u_c|/t)$, using the smooth
binary law at drift zero. Derivatives through order three
are bounded on the step interval. The central drift term
has absolute expectation at most $C |u_c|V_0/\sqrt t$
since $|f'|\le C f_0$. Apply (1) and the bound on $u_c$.

If the opposite argument is at most two, then
$x\ge 2b/\sqrt{vt}-2$. The corresponding contribution to
the increase is at most $C e^{-3\ell}/t$ for large $t$.
Indeed the absolute first derivative term uses
$|\mathbb E(x'-x)|\le C(1+x)/t$, and the second-order term
uses $|x'-x|\le C/\sqrt t$. The Gaussian factor at the left
endpoint of this range is $e^{-(4+o(1))\ell}$. This is a
summable error. In (4) it can be absorbed into $C V_0^2/t$
since one argument is always at most $b/\sqrt{vt}$ and the
active mass is at least half. These cases exhaust all arguments.

**Trits.** The bound is

$$
V'\le V+C e^{-L(t)}/\sqrt t+C/t.
\tag{5}
$$

For $\sigma Z\ge C_2 h$ the mean change of $y_\sigma$
is nonnegative. The second-order term is at most $C/t$
after integration, since $|f''|\le C(1+f_0)$ on the step
interval with the right side evaluated at the starting point.
Otherwise $y_\sigma\ge\sqrt{2L(t)}-C/\sqrt\ell$, so
$|f'|\le C e^{-L(t)}$ by the supply assumption on $b$
at the start of this note. This gives the other term in (5).

## From a sum of errors to a register

The bit remainders in (4) sum to a bounded amount since $2s>1$.
The sum of $1/t$ over trit steps is bounded as well. Grouping
the remaining additions in (5) over dyadic intervals of bit
counts gives $O(1+I_n)$ by the trit count and (2) of
[the integral bound](integral.md). Since $V$ is nonnegative
and its terminal value is bounded, telescoping gives

$$
\sum_{\rm bits} P_t/t\le C(1+I_n).
$$

On the steered slots the integral of $u^2$ is $M^2P_t/t$.
The central region has mass bounded below, so by Cauchy–Schwarz
its compensating drift adds at most a constant multiple of
this amount. The linear term in the binary error cancels by
$\mathbb E u=0$, leaving at most $C\mathbb E u^2\le C'P_t/t$
excess by Taylor expansion of the inverse rate rule. Rounding and frozen slots add only a
bounded sum even if every frozen path is charged at every
earlier tick. All bounds are uniform in the fixed input word.

Let $\epsilon_i$ be upper bounds on the base error excess
and $p_i$ the allowed errors. Give time $i$ an exact
correction with marginal probability
$\beta_i=\min(1,\epsilon_i/p_i)$. To limit worst-case memory,
lay intervals of lengths $\beta_i$ consecutively on a line.
Choose a uniform offset in $[0,1)$ and select intervals
containing that offset plus an integer, using half-open
intervals. The number selected is at most
$\lceil\sum_i\beta_i\rceil=O(1+I_n)$ on **every** tape.
Only finitely many offset intervals matter. Each selected
time uses its own four-state register as in ER38 and the tape
specifies which one. Its error becomes at most
$(1-\beta_i)(p_i+\epsilon_i)\le p_i$. The bounded initial
segment is stored literally. This proves the promised excess
in log width. $\square$
