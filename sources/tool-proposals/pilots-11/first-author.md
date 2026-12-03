# Five proposals

## 1. A shallow inversion can support a trefoil

**76D50 Stratification effects in viscous fluids × 57K10 Knot theory · A**

In a steady, nondiffusive Boussinesq Stokes fluid on $\mathbb R^3$, take buoyancy $b=z$ and velocity $u=0$ off a compact set. The equations, in units with unit buoyancy coefficient, are

$$-\nu\Delta u+\nabla p=b e_z+f,\qquad \operatorname{div}u=0,\qquad u\cdot\nabla b=0.$$

A periodic streamline is *regular* here if $\nabla b$ is nonzero along it. Thus the streamline lies on a smooth portion of one isopycnal. The example is a trefoil streamline on a regular knotted torus. For every $\varepsilon>0$ it can be realized with $\partial_z b\ge-\varepsilon$, while $\partial_z b\ge0$ everywhere rules it out.

For the obstruction, let $K$ be the streamline at level $c$. The flow $\Phi_s$ of $\nabla b/|\nabla b|^2$ embeds $K\times[-a,a]$ for small $a>0$ and gives $b(\Phi_s(k))=c+s$. For sufficiently small $\eta>0$, the equation $b+\eta z=c$ has a smooth solution $s=s(k)$ in this tube. It follows by the implicit function theorem or by opposite signs at $s=\pm a$ and strict increase in $s$. This curve is ambient isotopic to $K$. If $\partial_z b\ge0$, then $\partial_z(b+\eta z)>0$ everywhere, and $b+\eta z=c$ is a graph over the horizontal plane since $b=z$ at infinity. Every embedded circle on that graph bounds an embedded disk. More quantitatively, put $Z=\sup|z(\Phi_s(k))-z_0|$ and $M=\sup|\partial_s z(\Phi_s(k))|$ on this tube. The same argument with $b+\eta(z-z_0)$ gives $\sup(-\partial_z b)_+\ge \min(a/Z,1/M)$ for any nontrivial $K$, with the convention $1/0=\infty$. The bound uses the regular isopycnal thickness, which can degenerate in an example with shallow inversion.

For the example, use the tubular coordinates $(s,r,\theta)$ of a standard trefoil, with $s$ longitudinal and $r>0$ near a fixed small radius $r_0$. Let $\psi$ be a compactly supported smooth function equal to $r-r_0$ near $r_0$. Choose $h(x,y)$ and $v(z)$ valued in $[0,1]$, compactly supported and both $1$ on a neighborhood of this shell, with $zv'(z)\le0$. Set $\chi=hv$ and

$$b=(1-\chi)z+\delta\psi.$$

Because $1-\chi-z\partial_z\chi\ge0$, any $0<\delta<\varepsilon/(1+\|\partial_z\psi\|_\infty)$ suffices. If $J>0$ is the volume density of the tube coordinates, take $u=J^{-1}\alpha(r)\partial_s$, where $\alpha$ is a smooth bump supported in the shell and positive at $r_0$. This is smooth after extension by zero, has zero divergence because $\partial_s\alpha=0$, and is tangent to $b$ on its support. The circle $r=r_0$, $\theta=0$ is isotopic to the trefoil core. Taking $p=z^2/2$ and $f=-\nu\Delta u+(z-b)e_z$ gives compactly supported forcing.

The graph argument uses the same vertical monotonicity that makes isopycnal coordinates invertible. Camassa and coauthors instead use isopycnal geometry to classify vorticity sources in stratified Euler flow. The proposed test is whether one can obtain shallow inversion with the mechanical force zero in a neighborhood of the core streamline, by solving $\nabla\times(\nu\Delta u+b e_z)=0$ there together with $u\cdot\nabla b=0$. The present manufactured solution leaves that restriction open. [Camassa et al., *Topological effects on vorticity evolution in confined stratified fluids*](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/topological-effects-on-vorticity-evolution-in-confined-stratified-fluids/1B314DD6B97FBE86B21A701F25FCDB30).

## 2. Heat jets of closest-point extensions

**35B99 Other qualitative properties of solutions of PDEs × 53B25 Local submanifolds · B**

On an embedded Euclidean hypersurface patch $M^m$, let $E f=f\circ\mathrm{cp}$ for tubular closest-point projection and $R$ denote restriction to $M$. Define the sequence of differential operators

$$D_j=R\Delta_{\mathbb R^{m+1}}^j E-\Delta_M^j.$$

