# Joint tests on overlapping boxes and arbitrary sets

The [box relaxation](boxes.md) permits separate distributions of codes
on the different boxes. What if several boxes must use **one joint
distribution**, so that even the full laws on their overlaps agree?

Here is a quantitative extension. Keep the normalization, forbidden
differences and Fourier positivity from that relaxation. Require
$f|_D\in\mathcal P(D)$ for every domain $D$ formed by taking the union of

* at most $1.00001^n$ boxes, each with at most $0.749n$ free coordinates,
  with arbitrary proper alphabets on the other coordinates, and
* an arbitrary set of at most $3.08^n$ words.

**Theorem.** The maximum mass of $f$ still has exponential rate $t$,
the Lovász bound. In fact the maximum lies between $c_0t^n$ and $t^n$
for a constant $c_0>0$ independent of $n$.

Each tested union can use its own law. Requiring one law simultaneously
for *all* domains would amount to a global distribution of codes.
The theorem includes the case of arbitrary sets alone. Thus adding
every linear inequality valid for code indicators on at most $3.08^n$
words still permits the Lovász rate. Inequalities using further
identities specific to autocorrelations are outside this claim.

## The cost of covering a sparse set

We use the cost from [the box proof](boxes.md). It is monotone under
decreasing any weights, since words can independently be dropped from
codes in a decomposition. The cost of a restriction to a union is at
most the sum of costs on its parts. Assign each point to one part
containing it, then restrict the corresponding decomposition.

For a nonnegative one-letter vector $w$ the exact cost is

$$
 \max\left\{\max_j(w_j+w_{j+1}),\ \tfrac13\sum_j w_j\right\}. \tag{1}
$$

Indeed these are necessary bounds. Consider the polytope where they
are at most one. On a face $w_j=0$ the other six vertices form a
path. Its two color classes give a random independent set with the
prescribed marginals. For a uniform number $U\in[0,1]$ take vertices
of the first class when $U<w_i$ and of the second when $U>1-w_i$.
The edge inequalities prevent conflicts. An extreme point with all
entries positive would require at least six tight edge inequalities.
Along a path of six tight edges the entries alternate $x,1-x,\dots,x$,
with sum $3+x>3$. There are no such extreme points, proving (1).

For $r>1$ put $d=r/(r-1)$. For $v_z$ from the box proof write
$x=1-z+pz$ and $y=pz$ for its zero and nonzero entries. Define

$$
 M_r(z)=\max\left\{
 (x^d+y^d)^{1/d},\
 \tfrac13(x^d+6y^d)^{1/d}
 \right\}.
$$

For any set $E\subset V_j$, the cost of $v_z^{\otimes j}$ on $E$ is
at most

$$
                |E|^{1/r} M_r(z)^j. \tag{2}
$$

For the induction let $E_i$ be the sections at first letter $i$.
Take a one-letter decomposition with weights
$w_i=v_z(i)|E_i|^{1/r}M_r(z)^{j-1}$. Whenever letter $i$ is used,
fill its section by a random code from the induction hypothesis,
scaled so that its expected weighted contribution is the desired
section. Explicitly, for $w_i>0$ the required conditional marginals
are $v_z(i)v_z^{\otimes(j-1)}|_{E_i}/w_i$, of cost at most one.
Different first letters in the same code automatically separate
their sections. Apply Hölder to each term of (1) to get (2), since
$\sum_i|E_i|=|E|$. At $j=0$ the assertion is immediate.

## Three parts of the estimate

Use $F$ from (3) of the box proof. We will bound the cost of
$F-e^{\otimes n}$ on every allowed $D$ by one constant. Keep
$\lambda=3.2588$, $R=t/\lambda$, $u=2t/7$ and the functions $G,U$
from that proof.

**Early times, $0\le z\le0.79$.** Cover on the whole of $V_n$,
regardless of the number of boxes. The integrand has cost at most
$n(t-1)C_\lambda G(z)^{n-1}$. Here $G=1-(1-u)z$ up to $1/2$.
Its integral with exponent $n-1$ on this first part is at most
$1/(n(1-u))$. On $[1/2,0.79]$ the maximum is $G(0.79)<1$.
The integrated cost is bounded uniformly in $n$.

**Later times on the boxes.** For $z\ge0.79$, the estimate with
$\sigma=0.749$ in the box proof gives

$$
 G(z)^k U(z)^{n-k}\le (R^{0.749}u^{0.251})^n
             \quad (k\le0.749n).
$$

Indeed $G\ge U$ and the logarithm at this value of $\sigma$ is
increasing on the second half of the interval. Replacing one factor
by $h$ costs at most a factor $(t-1)/u$ as before. Even after summing
over the boxes and $n$ possible special positions, the cost is bounded
since

$$
                 1.00001^{1000} R^{749}u^{251}<1 .
$$

**Later times on the arbitrary set.** For a fixed special position
of $h$, split by its letter and use (2) on the remaining positions.
The cost is at most $(t-1)3.08^{n/r} M_r(z)^{n-1}$.
On each interval below, the indicated choice gives
$3.08^{1/r} M_r(z)<1$ uniformly.

| Interval | $r$ |
|---|---:|
| $[0.79,0.94]$ | $12$ |
| $[0.94,0.984]$ | $9$ |
| $[0.984,0.995]$ | $33/4$ |
| $[0.995,1]$ | $65/8$ |

The maximum on each interval occurs at an endpoint by convexity of
the norms of affine vectors. The [checker](check.py) verifies all
eight endpoint inequalities by rounding rational powers upward with
integer comparisons. This gives a uniform bound after summing over
the $n$ positions and integrating.

Together the estimates give the promised constant cost. Take a
constant $\eta>0$ small enough that $\eta(F-e^{\otimes n})$ costs
at most one on every tested union, with $\eta\le1$. All its support
is distinguishable from zero. Adjoining zero whenever present proves
feasibility of $f=(1-\eta)e^{\otimes n}+\eta F$ as in the box proof.
Its mass is at least $\eta t^n$. The upper bound follows from the
ordinary Fourier argument.
