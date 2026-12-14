# How much can three clocks reveal?

The [first eight-state example](sharing.md#eight-states) had fourth-moment
contrast about $1.11\cdot10^{-136}$. The much shorter accessible window
$10,12,15,18$ and a different generator give

$$
 \frac{\sqrt3}{2}\sin(3\pi/5)\,e^{-23\pi/3}
 \simeq 2.8544\cdot10^{-11}
$$

before adding a strictly positive rate floor. The improvement is over
125 orders of magnitude. Detectability in a finite experiment is still
a serious limitation.

## BS9 · Sharp exponential cost of a rate floor

Three observers start together with periods 15, 10 and 6. As in
[BS4](sharing.md), require every pair's entire pooled record to be
reversal-blind and the three together to see time direction. Require
also that all experiments at up to three arbitrary times are blind.
Let $C(r)$ be the supremum of the absolute fourth sign-moment difference
on any four pooled readings over all stationary eight-state systems
with deterministic sign output and all off-diagonal rates at least
$r>0$. Stationarity need not be uniform. Then

$$
 \boxed{\displaystyle
 \frac{\sqrt3}{2}\sin(3\pi/5)\,e^{-23\pi/3}e^{-64r}
 \ \le C(r)\le 8e^{-64r}.}
$$

Thus $-\log C(r)/r\to64$ as $r\to\infty$. For any one four-read
experiment the total variation distance is half the absolute contrast,
because lower moments agree. The optimal constant is open.

### Upper bound

Write $K_t=e^{tQ}$ and $\Pi=\mathbf1\pi$ for stationary reset.
Two copies from any initial states can be coupled to agree after an
independent uniform reset of rate $8r$. Indeed subtract
$8r(\mathbf1\mathbf1^\top/8-I)$ from $Q$ to leave a valid generator,
then insert the uniform resets and share the subsequent randomness.
Thus every row of $K_t$ is within total variation $e^{-8rt}$ of
$\pi$, by starting the other copy in stationarity. Hence
$\|K_t-\Pi\|_{\infty\to\infty}\le 2e^{-8rt}$.

In the four-point moment expand each gap as
$K_t=(K_t-\Pi)+\Pi$. Equivalently isolate the product of the three
centered kernels by inclusion-exclusion. Every remaining term uses
at least one reset and factors into moments of shorter blocks, hence
is unchanged when the dynamics are reversed. The centered term for
gaps $a,b,c$ is $\pi F(K_a-\Pi)F(K_b-\Pi)F(K_c-\Pi)F\mathbf1$.
In the reverse law it is the same expression with gaps reversed.
Bounding the difference by the two norms gives $16e^{-8r(a+b+c)}$.
We can halve this estimate. The initial signed row
$\pi F(K_a-\Pi)$ has $\ell^1$ norm at most $e^{-8ra}$.
Indeed it is the covariance of a sign with the transition to the next
state, or equivalently $2p(1-p)$ times the difference of the next-state
laws conditioned on the two signs, with $p$ the probability of plus.
Their total variation is at most $e^{-8ra}$ by the same coupling.
The degenerate case of a constant sign is immediate.

The pooled timestamps modulo 30 are $0,6,10,12,15,18,20,24$.
Every four distinct timestamps span at least eight, by checking
successive quadruples including those across a period boundary.
Repeated timestamps reduce to fewer readings. The upper bound follows.

### A generator with a short visible window

Index the states by sign triples in lexicographic order with minus
first. Put $J=\mathbf1\mathbf1^\top/8$. Use the first sign $A$ as
the observation. Set $Q=(\pi/60)M+8r(J-I)$, where here $\pi$ in the
scalar factor denotes the circle constant, and

~~~text
M =
 -50   0   0  15   0   0  15  20
  15 -50   0  16   0  15   4   0
  20  15 -50   0  15   0   0   0
   0   4  15 -50  16   0   0  15
  15   0   0   4 -50  15  16   0
   0   0  20  15   0 -50  15   0
   0  16  15   0   4   0 -50  15
   0  15   0   0  15  20   0 -50
~~~

The rate floor and uniform stationarity follow by inspection. To see
what this matrix does, use unnormalized sign columns $A,B,C$. The
three orthonormal pairs are

$$
(p_1,q_1)=\tfrac14(A+C,-B(A+C)),\quad
(p_2,q_2)=\tfrac14(-AB(A+C),AB(A-C)),\quad
(p_3,q_3)=\tfrac14(B(A-C),C-A).
$$

Multiplication of signs is entrywise. On these pairs $M$ has respective
blocks $\left(\begin{smallmatrix}-d&j\\-j&-d\end{smallmatrix}\right)$
for $(d,j)=(50,20),(70,30),(50,12)$. Constants and $AC$ have eigenvalues
zero and $-60$. The [integer check](check_contrast.py) verifies the
decomposition directly.

Thus the rotation periods in the sense of BS3 are $3,2,5$, in that
order. Multiplication by $A$ swaps $q_1,p_2$ and $q_2,p_3$, takes the
constant unit vector to $(p_1-q_3)/\sqrt2$, and exchanges the other
end combination with $AC/\sqrt8$. The minus sign at the second end
just negates the traversal formula in [BS3](construction.md).
The reflection proof works without distinct damping rates for the
blind steps and for every experiment with fewer than four readings.
Each pair's clocks share one of these blind steps.

The gaps $2,3,3$ at timestamps $10,12,15,18$ give a nonzero forward
product of absolute sine factors
$\sin(2\pi/3)|\sin(3\pi/2)|\sin(3\pi/5)$.
The reverse product is zero because the first plane would receive
gap three. Damping is
$\exp(-\pi(50\cdot2+70\cdot3+50\cdot3)/60-8r\cdot8)$.
This proves the lower bound. The baseline matrix arose by optimizing
over orthogonal coordinates inside each sign eigenspace and then
recovering the simple integer entries. The search does not prove
optimality.

[Hidden resets under active control](../../complexity/foundations/coalitions.md#fc27--how-much-of-a-long-test-survives-random-erasure)
uses the factorization at a reset for adaptive experiments with
a discrete survival probability. There the test can stop early
and start over. The question is how many calls it takes to turn
a small difference into a reliable distinction.

## BS5 · What remains

Even at a small floor the two bounds differ greatly. What is the best
coefficient for a span-eight experiment? For uniform stationary chains
adding rate-$8r$ uniform reset multiplies every first-visible contrast
of span $s$ by exactly $e^{-8rs}$. Conversely, one can subtract this
floor while preserving uniform stationarity. The expansion by reset
locations is triangular in the shorter moments, so equality of all
forward and reversed laws on any schedule is preserved in both
directions. This reduces the uniform fixed-window problem to optimizing
the zero-floor coefficient.

[Random waits](random-waits.md) · [Research register](../../research/README.md)
