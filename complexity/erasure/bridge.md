# A single register for many scales

This is the construction behind the [schedule bounds](envelope.md).
Use the two tasks, error guarantees and free random program of
[ER30](order.md). Write $\nu=\min(c,d)>0$.

**Lemma.** Fix a sufficiently large power of two $m_0$. A job
consists of successive epochs $m=m_0,2m_0,4m_0,\ldots$ through
any finite last epoch. Each contains $m/4$ trits and any number
of bits in any order. The last epoch can have fewer trits, even
zero. Let $N_m$ be the actual length of epoch $m$. There are
fixed $\lambda,\delta>0$, independent of $m_0$, such that

$$
\sum_m \exp\left(-\lambda\frac{m^2}{m+N_m}\right)\le\delta
\quad\Longrightarrow\quad
\ln M\le nc+kd+O(1).
\tag{1}
$$

Here $n,k$ are the total numbers of bits and trits in the job.
All constants may depend on the fixed tasks. We choose a single
$m_0$ for all applications. In particular the constant in the
conclusion is independent of the number of epochs. We take
$\delta$ small enough that $T=m+N_m\le m^2$ in every epoch.

## Construction

Using separate registers could charge a constant at every scale.
Here we work backwards on one vector of slot probabilities.
Most slots use the optimal
answer law. On unusually heavy or light slots, we gently change
the binary error rate. We balance these changes so their cost
in accuracy is quadratic in the size of the change. A much more
distant cutoff handles the requirement that the register have
a finite number of whole slots.

Take $M_0=\lceil e^{nc+kd+\nu m_0}\rceil$ main slots with uniform final
probabilities. At a cut let $a_0$ be $1/M_0$ times the exponential
of the linear cost of the suffix strictly after the cut. Thus
$a_0$ grows by $e^c$ or $e^d$ on a backwards tick. For a slot of
mass $v$ put $Z=\ln(v/a_0)$. At the terminal cut all $Z=0$.

Within an epoch put $N=N_m$, $T=m+N$. Let $R$ be the number
of ticks still to process backwards, $r$ the number of trits
among them, and $L=m+R$. At this cut at least $(m-m_0)/4+R$
ticks have occurred in forward time. Thus $a_0\le e^{-\nu L/4}$.

Use small fixed $h>0$, $\eta=h/4$ and $g=h/8$. Set

$$
b=hm/2+8hr-gm\sqrt{L/T},\qquad w=b+\eta L .
$$

The inner threshold $b$ is where we start steering the bit law.
The outer wall $w$ marks the limit of that steering. The square
root gives a little more room near the end of a backwards epoch.
It will pay for the changing slope of an exponential moment.

At entry to a complete epoch require $|Z|\le 2hm$ on active
slots. At entry to the final, possibly partial epoch we have
$Z=0$. After each reverse step **freeze** slots outside the new
wall $|Z|\le w$. Frozen slots keep their mass, use identity
updates for all earlier ticks and can give arbitrary answers
there. They still count in $M_0$. At the end of the epoch
$w\le(h/2+\eta)m<hm$, which supplies the entry bound for the
next smaller epoch. The construction will show that frozen mass
is exponentially small in the epoch where it first freezes.

In the estimates below $\mathbb E$ denotes the sum weighted by
active slot masses, without renormalizing. We maintain

$$
\mathbb E 1\ge1/2,\qquad |\mathbb E Z|\le1/2 .
\tag{2}
$$

The active conditional mean therefore has absolute value at most
one. We verify these assumptions by induction at the end.

## Ideal rule for one tick

For a sheet on an alphabet of size $s$, write $\rho_i$ for
the likelihood ratios of the tilted letter probabilities to
uniform. At a slot draw index $i$ with probability $\rho_i/s$.
The ideal change in $Z$ is $X=\ln\rho_i-c$ on bits, or
$X=\ln\rho_i-d$ on trits. All increments will be uniformly
bounded by a constant $H$.

