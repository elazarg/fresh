# Two safe clocks can erase the arrow when mixed

At each tick choose a rate $r>0$, wait for two independent exponential
stages of that same rate, read the bit, and repeat independently. Keep
only the bits. Every fixed choice of rate is [safe](gamma.md). A fair
coin choosing between rates 1 and 32768 at each tick can nevertheless
make the whole bit record agree with its reverse.

## BS13 · The exact range in which every mixture is safe

Suppose the rate is drawn from an arbitrary distribution supported on
$[a,b]$ with $0<a\le b$. **Every** such distribution preserves every
visible arrow of time if and only if

$$
                    b/a\le 7+4\sqrt3 .
$$

Above this threshold there is a failing distribution supported on the
two endpoints. It need not be fair. This is a worst-case statement
over mixing laws.

### Proof

By the [clock comparison theorem](random-waits.md), we need injectivity
on the open right half-plane of the mixture of $r^2/(z+r)^2$.
Positive weights send the upper half to strictly negative imaginary
parts, the lower half to positive imaginary parts, and the real ray
decreases strictly. Thus a collision need only be excluded for distinct
$z,w$ with positive real and imaginary parts.

Write $m=(z+w)/2$. Up to a common factor the divided differences
whose average must be nonzero are
$$
                   D_r=\frac{r^2(m+r)}{(z+r)^2(w+r)^2}.
$$

For $a\le s<t\le b$ put
$\phi(u)=\arg(u+s)-\arg(u+t)$, positive in this quadrant.
As $r$ increases from $s$ to $t$, the change in the continuous argument
of $D_r$ is

$$
                 2\phi(z)+2\phi(w)-\phi(m).
$$

Two geometric facts give the needed bound.

1. $\phi(u)<\arcsin((t-s)/(t+s))$. Indeed $(u+t)/(u+s)$ lies in the
   open disk of diameter $[1,t/s]$, by inversion of $\Re(u+s)>s$.
   Take the tangent from zero.
2. $\phi(m)\ge\min(\phi(z),\phi(w))$. The superlevel sets of $\phi$
   in the quadrant are convex. For $u=x+iy$ the condition
   $\phi(u)\ge\eta>0$ is
   $(x+s)(x+t)+y^2\le (t-s)y\cot\eta$, a disk inequality.

The argument change is therefore less than
$3\arcsin((b-a)/(b+a))$ and greater than $-\pi/2$.
When $b/a\le7+4\sqrt3$, the upper bound is at most $\pi$.
By compactness over $r\in[a,b]$ the arguments lie in an interval
of width strictly less than $\pi$. Averaging cannot give zero.

Conversely if $b/a>7+4\sqrt3$, the open disk for the endpoint pair
contains a point of argument $-\pi/3$. Thus for some $\Re z>0$,

$$
             \frac{z+b}{z+a}=\rho e^{-i\pi/3}.
$$

Take probability $p=b^2/(b^2+\rho^3 a^2)$ at $a$ and the remainder
at $b$. The derivative of the mixture vanishes at $z$ because

$$
             \frac{p a^2}{(z+a)^3}+
             \frac{(1-p)b^2}{(z+b)^3}=0 .
$$

A holomorphic function with a critical point in its domain cannot be
injective there, by its local power expansion. This proves both directions.

## BS14 · A fair coin and fourteen physical states

Here is a direct witness. Its mechanism is a derivative zero, so we can
build the system without finding two distinct points of equal transform.

Take $b=32768=32^3$ and $a=1$. The fair mixture has transform

$$
        L(z)=\tfrac12\left((1+z)^{-2}+b^2(b+z)^{-2}\right).
$$

Set $\rho=1024$ and
$z=x+iy=(b-1)/(\rho e^{-i\pi/3}-1)-1$.
The ratio above is exactly $\rho e^{-i\pi/3}$ and $\rho^3=b^2$,
so $L'(z)=0$. We have $14.98<x<14.99$, $27.73<y<27.74$ and
$y/(x-1)<2<\cot(\pi/7)$. The last inequality follows, for instance,
from $\arctan(1/2)>1/2-(1/2)^3/3>\pi/7$.

