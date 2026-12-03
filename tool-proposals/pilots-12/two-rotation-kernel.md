# Two independent comparison rotations change the boundary rate

Take two participants with public responses $f_1,f_2$ in the Bergman space $A^2$ of the disk, with normalized area. They compare their responses in three ways, with relative rotations $0$, $2\pi\alpha$, and $2\pi\beta$. With $C_\theta f(z)=f(e^{i\theta}z)$, use
$$
 \|(f_1,f_2)\|_\lambda^2=\|f_1\|_{A^2}^2+\|f_2\|_{A^2}^2+
 \lambda\sum_{\theta\in\{0,2\pi\alpha,2\pi\beta\}}
                   \|f_1-C_\theta f_2\|_{A^2}^2 .
$$
In degree $k$ the comparison matrix is the Hermitian matrix with both diagonal entries $3$ and off-diagonal entries $-S_k$ and $-\overline{S_k}$, with $S_k=1+e^{2\pi ik\alpha}+e^{2\pi ik\beta}$. Its eigenvalues are $3\pm|S_k|$. Put $\rho_k=d_{\mathbb T^2}(k(\alpha,\beta),0)$ for the flat torus distance. The identity
$$
9-|S_k|^2
=|1-e^{2\pi ik\alpha}|^2+|1-e^{2\pi ik\beta}|^2
  +|e^{2\pi ik\alpha}-e^{2\pi ik\beta}|^2
$$
gives $3-|S_k|\asymp \rho_k^2$, by division by $3+|S_k|$. Each diagonal of the resolvent is the average of the two eigenvalue resolvents, including when $S_k=0$. In degree zero this diagonal is $a_0(\lambda)=1/2+1/(2(1+6\lambda))$. The corresponding scalar toy model has only one public response and penalizes $\sum_{\theta\in\{2\pi\alpha,2\pi\beta\}}\|f-C_\theta f\|_{A^2}^2$. It has the same nonconstant asymptotics and constant term $1$. The three-comparison model keeps the two participants' responses separate.

Assume there are constants $c,C>0$ such that the first $m+1$ points $0,\omega,\ldots,m\omega$ of the orbit of $\omega=(\alpha,\beta)$ are pairwise at torus distance at least $c/\sqrt m$, and every block of $m$ consecutive points has covering radius at most $C/\sqrt m$. For example choose $\omega=(\theta,\theta^2)$ with $\theta=\sqrt[3]{2}$. The separation from zero follows from the simultaneous bad approximability in the proof of Goda's Theorem 3.3, applied to projective directions $[1:0]$ and $[0:1]$. The Euclidean covering bound there implies periodic covering, and translation in the torus gives it for every block. [Goda, “Algebraic constructions of point sequences with quasi-uniform two-dimensional projections,” Theorem 3.3](https://arxiv.org/html/2608.12690v1#S3.SS2)

Let $s=1-|z|^2$ and $N=\lceil s^{-1}\rceil$. For $\lambda\ge1$ and $s\downarrow0$, the nonconstant contribution to either diagonal is
$$
 K_{\lambda,ii}(z,z)-a_0(\lambda)
 \asymp_{\omega} \frac{N^2}{\lambda}
                    \log\!\big(1+\min\{\lambda,N\}\big).
$$
Thus the diagonal reaches the hard value $1/2$ exactly when $\lambda/(N^2\log N)\to\infty$. The one-holonomy triangle with a badly approximable angle requires $\lambda/N^3\to\infty$.

For the estimate, in the prefix $1\le k\le m$ let $r_j$ be the $j$-th smallest $\rho_k$. Packing disjoint balls of radius a small constant times $m^{-1/2}$, and using separation from zero for the first point, gives $r_j\gtrsim\sqrt{j/m}$. Conversely, in any block of size $m$, the covering bound gives $r_j\lesssim\sqrt{j/m}$. Indeed, for $r\ge 2C/\sqrt m$ the ball about zero of radius $r-C/\sqrt m$ must be covered by balls of radius $C/\sqrt m$ with centers within distance $r$ of zero. At least a constant times $mr^2$ centers are required for radii bounded by the diameter of the torus. For $j$ comparable to $m$, the torus diameter suffices directly. These estimates give an upper bound in the prefix and a lower bound in any block for the sum of unweighted resolvents, each of order
$$
 \sum_{j=1}^m \frac1{1+\lambda j/m}
 \asymp \frac m\lambda\log\!\big(1+\min\{\lambda,m\}\big).
$$
The sum comparison follows by integration when $\lambda\le m$, and by the harmonic sum when $\lambda\ge m$.

The full degree weights are $(k+1)(1-s)^k$. In the block $N\le k<2N$ these weights are comparable to $N$ for small $s$, giving the lower bound. For the upper bound, use the prefix of length $N$ and then use prefixes of length $2^{j+1}N$ to bound the sums on successive blocks $2^jN\le k<2^{j+1}N$. The factor $(1-s)^k$ contributes at most $e^{-2^j}$, which absorbs both polynomial growth and the extra logarithms in the enlarged prefix bounds. If $\lambda\le N$, the diagonal excess is bounded below by a constant times $N$. If $\lambda\ge N$, the displayed estimate becomes $\asymp_\omega N^2\log N/\lambda$, proving the criterion.

**Delete one comparison at the same strength.** Set $\lambda=N^{5/2}$ for the cubic example. The three-comparison kernel reaches $1/2$. Now remove the $\beta$ comparison and retain the identity and $\alpha$ comparisons. The smaller eigenvalue in degree $k$ becomes $2-|1+e^{2\pi ik\alpha}|\asymp\|k\alpha\|^2$. Along infinitely many convergent denominators $q$ with $\|q\alpha\|\le1/q$, take $s=1/q$. The degree-$q$ contribution alone is at least a constant times $q/(1+q^{1/2})$ and diverges. This deletion test requires only irrationality of $\alpha$, which holds for the cubic example.

The deletion test applies to **each** of the three comparisons. With any two left, a rotation of one participant's coordinate system turns their angles into zero and their difference. The possible differences in turns are $\alpha$, $\beta$, and $\beta-\alpha$. Each is irrational since $1,\sqrt[3]{2},\sqrt[3]{4}$ are rationally independent. Every pair therefore has exactly the same hard agreement space as the triple, and the convergent-denominator argument applies to every pair.
