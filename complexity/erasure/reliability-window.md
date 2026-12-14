# How close can a given memory get to a reliability threshold?

[All fixed thresholds](all-jumps.md) · [Family](fork-products.md) · [Checks](check_jumps.py)

## ER129 · Approaching a threshold from either side

In the model of ER125, let $1\le r<g$, $k=g-r$, and
$z=n^{-1/(k+1)}$. Allow the required simultaneous success to depend
on the horizon. For any $\eta=\eta(n)\ge0$ tending to zero,
uniformly for sufficiently small $\eta$,
$$
\begin{aligned}
 W_{F_r-\eta}(n)&=\Theta_g\left(n^{r+1}(\eta+z)^{-k}\right),\\
 W_{F_r+\eta}(n)&=\Theta_g\left(n^{r+2}(\eta+z)\right).
\end{aligned}
$$
The estimates also hold throughout a sufficiently small fixed
neighborhood of the threshold. The constants can depend on $g$.
Memory in bits is the base-two logarithm, up to an additive constant.

**Below.** Write $H=W/n^{r+1}$. [ER127](all-jumps.md#er127--how-repeated-collisions-multiply-the-cost)
and the ordinary counting bound $H=\Omega_g(1)$ give
$$
                     H(\eta+H/n)^k=\Omega_g(1).
$$
If $H/n\le z$ substitute $z$ in the parentheses. Otherwise $H>z^{-k}$,
which already suffices. For $\eta\le z$ the threshold construction
works. For $\eta>z$ use only the ordinary records of ER128, with
$h=\lceil 1/\eta\rceil$, rejecting on any extra entry.
This loses at most $1/h$ from $F_r$ and takes $O_g(n^{r+1}h^k)$ states.

**Above.** Monotonicity gives the threshold lower bound. Counting
successes with more than $r$ ones as in ER126 gives
$\eta=O_g(W/n^{r+2})$. Take the larger bound. For the upper bound
use ER128 with its threshold value of $h$ and
$b=\lceil 2^g n(\eta+1/h)\rceil$. For small $\eta$ and large $n$
this fits in $n$ ticks. The extra success after subtracting missed
violations is at least $\eta$. When fewer than $r+1$ copies open,
$1-1/h$ suffices. The size bound follows from $h^k=O_g(nz)$.

### An irrational coefficient with a moving target

For the **same two-copy language**, take
$\alpha(n)=3/4+n^{-\beta}$ eventually, with $0<\beta<1/2$.
The coefficient of $\log_2 n$ is $3-\beta$. From below it is
$2+\beta$. Any computable exponent strictly between 2 and 3 can
therefore occur by specifying how fast reliability must improve
or relax. One can use rational targets throughout. For example take
$$
      \alpha(n)=3/4+\lceil n^{1-\sqrt{2}/4}\rceil/n
$$
for sufficiently large $n$, giving coefficient $3-\sqrt{2}/4$.
Rounding the numerator to within one by effective approximation
also works. Similarly $\eta=1/\log_2 n$ from below gives
$(r+1)\log_2 n+k\log_2\log_2 n+O_g(1)$ bits.

In these examples the rate of change is supplied by the specification.
**An irrational exponent at a fixed success target remains open.**
The fixed-error family of ER125 gives unbounded reduced denominators.

## ER130 · How much of the random program must be sampled?

The constructions use independent increments at every tick.
At the thresholds and throughout the neighborhood above, the same
width orders hold with **$O_g(\log n)$ random bits** indexing a
read-only list of deterministic programs. Computing and storing
the list is outside the mutable memory model.

Here is a direct argument. Put $\lambda=\eta+z$. Use $h=\lceil
4/\lambda\rceil$ on the lower side when $\eta\ge z$ and omit
the extra entry. The success then exceeds the target by at least
$\lambda/4$. On the rest of the lower side use the upper-side
construction for $\eta=0$. On the upper side increase the sample
size to $\lceil 2^g n(\eta+1/h+\lambda)\rceil$ with $h$ as in
ER128. This buys a margin of at least $\lambda$, including on
words with too few active copies for sufficiently small $\eta$.
All width orders stay unchanged.

Draw $S$ independent deterministic programs from this distribution.
For each word, the number of successes is a sum of independent
indicators with mean per trial exceeding the target by at least
$\lambda/4$. The probability of falling below target is at most
$\exp(-S\lambda^2/8)$ by Hoeffding's inequality. There are fewer
than $(3g+3)^{n+1}$ words. Thus a power of two
$S=O_g(n/\lambda^2)$ suffices to make the probability of any
failure less than one. In particular the random index needs at
most $(1+2/(k+1))\log_2 n+O_g(1)$ bits.

This is finite sampling with a union bound. The specific issue at
equality is securing a positive margin without increasing the
exponent. For rational targets the list can even be found by finite
exhaustive search. This makes no efficient uniformity claim.

[Open questions](../FRONTIERS.md) · [Resource guide](../RESOURCES.md)