Start with two identical seven-cycles. Use the same clockwise and
counterclockwise rates on both, given by their sum and difference
$$
           u+v=\frac{x-1}{1-\cos(2\pi/7)},\qquad
           u-v=\frac{y}{\sin(2\pi/7)}.
$$
Both rates are positive. Add uniform reset on all 14 states at rate one,
giving a baseline generator $Q_0$. On each first Fourier plane it has
the same real rotation block with eigenvalues $-x\pm iy$.

Mark vertex 0 of the first cycle and vertices 0 and 1 of the second.
The baseline bit is reversible because reflecting the first cycle about
vertex 0 and the second about the midpoint of 0 and 1 preserves the bit
and transposes $Q_0$.

Let $E$ have just one nonzero block, with rows in the first cycle and
columns in the second. Indexing both by $0,\ldots,6$, set

$$
                 E_{i,7+j}=\frac27\cos(2\pi(i-j)/7).
$$

This is the orthogonal first-plane projection placed between the two
copies. Thus $E^2=0$, $E$ kills constants on both sides and $E$ commutes
with $Q_0$. With $\delta=1/10$ put $Q=Q_0+\delta E$. All off-diagonal
rates remain positive since $2\delta/7<1/14$. The stationary law is
uniform, and

$$
              e^{tQ}=e^{tQ_0}+\delta t e^{tQ_0}E .
$$

On the relevant plane the expectation of the correction uses
$\mathbb E[T e^{-zT}]=-L'(z)=0$ and its conjugate. In particular
**the entire 14-state sampled matrix is identical for the two generators**.
This proves blindness at every word length under the mixture.

### Why the bit sees time direction before sampling

Let $K(t)$ denote the baseline block on the three marks and let
$D(t)$ be the restriction of $t e^{tQ_0}E$. Its only possible nonzero
entries are in row one and columns two and three. Write $P(t)$ for
the transition on a single cycle without reset, and put
$g(t)=e^{-t}P(t)_{00}$.

The reset term of $K(t)$ is a multiple of the all-ones matrix.
For the other term its first entry stands alone with value $g(t)$.
The lower two-by-two block has diagonal $g(t)$ and off-diagonals
$e^{-t}P(t)_{01},e^{-t}P(t)_{10}$.

Let $d_0(t),d_1(t)$ be the two entries of the first row of $D(t)$,
and set $a_j(t)=e^{-t}P(t)_{j,1-j}$ for $j=0,1$.
The three-mark probability difference at gaps $t,s$ equals

$$
     \frac{\delta}{14}\sum_{j=0}^1
            \big(d_j(t)a_j(s)-d_j(s)a_j(t)\big).
$$

Indeed $D(t)D(s)=0$, the terms involving $g$ or uniform reset cancel,
and the baseline has zero difference by reflection. For any fixed
$s>0$ both $a_j(s)$ are positive. The first term in the sum over $j$
as a function of $t$ is $t e^{-xt}$ times a sinusoid with nonzero
cosine coefficient
$(2/7)(a_0(s)+a_1(s)\cos(2\pi/7))$.
The subtracted terms are linear combinations of ordinary exponentials
in $t$ with no factor of $t$, since the cycle is diagonalizable.
They cannot cancel that sinusoid times $t$ identically. Hence some
three readings distinguish the directions. By [BS11](gamma.md) either
constituent clock alone preserves the visible arrow.

## BS15 · How many states does mixing need?

The fair example gives an upper bound of 14. At least seven states
are needed for any finite mixture of two-stage rates. On at most six
states the [sector bound](gamma.md#lower-bound) puts all spectral
points of $-Q$ within absolute argument $\pi/3$. For nonreal points
in the upper half of this sector, $\phi(u)<\pi/3$ for any two positive
rates. The divided-difference proof of BS13 therefore applies without
a rate ratio restriction. It applies also to the derivative by taking
$z=w$. So the transform separates the spectral points and has nonzero
derivatives there. Interpolation recovers every deterministic gap.

Is the cost of the two seven-cycles necessary? The present example
duplicates a single high-frequency mode to exploit a derivative zero.
A different construction could try to use two distinct modes with
equal transform values.

[Checks](check_waits.py) · [Overview](README.md)
