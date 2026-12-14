# The energy cost of an almost empty bridge

On a chain of $2m+1$ sites, require the zero-energy state to have squared overlap at least $1-\varepsilon$ with the equal superposition of the two endpoints. With total squared hopping strength $W$, the largest achievable gap from zero is asymptotic to
\[
\frac{\sqrt{2W\varepsilon}}{m^{3/2}}
\]
as $m\to\infty$ and $\varepsilon\to0$, at any relative rate. This optimizes over every allowed zero state and every nearest-neighbor coupling. Every asymptotically optimal design spends essentially the full leakage allowance and approaches the uniform interior profile in total variation after normalizing that leakage.

## Exact inverse design at finite length

Write the chain as $A_0,B_0,A_1,\ldots,B_{m-1},A_m$ with $m\ge1$. Its Hermitian matrix, in sublattice order, is
\[
H=\begin{pmatrix}0&R^*\\R&0\end{pmatrix},
\qquad (Rv)_i=-a_i v_i+b_i v_{i+1},\qquad a_i,b_i>0.
\]
Phases of nonzero complex hoppings can be removed by rephasing the sites of a path. The signs here make the prescribed zero state positive on the $A$ sites. Write its probabilities as $p_0,\ldots,p_m>0$, with sum one. The $B$ sites have zero probability. The gap $g$ is the distance from zero to the nearest nonzero eigenvalue of $H$, equivalently the least singular value of its full-row-rank matrix $R$. The two diagonal blocks of $H^2$ are the supersymmetric partners $R^*R$ and $RR^*$.

Set $W=\sum_i(a_i^2+b_i^2)$. Give the occupied sites coordinates
\[
X_0=0,\qquad X_{i+1}-X_i=\ell_i=\sqrt{1/p_i+1/p_{i+1}}.
\]
Let $\mu=\sum_i p_i X_i$ and $V=\sum_i p_i(X_i-\mu)^2$.

**Theorem.** At the specified $p$ and $W>0$, the largest possible $g^2$ is $W/V$. The unique optimal hopping magnitudes satisfy
\[
a_i^2=c_i/p_i,\qquad b_i^2=c_i/p_{i+1},\qquad
c_i=\frac{W}{V\ell_i}\sum_{j=0}^{i}p_j(\mu-X_j).
\]

Indeed $R\sqrt p=0$ forces $a_i\sqrt{p_i}=b_i\sqrt{p_{i+1}}=\sqrt{c_i}$. Every positive choice of $c$ gives this kernel, and the budget becomes $\sum c_i\ell_i^2=W$. Write a trial state as $v_i=\sqrt{p_i}f_i$. Orthogonality to the zero mode is $\sum p_i f_i=0$, and $\|Rv\|^2=\sum c_i(f_{i+1}-f_i)^2$. The centered trial function $f=X-\mu$ yields $g^2\le W/V$ for all choices.

For equality it must be an eigenfunction. Put $\lambda=W/V$. The eigenvalue equation summed through site $i$ requires the flux $c_i\ell_i=\lambda\sum_{j\le i}p_j(\mu-X_j)$, proving uniqueness. The prefix average of $X$ is strictly below $\mu$ for $i<m$, giving positive weights. Differences of these fluxes give the eigenvalue equation including both endpoints, since the full centered sum vanishes. Multiplying that equation by $f$ and summing gives $\sum c_i\ell_i^2=\lambda V=W$. Finally $(Rv)_i=\sqrt{c_i}\ell_i>0$. It is a positive eigenvector of $RR^*$ at $\lambda$. The symmetric tridiagonal $RR^*$ has strictly negative adjacent entries, so the Perron theorem applied to a sufficiently large scalar multiple of the identity minus $RR^*$ puts $\lambda$ at its smallest eigenvalue. This proves attainment.

The same calculation designs an elastic chain with unit masses and energy $\tfrac12\sum_i(-a_i v_i+b_i v_{i+1})^2$. The simultaneous linear holonomic constraints $Rv=0$ admit one free displacement. Under the stiffness-trace budget $W$, the formula maximizes its separation from the first nonzero vibrational frequency.

## A sharp endpoint tradeoff

Assume $m\ge2$ and $p_0=p_m=(1-\varepsilon)/2$ with $0<\varepsilon<1$. The squared overlap with the normalized equal endpoint superposition is $1-\varepsilon$ in the specified phase convention. Let $D=X_m$. The endpoint contribution to $V$ alone gives $V\ge(1-\varepsilon)D^2/4$. Applying the Euclidean norm inequality to each edge and Jensen's inequality to the $m-1$ interior probabilities gives
\[
D\ge\frac1{\sqrt2}\sum_{i=0}^{m-1}
(p_i^{-1/2}+p_{i+1}^{-1/2})
\ge\sqrt2\sum_{i=1}^{m-1}p_i^{-1/2}
\ge\sqrt{\frac{2(m-1)^3}{\varepsilon}}.
\]
Thus every such chain has $g^2\le 2W\varepsilon/[(1-\varepsilon)(m-1)^3]$.

