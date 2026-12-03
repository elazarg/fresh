# Permanent Gaussian nodes can all have zero mass

Gaussian quadrature gives a positive weighted sum at finitely many nodes. Can every node be kept as the rule becomes more accurate, even if the final measure has no atoms? Yes. The construction starts with any finite Gaussian rule with distinct real nodes and strictly positive weights. At each refinement it preserves the old nodes exactly, and their weights can be made to shrink by any prescribed common factor. The same finite input can lead to a nonatomic measure, a pure point measure whose atoms are exactly the permanent nodes, or a pure point measure that assigns zero mass to every permanent node. In every case the support itself has Hausdorff dimension zero and is the closure of the permanent nodes.

## The finite step and its converse

A Jacobi matrix here is real symmetric tridiagonal, with every bond between consecutive rows positive. Its first-coordinate spectral measure has atoms at the eigenvalues and weights equal to the squared first entries of unit eigenvectors. The eigenvalues are simple and these weights are positive. Conversely a positive rule on \(n\) distinct real points gives a unique such matrix of order \(n\) by orthogonalizing the monomials and representing multiplication by the argument. Normalize all rules to total mass one.

Start with an \(n\)-row Jacobi matrix \(A\). Place two copies on either side of one center row with diagonal \(c\), reversing the order of the right copy. Connect the two sides to the center by bonds \(a,b>0\), respectively. In coordinates where the right block has been reversed back, its coupling also points to the last site of the original \(A\). Rotate the two copies by the orthonormal pair
\[
 (b,-a)/\sqrt{a^2+b^2},\qquad (a,b)/\sqrt{a^2+b^2}.
\]
The first sector loses its coupling to the center and is a copy of \(A\). The second sector is \(A\) coupled to the extra center row, through a bond of size \(\kappa=\sqrt{a^2+b^2}\). The first-coordinate spectral measure of the full matrix is the mixture
\[
 \rho\mu_A+(1-\rho)\nu_{A,c,\kappa},
 \qquad \rho=\frac{b^2}{a^2+b^2},
\]
where \(\nu_{A,c,\kappa}\) is the first-coordinate spectral measure of the coupled sector. The full matrix has positive bonds, so its two sectors have disjoint spectra. Thus the weight of **every inherited node** is exactly multiplied by \(\rho\), independently of the scale \(\kappa\). Equal bonds halve all old weights.

There is also a converse at this size. Suppose any irreducible Jacobi extension of order \(2n+1\) keeps the leading block \(A\) and retains all its eigenvalues. For a retained eigenvalue \(\lambda\), the middle coordinate of its extended eigenvector vanishes. This follows by taking the inner product of the left block equation with the \(\lambda\)-eigenvector of \(A\), whose last coordinate is nonzero. The center equation then forces nonzero eigenvectors on both sides. The right block is therefore isospectral to \(A\). Write \(u_\lambda,v_\lambda\) for the last coordinate of a unit left eigenvector and the first coordinate of a unit right eigenvector. The center cancellation gives the ratio of new to old node weight
\[
 \frac{b^2 v_\lambda^2}{a^2 u_\lambda^2+b^2 v_\lambda^2}.
\]
If this ratio is constant across the nodes, then the vectors of endpoint weights \(u_\lambda^2\) and \(v_\lambda^2\) are proportional. Both sum to one, so they coincide. The right first-coordinate measure is the left last-coordinate measure. Uniqueness of the finite Jacobi matrix proves that the right block is the reflected left block. Thus constant weight retention forces the reflected construction at size \(2n+1\), with the indicated bond ratio. For example, taking the right block to be an unreversed copy of \(A=\left(\begin{smallmatrix}0&2\\2&3\end{smallmatrix}\right)\) and using equal bonds keeps both eigenvalues but retains fractions \(4/5\) and \(1/5\) at nodes \(-1\) and \(4\).

## A nested limit with controllable atoms

Choose any seed block \(A_0\) of size \(n_0\ge1\) and fix \(c\) at one of its nodes. Inductively make \(A_{k+1}\) from \(A_k\) using the reflected extension, with sizes \(n_{k+1}=2n_k+1\). Write \(\mu_k\) for the first-coordinate rule of \(A_k\). Choose any retention schedule \(0<\rho_k<1\). At step \(k\), take \(a=\kappa\sqrt{1-\rho_k}\) and \(b=\kappa\sqrt{\rho_k}\), and choose \(\kappa>0\) below as small as necessary.