**Trit rule.** Give the heaviest quarter of the active mass
the pair sheets and the rest the singleton sheets, splitting
a boundary slot fractionally for this calculation. Use the
[optimal likelihood ratios](three.md#two-optimal-sheet-sizes).
The conditional drifts are $-d_-<0$ and $d_+>0$ respectively
with $d_-=3d_+$. Their average is zero. Choose $h$ small
enough that $\min(d_-,d_+)>20h$ and $3h<\nu/16$.

**Bit rule.** Write $Y=(|Z|-b)_+$. Prescribe a drift $u$ by

$$
u=-8\,\operatorname{sgn}(Z)Y/L\quad (|Z|>b).
$$

Use a single compensating value on $|Z|\le b$ so $\mathbb E u=0$.
Below we prove that $|Z|\ge b$ carries less than a tenth
of the active mass. In particular the compensation exists.
As $Y\le\eta L$, all drifts have magnitude at most $8\eta$.
Choose $h$ so small that for this range there is a smooth
solution $q=q(u)$ near $p$ to

$$
\ln2+q\ln q+(1-q)\ln(1-q)=c+u .
$$

Use ratios $2(1-q),2q$. These give conditional mean increment
$u$ and binary error $q$. Since $q(0)=p$, Taylor expansion and
the compensation give

$$
\mathbb E(q-p)\le C\mathbb E u^2
\le C\mathbb E Y^2/L^2 .
\tag{3}
$$

The second inequality uses Cauchy–Schwarz on the compensating
value. Fix $H$ using a compact neighborhood of $p$ inside
$(0,1/2)$ and the two trit laws before making $h$ small.

## Realizing the rule with whole slots

All the following one-step comparisons are made **before** the
new freeze. The active wall gives $w\le3h L$, so every active
slot has mass at most $e^{-\nu L/8}$ for large $m$. We give
details of the approximation since a persistent rounding cost
could invalidate the result.

Round the trit split to a whole slot. Sort the slots within
each sheet type, separately on the three regions $Z<-b$,
$|Z|\le b$ and $Z>b$. Subdivide each region into intervals
of $Z$ of length at most $\Delta=e^{-\nu L/32}$. Within each
interval take groups of $s$ slots. Give any incomplete group
the identity update. Its total mass summed over all intervals
is $O((1+L/\Delta)e^{-\nu L/8})$. In each complete group use
the law at its first slot. The drift and ratios vary by
$O(\Delta)$ inside each region.

For group masses $v_i$ and $v_*=\min_i v_i$, take the preceding
masses to be

$$
v'_i=v_i+v_*(\rho_i-1).
$$

Use the [permutation step of ER15](transport.md#one-exact-step-between-vectors)
with common mass $v_*$. For clarity, put the higher ratios first
on the largest slots. Use cyclic answer sheets with a uniform
renaming of letters. For each letter, pair the high ratios lost
under this assignment with the low ratios becoming high.
Swap each such pair $i,j$ with probability
$z/(v_i-v_j+z)$ where $z=v_*(\rho_{\rm high}-\rho_{\rm low})$.
Each fixed choice gives a permutation. For each fixed letter
the law averaged over the renaming and swaps is exactly $(v_i)$
when started at $(v'_i)$. Fresh choices at different times
give the specified slot law at every fixed prefix. The common
mass realizes the prescribed answer law. The relative residual
mass is $O(\Delta)$. In particular the trit mixture has the
quarter-error law up to the rounding losses, by the [optimal
mixture calculation](three.md#two-optimal-sheet-sizes).

We use the following precise error convention. For any of the
test functions $f$ below, the ideal contribution from a slot is
$v_i\sum_l(\rho_l/s)f(Z_i+\ln\rho_l-\text{rate})$.
In a complete group replace $v_i$ by $v_*$ and all ratios by the
representative ones. The resulting ideal sum equals the actual
sum with equal masses. Undoing these replacements costs at most
$C\Delta$ times the group mass times
$\sup(|f|+|f'|)$ on the range $|Z|\le3hL+H$.
Indeed relative mass changes, log changes and ratio changes are
all $O(\Delta)$ and ratios stay bounded away from zero. A Lipschitz
bound suffices at corners. Increase $H$ to cover actual changes
too. Incomplete groups and the rounded boundary cost at most a
constant times their mass times the same supremum.

Consequently the errors in the mean, the answer probabilities
and the exponential moments used below are all at most $e^{-\gamma L}$
for some fixed $\gamma>0$.
For the exponential tests restrict their slopes to sufficiently
small fixed constants so their growth on this range is at most
$O(e^{\nu L/64})$. This argument allows the bit law to change
with the slot and with time.

## A potential that pays for the bias

Use a small fixed $\xi>0$ and define

$$
\alpha=\frac{\xi m}{\sqrt{TL}},\qquad
V=e^{-\alpha b}\mathbb E\cosh(\alpha Z),\qquad
P=m^2/T .
$$

The slope grows in reverse as we approach the next smaller
epoch. It is always at most $\xi$ and $\alpha m\ge\xi P$.
At entry to a complete epoch $b\ge 2hm+3hm/8$ and
$|Z|\le 2hm$. At the terminal cut of a partial epoch $Z=0$
and $b\ge3hm/8$. Thus $V_{\rm entry}\le e^{-3h\xi P/8}$.
Whenever $V$ is sufficiently small, $\mathbb E{\bf1}_{|Z|\ge b}
\le2V$, which proves the small-tail assumption used by the
rules under (2).

Use primes for the next backwards cut and put $\beta=\alpha'$.
We have

$$
0\le\beta-\alpha\le\beta/L,\qquad
b'-b=\Delta_b-8h{\bf1}_{\rm trit},\qquad
\Delta_b=gm\frac{\sqrt L-\sqrt{L-1}}{\sqrt T}
\ge \frac{g\beta}{3\xi}
$$

for large $m$. The change of slope on a single slot satisfies

$$
e^{-\beta b}\cosh(\beta Z)
\le e^{-\alpha b}\cosh(\alpha Z)\,e^{\beta Y/L}.
\tag{4}
$$

This follows by integrating the logarithmic derivative, bounded
above by $|Z|-b\le Y$.

### Bit steps

At slope $\beta$ and fixed slot, Taylor expansion of the ideal
step gives an upper bound
$(1+C\beta^2)\cosh(\beta Z)+\beta u\sinh(\beta Z)$
on the expected new hyperbolic cosine. In the weighted sum of
the drift terms subtract from $\sinh(\beta Z)$ its conditional
mean $S$ on $|Z|\le b$. This leaves the sum unchanged and
cancels the central terms exactly. The central mass is at least
$1/3$, and by (4) we have $|S|\le 3 e^{\beta b}V$.
On either tail, when $V$ is small and $P$ large,

$$
\operatorname{sgn}(Z)(\sinh(\beta Z)-S)\ge\tfrac12\cosh(\beta Z).
$$

Indeed $\beta b\ge 3h\xi P/8$ and
$|S|/\cosh(\beta Z)\le 6V$. Thus after summation the ideal
moment is bounded by the weighted sum of

$$
(1+C\beta^2-4\beta Y/L)\cosh(\beta Z).
$$

Use $1+x\le e^x$ and (4). The gain on the tails absorbs the
change of slope. Moving the threshold and adding rounding gives

$$
V'\le e^{C\beta^2-\beta\Delta_b} V+e^{-\gamma L}
\le (1-c_1\beta^2)V+e^{-\gamma L}
$$

for some $c_1>0$ by taking $\xi$ sufficiently small. Freezing
only decreases positive contributions.

### Trit steps

Apply the [ER15 contraction](transport.md#contraction-for-the-ideal-split)
to the conditional active law at slope $\beta$, then multiply
by its mass. Under (2) this bounds the new unscaled ideal moment
by $(1-\kappa\beta)\mathbb E\cosh(\beta Z)+C\beta$.
Using (4), $Y/L\le\eta$ and $b'\ge3hm/8$, we get

$$
V'\le (1-\kappa\beta)e^{(8h+\eta)\beta}V
       +C\beta e^{-3\beta hm/8}+e^{-\gamma L}.
$$

Choose $8h+\eta<\kappa/2$ before choosing $\xi$. Hence the
multiplier is at most one. There are at most $m/4$ trits.
Since $m\beta\ge\xi P$, the sum of the trit additions is
$O(e^{-c_2 P})$ for some $c_2>0$, absorbing the linear
prefactor into the exponential.

### Summing the costs

The rounding terms sum to $O(e^{-\gamma m})$. Telescope the two
inequalities, first on every partial backwards epoch, obtaining

$$
\sup V +\sum_{\text{bit steps}}\beta^2 V\le C e^{-c_3P}.
\tag{5}
$$

In particular the assumption that $V$ is sufficiently small
holds by induction from entry, choosing $\delta$ small enough
in (1) so $P$ is large. The constants do not depend on $\delta$.
The bit bias in (3) satisfies

$$
\frac{\mathbb E Y^2}{L^2}
\le \frac{C V}{\alpha^2 L^2}
=\frac{C\alpha^2 V}{\xi^4 P^2}
\le C'\beta^2 V .
\tag{6}
$$

Indeed $x^2\le C e^x$ on $x\ge0$ and on the tails
$e^{\alpha Y}\le 2e^{-\alpha b}\cosh(\alpha Z)$.
Thus even over a long epoch the sum of the bit excesses is
exponentially small in $P$. A bound by the largest tail
probability at each tick would lose this conclusion.

## Hard cutoff and closure

We also need a much smaller probability of reaching the outer
wall. Put $W=\mathbb E e^{\tau(|Z|-w)}$ for a small fixed
$\tau>0$. When $Y\ge\eta L/2$, inward drift is at least
$4\eta$ on bits and $20h$ on trits. The wall retreats by at most
$\eta$ or $8h+\eta$ respectively. A bounded increment Taylor
estimate gives a conditional multiplier at most $1-\zeta$
for some $\zeta>0$, since the sign cannot flip. Else the next
contribution per unit mass is at most
$e^{\tau(H+8h+\eta-\eta L/2)}$. Including rounding, before
freezing we have

$$
W'\le (1-\zeta)W+C e^{-c_1 L}
$$

for some $c_1>0$. The entry gap to the wall is at least $3hm/8$.
Thus at each tick the new frozen mass is at most
$W'\le C e^{-c_2m}$, uniformly in the horizon.

Before freezing the active mean changes by at most
$e^{-\gamma L}$ because both ideal rules have zero average
drift. Removing the newly frozen terms changes it by at most
$C(L+1)e^{-c_2m}$. Since $N=O(m^2)$, the total loss in active
mass and total absolute mean change, summed over all epochs
above a large fixed starting scale, are arbitrarily small.
This excludes a first failure of (2) by backward induction
from mass one and mean zero.

The error contribution of a frozen mass can be charged once
for every remaining earlier tick. There are at most $O(m^2)$
such ticks for a freeze in epoch $m$, by (1) and the geometric
sum over smaller epochs. Thus these contributions are summable
with arbitrarily small tail, as are the rounding errors.
Choose $m_0$ large enough that
these two sums are small. By (5)–(6) and (1) the bit excesses
sum to $O(\delta)$ when $\lambda\le c_3$. Choose $\delta$
sufficiently small as well. This makes the sum of all base error
excess bounds $\epsilon_t$ less than $\min(p,1/4)$.

Use [one independent exact correction](transport.md#accuracy-before-a-small-correction),
choosing tick $t$ with probability $\epsilon_t/p_t$ where $p_t$
is its allowed error, or none with the remaining probability.
Store the current letter by a swap with blank in a four-state
auxiliary register, kept thereafter. The corrected error is at
most $(1-\epsilon_t/p_t)(p_t+\epsilon_t)\le p_t$.

Finally, sample the computed initial slot with the program.
The resulting width is $4M_0=O(e^{nc+kd})$. $\square$
