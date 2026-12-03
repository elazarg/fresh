# Recovering a transport kernel from ink mixtures

Keep the blue concentration fixed in the [original ink pilot](../08-proposals.md#4-can-an-eraser-leave-a-picture-of-how-ink-flowed). A finite, nonadaptive family of red mixtures recovers an entire $n\times n$ doubly stochastic transport kernel up to a single permutation of its output rows. With additive readout error $\delta$, there is a worst-case recovery bound $O(\delta^{1/n})$. The exponent is sharp even if every red mixture is available.

## Transport and readout

Let $K$ have nonnegative entries and all row and column sums equal to one. An input is a column vector $p$ in the probability simplex, so $r=Kp$ is a transported unit dose. Use $p$ for both the red pigment and the eraser before transport. Add blue of concentration $c>0$ at every output site. The eraser removes $r_i$ units in proportion to the local pigments, leaving exactly $c$ units in total and $cr_i/(c+r_i)$ units of red at site $i$. The only observation is
$$
I_K(p)=\sum_i \frac{c(Kp)_i}{c+(Kp)_i}
      =nc-c^2\sum_i\frac1{c+(Kp)_i}.
$$
The input coordinates are labeled by the experimenter. The observation is invariant under one common row permutation of $K$. Write $\rho(K,L)$ for the minimum, over row permutations of $L$, of the maximum absolute entrywise difference.

## A finite probe family

Assume $n\ge2$. Use the uniform mixture $u=\mathbf 1/n$ as the starting point. Take
$$
B=1+\binom{2n}{2}(n-2)
$$
positive integers $z=1,\ldots,B$, and for each take the direction $v(z)$ obtained by subtracting the coordinate mean from $(z,z^2,\ldots,z^{n-1},0)$. Fix a rational $\tau>0$ so small that $\tau \max_z\|v(z)\|_\infty\le 1/(2n)$. For each direction measure the $2n$ inputs $u+t_jv(z)$, using any $2n$ distinct nonzero rational times $t_j$ in $[0,\tau]$. These choices are independent of the unknown kernel and of $c$.

Suppose the largest readout difference for $K,L$ at these probes is $\delta$. Below, constants may depend on $n,c$ and the fixed probe family. There is a constant $C$ such that
$$
\rho(K,L)\le C\delta^{1/n}.
$$
In particular zero error gives a single common matching of all columns. For noisy data with each coordinate in error by at most $\eta$, a kernel minimizing the maximum discrepancy from the reports exists by compactness. Its probe readings differ from the true kernel's by at most $2\eta$, giving worst-case error $C(2\eta)^{1/n}$.

### 1. From ink readings to one projected row multiset

Fix one direction $v$, and set $h=Kv$, $g=Lv$ and $a=c+1/n$. Both kernels fix $u$ by their row sums. Define
$$
D_h(t)=\prod_i(a+t h_i),\qquad S_h(t)=\sum_i(a+t h_i)^{-1}
$$
and similarly for $g$. On $[0,\tau]$, all the factors are bounded above and below by positive constants, since $h_i,g_i$ are convex combinations of coordinates of $v$. The readout difference is $-c^2(S_h-S_g)$, and
$$
tW(t)=-a(S_h(t)-S_g(t))D_h(t)D_g(t),\qquad
W=D_h'D_g-D_g'D_h.
$$
Indeed, $tD_h'/D_h=n-aS_h$. The polynomial $tW$ has degree at most $2n-1$, since the possible degree-$2n-1$ terms in $W$ cancel. Its values at the fixed $2n$ times are $O(\delta)$. Interpolation at these times bounds every coefficient of $tW$ by $O(\delta)$, hence every coefficient of $W$ by the same bound.

It follows that the derivative of $\log D_h-\log D_g$ is $O(\delta)$ throughout the interval. Their logarithms agree at zero because $D_h(0)=D_g(0)=a^n$. Integrating and using the common positive bounds gives $\sup_t|D_h(t)-D_g(t)|=O(\delta)$. Interpolation at any fixed $n+1$ distinct points of the interval bounds its coefficients by $O(\delta)$. The coefficient of $t^k$ in $D_h$ is $a^{n-k}$ times the $k$th elementary symmetric polynomial in $h$. Thus the monic polynomials $P_h(X)=\prod_i(X-h_i)$ and $P_g(X)=\prod_i(X-g_i)$ differ coefficientwise by $O(\delta)$.

To see that this gives a full matching, join $P_h$ to $P_g$ by a straight line of monic polynomials $P_\theta$. Their roots are uniformly bounded, since the coefficients are. At any root $w$ of $P_\theta$,
$$
\prod_i|w-h_i|=|P_h(w)|\le C_1\delta.
$$
Every root stays within distance $(C_1\delta)^{1/n}$ of some $h_i$. For $\delta>0$, take the union of closed disks around the $h_i$ of radius $2(C_1\delta)^{1/n}$. Its connected components are separated, and every root stays in the interior of this union. Each component therefore retains its root count with multiplicity. For this last fact, if $\theta_j\to\theta$, any subsequence of the bounded root tuples has a converging further subsequence, and factoring the limit gives exactly the root multiset of $P_\theta$. Counts in separated components are consequently locally constant. Each component has diameter at most $4n(C_1\delta)^{1/n}$, by a chain of overlapping disks. Match the initial and final roots within each component. The case $\delta=0$ follows from equality of the polynomials.

### 2. From projected rows to one simultaneous row permutation

If $w$ is a nonzero vector of coordinate sum zero, $v(z)\cdot w=\sum_{j=1}^{n-1}w_jz^j$ is a nonzero polynomial. The first $n-1$ coordinates cannot all vanish because their sum fixes the last coordinate. The polynomial has at most $n-2$ nonzero roots.

Consider all distinct pairs in the combined list of rows of $K,L$. Every nonzero difference excludes at most $n-2$ of the proposed directions. Quantitatively, there is a $\kappa>0$, uniform over $K,L$, such that some chosen $v$ satisfies
$$
|v\cdot(r-r')|\ge \kappa\|r-r'\|_\infty
$$
for every pair in that combined list. To see this, set $J=\binom{2n}{2}$ and consider tuples of $J$ centered vectors of maximum norm one. The maximum over the $B$ directions of the minimum absolute inner product with the tuple is continuous and strictly positive by the exclusion count. Its minimum on the compact tuple space is positive. Apply this to the normalized nonzero differences, padding the tuple by repetitions if needed. When all rows coincide, the desired estimate is immediate.

For the resulting direction, match its two projected row multisets using the previous step. Each matched pair has full row difference at most its projected difference divided by $\kappa$. The matching gives a single row permutation for the entire matrices, including repeated rows, and proves the bound.

For $n=2$, the one chosen direction is $(1/2,-1/2)$. A kernel has rows $(k,1-k)$ and $(1-k,k)$, so their projections are $\pm(k-1/2)$. In fact a single nonzero time gives $S_h(t)=2a/(a^2-t^2(k-1/2)^2)$, which recovers $|k-1/2|$ with the square-root stability predicted by the theorem. The case $n=1$ has a unique kernel.

## Why the exponent cannot improve

Choose a real monic polynomial of degree $n$ with distinct real roots summing to zero, for example the polynomial whose roots are $i-(n+1)/2$ for $1\le i\le n$. Perturb only its constant coefficient by small opposite amounts, keeping all roots real and distinct. This persistence follows by choosing disjoint intervals around the initial simple roots whose endpoint signs survive both perturbations. The new root vectors $a_+$ and $a_-$ both sum to zero and have unequal multisets. Their first $n-1$ power sums coincide. For example, if $H(z)=\prod_i(1-a_i z)$, then
$$
-\frac{zH'(z)}{H(z)}=\sum_{k\ge1}\left(\sum_i a_i^k\right)z^k.
$$
Thus the power sums of orders below $n$ only involve the polynomial coefficients that agree.

Choose a nonzero vector $b$ of coordinate sum zero. Put $K_\pm=J_n/n+\varepsilon a_\pm b^{\mathsf T}$, where $J_n$ is the all-ones matrix. For small $\varepsilon>0$ both kernels are positive and doubly stochastic. Their distance up to row permutation equals
$$
\rho(K_+,K_-)=\varepsilon\|b\|_\infty
\min_\pi\max_i |a_{+,i}-a_{-,\pi(i)}|,
$$
a positive constant times $\varepsilon$. For every red mixture $p$, the reciprocal sum for $K_\pm$ is the sum of $1/(a+\varepsilon (b\cdot p)a_{\pm,i})$. Expand each summand geometrically. The terms through order $n-1$ cancel in the difference, and $|b\cdot p|\le\|b\|_\infty$ bounds the remainder uniformly by $O(\varepsilon^n)$. This rules out any larger uniform Hölder exponent, even with all mixtures at the fixed blue concentration. Under per-probe deterministic error of order $\varepsilon^n$, the midpoint of the two readout functions is consistent with either kernel. Any reconstruction errs by at least half their distance for one of the two kernels.

A rational cubic example uses $a_+=(-7,0,7)$, $a_-=(-8,3,5)$ and $b=(1,-1,0)$. The first two power sums are $0$ and $98$, and the third sums are $0$ and $-360$. For $0<\varepsilon\le1/48$ both kernels have positive entries. At $p=(1,0,0)$ the leading readout difference is $360c^2\varepsilon^3/(c+1/3)^4$. The [exact example checker](ink_mixtures_check.py) verifies the transport convention in dimension two and checks the cubic formula and separation with rational arithmetic.

The projection of an unordered row set is a finite-measure projection problem, and root matching from polynomial coefficients is a classical perturbation problem. Here the fixed-color readout supplies the projected multisets through rational interpolation. The same projection matches whole rows and gives the sharp error exponent for this experiment. [Rényi, *On projections of probability distributions*](https://static.renyi.hu/renyi_cikkek/1952_on_projections_of_probability_distributions.pdf) · [Fraiman, Moreno and Ransford, *A quantitative Heppes theorem and multivariate Bernoulli distributions*](https://doi.org/10.1093/jrsssb/qkad003) · [Bhatia, Elsner and Krause, *Bounds for the variation of the roots of a polynomial and the eigenvalues of a matrix*](https://www.sciencedirect.com/science/article/pii/002437959090267G)
