# How much incentive failure can a set hide?

In complex analysis, one studies exceptional sets across which regularity forces extension. In mechanism design the analogous local property has two parts. One needs both a consistent price and an incentive to report the truth at that price. Can the two parts have different removable sets?

On the unit cube $D=[0,1]^d$ a type $x$ values an allocation $q$ at $x\cdot q$. A payment $p(y)$ makes the allocation rule $q(y)$ truthful when
$$
 x\cdot q(x)-p(x)\ge x\cdot q(y)-p(y)\qquad(x,y\in D).
$$
Indeed writing $U(x)=x\cdot q(x)-p(x)$, these inequalities say that $q(y)$ supports $U$ from below. For continuous $q$, taking differences in both directions shows that on the interior $q=\nabla U$ and $U$ is convex. Conversely a convex potential gives the payment. We allow independent quantities of different goods, so the rule can take values in a box. Positive scaling and translation put any bounded example in the unit box without changing existence of payments.

Fix a compact exceptional set $E$ inside the open cube. Require $q$ to be 1-Lipschitz globally in Euclidean norm, and locally truthful at every point of the open cube outside $E$. Each neighborhood may choose its own payments. Define the maximum hidden circulation in dimension two by
$$
 C(E)=\sup_q\left|\int_{\partial D}q\cdot dx\right|.
$$
For this normalization $q$ need only be bounded. If values in the unit box are desired, each component has oscillation at most $\sqrt{2}$ and one common rescaling by $1/\sqrt2$ followed by translation suffices.

**Planar theorem.** There is an absolute $c>0$ such that for every compact $E$,
$$c\,|E|\le C(E)\le 2|E|.$$
Thus even a positive-area dust with no line segment can hide a net payment inconsistency. Null sets are removable for full truthfulness: the derivative is then symmetric positive semidefinite almost everywhere, and mollifying on smaller cubes makes this a classical convex gradient condition. Pass to the limit in the supporting inequalities, normalizing potentials at the center, and extend to the boundary by continuity.

**Dimension change.** For $d\ge3$ let $E=K^d$ for a compact nowhere dense $K\subset(0,1)$ of positive length. Every admissible rule has a global potential. Nevertheless there is an admissible rule with **no** truthful payments. A curl test on every loop would pass.

## Planar proof

The upper bound follows from Green's theorem for Lipschitz fields since curl vanishes off $E$ and has absolute value at most two. For the lower bound we construct a field with globally bounded derivative whose curl is supported on $E$ and has large integral. A simple choice of constant curl on $E$ could give an unbounded derivative near its irregular edges, so we are free to adjust the density.