For a matching construction take $p_i=\varepsilon/(m-1)$ at all interior occupied sites, and use the optimal weights above. Then
\[
D=(m-2)\sqrt{2(m-1)/\varepsilon}
+2\sqrt{(m-1)/\varepsilon+2/(1-\varepsilon)}.
\]
All coordinates lie between zero and $D$, so $V\le D^2/4$, as follows from $\mathbb E[X^2]\le D\mathbb E[X]$. Consequently $g^2\ge4W/D^2$. The displayed $D$ is asymptotic to $\sqrt{2m^3/\varepsilon}$ in the joint limit. Together the two bounds prove the formula for balanced endpoints.

The same sharp constant holds under the fidelity requirement alone. Let $\delta=1-p_0-p_m$. Even with arbitrary endpoint phases the squared overlap is bounded by $(\sqrt{p_0}+\sqrt{p_m})^2/2\le1-\delta$, so $\delta\le\varepsilon$. A squared overlap of at least $1-\varepsilon$ also forces $\sqrt{p_0p_m}\ge (1-2\varepsilon+\delta)/2$. Minimizing the two endpoint contributions over a possible center gives $V\ge p_0p_m D^2/(p_0+p_m)$. For $\varepsilon<1/2$ it follows that $V\ge(1-2\varepsilon)^2D^2/4$. Jensen's bound above with $\delta$ in place of $\varepsilon$ gives $g^2\le 2W\varepsilon/[(1-2\varepsilon)^2(m-1)^3]$. The balanced construction attains the same joint asymptotic.

**Rigidity of the optimal profile.** Let $q_i=p_i/\delta$ on the $m-1$ interior $A$ sites and let $u_i=1/(m-1)$. Write $T=\tfrac12\sum_i|q_i-u_i|$ and $A=\sum_i\sqrt{q_i u_i}$. Cauchy–Schwarz applied to $(\sqrt q-\sqrt u)(\sqrt q+\sqrt u)$ gives $T^2\le1-A^2$. Another Cauchy–Schwarz inequality gives $\mathbb E_u[(q/u)^{-1/2}]\,A\ge1$. Keeping this factor in the lower bound for $D$ yields
\[
g^2\le\frac{2W\delta(1-T^2)}{(1-2\varepsilon)^2(m-1)^3}.
\]
Thus any sequence attaining the leading constant must have $\delta/\varepsilon\to1$ and $T\to0$. Concentrating the tiny intermediate probability on a fixed fraction of the available sites costs a positive fraction of the squared gap.

## A seven-site certificate

Take $p=(8,1,1,8)/18$, so $8/9$ of the probability is at the two ends. The coordinates are $(0,9/2,21/2,15)$ and $V=51$. With $W=51$ the optimal squared hoppings in chain order are
\[
(5/3,40/3,21/2,21/2,40/3,5/3).
\]
The matrix $RR^*$ has diagonal $(15,21,15)$ and both adjacent entries $-\sqrt{140}$. Its eigenvalues are $1,15,35$. Thus the seven energies are $0,\ \pm1,\ \pm\sqrt{15},\ \pm\sqrt{35}$, and the variance certifies that no coupling change preserving the state and budget can increase the gap above one.

## Antecedents and next question

The classical absolute-algebraic-connectivity problem allocates edge weights to maximize a graph Laplacian gap. Its embedding dual maximizes spread, and the weighted generalization allows specified vertex masses and edge lengths. The fixed-profile formula here is the path specialization with edge lengths tied to the prescribed mode. The leakage problem also varies those masses, changing the edge lengths at the same time. The relation between rigidity matrices and chiral Hamiltonians is established in topological mechanics. Priority of the endpoint asymptotic with this budget has not been established. [Göring, Helmberg and Wappler](https://doi.org/10.1137/050639430) · [Maximization of the first Laplace eigenvalue of a finite graph](https://www.sciencedirect.com/science/article/abs/pii/S0024379525001697) · [Topological mechanics from supersymmetry](https://doi.org/10.1103/PhysRevResearch.1.032047)

For fixed $\varepsilon$ away from zero, the interior contributes at leading order to the position variance. Which bulk profile gives the sharp asymptotic gap in that regime?

Run `python3 -B geometry-physics/chiral-chain-gap/check.py` for the exact spectrum and the uniform-profile family through 16 bonds on the occupied sublattice.
