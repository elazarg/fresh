# Individual causal-diamond volumes can miss curvature that joint counts recover

In $3+1$-dimensional Minkowski space, place four stationary laboratories at noncoplanar spatial positions. There are curved metrics, equal to Minkowski outside a compact set in any prescribed open region away from the labs, with the same causal order and the same volume of **every** causal diamond with endpoints on the stations. They also give the same pairwise count covariance for station-centered diamonds sampled from one common Poisson process. But all triple count cumulants for station-centered diamonds determine any compactly supported change of conformal density.

More generally, for $d+1$ affinely independent stationary stations in $d\ge2$ spatial dimensions, the exact needed order of these cumulants is $d$ when each counted diamond has both endpoints on one fixed station. The lower bound uses common polynomial differential operators for different rotation symmetries. The upper bound uses the geometry of reflections across the faces of a simplex.

## Model

Use $n=d+1$ spacetime coordinates, the Minkowski metric $\eta$, and $g=\rho^{2/n}\eta$ for a positive smooth $\rho$ with $\rho-1$ compactly supported. Spacetime volume is $\rho\,dt\,dx$. Causal diamonds $J^+(p)\cap J^-(q)$ have the same sets under both metrics because positive conformal scaling preserves chronological and causal relations. Data consist of the volumes of specified diamonds or of counts in them from a common Poisson process of intensity $\rho\,dt\,dx$. There is no assumption of the vacuum Einstein equation or a curvature sign condition. The distinction between causal order and the missing scale is classical. [Malament](https://doi.org/10.1063/1.523436), [Gibbons and Solodukhin](https://arxiv.org/abs/hep-th/0703098).

## A localized construction for finitely many laboratories

Let $A_1,\dots,A_m$ be affine timelike subspaces of spacetime, each of codimension at least two. Here timelike means that the tangent space contains a timelike vector. Its Minkowski orthogonal complement is positive definite. For each $A_i$, choose a nonzero rotation in a two-dimensional plane in that complement. Rotate about $A_i$, fixing it pointwise. This defines a one-parameter group of time-orientation-preserving affine Minkowski isometries. Let $L_i$ be its infinitesimal generator as a vector field on functions. The coefficients of $L_i$ are affine-linear.

Every diamond with both endpoints in $A_i$ is invariant under that rotation, as is an intersection of any such diamonds. For any such set $E$ and any smooth compactly supported $\phi$, invariance of Lebesgue measure gives
$$
 \int_E L_i\phi=0
$$
by differentiating the invariant integral of $\phi$ transported by the group. The same conclusion holds for a diamond intersection whenever **all** endpoints lie in $A_i$.

The polynomial differential operators on $\mathbb R^n$ are spanned by $z^\alpha\partial^\beta$. Let $F_N$ be the subspace with $\lvert\alpha\rvert+\lvert\beta\rvert\le N$. The associated graded algebra is a polynomial ring in $2n$ variables, since interchanging a derivative and a coordinate introduces only a term of smaller degree. Consequently left multiplication by each nonzero $L_i$ is injective. Its image of $F_N$ has dimension $\binom{N+2n}{2n}$ and lies in $F_{N+2}$. Their intersection has dimension at least
$$
 \dim F_{N+2}-m(\dim F_{N+2}-\dim F_N),
$$
which is positive for large enough $N$ because $\dim F_{N+2}/\dim F_N\to1$. Thus there is a nonzero polynomial differential operator $D=L_iD_i$ for every $i$. This is the usual common-right-multiple property of the Weyl algebra, here obtained directly by a dimension bound.

In any prescribed open ball $U$, one coefficient of $D$ is nonzero at some point of $U$, since a nonzero polynomial cannot vanish on an open set. Prescribe a jet there to make $D\phi\ne0$ and multiply the corresponding polynomial by a smooth cutoff supported in $U$ and equal to one nearby. The function $f=D\phi$ is smooth, nonzero, compactly supported in $U$, and integrates to zero over each reported diamond or intersection. Set $\rho=1+\varepsilon f$ with $\varepsilon$ sufficiently small and nonzero. If the closure of $U$ avoids the laboratory subspaces, the metrics agree on neighborhoods of them, so their proper clocks and all local measurements there agree. Since each laboratory contains an inextendible timelike line, any compact ball is contained in a sufficiently long diamond from that laboratory. The hidden region can therefore lie inside observed diamonds.

This proves the following variants.

- **Relatively boosted laboratories.** For any finite prescribed set of inertial lines in at least $2+1$ dimensions, all same-line diamond volumes can be hidden simultaneously. A timelike subspace of the stated codimension also allows arbitrary accelerated paths confined to it.
- **Mixed endpoints.** Include the affine hull of each pair of station lines among the $A_i$. For any pair of inertial lines the hull has dimension at most three and contains a timelike vector. Thus arbitrary mixed-line endpoints can be included in spacetime dimension at least five. In $3+1$, the pair hull has dimension at most two for parallel inertial stations, so all their mixed endpoint volumes are included. The construction does not settle generic skew nonparallel station pairs in $3+1$.
- **Small intersections.** For stationary stations in $d$ spatial dimensions, take all affine hulls of every subset of at most $d-1$ lines. Their dimensions are at most $d-1$ in spacetime dimension $d+1$, so all intersections of at most $d-1$ station-centered diamonds can be hidden. In $3+1$, these include all pairwise station-centered intersections. Here station-centered means both endpoints are on its one station line.

As an explicit noncommuting example in $2+1$, let the station lines be $x=y=0$ and $x=vt,y=0$ for $0<|v|<1$. Their rotation generators are $X=x\partial_y-y\partial_x$ and $Y=(x-vt)\partial_y-y\partial_x-vy\partial_t$. With $Z=[X,Y]$, one has $[Z,Y]=(v^2-1)X+Y$. Consequently
$$
 X(Y^2+1-v^2)=Y(XY+Z+1).
$$
The common operator is nonzero by its leading symbol. It gives a concrete localized perturbation after application to a suitable smooth bump.

## Sharp recovery from joint counts

For Poisson counts $N(E_1),\dots,N(E_j)$ from one common process with intensity $\rho\,dt\,dx$, the mixed cumulant equals the $\rho$-volume of $\bigcap_i E_i$. Expand the generating function
$$
 \log\mathbb E e^{\sum_i s_iN(E_i)}
 =\int \left(e^{\sum_i s_i\mathbf1_{E_i}}-1\right)\rho\,dt\,dx
$$
and differentiate once in each $s_i$. Independent resampling for each diamond would omit this information. Agreement of all intersections for a fixed tuple also gives agreement of its full joint count law, since inclusion-exclusion determines the intensity of every atom of the finite partition by diamond memberships. [Last and Penrose, Poisson Laplace functional](https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf).

Fix $d$ affinely independent station centers $c_1,\dots,c_d$ in $\mathbb R^d$. A station-centered diamond with endpoint times $a_i,b_i$ at $c_i$ is the set
$$
 t-\lvert x-c_i\rvert \ge a_i,\qquad t+\lvert x-c_i\rvert\le b_i.
$$
Intersection volumes for one diamond at each center are therefore orthant masses of the pushforward under the $2d$-coordinate map formed by these two functions at each center. Equality of the volumes for two densities with compact difference $f$ says that this pushforward of $f\,dt\,dx$ is zero. Orthants determine the compactly supported signed measure by inclusion-exclusion and limits. Thresholds with any $a_i>b_i$ describe the empty preimage.

The map is equivalent to knowing $t$ and the $d$ distances from $x$ to the centers. Subtract squared-distance equations to recover the projection of $x$ onto their affine hyperplane, then use any one squared distance to recover its absolute normal displacement. Thus its fibers are precisely the orbits of reflection $r$ in that hyperplane. Pushing forward $f$ is the same as pushing forward the even part $(f+f\circ r)/2$. On one closed half-space the map is continuous and injective with continuous inverse on its image, by the same reconstruction. The reflected pair of open half-spaces contributes exactly twice the pushforward of that even part on one side, and the separating plane has Lebesgue measure zero. Vanishing therefore means $f=-f\circ r$ everywhere, by continuity.

Now take each $d$-subset of $d+1$ affinely independent centers. All the $d$-way intersection volumes determine $f$ uniquely. In fact, a common invisible difference would have to be odd under reflection in every simplex-face hyperplane. If $f$ were nonzero, some time slice would have nonempty compact support invariant under every face reflection. Any bounded nonempty subset of Euclidean space has a unique center of its smallest enclosing closed ball. It must be fixed by every reflection, but the affine face hyperplanes of a nondegenerate simplex have empty common intersection. This contradiction proves recovery.

The localized common-operator construction hides all lower-order station-centered cumulants simultaneously. Thus $d$ is the sharp order within this model. This conclusion is about cumulants of counts from a single common process, for all specified endpoint times. It leaves open whether allowing mixed-endpoint intersections can lower the required order.

## Why the hidden perturbations have curvature

Write $g=u^{-2}\eta$ with $u=\rho^{-1/n}$. Along a complete Minkowski-affine null line with parameter $s$ and tangent $k$, the conformal Ricci formula gives $\operatorname{Ric}_g(k,k)=(n-2)u''/u$. A $g$-affine tangent is $K=u^2k$ and $d\lambda=u^{-2}ds$. Since $u=1$ outside a compact set and is bounded above and below, the null line is complete for $g$ as well and
$$
 \int_{\mathbb R}\operatorname{Ric}_g(K,K)\,d\lambda
 =(n-2)\int_{\mathbb R}u u''\,ds
 =-(n-2)\int_{\mathbb R}(u')^2\,ds.
$$
Any line through a point with $\rho\ne1$ gives a strictly negative integral. This proves nonflatness and shows that none of the nontrivial compact perturbations can obey averaged null convergence on every null line. In particular these metrics cannot be vacuum metrics or satisfy pointwise null convergence. Pointwise conformal focusing rigidity on complete null geodesics is known in a much broader setting. [Folkestad and Hernández-Cuenca](https://arxiv.org/abs/2106.09037).

The same volume perturbation can preserve null convergence near a background that already has a strictly positive null Ricci margin on the compact region of the perturbation. For instance, take $u_0=1+a(t^2+\lvert x\rvert^2)$ with $a>0$ and density $\rho_0=u_0^{-n}$. Its Hessian on Minkowski-null directions is strictly positive. Replace $\rho_0$ by $\rho_0+\varepsilon f$. On the compact support, normalized null directions form a compact set, so a sufficiently small $C^2$ perturbation keeps the strict margin there. Off the support the metrics already agree. The resulting two metrics have matching measurements because the difference in densities is still $\varepsilon f$. This example is null incomplete at infinity: along a full straight null line, $u_0^{-2}$ is integrable at both ends. On a bounded comparison slab the same reasoning is local and places no claim on complete continuation.

## Where the draw led

The surviving transfer uses spacetime exact geometry (83C15) and invariant volumes (51M25, 20G45). The stochastic counterpart takes correlations of counts rather than more measurements of individual volumes. The earlier static-center reduction alone is classical tomography: for a single station $c$, $\partial_a\partial_b$ of its diamond volume is minus one half the spherical integral of the density at radius $(b-a)/2$ and time $(a+b)/2$. In one spatial dimension, matching one station's data reduces to oddness about that station. In higher dimensions, static center injectivity sets are an established spherical-mean problem. Those facts motivate the question without establishing the simultaneous local common-operator construction or the sharp intersection-order threshold above. [Agranovsky and Quinto](https://sites.tufts.edu/tquinto/files/2021/01/proc.pdf).

Two other transfers were set aside. Grounding the incidence operator of an ordered graph converts its inverse to a Green operator, a standard electrical-network reduction without a separate order phenomenon in the tested forms. Products of random Lorentz boosts naturally turn matrix conditioning into hyperbolic displacement, an established geometric representation. Neither branch produced a sharper discriminating example than the simultaneous locality and joint-count result.

The MSC draw used the physical pagewise output of `pdftotext -layout msc2020.pdf -`. Split on form feeds, parse with multiline regular expression `^[ \t]*(\d\d[A-Z]\d\d)[ \t]+([^\n]+)`, and discard entries ending in `99`. There are 4,969 codes in 63 families. With Python `random.Random("msc2020-fourth-ochre")`, sample eight distinct families from the sorted two-digit prefixes, then choose a code from the sorted leaves of each sampled family using the same generator. The 1-based page indices and labels are below.

| Code | Page | Description |
|---|---:|---|
| 20G45 | 60 | Applications of linear algebraic groups to the sciences |
| 49J55 | 131 | Existence of optimal solutions to problems involving randomness [See also 93E20] |
| 60G50 | 161 | Sums of independent random variables; random walks |
| 54F05 | 145 | Linearly ordered topological spaces, generalized ordered spaces, and partially ordered spaces [See also 06B30, 06F30] |
| 51M25 | 136 | Length, area and volume in real or complex geometry [See also 26B15] |
| 83C15 | 204 | Exact solutions to problems in general relativity and gravitational theory |
| 15A12 | 40 | Conditioning of matrices [See also 65F35] |
| 31C15 | 73 | Potentials and capacities on other spaces |

Run `python3 observation/causal-diamond-observers/check.py` for exact polynomial checks at three rational relative velocities and reflection checks on 125 tetrahedral test points. The targeted sources establish the component tools. The search did not establish publication priority for the localized multi-laboratory construction or the sharp cumulant threshold.