Let $T=D^2\Delta^{-1}$ on $\mathbb R^2$, with inverse given by convolution with $(2\pi)^{-1}\log|x|$. The adjoint on smooth compactly supported matrix fields satisfies
$$|\{|T^*h|>\lambda\}|\le C_0\|h\|_1/\lambda.$$
This is the classical [Calderón–Zygmund weak $(1,1)$ inequality](https://www.math.uni-bonn.de/ag/ana/WiSe1415/V4B5_notes.pdf#page=82). Each component is a double Riesz transform up to sign, with bounded Fourier multiplier and a smooth homogeneous mean-zero kernel off the origin, plus a possible multiple of the identity. Use the Frobenius norm on matrices.

In $L^1(E)\oplus_1 L^1(\mathbb R^2;\mathbb R^{2\times2})$ the distance from $(1,0)$ to the subspace of pairs $((T^*h)|_E,-h)$ is at least $c_0|E|$. Indeed either $\|h\|_1\ge |E|/(4C_0)$ or on at least half of $E$ one has $|T^*h|\le1/2$. In the latter case the first component of the error has norm at least $|E|/4$.

By Hahn–Banach there is a norm-one functional $(g,B)$ annihilating that subspace with $\int_E g\ge c_0|E|$ for positive area. Extend $g$ by zero. Then $Tg=B$ distributionally, with both $g,B$ bounded by one. Put $\psi=\Delta^{-1}g$ and $v=(-\partial_y\psi,\partial_x\psi)$. The gradient of $\psi$ is locally integrable and its weak derivative is bounded, so $v$ admits a 1-Lipschitz representative. Its curl is $g$. Now
$$q(x)=(x+v(x))/2$$
is 1-Lipschitz. Off $E$, $Dv$ is symmetric of norm at most one, so $Dq$ is positive semidefinite there. On small balls this gives local truthfulness. Its boundary circulation is $\int_E g/2$, as claimed.

**A calibration.** For a disk of radius $R$ centered at the origin in translated coordinates, $C(E)=\pi R^2$. Outside, the derivative is symmetric with eigenvalues in $[0,1]$, so in any orthonormal frame the off-diagonal component has magnitude at most $1/2$. On a concentric circle of radius $r>R$ inside the cube, integrate the radial component of $Dq\,e_\theta=(1/r)\partial_\theta q$ over angle. Integration by parts gives $(1/r)\int q\cdot e_\theta\,d\theta$. Thus circulation is at most $\pi r^2$ for almost every such radius. Take $r\downarrow R$. Equality is attained by
$$q(x)=\tfrac12 x + \tfrac12 Jx\,\min(1,R^2/|x|^2),$$
where $J$ rotates by a quarter turn and the minimum at zero is one. Inside the derivative has norm $1/\sqrt2$, outside the added field has symmetric trace-free derivative of norm $R^2/(2|x|^2)$. The formulas agree at the circle and give the stated circulation.

## Why dust changes in higher dimension

Write $B_{ij}=\partial_i q_j-\partial_j q_i$. These bounded functions vanish off $E$ and satisfy
$$\partial_k B_{ij}+\partial_i B_{jk}+\partial_j B_{ki}=0$$
in distributions. Choose $k$ distinct from $i,j$. There are smooth functions $s_\epsilon$ of one variable with $|s_\epsilon|\le\epsilon$ and $s'_\epsilon=1$ near $K$. Indeed partition $K$ into finitely many pieces in disjoint intervals of length less than $\epsilon$ with endpoints outside $K$, then cut off a translated linear function in each interval. Test the identity against $\phi(x)s_\epsilon(x_k)$. Only the term with $s'_\epsilon$ survives the limit, giving $\int B_{ij}\phi=0$. This proves the potential assertion by smoothing on inner cubes.

For failure of convexity let $\mathbf1$ be the all-ones vector and put
$$
 q_i(x)=2x_i-\int_0^{x_i}1_K(t)\,dt-\alpha\sum_j x_j,
 \qquad 1/d<\alpha<1/(d-1/2).
$$
Scale down to meet the Lipschitz bound. Before scaling the derivative is $D_0-\alpha\mathbf1\mathbf1^T$ with diagonal entries of $D_0$ equal to one on $K$ and two elsewhere in each coordinate, almost everywhere. Off $E$ the sum of their reciprocals is at most $d-1/2$, which proves positivity by weighted Cauchy–Schwarz. On $E$ the all-ones direction has negative derivative almost everywhere. This contradicts the monotonicity required of any convex gradient.

## Neighbors and tests

[Local incentive constraints](https://doi.org/10.3982/ECTA9454), [path conditions for payments](https://cris.maastrichtuniversity.nl/ws/files/1740116/guid-3589f728-18e8-49c9-9b27-279816a38b59-ASSET1.0.pdf) and [removability for convex functions](https://arxiv.org/abs/1309.1304) all predate this question. Here the allocation is given globally, the potential is initially only local, and one measures the worst net inconsistency the omitted set can hide.

Is the disk extremal for $C(E)/|E|$? In higher dimensions classify the compact sets supporting nonzero curl of a Lipschitz rule, and compare them with those supporting failure of convexity alone. For Hölder rules, even identifying the correct size measure for the planar estimate would give a useful second test.
