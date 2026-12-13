# How many bits can an observer inspect without seeing anything?

[One known bit](one-clean-bit.md) · [Fixed-start comparison](small-width.md) · [Checks](check_local_marginals.py)

A reversible register has $w\ge2$ physical bits, one bit of
entropy deficit and a free random program as in [ER63](one-clean-bit.md).
Given the program, it starts uniformly on a specified half of the
cube. The program may choose this half. Equivalently, a reversible
initial encoding of a known bit and $w-1$ random bits is free.
At each tick one input bit selects a permutation of the cube.
The reader sees the whole current state, program and time, and
guesses the latest bit. Bias is twice success probability minus one.

Require **every** set of $s$ bits to be jointly uniform, conditional
on the program and any fixed input prefix, including the empty one.
The observer can even choose the next bit to inspect adaptively
within that snapshot. Each transcript fixes at most $s$ bits.
Observations across several ticks are a different condition.

Let $A_s(n,w)$ be the best guaranteed bias at every prefix and
tick, averaged over initial randomness and program. Then

$$
 A_{w-1}(n,w)=1/n,\qquad
 A_{w-2}(n,w)=\Theta\!\left(\frac{\min(w,n^{1/3})}{n}\right).
$$

In the second case $A_{w-2}(n,w)\sim w/n$ whenever
$w=o(n^{1/3})$, even at fixed $w$. Arbitrarily many physical bits
still leave a gap from the order $n^{-1/2}$ available when only
one designated register of $w-1$ bits must stay uniform.
An observer missing one coordinate forces a single usable parity.
Missing two permits the machine to move a parity constraint from
one set of coordinates to another.

## ER74 · What can remain hidden