These are the right time derivatives at zero of the difference between ambient heat evolved from $Ef$ and intrinsic heat evolved from $f$, both evaluated on the surface. All assertions are local and can use smooth cutoffs before evolving. Reapplying the closest-point extension between Laplacians gives $(R\Delta E)^j=\Delta_M^j$, whereas a single extension gives the sequence $D_j$.

**Exact result.** $D_1=0$ on every patch. On a connected patch, $D_2=0$ as an operator exactly for open pieces of planes and round cylinders $S^3(a)\times\mathbb R^{m-3}$, including $S^3(a)$ itself. On the cylinder $D_3=8a^{-2}\Delta_{S^3(a)}^2$. In particular, vanishing through the third time derivative characterizes planes locally.

To check the classification, choose a local normal $n$ and use $A=-Dn$, $H=\operatorname{tr}A$, $J_r=\det(I-rA)$, $P_r=(I-rA)^{-2}$ in the coordinates $q+rn(q)$. Derivatives without $r$ are intrinsic to $M$. The ambient Laplacian is $\partial_r^2+\partial_r\log(J_r)\partial_r+L_r$, where

$$L_rf=\operatorname{div}(P_r\nabla f)+\langle\nabla\log J_r,P_r\nabla f\rangle.$$

Since $Ef(q,r)=f(q)$, $D_1=0$ and $D_2=(\partial_r^2-H\partial_r)L_r|_{r=0}$. Expanding $P_r\!=\!I+2rA+3r^2A^2+O(r^3)$ and $\log J_r=-rH-r^2\operatorname{tr}(A^2)/2+O(r^3)$ gives

$$D_2 f=\operatorname{div}((6A^2-2HA)\nabla f)
  +\big\langle -2A\nabla H-\nabla\operatorname{tr}(A^2)+H\nabla H,\nabla f\big\rangle.$$

Vanishing of the second-order coefficients gives $3A^2=HA$. Where $H=0$ this forces $A=0$. Where $H\ne0$, the nonzero eigenvalue is $\lambda=H/3$ with multiplicity three, and $\operatorname{tr}(A^2)=H^2/3$. The remaining first-order coefficient is $(H I/3-2A)\nabla H$, so invertibility forces $\nabla H=0$. This makes the nonflat locus locally constant in $H$ and closed on a connected oriented patch, with the result extending across overlapping normal charts.

For constant $\lambda\ne0$, write $F=\ker A$ and $U=F^\perp\cap TM$. Codazzi for $X\in U$ and $Y\in F$ reads $-A\nabla_XY=(\lambda I-A)\nabla_YX$. The two sides lie in orthogonal summands. Hence $\nabla_XY\in F$ and $\nabla_YX\in U$. Metric compatibility makes both distributions parallel, and $A|_F=0$ makes $F$ a constant subspace also for the ambient derivative. For the projection $\pi$ onto the fixed $F^\perp$, the derivative of $\pi q+n/\lambda$ vanishes, placing the patch in the stated cylinder. These shapes also satisfy the displayed formula for $D_2=0$.

For the third derivative, in the curved ambient factor $\mathbb R^4$ write $Q=\Delta_{S^3(1)}$. Its Laplacian sends $r^{-2k}g(\theta)$ to $r^{-2k-2}(Q+4k(k-1))g(\theta)$. Evaluating at $r=a$ after three applications gives $a^{-6}(Q^3+8Q^2)$. The Euclidean factor commutes and the lower derivatives already match.