At level \(k\) surround each node \(\lambda\) by a closed interval \(I_{k,\lambda}\) of radius \(r_k>0\). Choose the intervals disjoint and take \(r_k\le 2^{-n_k}\). Each interval will contain its descendants' intervals in its interior. Fix numbers \(0<\delta_k<1/4\) with \(\sum_k\delta_k<\infty\).

As \(\kappa\) tends to zero, the coupled-sector spectrum converges to the spectrum of \(A_k\) together with the center \(c\). The center is already a node, by nesting. The first-coordinate weight in each parent interval converges to the original weight in \(\mu_k\), since at zero coupling the extra row carries no first-coordinate mass. For example, isolate each parent eigenvalue by a spectral projection around its interval. This projection varies continuously at zero coupling, including when it encloses the repeated eigenvalue at \(c\). The number of coupled-sector nodes in each parent interval is also constant for sufficiently small positive coupling, by the rank of its spectral projection. It is one at a noncenter node and two at the center. Thus we can take \(\kappa\) small enough that all new nodes lie in the interiors of the parent intervals and that, for every parent node,
\[
 \bigl|\nu_{A_k,c,\kappa}(I_{k,\lambda})-\mu_k(\{\lambda\})\bigr|
 \le \delta_k\mu_k(\{\lambda\}).
\]
Then choose the next common interval radius small enough for nesting and disjointness. We may also stipulate any additional sequence of upper bounds on the radii and couplings. For algebraic initial data and algebraic retention factors, the choices are effective. Search over rational radii and small rational \(\kappa\) using strict finite inequalities and algebraic eigenvalues and weights. The limiting continuity argument guarantees success.

The matrices are consistent leading corners of a bounded Jacobi operator \(J\), since all new bonds can be chosen at most one and the diagonals stay in a fixed finite range. Its first-coordinate probability measure \(\mu\) is the weak limit of the rules. Indeed every moment through degree \(2n_k-1\) already equals the corresponding infinite-matrix moment. A matrix walk from the first site out of the first \(n_k\) rows and back needs at least \(2n_k\) steps. All rules are supported in a common compact interval from the uniform norm bound, so polynomial approximation gives weak convergence. The moment equality makes each \(\mu_k\) the true \(n_k\)-node Gaussian rule of the one final measure \(\mu\). The first \(2n_0-1\) moments, along with mass, are fixed by the seed.

Put \(F_k=\bigcup_\lambda I_{k,\lambda}\). The sets are decreasing, and \(\mu\) is supported on \(F=\bigcap_k F_k\). For a fixed parent \(I_{k,\lambda}\), the \(\mu\)-mass is the limit of its later total descendant masses. To see this directly, take a continuous test function equal to one on that interval and zero on the other intervals of \(F_k\). All later rules and the limit are supported on \(F_k\). Each parent’s group of children has total mass within relative factor \(1\pm\delta_k\) of its parent's weight. Summing within an ancestor and iterating therefore bounds its mass by
\[
 \mu_k(\{\lambda\})\prod_{j\ge k}(1-\delta_j)
 \;\le\; \mu(I_{k,\lambda})
 \;\le\; \mu_k(\{\lambda\})\prod_{j\ge k}(1+\delta_j).
 \tag{1}
\]
In particular all these cluster masses are positive.

Every node persists at every later level. Its shrinking parent intervals have positive \(\mu\)-mass, so that node belongs to the support. Every point of \(F\) lies arbitrarily close to a level's node. Conversely the closed support contains the closure of all these nodes. Thus \(F=\operatorname{supp}\mu\) is precisely that closure. Its covering numbers satisfy \(n_k(2r_k)^s\to0\) for every \(s>0\), so its Hausdorff dimension is zero. This bounds the whole support.

For any node born at level \(k\) with weight \(w\), its weight at level \(l\ge k\) is \(w\prod_{j=k}^{l-1}\rho_j\). The intervals centered at that node are nested and shrink to it, and the two multiplicative factors in (1) tend to one as \(l\to\infty\). Its exact limit atom is therefore
\[
 \mu(\{\lambda\})=w\prod_{j\ge k}\rho_j .
 \tag{2}
\]
To control even points that were never nodes, the largest weight at each refinement is at most \((1+\delta_k)\max(\rho_k,1-\rho_k)\) times the preceding largest weight. The old node weights follow the exact rule and new ones are bounded by the entire coupled-sector contribution in their parent cluster. Equation (1) then gives the first two regimes.

