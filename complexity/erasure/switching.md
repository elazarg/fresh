# The weaker direction can change

**ER47.** In the [heterogeneous register of ER45](portfolio.md)
the **only** regular supply condition required for its integral
conclusion is

$$
m(t)=\min(A,B)=G(t)+O(h(t)),\qquad G(t)=\sqrt{2tL(t)}
\tag{1}
$$

at all sufficiently late cuts, uniformly. The two sums need
no limiting proportions. Here $t$ is cumulative vector score
variance, $A,B$ the sums of available positive and negative
drift magnitudes and $h=\sqrt{t/\ell}$, $F=\sqrt{t\ell}$,
$\ell=\ln\ln(e^e+t)$. The notation $m(t)$ allows several
cuts with the same clock. Use the regular $L$ of ER43. Then

$$
1+D_T\asymp 1+\int_{t_0}^T\sqrt{\ell(t)}e^{-L(t)}\,dt/t .
$$

The lower bound needs only the upper inequality in (1).
For the upper bound use free random programs. The type lists
are still fixed and finite.

## Two tests on the same history

Apply [the lower test](portfolio.md#scores-and-the-lower-bound)
twice, once to $(A+X)/\sqrt t$ and once to $(B-X)/\sqrt t$.
Both tests are defined over the entire reverse history. In
each case the generator and entropy calculations through
[inequality (8)](integral.md#from-the-generator-to-conditional-entropy)
use only a bound of $O(F(t))$ on the number of equality ticks.
This follows from the upper bound on the minimum since every
drift magnitude is bounded below by a positive constant.

Add the inequalities, spending the entropy budget twice.
At every vector step retain the nonnegative contribution for
the smaller of $A,B$. This choice depends only on the public
schedule. The mean and truncation argument of ER45 applies
uniformly to the retained terms, since the selected numerator
has expectation at most $G+O(h)+D_T$ and both sums are
$O(F)$. This proves the lower bound. Switching tests *before*
telescoping could have charged for each switch.

## The issue with unequal distances

Use the [ER45 construction](portfolio.md#the-two-distances)
with **unscaled** distances
$y_-=(A+Z)/\sqrt t$ and $y_+=(B-Z)/\sqrt t$.
Write $b_-=A$, $b_+=B$, so $y_\sigma=(b_\sigma-\sigma Z)/\sqrt t$.
Each $b_\sigma$ lies between $G-O(h)$ and $C_0 F$.
At a reverse equality step on the correct outer tail the
conditional mean change in $b_\sigma-\sigma Z$ is exactly zero.

The first potential
$V_0=\mathbb E\sum_\sigma f_0(y_\sigma)$ of the
[critical register](critical-register.md#first-estimate--the-rare-states)
still satisfies the induction estimate $V_0\le e^{-s\ell}$
for a fixed $s>1/2$. Indeed, assuming the rank split points
inwards outside $\lambda F$, the central lower bound on each
argument remains $(\sqrt2-\lambda+o(1))\sqrt\ell$, and on
the correct outer tail its upper bound is $C\sqrt\ell$.
Those are precisely the two estimates in the bit and trit
inequalities there, with the variance clock as in ER45.
The schedule still gives $O(h)$ vector steps between equality
ticks. The bit contraction and summation are unchanged.

What no longer follows immediately from $V_0$ is that the
mass beyond $2\lambda F$ is small. A large $b_\sigma$ could
hide such a deviation. We prove the missing bound by following
a random slot over a finite interval of clock time.

## A window of bounded clock ratio

Choose $\lambda>0$ sufficiently small. For both signs and
any cuts with clocks $t\le u\le Ct$ in forward order, for
fixed $C$, we have

$$
b_\sigma(u)-b_\sigma(t)
\ge c_1(F(u)-F(t))-O_C(h(t)).
\tag{2}
$$

Indeed at an equality tick each sum increases by at least
a fixed fraction of the increase of the minimum. Sum and
use (1) and $G'/F'\to\sqrt2$. The constant $c_1>0$ is
independent of $C$. Take $\lambda<c_1/2$.

Consider a new cut at clock $t$ in backwards induction. At
all already processed cuts use the induction hypotheses of ER45,
including the inward rank split beyond $\lambda F$ and the
bound on $V_0$. Start the window at the terminal cut if its clock
is below $Ct$. Otherwise start at a cut with clock $u_0=Ct+O(1)$,
using bounded vector step sizes. At a nonterminal start, except
on mass $O(e^{-\rho\ell(t)})$ for some $\rho>0$,

$$
b_\sigma(u_0)-\sigma Z(u_0)\ge \delta F(u_0).
\tag{3}
$$

Indeed $f_0$ is decreasing and $f_0(\delta\sqrt\ell)$ is
$e^{-\delta^2\ell/(2w)}$ for large clocks, with $w=11/10$.
Choose fixed $\delta$ small with $\delta^2/(2w)<s$.
Take $C$ so large that $\delta\sqrt C>2C_0+2$. At a terminal
start $Z=0$ and we will use the central-start case below.

### Following mass through whole groups

Start a path with the active masses at the start cut, sending
missing probability to a cemetery state. In each complete
[group of slots](bridge.md#realizing-the-rule-with-whole-slots)
send every incoming mass element to a random slot of the same
group with probabilities proportional to the new masses $v'_i$.
The group total is unchanged, so this coupling gives exactly
the constructed marginal law at every cut. It is a device for
analysis only. Discard paths when frozen. Stop also on incomplete
groups and the rounded rank boundary group. The total newly
exceptional probability from these latter groups over the
window is exponentially small by the whole-slot bounds.
Discarding only decreases the surviving marginal mass, so
one may equivalently keep the correct marginals and flag
these paths as exceptions.

On a good group the ratio of any two old masses is
$1+O(e^{-ct})$. Hence the conditional distribution over new
indices differs from the tilted probabilities by $O(e^{-ct})$
and the log increments differ by that order as well. All
increments of $Z$ are bounded. Stop before exceptional groups,
and just after a jump to a frozen slot. Subtract conditional
means from the signed increments of this stopped path.
The resulting martingale has at most $O_C(t)$ bounded steps.
Except on probability $O(e^{-c_{\lambda,C}\ell(t)})$, all its
interval increments have magnitude at most $\lambda F(t)/4$.
Indeed the conditional exponential moment of a centered bounded
step is at most $e^{K\theta^2}$ for $|\theta|\le1$ by Taylor's
formula. Stop the exponential supermartingale at a first
crossing of $\lambda F(t)/8$ in either direction and take
$\theta$ of order $F(t)/t$. Differences of partial sums give
the interval assertion.

### Two possible paths to the tail

On any stretch where $\sigma Z>\lambda F$, the conditional
drift of $\sigma Z$ on an equality step is minus the amount
by which $b_\sigma$ decreases, up to exponentially small error.
On a vector step the steering is inward or the central
compensation has magnitude at most $C'/\sqrt t$. Thus the
total unfavorable vector drift is $O_C(\sqrt t)=o(F(t))$.

If the entire window stays on that outer side, (3) implies

$$
\sigma Z(t)\le b_\sigma(t)-\delta F(u_0)
                +\lambda F(t)/4+o(F(t))<0,
$$

a contradiction. Otherwise take the last visit, in reverse
processing order, to $\sigma Z(u)\le\lambda F(u)$. If that
is the final cut we are done. For the first step after the
visit charge a bounded error for its jump and barrier change.
For the remaining interval use (2), obtaining

$$
\sigma Z(t)
\le \lambda F(u)-c_1(F(u)-F(t))
      +\lambda F(t)/4+o(F(t)) <2\lambda F(t).
$$

This includes a start at the terminal cut. Consequently the
active mass past $2\lambda F(t)$ is $O(e^{-\rho'\ell(t)})$
for some $\rho'>0$. The same bound with a possibly smaller
exponent holds weighted by $(1+|Z|/F)^2$. Up to $2C_0 F$
this weight is bounded. Farther out the exponential continuation
of $f_0$ dominates the weight and we have the new $V_0$ estimate.

## Closing the induction

The window proof uses the rank hypothesis only **before**
the current cut. The weighted estimate just obtained is exactly
the missing tail input to the [second moment induction](critical-register.md#first-estimate--the-rare-states).
More explicitly use a checkpoint bound $Q=\mathbb E Z^2\le
\zeta^2\lambda^2 F^2$ after each backwards equality tick, with
twice that bound between checkpoints. Choose $\zeta$ small
enough for the mass beyond $\lambda F$ to be below both rank
fractions. Near half the checkpoint bound or higher, the tail
estimate gives $\mathbb E|Z|\ge c\zeta^2\lambda F$ by restricting
the second moment to $|Z|\le2\lambda F$. The rank contraction
at the next equality step thus absorbs the $O(\zeta^2\lambda^2 F)$
retreat of the checkpoint and $O(h)$ accumulated vector growth.
Choose $\lambda$ small enough first and then the starting clock
large. Below half the bound the slack suffices directly.
The terminal checkpoint starts at zero. This closes the rank
induction together with the unchanged freezing estimate.

Take $2\lambda$ below the small fixed cutoff used in the clipped
cosh argument. It now gives the split within $O(h)$ as before.
For the last Gaussian test use $y_-+y_+\ge2\sqrt{2L}-O(1/\sqrt\ell)$,
with both barriers $O(F)$. If both distances exceed two they
are $O(\sqrt\ell)$, and if one is at most two the opposite
derivative has the same exponentially small bound as in ER45.
The term $e^{-3\ell}/t$ is summable directly. The equality
step error remains $O(e^{-L}/\sqrt t+1/t)$. Telescoping and
the shared correction schedule prove the upper bound. $\square$

## A schedule without limiting proportions

At each vector cut add equality ticks until the minimum first
reaches $G(t)$, after any necessary bounded initial adjustment.
Always use the current type from the [three and five example](portfolio.md#er46--a-separation-at-quarter-error).
Switch types after successive runs of lengths $2^{2^j}$.
The overshoot and the discrepancy inside each batch are bounded,
since the increments are bounded above and below and $G'$ is
eventually small. At run ends the most recent type dominates
all previous ones, so the weaker direction alternates infinitely
often. Equation (1) holds even with $O(1)$ discrepancy.
The [finite checks](check_portfolio.py) test both directions.

How far can the regularity of $G$ be relaxed? For instance,
a plateau of length much greater than $h$ need not satisfy the
spacing estimate used in the central rank argument.
