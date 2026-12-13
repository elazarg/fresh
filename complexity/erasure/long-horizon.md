# A finite correction that survives very long runs

[ER51](small-width.md) · [ER55](wagers.md) · [Surface certificates](curve-certificate.md)

**ER60.** Write the best guaranteed reversible last-bit bias as

$$
       b(n,W)=\frac{W-1}{n+\theta(n,W)W^2}.
$$

Then uniformly over **every** integer $n\ge W^2$, as $W\to\infty$,

$$
        0.092604-o(1)\ \le\ \theta(n,W)\ \le\ 0.094328+o(1).
$$

In particular the loss relative to the idealized budget $W-1$
is equivalent to charging about $0.093W^2$ extra ticks, within
the displayed interval. [ER59](curve-certificate.md#a-band-for-every-smaller-width-factor)
took the scaled horizon fixed first. Here even a horizon
exponential in the number of states is allowed. The numerator
$W-1$ matters. Replacing it by $W$ could overwhelm the entire
correction.

## A dual estimate that can be repeated indefinitely

Use the notation, two surfaces and estimates of
[ER58–59](curve-certificate.md). Put $N=n-W^2$ and $D=N/W^2$.
In the final $W^2$ ticks the upper surface pays all the prices
from the certificate up to at most $\epsilon_W r^2$ per step
with $\epsilon_W\to0$. This is the uniform small-stake error
in the upper proof, with zero error for sufficiently large stakes
and for zero. Add $\epsilon_W k(W-k)$ to the potential on this
segment. Its expected drop is exactly $\epsilon_W r^2$.
The segment therefore starts with a required potential at most
$(C+\epsilon_W)k(W-k)$.

Prepend $N$ ticks using that quadratic potential unchanged,
at price $C+\epsilon_W$ each. This works exactly by $r^2\ge r$.
The initial value at one divided by the sum of the prices gives

$$
 b(n,W)\le
 \frac{W-1}{N+W^2 J/(C+\epsilon_W)} .
$$

Only the final $W^2$ ticks incur any approximation loss. This
gives the lower bound on $\theta$ for all $N$ simultaneously.

## The opposite direction and the price of a short interval

Take optimal dual prices of sum $n$, so $V_0(1)=nb(n,W)\le W-1$.
Any interval of at most $W^2$ ticks has price sum $O(W^2)$.
Indeed a player could wait, use a strategy guaranteeing
$b(W^2,W)\ge c_0/W$ on that interval and stop. Such a strategy
exists by ER51, with absolute $c_0>0$ and truncation if needed.
The weighted optimum from one is at most $W-1$, proving the claim.

Use the lower surface insertion of ER59 with duration $D$.
Give its inserted segment exactly $N$ ticks. Split the remaining
$W^2$ ticks between the original pieces by rounding the first
length to the nearest tick. Across the two original pieces the
proof of [inequality (3)](curve-certificate.md#testing-every-price-schedule-from-below)
still works to total error $o(W)$ **uniformly in $N$**.

* The two price sums are $O(W^2)$ by the interval estimate, even
  if there are many more ticks elsewhere. Hence a vanishing
  relative reward error in those pieces costs only $o(W)$.
* The sums of $G_{j+1}$ there are at most $W^3$ in total, and
  the sum of $D_j$ over the whole game is at most $W^3$ by
  telescoping. The constant added to the prefix changes neither
  derivative. The two joins only release potential.
* On the inserted segment no limiting approximation is needed.
  The spatial and temporal terms in (3) are exactly $c$.
  At every interior capital the unit stake is legal, giving
  $D_j(k)+G_{j+1}(k)\ge\lambda_j$. Each tick earns a lower
  bound $c(W-1)\lambda_j/W^2$ for the pairing drop.

Using that same reward coefficient on the original pieces
only weakens their bound. With $E=u-l$ the seam adjustment,
summation gives

$$
 (M+E+cD)n b(n,W)
   \ \ge\ c(W-1)n/W^2-o(W).
$$

Set $T=n/W^2\ge1$ and $P=(M+E)/c-1$. Rearranging yields

$$
 \theta(n,W)\le \frac{T(T+P)}{T-o(1)}-T=P+o(1)
$$

uniformly in $T$. The same rational certificate bounds $P$ from
above and $J/C-1$ from below. This proves the claimed interval
without assuming an exchange of limits.

[ER61](terminal.md) then proves convergence of $\theta$ by
comparing optimal schedules at different lengths.