- With \(\rho_k=1/2\), the maximum cluster mass tends to zero. Every point has mass zero, including every permanent node. The measure is singular continuous because its support has dimension zero.
- With \(\sum_k(1-\rho_k)<\infty\), every permanent node has positive mass by (2). The total limit mass of the finite level-\(k\) node set is \(\prod_{j\ge k}\rho_j\), which tends to one. The limit is pure point, and its atoms are exactly the permanent nodes.

## A pure point limit whose permanent nodes all miss the atoms

Now take \(\sum_k \rho_k<\infty\), for example \(\rho_k=2^{-k-2}\). Equation (2) gives zero mass to every permanent node, including the fixed center \(c\). Yet the measure is pure point.

Each point of the support belongs to exactly one interval at every level, because the intervals are disjoint and nested. Let \(E_k\) be the event that its level-\((k+1)\) interval is centered at the **retained** node of its parent interval. Those retained centers have total weight \(\rho_k\) in the level-\((k+1)\) rule. Summing (1) over them gives
\[
 \mu(E_k)\le \rho_k\prod_{j\ge k+1}(1+\delta_j).
\]
The sum is finite. The union bound on tails shows that almost every branch takes only finitely many retained steps. Also almost every branch eventually leaves the intervals centered at \(c\). A branch in all of those intervals converges to \(c\), which has mass zero. Once a branch leaves those intervals, nesting and disjointness prevent it from returning.

At any noncenter parent there is exactly one child besides the retained one, by the coupled spectral multiplicity in the preceding construction. Therefore a branch that has left the center and is past its last retained step has a uniquely determined tail. Each such tail is specified by a finite level and a node at that level. There are countably many of them, and their shrinking intervals give at most one point per tail. They carry all the mass, proving the claim. So all quadrature nodes are permanent and dense in the support, and every atom lies outside that countable set of nodes.

The same seed rule works in all three constructions. The resulting supports may differ. The proof also gives a nonatomic limit whenever \(\prod_k\max(\rho_k,1-\rho_k)=0\), and the exact permanent-node law is valid for every retention schedule.

## Antecedents and finite checks

The one-step reflected extension is classical in averaged Gauss quadrature. Borges and Reichel exhibit the very same reflected blocks, possibly with unequal bonds, when computing the optimal averaged rule paired with a Gauss rule for a fixed integration measure. Gauss–Kronrod and Patterson rules pursue nested quadrature for fixed measures, with exactness conditions different from the Gaussian rule of the enlarged size. The reflection symmetry of finite Jacobi matrices and their weights is also classical. The construction above chooses the limiting measure, uses exact Gaussian rules at every retained size, and simultaneously controls the support and whether the inherited nodes become atoms. In the moving-child regime the entire limiting mass is atomic, although no Gaussian sampling node ever lies on one of those atoms. The simple finite converse shows what the prescribed uniform retention adds beyond node nesting. [Borges and Reichel, §5.1](https://www.math.kent.edu/~reichel/publications/DC.pdf) · [Patterson’s original nested extensions](https://doi.org/10.1090/S0025-5718-1968-0241010-7) · [Genest, Tsujimoto, Vinet, and Zhedanov](https://arxiv.org/abs/1605.00708)

Barnsley, Geronimo, and Harrington construct orthogonal polynomials on Julia sets with subsequences given by polynomial iteration. Those formulas identify zeros as iterated preimages of zero, which need not remain zeros of subsequent iterates. Zero-dimensional singular-continuous Jacobi spectra are also known in the limit-periodic setting. Here the new bonds tend to zero on a sparse hierarchy, and the conclusion is about chosen persistent Gauss nodes and their exact masses for an arbitrary starting rule. The search did not establish priority for this limiting construction. [Barnsley, Geronimo, and Harrington](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/276A5F0587D53013C0099FE0A0A1531D/S0143385700002108a.pdf/geometry_electrostatic_measure_and_orthogonal_polynomials_on_julia_sets_for_polynomials.pdf) · [Damanik, Fillman, and Wang on thin limit-periodic Jacobi spectra](https://arxiv.org/abs/2110.10113)

The checker uses rational coefficient polynomials and compares exact first-coordinate moments. It tests old-node divisibility, exact weight ratios via the residues of the first-coordinate resolvent, and the nonreflected two-node example. These finite checks do not probe numerical eigenvalue separations at the small scales in the infinite construction.

~~~sh
.venv/bin/python -B geometry-physics/nested-gauss-cantor/check.py
~~~