Write the physical bits as signs $x_1,\ldots,x_w$ and put
$F_0=\prod_i x_i$, $F_i=F_0x_i$ for $1\le i\le w$.
A reversible trajectory at any fixed prefix has density $1+f$
relative to uniform measure, with $f$ a balanced sign function.
Uniformity of the specified marginals is equivalent to vanishing
of the Fourier coefficients of $f$ at every degree up to $s$,
by expanding each marginal in products of coordinates. This is
the classical [Xiao–Massey spectral criterion](https://www.isiweb.ee.ethz.ch/archive/massey_pub/pdf/BI431.pdf#page=1).

For $s=w-1$ only $f=\pm F_0$ is possible. Each input permutation
must therefore permute the two parity classes, since the other
class is the complement of a reachable one. The parity itself
is a reversible two-state machine. Conditional on that parity,
the state is uniform in its class, hence extra coordinates give
no better prediction. [ER51](small-width.md) gives $1/n$, attained
by flipping one coordinate according to the input at a uniformly
chosen tick and guessing randomly elsewhere.

For $s=w-2$ the product $F_0f$ has degree at most one. Squaring
a linear combination of $1,x_1,\ldots,x_w$ and comparing the
nonconstant coefficients with zero shows all pairwise products
of coefficients vanish. Therefore exactly the signs $\pm F_i$
are allowed.

Now fix a program and average over independent fair input bits.
The density at any tick is $1+\sum_{i=0}^w p_iF_i$ with
$\|p\|_1\le1$. Initially $p$ is a signed unit vector. A fixed
input permutation transports reachable $F_i$ by composition
with its inverse. This respects negation and orthogonality,
so it maps each reachable direction to a distinct signed
direction. Extend the map arbitrarily to a signed permutation
of all $d=w+1$ indices. If $a,b$ are the two resulting images
of $p$, the new vector is $q=(a+b)/2$ and the optimal fair-input
bias at this tick is the total variation

$$
 G(a,b)=\tfrac12\mathbb E_{x\text{ uniform}}
            \left|\sum_i(a_i-b_i)F_i(x)\right|.
$$

The two images need not arise from arbitrary independent signed
permutations. Keeping track of one constraint below will recover
the sharp coefficient $w$.

## ER75 · A bound independent of the number of physical bits

For every integer $L\ge1$,

$$
 n A_{w-2}(n,w)\le\min\{w,\ L+\sqrt{2n/L}\}.
$$

**Rank potential.** Write $|z|_{(i)}$ for decreasingly ordered
magnitudes, indexed from one. Put

$$
 V_L(z)=\sum_{i=1}^{\min(L,d)}(L+1-i)|z|_{(i)}.
$$

This is convex and positively homogeneous, as a maximum of
signed linear forms. For signed permutation images $a,b$ of
$p$ with at most $L$ nonzero entries we claim

$$
 G(a,b)\le V_L(p)-V_L((a+b)/2). \tag{1}
$$

It suffices to check $0,\pm1$ vectors. Indeed, replace each
coordinate by its sign times the indicator that its magnitude
exceeds $u$ and integrate over $u\ge0$. The left side is
subadditive and the potential of the midpoint is at most the
integral of midpoint potentials. The potential of $p$ is
exactly its corresponding integral because ordering never changes.

At one such level let $k$ be the size of each support, $h$ the
number of indices in the first support alone and $c$ the number
in both with opposite signs. The midpoint has $k-h-c$ unit
magnitudes and $2h$ halves. When $k-c+h\le L+1$, subtracting
the potentials gives exactly

$$
 c(L+1-k)+\frac{c(c-1)}2+\frac{h^2}2. \tag{2}
$$

The gain is at most $c+h/2$. Each cancellation contributes at
most one, and the $2h$ remaining half terms can be paired. Two
distinct signed parities agree half the time, so each pair costs
at most $1/2$ in expected absolute value. For $k\le L$ this
proves (1) in the displayed range. If $k-c+h>L+1$, imagine
extending the weights below zero in the calculation of (2).
Replacing these negative weights by zero reduces the drop by
$r(r+1)/4$ for $r=k-c+h-L-1\le h-1$. The remaining $h$ term
is still at least $h/2$, proving (1).

**Clipping.** Set $\alpha=1/L$. Split every vector into its
coordinatewise clipping $C$ to $[-\alpha,\alpha]$ and excess
$R=I-C$. Each excess has at most $L$ nonzero coordinates.
Coordinatewise,

$$
 |R((a+b)/2)|\le |(R(a)+R(b))/2|.
$$

For opposite signs this follows by subtracting the smaller
magnitude first, and for equal signs by convexity of the
positive part. Thus (1) bounds the total gain from the excess
by the initial $V_L(R(p))\le L$, by telescoping.

For the clipped part define $J(z)=\sum_i j(z_i)$ with
$j(u)=u^2$ for $|u|\le\alpha$ and $j(u)=2\alpha|u|-\alpha^2$
otherwise. For any $x,y$,

$$
 j(x)\ge j(y)+2C(y)(x-y)+(C(x)-C(y))^2.
$$

Indeed $j(x)=\max_{|v|\le\alpha}(2vx-v^2)$, and projection
onto the interval loses at least the squared distance from its
maximizer when trying $v=C(y)$. Apply this at $y=q_i$ to both
children and average. By orthogonality and the squared-distance
identity,

$$
 G(C(a),C(b))^2\le\tfrac14\|C(a)-C(b)\|_2^2
                  \le J(p)-J(q).
$$

Initially $J(p)\le2/L$. Cauchy–Schwarz over $n$ ticks and the
triangle inequality give the second bound. This calculation
uses a rank drop in the spirit of [Braverman et al., Lemma 4](https://www.ias.edu/sites/default/files/math/Braverman_Rao_Raz_Yehudayoff.pdf#page=6).
Here the reader observes signed parities, and the clipped
quadratic is what removes the width dependence.

**Saving the last unit.** For $L=d-1=w$, (1) also holds at
levels with $k=d$ provided $c$ is even. Indeed $h=0$ there,
and (2) gives $c(c-1)/2$. Pair the cancellations themselves
to bound their gain by $c/2$. The same reasoning works for
any block of $d'$ directions with potential $V_{d'-1}$.

When $w$ is even the product of all $F_i$ equals one.
At full support every direction is reachable. Composition with
each inverse permutation preserves this product, so each signed
permutation has an even number of sign changes. At full support
the signs of $a$ and $b$ therefore disagree evenly. This proves
the $w$ bound by telescoping (1).

When $w$ is odd the unique nonempty product of distinct $F_i$
equal to one is the product over $1\le i\le w$. Indeed, a subset
of $k$ factors has product $F_0^k$ times the product of its
selected coordinates with positive index. Until all $d$ directions
are reachable, (1) with $L=w$ applies directly. Reachability here
allows either sign and can include directions with zero mean.
Once all directions are reachable they remain so. Both permutations
must then fix direction zero up to sign and preserve the positive
index block with an even number of sign changes. Switch to the
potential

$$
 |p_0|+V_{w-1}((p_i)_{i=1}^w).
$$

This never exceeds $V_w(p)$ by sorting the weights. It pays for
both blocks separately by the scalar triangle gap for two signed
copies of one magnitude and the even cancellation argument.
Thus the switch only decreases the available budget. This proves
the first bound in both parities. Averaging over programs preserves
both bounds, and any guarantee at every word holds on fair words.

## ER76 · One operation per tick suffices for the order

For integers $1\le r\le w$ and $k\ge1$,

$$
 A_{w-2}(n,w)\ge
 \frac{r}{n+k-1}\left(1-\frac{2r^3}{k}\right).
$$

Choose $r$ independent parity directions from
$F_0,F_1,\ldots,F_{w-1}$. These form part of a binary linear
coordinate system, since $F_0F_i=x_i$ recovers the first
$w-1$ coordinates and then $F_0$ recovers the last.
Any signed permutation on these directions has an affine
reversible implementation in those coordinates.

Start with density one plus the first chosen parity. At each
internal tick choose $i$ uniformly from $1,\ldots,r$, independently
in the program. On a zero input do nothing. On one, swap directions
$i$ and $i+1$ when $i<r$, or negate the last direction when $i=r$.
At each fixed prefix the density remains one plus a signed parity.
Given the schedule and fair inputs, the mean coefficient vector
starts at $(1,0,\ldots,0)$ and stays decreasing and nonnegative.
The two possible operations on this vector are averaging adjacent
entries and zeroing the last entry. The best bias is respectively
$(p_i-p_{i+1})/2$ and $p_r$, exactly the decrease of $V_r$.
The reader can use the $i$th parity alone, which breaks likelihood
ties in favor of its sign.

To bound the remaining potential put $v_i=r+1-i$,
$u_r=\sum_j v_j$ and $u_i-u_{i+1}=2\sum_{j\le i}v_j$.
Then $u_1\le2r^3$. By summation by parts,

$$
 \mathbb E[u\cdot(p-q)\mid p]
 =\frac1r\left(\sum_{i<r}(u_i-u_{i+1})
                        (p_i-p_{i+1})/2+u_r p_r\right)
 =V_r(p)/r.
$$

The potential never increases, so $k\mathbb E V_r(p_k)\le r u_1$.
The expected total gain is at least $r(1-2r^3/k)$.

As in [ER51](small-width.md), place the $k$-tick run with a
uniform start in $2-k,\ldots,n$. Simulate any earlier steps on
fair program bits when choosing the initial parity. The reader
uses the internal schedule's decoder and ignores these earlier
bits. Outside the run guess fairly and do nothing. Mask every
real input by a fresh fair program bit and undo it on prediction.
Each real tick sees each internal position once across the starts,
with the correct fair-input law for every fixed word. The
marginal condition holds even with all masks and simulations
fixed. This proves the bound.

Taking $k=4r^3$ and $r=\min(w,\lfloor n^{1/3}\rfloor)$ gives
the asserted order, using $L=\lceil n^{1/3}\rceil$ above.
For $w^3=o(n)$ take $r=w$ and $k=\lceil\sqrt{nw^3}\rceil$.

**Physical locality.** For $r\le w-1$ choose just the omissions
$F_1,\ldots,F_r$. Swapping two directions now takes one physical
swap. Negating the last uses flips on coordinates $r$ and $w$.
All other selected parities see both flips. Thus the same order
is attainable using at most two touched bits per update, after
initialization. The global parity readout still has a cost if
one charges for reading coordinates.

**Next test.** With only $w-3$ visible bits, multiplying the
density deviation by $F_0$ gives a Boolean polynomial of degree at
most two. Its possible images need no longer be orthogonal.
Can this additional freedom change the exponent $2/3$?

**Resolved.** [ER77–80](integer-vectors.md) prove that the
exponent is unchanged for every fixed number of missing bits
from two upward. [ER81–83](exchangeable.md) bound a class of
swap constructions. [ER84–85](two-times.md) show what happens
when the observer can also inspect one bit a tick later.
