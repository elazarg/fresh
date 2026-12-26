# Cone estimates for the smallest diamond

This supplies the limit statements used in [COLLAPSE](COLLAPSE.md#a-thin-diamond-is-a-plane-wave).
The issue is that the apex of a cone probing the experiment may go to
infinity in the new coordinates. Also the next magnification can be
arbitrarily fast. Convergence of the metric on compact sets alone would
not justify either step.

Use a spatial Fermi chart along the central segment, with the lower tip
at the origin. Work inside a sufficiently small fixed original region of
diameter $O(b)$, with room for the chart around it. All constants can be
taken uniformly as $b$ decreases, by smoothness and compactness. Pass to
a subsequence with convergent base frames. Write
$$
 m=\mu_n,\quad N=\nu_n,\quad a=\sqrt{mN},\qquad
 t=(mu+Nv)/2,\quad s=(Nv-mu)/2,\quad z=aZ .
$$
Thus $0<m\le N=O(b)$, $m\to0$, $N\to\nu$. Use normalized coordinates
$P=(u,v,Z)$ and $Q=(U,V,W)$. When $\nu>0$ we need only the strip of
$v$ coordinates corresponding to the small original chart, with
$\nu|v|=O(b)$. Leave a little room at both sides of the strip.

## A smooth expression on both sides of a cone

For the two spatial positions in the chart, write their squared distance
as
$$
 d^2=(s-s')^2+
 (z,z')^T M(s,s',z,z')(z,z').
$$
The linear terms in transverse displacements vanish by the first
variation of length squared along the axis. Taylor's formula gives a
smooth symmetric matrix $M$ with bounded derivatives. At the origin
its quadratic form is $|z-z'|^2$, so the difference of the two matrices
is $O(b)$. In particular with one point on the axis the transverse
quadratic term is at least $|z|^2/2$ for the other point.

The squared time difference minus squared distance, divided by $mN$, is
$$
 S_n(P,Q)=(u-U)(v-V)-(Z,W)^T M(s,s',aZ,aW)(Z,W).
$$
This expression is smooth even at the apex. On the cone away from the
apex its differential in $P$ is nonzero and null for the rescaled
metric, by $|\nabla d|=1$. Take the past or future sheet according to
time orientation.

The frame diamond has tips $(0,0,0)$ and $(1,1,0)$. For an intermediate
point the original inequalities give $t\ge |s|$ and
$T_n-t\ge |\delta_n-s|$. Hence $0\le u,v\le1$, and
$uv\ge |Z|^2/2$. Thus the entire diamond stays in a fixed box.

## Bounded apex

On bounded boxes $S_n$ converges smoothly to the signed squared interval
of the limiting plane wave, positive for timelike separation. Here are
details identifying that interval. Join the original endpoints by the
product geodesic with affine parameter in $[0,1]$. Its spatial part
depends smoothly on the endpoints. Along it $z=O(a)$ and $s$ differs
from linear interpolation by $O(a^2)$, also in the first two parameter
derivatives. Indeed the first variation in transverse endpoint data is
a Jacobi field whose longitudinal component is affine and zero at both
ends. This remains true on a constant segment. Time is affine, so after
rescaling the corrections in $u,v$ are $O(N),O(m)$. Thus these geodesics
converge along a subsequence to a geodesic of the limit metric with the
same limiting endpoints. Their negative metric energies are $S_n$.

In the limit $v$ is affine along a geodesic. For $\Delta v\ne0$ its
transverse motion uniquely minimizes
$$
 \int_0^1 \left(|\dot Z|^2-
       (\nu\Delta v/2)^2\kappa_{\nu v/2}(Z,Z)\right)\,d\lambda .
$$
The quadratic form on variations vanishing at the ends is strictly
positive by the one-dimensional Poincaré inequality, since
$\nu|\Delta v|=O(b)$ and curvature is bounded. The Euler equation
is precisely the transverse geodesic equation. Constant energy then
determines $u$ from the endpoints. For $\Delta v=0$ the geodesic is
straight. Hence the limiting interval is unique. Its sign tests
causality. In fact for $\Delta v>0$ a future causal path needs
$\Delta u\Delta v$ at least the minimum of this integral, by using
$v$ as parameter. Segments with $v$ constant only increase $u$.
The geodesic attains the bound at contact. For equal $v$, only forward
motion in $u$ with $Z$ fixed is causal. In particular cones have no
second generator through the same pair of distinct points in this strip.

This also proves convergence of closed diamonds with strictly related
limiting tips. Limit points satisfy the weak comparisons, and interior
points satisfy the strict comparisons eventually. Boundary points can
be approached from the interior.

## Escaping apex

Suppose $Q=Q_n$ escapes in the normalized coordinates, while lying in
the small original chart. We need only a cone meeting a fixed bounded
box. Otherwise on that box its past is eventually everything or nothing
after passing to a subsequence. Enlarge the box a little, and use a
bounded point $P_n$ of contact. At this point the formula for $S_n=0$
and the $O(b)$ estimate on $M$ imply
$$
 |W|^2\le C(1+|U|)(1+|V|).
$$
Indeed the transverse quadratic form is at least $|W|^2/2-O(1)$ for
bounded $Z$ and small $b$. Set $L=1+|U|+|V|$, which therefore tends to
infinity. Since $N|V|=O(b)$,
$$
 |W|=O(L),\qquad N(1+|W|)^2/L=O(b).
$$
On any fixed box around the experiment, differentiation in $P$ gives
$$
 \frac{\nabla_P S_n}{L}
 =\frac{(-V,-U,2W)}{L}+O(b)+O(1/L),
 \qquad
 \frac{\|D^2_P S_n\|}{L}
 \le C\frac{1+N(1+|W|)+N^2(1+|W|)^2}{L}.
$$
For the two longitudinal derivatives of the matrix term the factors
are respectively $O(m)$ and $O(N)$. For a transverse derivative they
are $O(a)$, in addition to differentiating the displayed quadratic
factors. All estimates follow from bounded derivatives of $M$.
In particular the gradient stays away from zero for small enough $b$.
The fixed box containing the frame can be chosen before choosing $b$.

- If $\nu=0$ the second bound tends to zero. After a subsequence
  $S_n/L$ converges in $C^1$ on the box to a nonconstant affine function,
  using $S_n(P_n,Q_n)=0$ to control the constant. Its normal is null
  by smooth convergence of the metrics at contact.
- If $\nu>0$, then $V$ stays bounded, $|U|\to\infty$ and
  $|W|=O(\sqrt L)$. The $u$ and transverse derivatives of $S_n/L$
  tend to zero (use the factors $m,a$ above), while its $v$ derivative
  has fixed sign and magnitude bounded below. The second derivative
  bound gives subsequential $C^1$ convergence to a function of $v$
  alone. Its zero set is a single plane $v=\mathrm{constant}$.

In both cases the limiting boundary cuts the box into two sides.
There is only one sheet of the cone there for large $n$. For example,
near any part of the limiting plane use the implicit function theorem
in a fixed transverse direction. On a slightly enlarged box the zeros
over the convex section of the limiting plane form one graph, and a
change of sheet would require the escaping apex there. Equivalently
one can use overlapping smaller boxes along that section. For pasts
the included side is the past side and for futures the future side.

## A second magnification

If the apex stays away from a limiting boundary point $P$, the preceding
estimates give defining functions $H_n$ for the cone near $P$ with
$C^1$ convergence, nonzero limiting gradient and uniformly bounded second
derivatives. Use $S_n$ or $S_n/L$ as appropriate and choose the sign of
the sheet. For any centers $P'_n\to P$ and any $e_n\downarrow0$,
$$
 \frac{H_n(P'_n+e_n X)}{e_n}
 =\frac{H_n(P'_n)}{e_n}+D H_n(P'_n)X+O(e_n)
$$
uniformly on bounded $X$. The first term may diverge. If points on both
sides occur at this scale it is bounded and has a convergent subsequence.
This is exactly the affine threshold needed for [Lemma 6](COLLAPSE.md#no-two-directions-at-one-point).
No convergence rate of the cone normals relative to $e_n$ is required.
