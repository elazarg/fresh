# Exponential exclusion of the product spectrum

Here is an unconditional restriction for **every** code, with arbitrary
complex weights on its words. The starting observation, suggested by
Claude Opus 5.6, was that a single coordinate line rules out exact
Fourier support on the three frequencies below. To get an exponential
bound one has to control correlations among the coordinates.

Let $S=\{0,3,-3\}\subset\mathbb Z/7$, let $C$ be a length $n$ code, and
let $f\ne0$ be supported on $C$. Use the unitary Fourier transform and
put $\mu_f(\xi)=|\widehat f(\xi)|^2/\|f\|_2^2$. Write

$$
 c=\cos(\pi/7),\qquad d=\cos(2\pi/7),\qquad
 B=\frac7{1+c},\qquad
 q=\frac{3+Bd}{B(c+d)}=0.94341078165\ldots .
$$

**Theorem.** For every set of coordinates $I$ and arbitrary shifts
$w_i$,

$$
 \Pr_{\xi\sim\mu_f}[\xi_i\in w_i+S\text{ for all }i\in I]
 \le q^{|I|}.
$$

In particular the Fourier energy on the entire product $S^n$ is at
most $q^n$ times the total energy. This conclusion permits different
weights and different translates in each block length.

## A positive kernel with a small absolute row sum on every code

Define $H$ on the seven letters by cyclic distance. Its entries at
distances $0,1,2,3$ are

$$
             h=1+Bd,\qquad 1-B/2,\qquad 1,\qquad 1.
$$

Equivalently $H=J+Bd\,I-(B/2)A$ for cycle adjacency $A$ and all-ones
matrix $J$. Its eigenvalue on frequency $k$ is

$$
     7\,\mathbf 1_{k=0}+B(d-\cos(2\pi k/7)).
$$

This is nonnegative everywhere, with maximum $B(c+d)$ on exactly $S$.
Indeed $7=B(1+c)$, and among nonconstant frequencies the cosine
ranges from $-c$ to $d$. Also $q<1$ since $c>3/4$.

Fix a letter $x$. Cover the absolute values of its kernel row by
weights on four cliques. Give the two edges from $x$ to $x\pm1$
weight $h/2$ each. Give the two edges $\{x+2,x+3\}$ and
$\{x-2,x-3\}$ weight one each. This covers the row since
$B/2-1\le h/2$ (use $d>1/2$ and $B<4$).
The total cost is $h+2$.

Take products of these covers on $I$. On the remaining coordinates
use the identity matrix and the singleton clique at the row letter.
Each product clique meets $C$ at most once. Hence the compression to
$C$ of the tensor matrix has absolute row sums at most
$(h+2)^{|I|}$. Conjugating any letter factor by a diagonal character
shifts its spectrum while leaving this estimate unchanged.

The compressed Hermitian matrix has operator norm at most the same
row bound. In the full Fourier basis its quadratic form on $f$ is at
least $[B(c+d)]^{|I|}$ times the Fourier energy in the specified box,
by positivity. Division proves the theorem.

## Robust form and relevance to the capacity

For fixed shifts let $X$ count coordinates landing in their specified
translates. Expanding $(1+z)^X$ and applying the result to every $I$
gives $\mathbb E(1+z)^X\le(1+qz)^n$ for $z\ge0$. Thus for
$q<p<1$,

$$
    \Pr[X\ge pn]\le
    \left[(q/p)^p((1-q)/(1-p))^{1-p}\right]^n
$$

by taking $1+z=p(1-q)/(q(1-p))$. In particular even a fixed
small fraction of exceptions is allowed.

Consider the candidate autocorrelation
$r(j)=(c+\cos(6\pi j/7))/(1+c)$. It has $r(0)=1$, $r(\pm1)=0$,
nonnegative entries and nonnegative Fourier coefficients supported
on $S$. Its sum is $t=7c/(1+c)$. Thus $r^{\otimes n}$ obeys the usual
two-point nonnegativity, positive definiteness and forbidden-difference
constraints with total $t^n$. Its Fourier probability measure gives
the box $S^n$ mass one. For an actual normalized autocorrelation of
code weights the corresponding measure is $\mu_f$, so the two
probability measures have total variation distance at least $1-q^n$.

The unresolved issue is that attaining the Lovász **rate** need not
force a code's spectrum toward this particular optimizer. For
$f=\mathbf 1_C$ the single atom at zero has mass $|C|/7^n$.
Bounding it by $q^n$ is much weaker than Lovász's $(t/7)^n$.
