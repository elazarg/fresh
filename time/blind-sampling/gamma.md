# A third exponential wait can erase time direction

One bit is read repeatedly, each time after a new independent wait.
Keep the order and discard the timestamps. A clock is **safe** if
every bit that reveals time direction at some continuous times still
reveals it in the sampled law. The comparison is between entire
stationary laws. See the [two-clock criterion](random-waits.md).

## BS11 · A sharp threshold, including the exact number of states

A gamma wait of shape $\alpha>0$ and rate $\lambda>0$ has transform
$L(z)=(1+z/\lambda)^{-\alpha}$. For integer shape it is the sum of
$\alpha$ independent rate-$\lambda$ exponential waits.

* Shapes $0<\alpha\le2$ are safe.
* For $\alpha>2$, the smallest hidden state count for a visible arrow
  that this clock completely erases is

$$
\boxed{\displaystyle n_{\min}(\alpha)=
 \max\left(4,\ \left\lfloor\frac{2\alpha}{\alpha-2}\right\rfloor+1\right).}
$$

The bound applies to arbitrary stationary finite continuous-time systems
with a deterministic binary output. It is attained with uniform stationarity
and positive rates on every directed edge. In the examples three readings
are enough to see the arrow before random sampling.

| Shape | Least hidden state count |
|---|---:|
| 2 | Impossible |
| 2.01 | 403 |
| 2.5 | 11 |
| 3 | 7 |
| 4 | 5 |
| 5 and larger | 4 |

Rescaling time reduces the proof to $\lambda=1$.

### Lower bound

The map $z\mapsto1+z$ sends the open right half-plane into an argument
range of width $\pi$ with neither endpoint included. Hence the negative
power is injective for $\alpha\le2$. For $\alpha>2$, bounding the
possible arguments on $n$ states gives more information.

Every nonzero eigenvalue $z$ of $-Q$ satisfies

$$
                        |\arg z|\le \pi/2-\pi/n .
$$

