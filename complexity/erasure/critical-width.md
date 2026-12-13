# The small-width law fails at every fixed square-root scale

[ER51](small-width.md) · [ER52](threshold.md) · [Checks](check_threshold.py)

**ER54.** In the same free-program reversible last-bit experiment,
for every $W\ge2$ and $n\ge1$,

$$
 n b(n,W)\le W-1-
 \frac{W^2}{\pi^2}\sin(\pi/W)\cos(\pi/W)^n .
$$

Thus at $W=\lfloor a\sqrt n\rfloor$ for **any** constant $a>0$,

$$
\limsup_{n\to\infty}\sqrt n\,b(n,W)
\le a-\frac{a}{\pi}\exp(-\pi^2/(2a^2))<a .
$$

The correction can be tiny. At $a=2$ the bound on the scaled
bias is about $1.815$. The ER51 small-width equivalent holds
along all $W=o(\sqrt n)$ with $W\ge2$. It therefore breaks down
precisely at the square-root scale. [ER53](scaling.md) now proves convergence.
[ER57](unit-starts.md) improves the small-$a$ correction to cubic order.

## What prevents spending the entire budget?

On uniform independent bits, the sum of the optimal per-tick
biases is at most the initial dispersion $W-1$. Some dispersion
may remain unused at the end. An update can also destroy more
dispersion than it delivers in bias. We track the sum of these
two losses. Efficient updates have to move adjacent probability
ranks, and such moves are slow to flatten a distribution.

For a state law $p$ in decreasing order and any sequence
$A_0=A_W=0$ write

$$
 P_A(p)=\sum_{j=1}^W(A_j-A_{j-1})p_j
       =\sum_{j=1}^{W-1} A_j(p_j-p_{j+1}).
$$

Always sort the argument before evaluating. Taking $h_j=j(W-j)$
gives $P_h=D$, the sum of pairwise absolute differences. Use

$$
 A_j=(W/\pi)^2\sin(\pi j/W),\qquad \rho=\cos(\pi/W).
$$

Then $0\le A_j\le h_j$, since $\sin(\pi j/W)\le
\pi\min(j,W-j)/W$ and $\max(j,W-j)\ge W/2$.
The slopes of $A$ decrease, and their consecutive drops are

$$
 2A_j-A_{j-1}-A_{j+1}=2(1-\rho)A_j\le1.
$$

The slopes of $h$ drop by two.

## An inequality for a single step

Let $u,v$ be permutations of $p$, put $q=(u+v)/2$, and let
$g=\|u-v\|_1/2$ be the available bias. We claim

$$
 P_A(q)\ge \rho P_A(p)-\big(D(p)-D(q)-g\big).
$$

Order the output slots by decreasing $q$ **once**. At height
$z>0$, let $k$ count entries of $p$ above $z$. Mark each
output slot by $m_i=([u_i>z]+[v_i>z])/2$. There are $2r$
half-marks for some integer $r$ and $k-r$ full marks.
Their integral over heights gives $q$ in the fixed order,
and the integral of $r$ gives $g$.

Write $\Delta_A=A_k-\sum_i(A_i-A_{i-1})m_i$ for the loss at
this height and similarly for $h$. The cumulative deficits
$e_j=\min(j,k)-\sum_{i\le j}m_i$ are nonnegative half-integers.
Summation by parts gives

$$
 \Delta_A=\sum_{j=1}^{W-1}e_j(2A_j-A_{j-1}-A_{j+1})
 \le\sum_j e_j=\Delta_h/2 .
$$

The smallest $\Delta_h$ at fixed $k,r$ puts full marks first,
then halves, then zeros, by decreasing slopes. Its value is
$h_k-(h_{k-r}+h_{k+r})/2=r^2$. In particular the unused
dispersion $\Delta_h-r$ is nonnegative.

* If $r=0$ or $r\ge2$, then $\Delta_h/2\le\Delta_h-r$.
* If $r=1$ and $\Delta_h>1$, integrality gives $\Delta_h\ge2$,
  with the same conclusion.
* In the only remaining case $r=\Delta_h=1$, strict decrease
  of the slopes forces the minimizing order. The two halves are
  in positions $k,k+1$. Thus $\Delta_A=(1-\rho)A_k$.

Consequently $\Delta_A\le (1-\rho)A_k+\Delta_h-r$ at every
height. Integration proves the claim. The use of a fixed output
order is essential because different heights can rank slots
differently.

## Across time

Fix the program, write $p_j$ for the state law after tick $j$,
and let $s_j=D(p_{j-1})-D(p_j)-g_j\ge0$. Iterating gives

$$
 D(p_n)+\sum_{j=1}^n s_j
 \ \ge\ P_A(p_n)+\sum_{j=1}^n \rho^{n-j}s_j
 \ \ge\ \rho^n P_A(p_0)=\rho^n A_1 .
$$

The left side equals $W-1-\sum_j g_j$ because the initial
state is fixed given the program. Average over programs to
bound the guaranteed bias. The displayed asymptotic follows
from the Taylor expansions of sine and log cosine.

This refines the [classical weight argument](https://www.math.ias.edu/files/Braverman_Rao_Raz_Yehudayoff.pdf#page=6)
by keeping track of finite time. It does not show the upper
bound is attainable. For large $a$ the entropy estimate in
[ER52](threshold.md#two-accounts-for-one-update) can be stronger.
