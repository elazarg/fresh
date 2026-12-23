# How much can exact tests on coordinate boxes prove?

Let $\Theta=\Theta(C_7)$, $t=7\cos(\pi/7)/(1+\cos(\pi/7))$ and
$V_n=(\mathbb Z/7)^n$. Two words are confusable if every difference
is $0$ or $\pm1$. Let $\alpha_n$ be the largest size of a code,
with $\alpha_0=1$. The question here is whether a two-point bound
can beat $t$ if augmented by **all valid code inequalities on large
coordinate boxes**.

## The relaxation and its exact exponential rate

A box $D=\prod_i D_i$ has a free coordinate wherever $D_i=\mathbb Z/7$.
All other alphabets may be arbitrary proper subsets, including sets
of six letters. Write $\mathcal P(D)$ for the convex hull of the
indicators of all codes contained in $D$, including the empty code.

Maximize $\sum_{x\in V_n} f(x)$ over real functions satisfying

1. $f\ge0$, $f(0)=1$ and $f(x)=0$ for every nonzero confusable
   difference $x\in\{0,1,-1\}^n$.
2. $\widehat f\ge0$, using the unnormalized Fourier transform.
3. $f|_D\in\mathcal P(D)$ for **every** box with at most $k$ free
   coordinates. Different boxes can use different convex decompositions.

Call the optimum $L(n,k)$. This upper bounds $\alpha_n$. Indeed a
nonempty code $C$ has the feasible normalized autocorrelation

$$
 f_C(x)=|C|^{-1}\sum_{y\in C}\mathbf1_C(x+y).
$$

Its mass is $|C|$, its transform is $|\widehat{\mathbf1_C}|^2/|C|$,
and each restriction averages the indicators of $(C-y)\cap D$.

**Theorem.** For any sequence $k/n\to s$ with $0\le k\le n$,

$$
  \lim_{n\to\infty} L(n,k)^{1/n}
     =\min\{t,\ \Theta^s(7/2)^{1-s}\}. \tag{1}
$$

In particular the rate is exactly $t$ for $s\le0.749$, using only
the [200-coordinate construction](NOTES.md) for a numerical lower
bound on $\Theta$. This includes testing every box that omits just
one letter in each of $\lceil0.251n\rceil$ coordinates. The statement
concerns the growth rate. The finite optimum can be smaller than $t^n$.

This also handles the [Fourier box inequalities](spectrum.md) for the
probability measure $7^{-n}\widehat f$. Indeed every clique lies in a
product of adjacent pairs, so condition 3 implies its $f$-mass is
at most one. In the Fourier proof the tensor kernel's absolute row
at zero has a cover by such cliques of cost $(h+2)^{|I|}$. Its
pairing with $f$ is bounded by that cost, and Fourier inversion
gives precisely the same inequalities, including arbitrary shifts.
This implication concerns two-point data. It does not give a common
code or actual code weights representing the measure.

## Upper bounds

For $K(0)=1$, $K(\pm1)=1/(2\cos(\pi/7))$ and zero elsewhere,
$\widehat K\ge0$ and $\widehat K(0)=7/t$. The pairing of $f$ with
$K^{\otimes n}$ equals one by condition 1. Keeping its constant
Fourier term gives $\sum f\le t^n$.

Take a box with $k$ free coordinates and independent uniformly
translated adjacent pairs in the remaining coordinates. Its
projection onto the free coordinates takes every code injectively
to a code, so its $f$-mass is at most $\alpha_k$. Averaging gives

$$
  L(n,k)\le \min\{t^n,\ \alpha_k(7/2)^{n-k}\}. \tag{2}
$$

The limit $\alpha_j^{1/j}\to\Theta$ follows from products of codes
and superadditivity of the logarithms.

## A different two-point function at the Lovász value

Write $c=\cos(\pi/7)$, $p=t/7$, $u=2p$, and let $e$ be the
indicator of zero on one letter. Use the functions

$$
 r(x)=\frac{c+\cos(6\pi x/7)}{1+c},\quad
 h=r-e,\qquad v_z=(1-z)e+zp\mathbf1,\quad 0\le z\le1.
$$

Here $h$ is nonnegative, supported on the four far letters, and
has mass $t-1$. Define

$$
 F=e^{\otimes n}+
      \int_0^1\sum_{i=1}^n h(x_i)\prod_{j\ne i}v_z(x_j)\,dz . \tag{3}
$$

One way to obtain the integral is to order coordinates by independent
uniform times. In the summand for $i$, use $p\mathbf1$ on earlier
coordinates and $e$ on later coordinates. Conditional on the time
$z$ at $i$, the other factors average to $v_z$.

Condition 1 holds term by term. To verify positivity, note that
$\widehat v_z(\xi)=1-z+zt\mathbf1_{\xi=0}$ is nonnegative and

$$
 \widehat h(\xi)=\frac{d}{dz}\widehat v_z(\xi)
             +\frac{7}{2(1+c)}\mathbf1_{\xi=\pm3}.
$$

Thus the derivative terms telescope after integration, giving

$$
 \widehat F(\xi)= t^n\mathbf1_{\xi=0}+
 \frac{7}{2(1+c)}\int_0^1
 \sum_{i:\xi_i=\pm3}\prod_{j\ne i}\widehat v_z(\xi_j)\,dz .
$$