This is the [generator sector bound](https://projecteuclid.org/journals/electronic-journal-of-probability/volume-15/issue-none/Embeddable-Markov-Matrices/10.1214/EJP.v15-733.pdf#page=7).
Here is a proof in the stationary setting. Restrict to the positive
stationary support. The off-diagonal flows $\pi_i Q_{ij}$ are balanced
at every vertex, so decompose them into positive multiples of directed
simple cycles by subtracting the minimum flow around a cycle until
no edges remain. The quadratic form
$\langle f,-Q f\rangle_\pi$ is the corresponding positive sum of
cycle forms $\sum_{i\to j}\bar f_i(f_i-f_j)$. On a cycle of length $l$
the Fourier eigenvalues of identity minus shift are $1-e^{2\pi i k/l}$,
inside the stated sector since $l\le n$. The sector is convex. Substituting
an eigenvector proves the inequality.

For nonreal $z$, adding one makes the bound on the absolute argument
strict. Thus if $\alpha(\pi/2-\pi/n)\le\pi$, the sampled eigenvalues
cannot coincide for distinct original eigenvalues. The derivative of
$L$ is nonzero there too. [Polynomial interpolation](random-waits.md#why-the-complex-condition-suffices)
recovers every deterministic transition from the sampled one.
Consequently erasure needs $n>2\alpha/(\alpha-2)$.

Finally a binary observation on at most three states marks a singleton
or its complement, or is constant. The probability of visiting a fixed
state at all specified instants is its stationary mass times a product
of return probabilities at the gaps. This is unchanged under reversal.
Inclusion-exclusion recovers every binary word. Thus at least four
states are necessary.

### A resonant directed cycle

Fix $n\ge4$ with $n>2\alpha/(\alpha-2)$. Let $\theta=2\pi/n$,
$h=\tan(\pi/\alpha)$ and write $J$ for uniform reset. With $P$ the
one-place cyclic shift, take

$$
 Q_0=c(P-I)+(J-I),\qquad
 c=\frac{2h}{\sin\theta-h(1-\cos\theta)}>0 .
$$

The denominator is positive by the strict state bound. The first
Fourier plane of $-Q_0$ has eigenvalues $x_1\pm i y_1$, where

$$
 x_k=1+c(1-\cos(k\theta)),\qquad y_k=c\sin(k\theta).
$$

Now $y_1/(1+x_1)=h$, so $L(x_1+i y_1)=L(x_1-i y_1)$ is real.
**The sampled matrix is scalar on the whole first plane.**
The generator is not scalar there. This freedom lets us change the
continuous-time dynamics while protecting sampled reversibility.

Mark adjacent vertices 0 and 1, using their common bit.
In the sum and difference basis of those two coordinates write
$H(t)$ for the restriction of $e^{tQ}$ to their two-by-two block.
For any uniformly stationary generator the probability of three marks
at gaps $t,s$ is $2(H(t)H(s))_{11}/n$. Therefore the arrow is visible
if $H_{12}(t)$ and $H_{21}(t)$ are linearly independent functions.
Indeed their two-by-two evaluation determinant is exactly the difference
up to the factor $2/n$.

### Five or more states

Use orthonormal cosine and sine vectors centered at the midpoint of
the marked pair, proportional to $\cos(k\theta(j-1/2))$ and
$\sin(k\theta(j-1/2))$ at vertex $j$. Restricting these to the two
marks and changing to the sum and difference basis gives two nonzero
diagonal entries for each $1\le k<n/2$. Their product is
$\pm(2/n)\sin(k\theta)$ with a common sign convention.

On the first plane scale the cosine vector by $d>1$ and leave all other
directions fixed. Call this invertible operator $S$. Replace the generator
by $Q=S Q_0 S^{-1}$. For $d$ sufficiently close to one all jump rates
remain strictly positive by continuity. Uniform stationarity persists.
The sampled transition is **exactly unchanged** because $S$ commutes
with the scalar sampled block. The original sampled bit was reversible.
Reflection of the cycle about the midpoint exchanges the two marked
vertices and conjugates the original generator to its transpose. The
same reflection works for its sampled kernel.

Before sampling, up to the common orientation sign the new off-diagonal
entries in the marked block are

$$
 H_{12}(t)=d f_1(t)+B(t),\qquad
 H_{21}(t)=-d^{-1} f_1(t)-B(t),
$$

$$
 f_k(t)=(2/n)\sin(k\theta)e^{-x_kt}\sin(y_k t),\qquad
 B(t)=\sum_{2\le k<n/2} f_k(t).
$$

The constant mode and possible alternating mode have zero cross term.
The second plane exists for $n\ge5$, and all the displayed decay rates
are distinct, so $B$ and $f_1$ are linearly independent. Since
$d\ne d^{-1}$, the new bit reveals time direction with three readings.

### Four states

There is only one rotation plane, so scaling it would leave proportional
cross terms. Instead rotate the alternating unit vector $a$ toward the
first cosine vector through a small nonzero angle, using an orthogonal
operator $S$ fixing constants and the sine vector. Put $Q=S Q_0 S^\top$.
Again all rates are positive for sufficiently small angles. This time
the sampled matrix itself is symmetric. It is an orthogonal conjugate
of a symmetric matrix with one scalar plane and two real modes.

To check the continuous-time arrow, let $a'=Sa$, and let $r,s$ be its
two marked components in the sum and difference basis. Both are nonzero
since the original alternating vector restricts to the difference axis
and the cosine vector to the sum axis. For the new marked block,

$$
 \tfrac12(H_{12}(t)+H_{21}(t)) =
 rs\big(e^{-x_2t}-e^{-x_1t}\cos(y_1t)\big).
$$

This follows by subtracting the constant and alternating projections
from the identity to get the plane projection. The antisymmetric part
is a nonzero multiple of $e^{-x_1t}\sin(y_1t)$, since the rotated
cosine and unchanged sine still have independent restrictions.
The two functions are independent, proving the remaining case.

## BS12 · Comparing two gamma clocks

For an unsafe shape $\alpha>2$ and rate $\lambda$, blindness under
this clock implies blindness under a second gamma clock of shape
$\beta$ and rate $\mu$ for **every** system exactly when
$\mu=\lambda$ and $\beta/\alpha$ is a positive integer.

The stated condition suffices by taking independent sums of waits.
For necessity, consider $z=-\lambda+R e^{i\pi/\alpha}$ and its conjugate
for real $R$ sufficiently large. The first clock identifies these points.
The [two-clock criterion](random-waits.md) forces
$\beta\arg(\mu-\lambda+R e^{i\pi/\alpha})\in\pi\mathbb Z$
throughout that interval of $R$. Continuity forces the argument to be
constant, so $\mu=\lambda$. The integer condition follows.

[Two safe clocks with an unsafe mixture](mixture.md) · [Checks](check_waits.py)
