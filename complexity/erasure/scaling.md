# The square-root limit exists

[Betting equivalence](wagers.md) · [Finite-time upper bound](critical-width.md) · [Checks](check_wagers.py)

**ER53.** In the free-program reversible last-bit model, for
every real $a>0$ there is a common limit

$$
            \sqrt n\, b(n,W_n)\longrightarrow F(a)
            \qquad\text{whenever }W_n/\sqrt n\longrightarrow a.
$$

Here $b$ is twice the optimal guaranteed success probability
minus one. The function $F$ is continuous, nondecreasing and
satisfies

$$
 0<F(a)\le a-\frac a\pi e^{-\pi^2/(2a^2)}<a,\qquad
 F(a)\sim a\ (a\downarrow0),\qquad
 F(a)\sim\sqrt{2\ln a}\ (a\to\infty).
$$

An exact variational value is

$$
 F(a)=\sup_{\substack{n,W\in\mathbb N,\ W\ge2,\ 0<\delta<1\\
 W<a\sqrt{(1-\delta)n}}}
 \sqrt{(1-\delta)n}\,b(n,W)
 \left(1-\frac{1}{\delta^2 n}\right)_+ . \tag{1}
$$

One can use rational $\delta$ and [finite rational linear
programs](wagers.md#an-exact-finite-computation). This gives
lower approximations. [ER56](scaling-upper.md) supplies separate finite upper bounds
with a convergent gap. A closed form remains open.

## Why scaling time is delicate

An integer betting strategy can be enlarged by changing each
wager into a walk. Its exit time fluctuates. The guarantee we
need is the smallest expected stake at **any one time**. A
comparison of totals would not suffice. We arrange that the
clock is independent of the old strategy, including when it
chooses to do nothing.

Fix integers $m\ge1$, $W\ge2$, and $0<\delta<1$. For every
positive integer $N\le(1-\delta)nm^2$,

$$
 b(N,mW)\ge \frac{b(n,W)}{m}
                \left(1-\frac1{\delta^2 n}\right)_+. \tag{2}
$$

Use [ER55](wagers.md) and first start the enlarged player at
capital $m$. To simulate a small wager $r$ at capital $k$,
start at $mk$ and keep betting $r$ until the signed count of
steps reaches $+m$ or $-m$. The new capital is $m(k\pm r)$.
Every intermediate wager is legal since the next position is
between those two endpoints. For $r=0$ use exactly the same
clock with independent internal coins. At every exit simulate
the next step of the old strategy using the sign just obtained.

By reflection the exit sign is fair and independent of duration.
Durations are independent copies of the exit time $T$ of a
simple symmetric walk from zero to $\{\pm m\}$. Thus the entire
clock can be sampled independently of the simulated small game.
For completeness the mean from position $i$ is $m^2-i^2$,
and the variance from zero is $2m^2(m^2-1)/3$. The mean solves
the first-step equation with boundary zero. For the second
moment substitute

$$
       s_i=(m^2-i^2)(5m^2-i^2-2)/3
$$

into $s_i=2(m^2-i^2)-1+(s_{i-1}+s_{i+1})/2$. Both moments
are finite by the geometric tail from taking blocks of $2m$
steps in one direction.

The chance that the $n$ simulated steps finish before tick $N$
is at most $1/(\delta^2 n)$ by Chebyshev. At any given tick
before completion, conditioning on the clock selects an old
tick independently of its stake. The expected stake is therefore
at least $b(n,W)$ times the survival probability.

We actually start with one coin. Bet one until reaching zero
or $m$, then begin the simulation on success. Success probability
is $1/m$ by the linear hitting probability. Before this opening
walk finishes the stake is one, at least the target for a
successful simulation. Formally at tick $j$ the probability of
still playing the opening plus that of having succeeded earlier
is at least $1/m$. Conditional on an earlier success time the
fresh simulation has run for at most $N$ ticks. This proves (2).
At $m=1$ begin the simulation immediately.

## Putting a little time at the end

For $d\ge1$, mixing a strategy active only on the first $n$
ticks with one active only on the final $d$ ticks gives

$$
 b(n+d,W)\ge\frac{b(n,W)}{1+b(n,W)/b(d,W)}. \tag{3}
$$

Choose the mixture to give both intervals the same expected
stake. No reset is needed. The second strategy simply stakes
zero before its interval. For $W\ge\sqrt d$ and $W\ge2$,
$b(d,W)\ge c/\sqrt d$ with an absolute $c>0$ by [ER51](small-width.md),
using width $\max(2,\lfloor\sqrt d\rfloor)$ and its lower
bound with $k=8d$. Also $b(n,W)\le(W-1)/n$ by ER51. Hence if
$W/\sqrt n\to a$ and $d=o(n)$, this extension costs a vanishing
relative fraction.

## Identifying the limit

Denote the right side of (1) by $G(a)$. For any fixed admissible
triple set $m=\lceil\sqrt{N/((1-\delta)n)}\rceil$. Along any
sequence $W_N/\sqrt N\to a$ the strict width inequality gives
$mW\le W_N$ eventually. Monotonicity in width and (2) imply

$$
               \liminf_{N\to\infty}\sqrt N\,b(N,W_N)\ge G(a).
$$

Conversely take any sequence $W_n/\sqrt n\to a$. Put
$\delta=n^{-1/4}$ and, for large $n$, take

$$
 n'=\max\{n,\ \lfloor W_n^2/(a^2(1-\delta))\rfloor+1\}.
$$

Then $n'=n+o(n)$, the triple $(n',W_n,\delta)$ is admissible,
and the Chebyshev loss vanishes. Equation (3), or equality if
$n'=n$, shows
$G(a)\ge(1-o(1))\sqrt n\,b(n,W_n)$. This proves the limit and
(1). Strict admissibility and continuity in $\delta$ permit
rational approximations.

Monotonicity follows by increasing the number of states. For
continuity along $a_j\to a>0$, choose horizons $n_j\to\infty$
so large that the scaled answer at width $\lfloor a_j\sqrt{n_j}\rfloor$
differs from $F(a_j)$ by at most $1/j$. The common limit result
applies along this diagonal. [ER54](critical-width.md) gives
the strict upper bound, and ER51 gives positivity by taking
$k$ a sufficiently large multiple of $n$. For $a_j\downarrow0$
take the diagonal error $o(a_j)$ and widths tending to infinity.
ER51 gives the first equivalent. For $a_j\to\infty$ also choose
$n_j$ large enough that $\ln a_j=o(n_j)$. The second equivalent
follows from [ER52](threshold.md).

## Follow-up

**ER56.** Can finite computations give certified upper and
lower bounds on $F(a)$ with an explicit gap tending to zero?
In particular, what is $F(1)$ to two decimal places? The
supremum in (1) alone does not provide a stopping rule.
[ER56](scaling-upper.md) supplies one. [Plot the bounds](critical-curve.html) in a local browser. [ER58](unit-starts.md#next-question)
retains the numerical question.
