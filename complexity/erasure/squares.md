# Enough at every prefix can still be too little

Use the [two tasks and costs of ER30](order.md), now in any
public order. Count $n$ bits and $k$ trits. Subtract the linear
cost from log width to define the excess

$$
D=\ln M-nc-kd .
$$

**ER32.** Insert a trit immediately before bit $1,4,9,16,\ldots$
through bit $n$. The minimum excess is $\Theta(\ln n)$.
Moving just these same $\lfloor\sqrt n\rfloor$ trits to the
beginning gives $O(1)$ excess.

Look at any prefix with $t$ bits and $u$ trits. The single
prefix lower bound from ER30 charges
$[\tfrac12\ln t-\ln(1+u)]_+$ for $t\ge1$. This is zero
everywhere on the square schedule. In fact for **each** prefix,
if one were allowed to put all its trits first, its two tasks
would fit within constant excess. The benefits of these separate
rearrangements cannot all be realized on one schedule.

The logarithmic lower bound holds whenever the number of trits
through bit $t$ is at most $A\sqrt t$ for every $t$, for any
fixed $A$. The matching order upper bound always holds with a
free program. Just run two separate registers and update the
one whose turn it is, using ER31 and ER15. The lower bound also
applies when retained randomness is charged.

## A lower bound from several scales

Let $K(t)$ be the number of trits through and including bit $t$.
Set $K(0)=0$. For $0\le j\le J=\lfloor\log_4 n\rfloor$, set

$$
a_j=\frac{K(4^j)-K(\lfloor 4^{j-1}\rfloor)}{2^j},\qquad
R_j=R_*+8C K(4^j)/2^j .
$$

Here $C\ge1$ bounds absolute trit scores and $R_*$ is a large
constant depending on the bit tolerance. For some fixed
$b,B,\epsilon>0$,

$$
D \ \ge\
 b\sum_{\substack{1\le j\le J\\ R_j\le\epsilon\,2^j}}
 \exp(-B R_j^2)-O(1).
\tag{1}
$$

In particular if $K(t)\le A\sqrt t$ then $R_j$ stays bounded
and all but a bounded number of scales contribute a positive
constant each. Using the cumulative count allows a large number of
trits at an early time to influence the estimate at many
subsequent scales. Ignoring those early trits could contradict
the cheap order in ER30.

## Proof

Use the [backwards counting experiment](order.md#lower-bounds)
at any terminal slot. Extend invalid paths with arbitrary sheets
and bit predictions. We bound the probability of a unit interval
about any target $v$ for the final sum of scores in this reverse
walk. First draw the suffix after bit $4^J$, with no restriction
on what happens there.

At the cut just after bit $4^j$, let $x$ be the score already
accumulated in reverse minus $v$, divided by $2^j$. When we
move back to the cut after bit $4^{j-1}$, the new value is

$$
x'=2(x+Z+U).
$$

Here $Z$ is the sum of $3\cdot4^{j-1}$ independent centered
bit scores divided by $2^j$. This conditional law holds for
every past in reverse. We have $|U|\le C a_j\le R_j/8$ for
the trit contribution. Allow even dependence on all of $Z$.
Use the functions $f_j(x)=\min(1,R_j/|x|)$ with value one at zero.
The cumulative count gives the useful identity

$$
R_{j-1}/2=R_j-R_*/2-8C a_j .
$$

**Far from the target.** For $|x|\ge R_j$, on $|Z|\le |x|/4$,
we have $(|Z|+C a_j)/|x|\le 3/8$, hence

$$
\frac{f_{j-1}(x')}{f_j(x)}
\le \frac{R_{j-1}}{2R_j}
   \left(1+\frac{2(|Z|+C a_j)}{|x|}\right).
$$

On the exceptional event use the bound $|x|/R_j$ for the
ratio. With $V$ bounding the variance of $Z$, its contribution
to the expectation is at most $16V/(|x|R_j)$ by Chebyshev.
Using the identity and $\mathbb E|Z|\le\sqrt V$, the expected
ratio is at most

$$
1-\frac{R_*/2+6C a_j-2\sqrt V-16V/R_*}{R_j}
\le 1-\frac{R_*}{4R_j}
$$

for sufficiently large $R_*$.

**Near the target.** For $|x|<R_j$ the bound by $f_j(x)=1$
is automatic. Whenever $R_j\le\epsilon\,2^j$ we also have

$$
\Pr(Z\ge 4R_j)\ge b_0\exp(-B R_j^2).
$$

Indeed the error count is binomial with parameters
$m=3\cdot4^{j-1}$ and $p$. Take the integers in
$[mp-(4R_j+1)2^j/\lambda,mp-4R_j2^j/\lambda]$ where
$\lambda=\ln((1-p)/p)$. With $\epsilon$ small and $R_*$
large there are at least a constant times $\sqrt m$ such
integers, with fractions in a fixed compact subinterval of
$(0,1)$. By Stirling each has probability at least
$\mathrm{const}\cdot m^{-1/2}\exp(-B R_j^2)$, using the
quadratic upper bound on binary relative entropy near $p$.
On this event $|x'|\ge 23 R_j/4$, hence $f_{j-1}(x')\le1/2$.

Combined, these give a conditional contraction by a factor at
most $1-b\exp(-B R_j^2)$ on each scale included in (1), and
a bound by one on the expected ratio elsewhere. Here we use
$R_*/(4R_j)\ge b\exp(-B R_j^2)$ for small enough $b$.
Iterate from $J$ down to zero, starting with $f_J\le1$.

There remain only the first bit and $K(1)$ trits. To finish
within distance one of $v$, at the cut after bit one we must
have $|x|\le 1+C K(1)+\lambda$. As $R_0=R_*+8 C K(1)$
and $R_*\ge1+\lambda$, this forces $f_0(x)=1$. The bound on interval
probabilities passes to a bound on the expected payoff by
the same unit-interval sum as in ER30. Taking logarithms
gives (1). $\square$