In particular $\widehat F\ge0$ and $\sum F=t^n$. Unlike the product
$r^{\otimes n}$ this function can be made locally feasible with
controlled loss. We next quantify that loss.

## Cover cost on a box

Call a nonnegative vector of cost at most $b$ if it is a sum of
indicators of codes with nonnegative coefficients totaling at most
$b$. Cost at most one is exactly membership in $\mathcal P$. Costs
add as upper bounds for sums and multiply as upper bounds for
products on disjoint sets of coordinates. These bounds also pass
to integrals by finite-dimensional convexity and compactness.

Fix $3.2588\le\lambda<\Theta$ and put $R=t/\lambda$. There is a
finite $C_\lambda\ge1$ with $\alpha_j\ge\lambda^j/C_\lambda$ for
all $j$. Uniform translates of a largest code in $V_j$ therefore
give the constant vector $p^j\mathbf1$ cost at most
$p^j7^j/\alpha_j\le C_\lambda R^j$.

Write $a=1-u$. The following are upper estimates for the cost of
the variable factors in (3).

* On a proper alphabet the induced graph is bipartite. Its two
  color classes cover the constant vector, so $v_z$ restricted to
  that alphabet has cost at most $U(z)=1-az$.
* On the full alphabet, $v_{1/2}$ has cost at most $1/2+p$.
  Give weights $p/2$ to each of the codes
  $\{0,2,4\}$, $\{0,3,5\}$ and $\{1,6\}$, and weight $(1-p)/2$
  to $\{0\}$. This gives exactly the required entries.
  Interpolating with $v_0$ gives cost at most $U(z)$ for $z\le1/2$.
* For $z\ge1/2$, write $v_z=2(1-z)v_{1/2}+(2z-1)v_1$.
  Expand across **all** free positions. In each term use the
  translated-code bound jointly on the $j$ positions receiving
  $v_1$. This spends the factor $C_\lambda$ only once.

Consequently for a box with $k$ free coordinates the joint cost for
the $v_z$ factors is bounded by $C_\lambda G(z)^k U(z)^{n-k}$, where

$$
 G(z)=\begin{cases}
 U(z)&0\le z\le1/2,\\
 2(1-z)(1/2+p)+(2z-1)R&1/2\le z\le1.
 \end{cases}
$$

Both factors are at least $u$ and $G\ge U$, so the bound applies
with at most $k$ free positions. Replacing any one factor by $h$
costs at most a further $(t-1)/u$, by using singleton codes for $h$
and applying the bound on the remaining $n-1$ positions.

## Bounding the integral

Put $W=\max(1,R^k u^{n-k})$ and $b=a(2-1/u)/3>0$. Then

$$
 n\int_0^1 G(z)^k U(z)^{n-k}\,dz\le 1/a+W/b. \tag{4}
$$

On the first half the integrand is at most $\exp(-naz)$.
On the second half take $\sigma=\max(k/n,2/3)$ and upper bound
the integrand by $\exp(n\ell(z))$ for

$$
 \ell(z)=\sigma\log G(z)+(1-\sigma)\log U(z).
$$

This function is concave there. Since $R\ge1$,

$$
 \ell'(1)=\sigma\left(2-\frac{1+u}{R}\right)
          -(1-\sigma)a/u \ \ge\ b .
$$

Also $\exp(n\ell(1))\le W$. When $\sigma>k/n$ this uses
$R^2u<1$, which follows from $\lambda\ge3.2588$ and $t<3.31767$.
The tangent at one thus gives the bound $W\exp(-nb(1-z))$.
Integration proves (4).

It follows that the restriction of $F-e^{\otimes n}$ to every
such box has cost at most $C_\lambda D W$, where

$$
 D=\frac{t-1}{u}\left(\frac1a+\frac1b\right).
$$

Set $\eta=1/(C_\lambda D W)$ and
$f=(1-\eta)e^{\otimes n}+\eta F$. Conditions 1 and 2 hold by
convexity. On any tested box the part away from zero has cost at
most one. Every word used by this part is distinguishable from
zero because of the factor $h$. If the box contains zero, fill any
unused probability with the empty code and adjoin zero to every
code. This proves condition 3, including the required unit entry
at zero.

We have proved a finite lower bound

$$
 L(n,k)\ \ge\ 1+\eta(t^n-1)
 \ \ge\ \frac{\min\{t^n,\ \lambda^k(7/2)^{n-k}\}}{C_\lambda D}.
 \tag{5}
$$

Taking $n$-th roots and then letting $\lambda$ increase to $\Theta$
proves (1) together with (2). For the numerical claim, take
$\lambda=3.2588$. Then $R^{749}u^{251}<1$ and (5) even gives a
constant multiple of $t^n$ uniformly for $k\le0.749n$.

## What is missing

The formula concerns the specified relaxation. Consistency of
the distributions used **between** different boxes could add real
information. For an actual code one can choose a single random
translate $C-y$ and restrict it to every box. Our proof only
produces the correct one-point marginals on overlaps. For example,
it supplies no common probabilities for two particular words to
occur together on all boxes containing them. This is a concrete
place to look for a stronger upper bound. There is a further
[limitation for jointly tested unions](unions.md), even when the
number of boxes per test grows exponentially.

The [checker](check.py) verifies the numerical comparisons using
integers, checks the one-letter covers, and tests the Fourier
identity and local decompositions on small instances.
