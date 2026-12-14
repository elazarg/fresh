# How much memory does a fixed polynomial deadline cost?

Keep the [TM33 sign interface](menu-entropy.md#tm33--memory-at-the-turning-point).
The machine gets $r$ blocks, one sign per block from a read-only
menu of at most $q$ cosine probes, and a public clock. The aim is
worst-case advantage of order $q/N$ for the common addressed sign.
Let $q$ grow, with $q\le4N$. Working storage excludes the menu
and clock. For each fixed exponent $\alpha\ge2$ take
$r=\lfloor q^\alpha\rfloor$.

| Deadline | Working bits for that order of advantage |
|---|---|
| $2\le\alpha<3$ | $(3-\alpha)\log_2 q+O_\alpha(1)$ |
| $\alpha=3$ | Between $(1-o(1))\log_2\log_2 q$ and $O(\sqrt{\log q})$ |
| $\alpha>3$ | $(1+o(1))\log_2\log_2 q$ |

The constants in the attained advantage may depend on $\alpha$.
At cubic time this gives a **subpolynomial** number of states.
TM32 still asks for the sharp cost there.

The construction adapts the recursive counters of [Braverman,
Garg and Zamir, sections II and V](https://ieee-focs.org/FOCS-2021-Papers/pdfs/FOCS2021-5stbVHiOp5jRHWlSl41FkR/205500b068/205500b068.pdf#page=4).
They serialize the possible counter states so that only one state
calls a child program at a time. Here different calls can have
different biases, even with opposite signs. We need uniform control
of nonlinear terms through a growing number of levels. We also
spend memory differently at the bottom of the recursion.

## TM36 · A counter with one active state per slot

For integer $m\ge2$ start at zero, take $T=m^2$ lazy steps
and absorb at $\pm 2m$. At each interior state $x$, at step $t$,
stay with probability half, otherwise add a sign of mean $z_{t,x}$.
Return a random sign of mean the final position divided by $2m$.
Use independent inputs and coins. There is a separate input slot
for every $(t,x)$. Visit all slots in public order, skipping the
ones for other states. Hold updated states in a second copy until
the whole step ends. Each slot therefore has only one active
state. Cost is at most $4m^3$ slots and $O(m)$ states.

Let $P$ be the output mean, a multilinear polynomial with zero
constant term. Write $g$ for the sum of linear coefficients
and $C_j$ for the sum of absolute degree-$j$ coefficients. Then
$$
  C_1=g,\qquad 3m/16\le g\le m/4,\qquad C_j\le (C m)^j
$$
for an absolute $C$. Indeed, at zero bias the position is a
martingale. The coefficient at $(t,x)$ is the fair probability
of being there before that step divided by $4m$, by adding
expected displacements. The chance of absorption by $T$ is at
most $T/(4m^2)$ by the second moment.

**Controlling higher orders.** Let $K$ be the fair transition.
The signed perturbation at state $x$ is
$(\delta_{x+1}-\delta_{x-1})/4$. After $u$ fair steps this row
has one-norm at most $C_0/\sqrt{1+u}$. To prove this, couple
walks starting two apart. Until they meet choose one walk
uniformly to attempt a fair unit step. An absorbed walk stays
put. The gap is a nonnegative martingale starting at two, with
conditional variance at least $1/2$ until meeting or reaching
a level $h\le4m$. For $u\ge4$ take $h=\lceil\sqrt u\rceil$
(only $u\le T$ is needed). The chance to reach $h$ before
meeting is at most $2/h$. The expected time to either boundary
is at most $4h$ by applying the drift bound to
$D(h-D)$ for gap $D$. Hence nonmeeting
by $u$ has probability $O(1/\sqrt u)$. After meeting use
identical moves. This proves the row bound including small $u$
by adjusting the constant.

Expand the transition product by the perturbed times
$t_1<\cdots<t_j$ and put $t_{j+1}=T+1$. Sum absolute contributions
over their state indices. The first fair row has mass one.
Each selected state contributes its signed perturbation followed
by fair propagation up to the next selection. The one-norm
bound above and the bounded final payoff give at most
$$
               \prod_{i=1}^j C_0/\sqrt{t_{i+1}-t_i}.
$$
The positive gaps determine the selected times. Summing each
gap independently up to $T$ proves the claim.

At the **bottom** all states at a given step can use the same
observed sign. Identifying the variables $z_{t,x}$ across $x$
preserves $g$, cannot increase any $C_j$, and leaves the
polynomial multilinear since a path visits only one state per
step. This counter takes $m^2$ blocks.

## TM37 · The errors stay bounded through recursion

Use a bottom counter and zero or more serialized levels above it,
with sizes $m_i$ chosen separately, each at least 16. Every active
slot calls a copy of the preceding program on a fresh stretch
of stream. Inactive slots skip that stretch. Since the caller's
state is known during an active slot, widths add, up to constant
factors. More precisely the new width is at most the child's
width plus $O(m_i)$ dormant states. The clock locates the call
and the return. No data-dependent stack is needed.

Write $g_i$ for the actual linear gain at level $i$ from TM36,
and $G_i=\prod_{j\le i}g_j$ from the bottom up. All linear
coefficients are nonnegative so the composed linear gain is
$G=G_{\rm last}$. Uniformly in the number of levels, the sum
of absolute coefficients weighted by $(c/G)$ to their degree
is at most one for an absolute $c>0$.

Indeed TM36 bounds the single-level absolute generating polynomial
at $x\ge0$ by $g_ix/(1-Dg_ix)$ for some absolute $D\ge1$
when the denominator is positive. This uses the exact first
coefficient and a geometric majorant from degree two onward.
Substitution bounds the composed sum at $x$ by
$$
                \frac{Gx}{1-Dx\sum_i G_i}.
$$
Every $g_i\ge 2$, hence $\sum_iG_i\le2G$ and $c=1/(4D)$ suffices.

Use the [TM35 residue menu](menu-memory.md#tm35--fixed-memory-at-every-horizon)
of $s$ slots, $q/2<s\le q$. For any fixed stream the sign means
$\mu_j$ conditional on the menu satisfy
$\mathbb E\mu_j=b/(2N)$, $\mathbb E\mu_j^2\le1/(Ns)$,
$|\mu_j|\le3/s$. Retain each observation independently with
probability $\eta=\epsilon\min(1,s/G)$, substituting a fair
sign otherwise. The signed linear contribution is $\eta G/(2N)$.
For every higher monomial bound two distinct factors in expectation
by Cauchy–Schwarz and the rest pointwise. For $3\epsilon\le c$
their total cost is at most $\eta^2G^2/(c^2Ns)$, as in TM35.
Small absolute $\epsilon$ leaves advantage
$\Omega(\min(q,G)/N)$. Inactive inputs may be generated in
advance for this analysis. Only one sign per block is used.

## TM38 · Allocate the deadline from the bottom up

For bottom size $B$ and $k$ serialized levels of common size $m$,
the following bounds hold with absolute constants.
$$
 r_{\rm used}\le B^2(4m^3)^k,\qquad
 w=O(B+km),\qquad G\ge(3/16)^{k+1}Bm^k .
$$
The bottom saves a factor $B$ in time relative to serializing
every level. This is the source of the linear tradeoff in bits.

* **Below cubic.** At $\alpha=2$ use TM33. Otherwise set
  $a=3-\alpha$ and choose a fixed positive integer
  $k\ge(1-a)/a$. Take $B=\lfloor q^a\rfloor$ and
  $m=\lfloor q^{(1-a)/k}/2\rfloor$. The time is at most
  $q^{3-a}$, width is $O_\alpha(q^a)$, and gain is
  $\Omega_\alpha(q)$. Conversely TM33 gives
  $rw=\Omega(q^3)$ for this advantage.
* **Exactly cubic.** Take $k=\lfloor\sqrt{\ln q}\rfloor$,
  $B=1024^k$ and $m=\lceil 6(q/B)^{1/k}\rceil$. For large $q$
  both counter sizes diverge, $m\le 6.1(q/B)^{1/k}$,
  and the gain is at least $3q/16$. Time is at most
  $q^3(4\cdot6.1^3/1024)^k\le q^3$. Width is
  $\exp(O(\sqrt{\ln q}))$.
* **Above cubic.** Fix $B=16$ and choose a sufficiently large
  constant $m$ so $\ln(4m^3)/\ln(3m/16)<\alpha$. Use
  $k=\lceil\ln q/\ln(3m/16)\rceil$ levels. Time is $o(q^\alpha)$
  and width is $O_\alpha(\log q)$. The [TM35 lower bound](menu-memory.md)
  for polynomial time applies both here and at cubic time.

Thus the limiting working bits divided by $\log_2 q$ equal
$\max(3-\alpha,0)$ throughout the polynomial range. The exact
cubic deadline is where this normalization loses resolution.

[TM41](observation-value.md#tm41--a-comparison-valid-at-all-widths)
transfers this polynomial tradeoff to a class of finite measurement
tables using two separations of the one-round reply laws.

[Finite checks](check_counter_deadline.py) · [Resource comparison](../../RESOURCES.md)
