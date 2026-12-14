# Equal-volume ellipsoids with indistinguishable proper projections

Three sites, each carrying two complex coordinates, suffice for the following experiment. Two ellipsoids in the same phase space have equal volume. After dropping any one site, one ellipsoid's orthogonal projection can be carried onto the other's by rotating the coordinates at the remaining sites. Yet the largest symplectic ball one can put inside the second has more than **600 times** the capacity of the largest ball that fits inside the first. The factor can be made arbitrarily large.

The construction works on a ring of any fixed length $n\ge3$. With a single complex coordinate per site it is rigid within the model below. With $k$ coordinates, the exact exponent for the worst width ratio is $2-2/k$ in the parameter $\alpha\downarrow0$.

## A ring of oscillators

At each site take $\mathbb C^k$ with the standard real symplectic form $\sum dx_j\wedge dy_j$. Let $S$ be a unitary cyclic one-site shift with an optional unitary transformation on each link. Write $U$ for the product of the transformations around the ring. For $r=e^\alpha>1$ define
$$
H=(r+r^{-1})I-S-S^*,\qquad E(H)=\{z:z^*H^{-1}z<1\}.
$$
The matrix $H$ is positive definite because $r+r^{-1}>2$. In graph terminology it is a massive unitary connection Laplacian. A change of basis at each site moves all the link transformations onto one link; a common unitary change then diagonalizes $U$. Its eigenphases $\theta_1,\ldots,\theta_k$ determine the global spectrum. This reduction is the usual gauge freedom of a graph connection. [Kenyon on vector bundle Laplacians](https://arxiv.org/abs/1001.4028)

**Local measurements.** Projection onto a set $J$ of sites gives $E(H_{JJ})$. For instance, both bodies have support function in any retained direction $w$ equal to $(w^*H_{JJ}w)^{1/2}$ using the real inner product. Every proper induced subgraph of a cycle is a forest. On a forest, start at one vertex per component and propagate bases along the edges to set all link transformations to the identity. Thus for fixed $r$ **every proper site projection is unitarily congruent site by site for every choice of $U$**. The calibrating rotations may depend on the chosen subset. In preassigned complex coordinates the projected matrices can differ.

**Global measurements.** With $N=nk$, the real $2N$-volume is $\operatorname{vol}(B^{2N})\det_{\mathbb C}H$, by applying $H^{1/2}$ to the unit ball. The Gromov width is $\pi\lambda_{\min}(H)$. Indeed unitary diagonalization of $H$ is symplectic. The resulting ellipsoid contains the ball of radius $\sqrt{\lambda_{\min}}$ and fits in the cylinder of that radius over the smallest complex coordinate. Gromov's non-squeezing theorem makes the bounds equal. [Gromov's original paper](https://www.ihes.fr/~gromov/symplecticmanifolds/160/)

For one channel of phase $\theta\in[-\pi,\pi]$, the shift eigenvalues $z$ are the $n$ roots of $z^n=e^{i\theta}$. The corresponding eigenvalues of $H$ are $r+r^{-1}-z-z^{-1}$. Multiplying $r^{-1}(r-z)(r-z^{-1})$ over these roots gives the determinant, and maximizing $\Re z$ gives the smallest eigenvalue. They are respectively
$$
x(\theta)=r^n+r^{-n}-2\cos\theta,\qquad
\lambda(\theta)=r+r^{-1}-2\cos(\theta/n).
$$
For $k$ channels take the product of their $x$'s and the minimum of their $\lambda$'s. When $k=1$, the volume fixes $\cos\theta$ and hence the whole spectrum.

## A pair with two channels

Use phases $(0,\pi)$ for ellipsoid $A$ and $(t,t)$ for $B$, with $\cos t=r^{-n}$. Their determinants coincide by
$$
(r^n+r^{-n}-2)(r^n+r^{-n}+2)=(r^n-r^{-n})^2.
$$
The ratio of their widths is
$$
\frac{r+r^{-1}-2\cos(t/n)}{r+r^{-1}-2}
\sim\frac{2}{n\alpha}\qquad(\alpha\downarrow0).
$$
Indeed $1-\cos t=1-e^{-n\alpha}\sim n\alpha$, and the denominator is asymptotic to $\alpha^2$. A common dilation can fix the simultaneous volume to any prescribed positive value without changing the ratio.

For the opening example use $n=3$, $r=1001/1000$. Write $\delta=r+r^{-1}-2$ and $s=2-599\delta$. The leading minors of $H(t)-600\delta I$ in one channel are $s$, $s^2-1$, and $s^3-3s-2r^{-3}$. All three are strictly positive by rational arithmetic, as the checker verifies. The other ellipsoid has smallest eigenvalue exactly $\delta$. Thus the stated strict ratio uses a finite certificate.

## The sharp exponent with $k$ channels

For fixed $n,k$, let $R_{n,k}(\alpha)$ be the largest ratio of widths of two members at the same $r=e^\alpha$ and of equal volume, with the larger width in the numerator. Then
$$
R_{n,k}(\alpha)\asymp_{n,k}\alpha^{-2(1-1/k)}\quad(\alpha\downarrow0).
$$
Here both implied constants are positive and independent of $\alpha$. Put $a=2\cosh(n\alpha)-2$, $b=2\cosh(n\alpha)+2$. Every determinant factor $x$ lies in $[a,b]$, and every value in that interval occurs. Uniformly for small $\alpha$ and $|\theta|\le\pi$, the smallest eigenvalue $\lambda(\theta)$ is comparable to $x(\theta)$ with constants depending only on $n$. This follows from $\cosh u-1\asymp u^2$ on bounded intervals and $1-\cos u\asymp u^2$ on $[-\pi,\pi]$.

If the denominator body's smallest factor is $u$, its product is at most $ub^{k-1}$. The numerator body's smallest factor is at most the $k$th root of their common product. Its width divided by the denominator width is thus $O_{n,k}((b/u)^{1-1/k})$, at most $O_{n,k}((b/a)^{1-1/k})$. To attain this order choose factors $a,b,\ldots,b$ in one body and $(ab^{k-1})^{1/k}$ in every channel of the other. Finally $a\sim n^2\alpha^2$ while $b\to4$.

## A probability experiment with the same matrices

Let $Z$ be a centered circular complex Gaussian of covariance $H$, and at site $j$ record $Y_j=\|Z_j\|^2$. For the two-channel pair every proper joint law of the $Y_j$ is **literally identical**. The sitewise basis changes preserve these readings. Even the differential entropies of the full Gaussian vectors agree, because both equal $N\log(\pi e)+\log\det H$.

One sample moment of degree $n$ distinguishes the rings. Specifically,
$$
\mathbb E_B\prod_{j=1}^nY_j-\mathbb E_A\prod_{j=1}^nY_j
=4(-1)^n r^{-n}.
$$
To see this let $T$ be block diagonal with entries $t_j I_k$. The joint log moment generating function near zero is $-\log\det(I-HT)=\sum_{\ell\ge1}\operatorname{tr}((HT)^\ell)/\ell$, by the complex Gaussian integral. Only $\ell=n$ contributes to $t_1\cdots t_n$. Its terms traverse each site exactly once, so they are the two directed tours of the ring. Each has $n$ starting choices, canceling the $1/n$. The resulting mixed cumulant is $2(-1)^n\Re\operatorname{tr}U$. The proper mixed cumulants agree, so the difference of the product moments equals the difference of these full cumulants. For the two holonomies the real traces are $0$ and $2r^{-n}$. Every polynomial of lower total degree depends term by term on proper subsets and gives equal expectations.

## The exponent on any connected graph with a cycle

Let $G$ be a fixed finite connected simple graph containing a cycle. Place $k$ modes per vertex and choose arbitrary unitary links $U_{ij}$ on oriented edges, with reverse links adjoints. Use the massive connection Laplacian
$$
z^*H_\mu z=\mu\sum_i\|z_i\|^2+\sum_{ij\in E(G)}\|z_j-U_{ij}z_i\|^2
$$
with each undirected edge counted once. On a ring this agrees with the initial model for $\mu=2\cosh\alpha-2$. All induced-forest projections are sitewise congruent for fixed $\mu$, since the graph degrees on the diagonal are fixed. Some proper subsets of a general graph may themselves contain cycles.

**Theorem.** Over equal-volume pairs in this family, the largest Gromov width ratio is of order $\mu^{-(1-1/k)}$ as $\mu\downarrow0$. The constants may depend on $G,k$. This includes arbitrary noncommuting link products.

To prove the upper bound, fix a spanning tree and make its links identity by sitewise basis changes. Discarding all other edges lowers the quadratic form. Its $(k+1)$st eigenvalue is now at least the positive spectral gap of the scalar tree Laplacian, because the tree Laplacian occurs in $k$ copies. By the min-max principle the original $H_\mu$ has at most $k$ small eigenvalues; all its eigenvalues are bounded above by $\mu+2\max_i\deg(i)$. For $0<\mu\le1$ it follows with fixed positive constants that
$$
c\lambda_{\min}(H_\mu)^k\le \det H_\mu\le C\lambda_{\min}(H_\mu).
$$
For two bodies with equal determinant and smallest eigenvalues $v\ge u\ge\mu$, this gives $v/u\le C' u^{1/k-1}$.

For attainment, fix one nonbridge edge. Use the identity on every other edge and a scalar phase $e^{it}$ on the chosen edge. Write $b_\mu(t)$ for the scalar determinant. At phase zero the scalar Laplacian has a one-dimensional kernel, hence $b_\mu(0)\asymp\mu$. At phase $\pi$ the massless Laplacian is positive definite: a null vector would agree across every other edge, which form a connected graph, and would negate itself across the chosen edge. Thus $b_\mu(\pi)\asymp1$. Give the first body one zero phase and $k-1$ phases $\pi$. By continuity choose a single phase $t$ with
$$
b_\mu(t)=\big(b_\mu(0)b_\mu(\pi)^{k-1}\big)^{1/k}\asymp\mu^{1/k}.
$$
Use this phase in every channel of the second body. Volumes agree. The same tree gap with one channel makes its scalar smallest eigenvalue comparable to $b_\mu(t)$ uniformly in $t$. The first body's smallest eigenvalue is exactly $\mu$, giving the matching ratio. For a tree every link can be removed by a choice of site bases and the ratio is identically one.

**Remaining question.** For a fixed graph and $k\ge2$, can noncommuting link products improve the asymptotic leading constant over simultaneously diagonal links? The spanning-tree bound settles the exponent for both classes.

Run `python3 -B geometry-physics/cycle-ellipsoid-width/check.py` for the finite certificates. The argument combines classical gauge equivalence and non-squeezing. Priority of the equal-volume width bound in this observation model has not been established.
