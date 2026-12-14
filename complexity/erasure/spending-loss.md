# Can we spend the same error allowance twice?

[Erasure](README.md) · [Exact and approximate cuts](compatible-cuts.md) · [Checks](check_spending_loss.py)

At zero excess, [ER180](compatible-cuts.md) gives a smallest
predictive memory at all times together if the auditor gets no
extra letters or if the source has full support. With a small
fixed allowance the situation changes even with **both**
assumptions. One tick on its own needs only the two display
states. Requiring the preceding tick to be as small as possible
forces an unbounded number of states at this one.

## ER184 · A sharp width tradeoff at fixed total excess

Use the [predecessor loss](correlated-streams.md) of a
deterministic machine displaying each arriving bit on **all**
inputs. Time is public, cleanup is charged. Fix any audit
horizon $h\ge0$ and allow total excess $E_h-H(X_{1:n})$
at most $\epsilon=10^{-4}$ bits. For arbitrarily large
$N=L^3$ with $L$ a power of two, there are binary sources
of full support with the following behavior at adjacent
ticks $t,t+1$. Write $w+1$ for the state budget at $t$ and
$k$ for the least total states needed at $t+1$ under that
budget. All other widths are free.

* With no previous restriction, **two** states suffice at $t+1$.
* The minimum feasible $w$ is $\Theta(N^{1/3})$.
* Throughout the feasible range,
  $k=\Theta(1+N/w^2)$. In particular using the minimum
  previous width forces $k=\Theta(N^{1/3})$.

The example has two independent demands given a hidden index.
One asks for an accurate approximation to a probability that
varies gradually with the index. The other occasionally asks
a uniformly random parity of that same index. An approximate
probability is cheap to describe, while helping even a little
on the parities requires many different state names.

### The two demands

First use a source with possible zeros in its law. Display
a uniform index $U\in\{0,\ldots,N-1\}$ in binary, then a
zero at tick $t$, then $h$ more zeros, then a bit $Z$ with

$$
          \Pr(Z=1\mid U=u)=p_u=\tfrac14+\tfrac{u}{2N}.
$$

Append a fixed-length binary record $W$, independent of $Z$
given $U$. With probability $\eta=\epsilon(1-1/N)$ it
contains a flag one, a uniform nonzero binary vector $J$
of the same length as $U$ and the bit $J\cdot U$ over the
binary field. Otherwise the record is all zeros. Thus
$I(U;W)=\eta$. A final small perturbation makes the
entire source positive.

Write $S$ for the state at $t$ and $R$ for the next state.
Put $D=(R,Z)$. For $h=0$ the incoming bit at $t+1$ is $Z$
itself and $D$ is equivalent to $R$. For $h>0$ it is a
zero and $Z$ is the last bit in the next auditor's block.

The total excess is at least

$$
 \underbrace{H(Z\mid S)-H(Z\mid U)}_{\text{probability error}}
                    +\eta-I(W;D).                         \tag{1}
$$