März and Macdonald establish the closest-point differential calculus behind $D_1$. Ou already proves the special role of $S^3$ through radial projection as a biharmonic morphism. The classification above imposes equality only on the hypersurface, for every datum. The cylinder with a nonzero flat factor has a projection whose curved and flat directions have different dilations off the cylinder. The proposal asked whether simultaneous vanishing of $D_2$ and $D_3$ implies flatness in codimension two. The independent follow-up proves this in arbitrary codimension. [Quartic identity and proof](closest-point-heat-jets.md) In normal coordinates the second-order coefficient of $D_2$ there starts with $6\sum_\alpha A_\alpha^2-2\sum_\alpha(\operatorname{tr}A_\alpha)A_\alpha$. A product of round $3$-spheres has $D_2=0$, and its $D_3$ is the sum of the nonzero sphere-factor defects because the Laplacians and product projections commute. [März–Macdonald, *Calculus on surfaces with general closest point functions*](https://arxiv.org/abs/1202.3001). [Ou, *p-Harmonic morphisms, biharmonic morphisms and nonharmonic biharmonic maps*](https://www.sciencedirect.com/science/article/pii/S0393044005000173).

## 3. Identical reachability polynomials, opposite service rankings

**05C90 Applications of graph theory × 05C31 Graph polynomials · A**

Consider a source with two gateway vertices and two further clients. In one network both clients use the first gateway, and in the other each gateway serves one client. Edges independently work with probability $p\in(0,1)$. Both five-vertex trees have Tutte polynomial $x^4$, the same multiset of individual client and gateway reachability polynomials $\{p,p,p^2,p^2\}$, and the same expected service polynomial $2p+2p^2$ when the source is excluded. Yet a target of at least two working non-source vertices favors splitting, and a target of at least three favors concentrating, for every $p$.

In general let $m_i$ count clients at gateway $i$ and let $N$ be the number of non-source vertices reachable. Put $q=1-p$ and $U=q+pz$. Its probability generating polynomial is

$$F(z)=\mathbb E[z^N]=\prod_i (q+pzU^{m_i}).$$

The example follows from $F_{(2,0)}-F_{(1,1)}=p^3qz(z-1)^2$. The two tail differences are $-p^3q$ and $+p^3q$. The service gap persists at scale. With $k$ gateways and $k$ clients, evenly spread service satisfies $N/k\to p+p^2$ in probability, while concentrating all clients behind one gateway gives $N/k\Rightarrow p+pB$ for $B\sim\mathrm{Bernoulli}(p)$. At any threshold fraction strictly between $p$ and $p+p^2$, the service probabilities tend to $1$ and $p$ respectively. At a threshold strictly between $p+p^2$ and $2p$, they tend to $0$ and $p$.

There is a tractable reassignment rule. If two gateways have loads $a\ge b+2$, their product factor before balancing minus the factor after moving one client from $a$ to $b$ is

$$pqz(U-1)^2\sum_{j=b}^{a-2}U^j=(z-1)^2p^3qz\sum_{j=b}^{a-2}U^j.$$

Other factors have nonnegative coefficients. Thus each balancing step reduces $N$ in convex order by the discrete second-difference test. For a service threshold $s$, if the full polynomial change is $(z-1)^2C(z)$ and $c_j=[z^j]C(z)$, the tail difference is $c_{s-2}-c_{s-1}$. The natural follow-up is to maximize $\Pr(N\ge s)$ over integer gateway allocations with fixed counts. The optimum need not have nearly equal positive loads. With three gateways, eight clients, $p=2/3$, and $s=5$, the unique optimum up to permutation is $(4,2,2)$, with probability $117728/3^{11}$. The best allocation whose positive loads differ by at most one has probability $117440/3^{11}$. [Check the ten partitions](gateway_check.py). Test whether some maximizer always uses at most two distinct positive loads, then use the coefficient criterion to prove or disprove that structure.

Rooted expected-value polynomials and the tree recursion for percolation generating functions are established. The proposed optimization holds even when the marginal polynomial of every vertex, up to relabeling, is fixed. [Bailey et al., *Expected value expansions in rooted graphs*](https://doi.org/10.1016/S0166-218X(02)00568-1). [Karrer–Newman–Zdeborová, *Percolation on sparse networks*](https://arxiv.org/abs/1405.0483).

## 4. A hyperedge contraction can require a larger subbasis

**54D70 Base properties of topological spaces × 05C65 Hypergraphs · B**

Use the hyperedges of a finite hypergraph as a topological subbasis on its vertices and assume they distinguish points. The topological object is the quotient subbasis problem. For an open set $S$, collapse all its vertices to one point and seek the fewest hyperedges that generate the quotient topology. Write $b(X)$ for the minimum subbasis size, allowing the empty subbasis for a one-point space. Collapsing an open set gives $b(X/S)\le b(X)+1$, and the increment is attained for every $b(X)\ge3$ by collapsing a single hyperedge.

Indeed, an $m$-element subbasis labels each vertex by the subset of $[m]$ that contains it. This embeds the specialization order (chosen with opens upward) into the Boolean lattice by inclusion. Since $S$ is upward, the quotient order is unchanged on its complement. The collapsed point $\ast$ lies above exactly those outside vertices below some point of $S$, and above itself. It lies below no outside vertex. Keep the outside labels and assign $\ast$ the union of all $S$ labels. This reflects its noncomparability in the direction $\ast\nleq y$, because $y$ lies outside an upper set. To block false relations in the other direction, add one coordinate present exactly on outside vertices below no element of $S$. This describes a subbasis explicitly.

For sharpness use $d=m-1\ge2$ ordinary coordinates and a new coordinate $0$. Outside $S$ put every subset of $[d]$. Inside $S$ put the labels $\{0\}\cup([d]\setminus\{i\})$ for $i\in[d]$. Then $S$ is a hyperedge, and $b(X)=m$ by counting the $2^d+d$ distinct labels. The quotient has two incomparable maxima, each above every proper subset of $[d]$. In any Boolean embedding, the ordered failure $\{i\}\nleq[d]\setminus\{i\}$ requires a witness coordinate present in the first image and absent in the second. These $d$ coordinates are distinct, and all occur in both maxima. Their incomparability needs two additional coordinates.

More generally, if the outside order is a full $d$-cube and $\ast$ is above a down-set $D$ of the cube, the quotient has $b=d+1$ exactly when $D$ is principal, including the full cube. Otherwise $b=d+2$. To see necessity in a $(d+1)$-coordinate representation, the same atom/coatom witnesses must each reproduce the corresponding Boolean coordinate on the original cube. If $\ast$ lies below no cube point and is incomparable with its top, $\ast$ must use the last coordinate while the top omits it. This bit is then zero throughout the cube, so $D$ must be the principal down-set given by the first $d$ bits of $\ast$. If $D$ is the full cube, the added point extends a maximal chain. Conversely use the last coordinate only at $\ast$ when $D$ is principal. In the remaining cases a last coordinate marking $\ast$ and another marking the cube points outside $D$ give $d+2$. A $d$-bit embedding is impossible by counting.

The rank $b$ is the known 2-dimension of a finite $T_0$ space. The operation here is quotienting an open set using the original hypergraph presentation. For a concrete further test, identify a non-open antichain and determine the sharp worst-case change in $b$. Start with antichains of size two in induced suborders of Boolean lattices, where outside vertices can acquire new comparabilities through $\ast$. [Barmak–Minian, *2-Dimension from the topological viewpoint*](https://people.kth.se/~jbarmak/2dimrevised.pdf#page=1).

## 5. Equal jump moments can hide a horizon switch

**35Q90 PDEs in connection with mathematical programming × 60J76 Jump processes on general state spaces · A**

At each event of a rate-one Poisson clock, the real state $X$ jumps according to a mark law selected predictably by the controller. Law $A$ jumps by $0$ or $2$ with probabilities $1/4,3/4$. Law $B$ jumps by $1$ or $3$ with probabilities $3/4,1/4$. Maximize $\mathbb E[(X_t)_+]$ at a deadline. Both laws have $\mathbb E Y=3/2$ and $\mathbb E Y^2=3$. The replacement generator $\tfrac32\partial_x+\tfrac32\partial_x^2$ is identical under the two controls. The nonlocal problem at $X=-9/4$ has an exact switch. It favors $B$ for less than $4\log 2$ time remaining and $A$ for longer, The same choice applies while the state stays at $-9/4$, with time remaining measured from the current instant.

Write $W(t,r)$ for the maximum expected $(r-\sum Y)_+$, where the initial reserve is $r=-X$. The call value is $W(t,r)+3t/2-r$ for any reserve because the mean increment is policy-independent. Nonnegative jump sizes give $W(t,r)=0$ for $r\le0$. The finite-horizon Bellman equation is

$$\partial_tW=\max\left(-\tfrac34W+\tfrac34 W(t,r-2),\ -W+\tfrac34W(t,r-1)+\tfrac14W(t,r-3)\right),\qquad W(0,r)=r_+.$$

The generator verification is finite for this initial state, since every reachable positive reserve lies in $\{9/4,5/4,1/4\}$ and nonpositive reserves can be pooled. Solving the ODE and applying the compensated jump formula gives an upper bound for every predictable policy and equality when the policy takes the maximizing action. The affine expectation identity restores the call payoff after this verification.

Set $Z_r=e^{3t/4}W(t,r)$. At $r=1/4$, $Z_{1/4}=1/4$. At $r=5/4$ the $A$ derivative for $Z$ is zero, and the $B$ candidate is $3/16-Z_{5/4}/4$, giving $Z_{5/4}=5/4$. At $r=9/4$ the normalized equation is

$$Z'=\max\left(\tfrac{3}{16},\tfrac{15/4-Z}{4}\right),\qquad Z(0)=\tfrac94.$$

Initially it follows $Z=15/4-(3/2)e^{-t/4}$, hits $Z=3$ at $t=4\log 2$, and then travels linearly with slope $3/16$. This proves strict preference on either side of the threshold at the given state.

This is a pure-jump instance of the usual HJB equation for Poisson control. The reduction uses the support of the jumps as well as the payoff kink. The next test is to analyze all starting reserves $r\in[3,6]$ for both laws and decide whether any fixed $r$ yields two strict reversals as time-to-go increases. The same triangular equation reduces each step to finitely many lower residues. [Bandini–Fuhrman, *Constrained BSDEs representation of the value function in optimal control of pure jump Markov processes*](https://arxiv.org/abs/1501.04362).