Indeed the summand of [ER180](compatible-cuts.md) for $Z$
is exactly the first term. All later summands together
dominate $I(U;W\mid D)$ by the cut inequality in
[ER182](compatible-cuts.md#er182--a-gap-with-full-support-and-a-fixed-error-allowance)
at $t+1$. This is the remaining term by conditional
independence. The two charges use disjoint summands.
Equality is attainable for any maps to $S,R$ respecting
causality and display. Keep the whole prefix before $t$,
and from $t+1$ on retain $R$ and all subsequent letters.
Then the conditioning information for each later summand
is exactly $D$ together with earlier record bits.

### What a state can buy

The probability error is the expected relative entropy in
bits of a Bernoulli law with parameter $p_U$ from the law
with the conditional mean parameter given $S$. There are at
most $w$ live states since one must display one. By Pinsker
the error is at least $2\mathbb E\operatorname{Var}(p_U\mid S)$.
Any $a$ distinct integers have uniform variance at least
$(a^2-1)/12$, by summing squared pair differences. Sum over
the cells and use convexity of the cube to get

$$
 H(Z\mid S)-H(Z\mid U)\ge (w^{-2}-N^{-2})/24 .
$$

Conversely keeping the leading $\log_2 m$ bits of $U$ for
a power of two $m\le N$ gives error at most $2/m^2$. The
parameter interval has length at most $1/(2m)$ and
$D_2(\operatorname{Ber}(p)\Vert\operatorname{Ber}(q))$
in bits is at most $(p-q)^2/(q(1-q)\ln 2)$ by $\ln x\le x-1$.

For any observation $D$ with $K$ possible values generated
from $U$ independently of $W$ given $U$,

$$
                       I(W;D)\le\frac{2\eta(K-1)}{N-1}.
$$

For a value $d$ of positive probability let $Q$ be the
posterior on $U$ and $b_j=\sum_u Q(u)(-1)^{j\cdot u}$.
The saving for parity $j$ is $1-h_2((1+b_j)/2)\le 2b_j^2$
by the same relative entropy inequality. Orthogonality of
the signs gives $\sum_{j\ne0} b_j^2=N\sum_u Q(u)^2-1$.
Since $\max_u Q(u)\le 1/(N\Pr(D=d))$, averaging the sum
over $d$ gives at most $K-1$. Average over the requested
parity and include the flag. In the other direction, if
$D$ reveals the first $\log_2 l$ index bits then $l-1$
nonzero parities are known, giving a saving of at least
$\eta(l-1)/(N-1)$.

### Matching budgets

Allow a perturbation of the excess estimates of at most
$\epsilon/(4N)$ as justified below. In (1) we have
$K\le2k$. Since $R$ is determined by $S$ and one bit and
the $h>0$ branch gets a constant bit there, also $K\le2w$.
For $w\le N/2$ we obtain

$$
            \frac1{32w^2}\le
           \frac{5\epsilon}{4N}+
           \frac{4\eta\min(k,w)}{N-1}.
$$

This gives $w=\Omega(N^{1/3})$ and $k=\Omega(1+N/w^2)$.
For larger $w$ these bounds are immediate.

For sufficiency take $w\ge 128L$, and let $m$ be the largest
power of two at most $\min(w,N)$. Keep the leading $\log_2 m$
bits at $t$. At $t+1$ keep just the leading $\log_2 l$ bits
plus the display, taking the smallest power of two $l$ with

$$
                    l\ge 1+\frac{2N}{\epsilon m^2}.
$$

For sufficiently large $L$ we have $m\ge64L$ and $l\le m$
since $64^3>4/\epsilon$. The saving $\eta(l-1)/(N-1)$
covers the entire probability error. The remaining cost
is at most $\eta$, leaving room for the perturbation. This
uses $k\le2l=O(1+N/w^2)$. For any smaller **feasible** $w$,
continue from a feasible previous state by storing it and
the incoming bit. This refinement costs at most $2(w+1)$
states at the next tick and can reproduce the old state for
all later transitions. The excess formula in ER180 shows
that this refinement only helps. Here $w<128L$, giving the
same claimed order. With unrestricted previous width just
store $U$ at $t$ and only display the next letter at $t+1$.
Equation (1) is then at most $\eta$ with the stated continuation.

Finally mix in independent fair strings with positive dyadic
probability $\rho$ small enough that
$\rho n+(n+1)h_2(\rho)<\epsilon/(4N)$. The flag estimate of
ER182 bounds the change in excess uniformly over all machines.
The constructions display every bit correctly even on formerly
impossible words. This proves the theorem.

### Why the tolerance matters

The second demand alone costs just under the allowance.
An additional fixed amount of slack would let the machine
ignore it and quantize the first probability to constant
accuracy. [ER182](compatible-cuts.md) uses a different
mechanism that survives a constant factor of slack. For
individual minima at tolerance $\epsilon$, what width can
always be achieved at the second tick with twice the total
allowance and the first individual budget? This separates
the cost of combining two error accounts from the cost of
making their encodings work together.

[ER186–187](advance-answers.md) give a bound with any fixed
positive slack. At two extra audit letters the sharp exponent
for the next width is two, even with twice the allowance.
