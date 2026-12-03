# How many times can a future reverse the ranking of two pasts?

Start a continuous-time Markov chain in either state $i$ or state $j$, with equal prior probabilities. Observe that at time $t$ it occupies a third state $k$. This observation is impossible at time zero. Its posterior ranking at positive time is the sign of
\[
F(t)=(e_i-e_j)^T e^{tQ}e_k,
\]
where $Q$ is the generator, since the posterior difference is $F(t)/((e^{tQ})_{ik}+(e^{tQ})_{jk})$. For an irreducible finite chain the denominator is positive at every positive time. A reversal means that the sign changes across a time, as opposed to a tie at which the sign stays constant.

## Exact reversal budget

For an irreducible symmetric generator on $n\ge 3$ states and three distinct $i,j,k$, either $F$ vanishes identically or it has at most $n-3$ positive zeros, counted with multiplicity. Every list of $n-3$ distinct positive times occurs as exactly the reversal times, even with every jump rate arbitrarily close to a common positive value.

Put $\Pi=I-\mathbf 1 \mathbf 1^T/n$, $a=e_i-e_j$, and $b=\Pi e_k$. Both contrasts belong to $\mathbf 1^\perp$, and $a^Tb=0$. Diagonalization on $\mathbf 1^\perp$ represents $F=a^Te^{tQ}b$ as a sum of at most $n-1$ real exponentials. A nonzero sum with $m$ distinct exponents has at most $m-1$ real zeros counted with multiplicity. To see this, divide by one exponential and differentiate. Rolle's theorem, with multiple roots contributing their reduced multiplicities to the derivative, gives the claim by induction. The compulsory zero at $0$ leaves at most $n-3$ positive zeros.

For the construction, write $d=n-2$, with times $t_0=0<t_1<\cdots<t_{d-1}$, and choose $\lambda>0$ and $0<\epsilon<\lambda/(nd)$. Set
\[
P(x)=\prod_{\ell=0}^{d-1}(x-e^{-\epsilon t_\ell})=\sum_{r=0}^d c_rx^r,
\qquad L=\sum_r |c_r|.
\]
The vectors $\alpha_r=\sqrt{|c_r|/L}$ and $\beta_r=\operatorname{sgn}(c_r)\alpha_r$ are orthonormal since $P(1)=0$. Choose an isometry $U:\mathbb R^{d+1}\to \mathbf 1^\perp$ sending $\alpha$ to $a/\|a\|$ and $\beta$ to $b/\|b\|$. With $Q=U\operatorname{diag}(-\lambda-\epsilon r)U^T$, the row sums vanish and
\[
\|Q+\lambda\Pi\|_{\rm op}\le d\epsilon<\lambda/n.
\]
Each off-diagonal rate therefore differs from $\lambda/n$ by at most $d\epsilon$. In particular all rates are positive. Direct substitution gives
\[
F(t)=\frac{\|a\|\|b\|}{L}e^{-\lambda t}P(e^{-\epsilon t}).
\]
The change of variable has nonzero derivative at every finite time. Thus all the prescribed roots are simple and each positive root reverses the ranking. This also covers $n=3$, where $P(x)=x-1$ and there are no positive reversals.

For $n=4$, take $i=1,j=2,k=3$, $\epsilon=1$, $\lambda=9$, and $P(x)=(x-1)(x-\tfrac12)$. The orthonormal inputs for $U$ are $\alpha=(1,\sqrt3,\sqrt2)/\sqrt6$ and $\beta=(1,-\sqrt3,\sqrt2)/\sqrt6$. Send them to $(1,-1,0,0)/\sqrt2$ and $(-1,-1,3,-1)/\sqrt{12}$ and send their cross product to $(1,1,0,-2)/\sqrt6$. The score is
\[
F(t)=\frac{\sqrt{3/2}}{3}e^{-9t}(e^{-t}-1)(e^{-t}-\tfrac12).
\]
It is negative before $\log 2$ and positive afterwards. Run `python3 -B postselection_check.py` from this directory to check the rates and the reversal using a power series for the matrix exponential.

The same upper bound applies to any irreducible time-homogeneous reversible generator, including those with nonuniform stationary law. Detailed balance gives diagonalizability over the reals. The stationary spectral projection has identical rows, so its contribution to the score cancels. There are again at most \(n-1\) nonstationary exponents and a compulsory tie at zero. Periodically changing a reversible generator has a different outcome even if every phase has the same stationary law. [Three-phase example](switching.md)

## Exact strength at a fixed distance from equal rates

Fix the tie at zero and the $d-1$ prescribed positive ties, a time $t>0$ outside that list, and a radius $0<\delta<\lambda/n$. Among symmetric generators $Q$ with these ties and $\|Q+\lambda\Pi\|_{\rm op}\le\delta$, define $M_\delta (t)$ as the maximum of $e^{\lambda t}|F(t)|/(\|a\|\|b\|)$. Then
\[
M_\delta (t)=\inf_{p\in V}\|e^{\delta t x}-p(x)\|_{C[-1,1]},
\qquad V=\operatorname{span}\{e^{\delta t_\ell x}:0\le\ell<d\}.
\]

Indeed, diagonalization represents the normalized score as $\int e^{\delta t x}\,d\mu(x)$ for a signed measure on $[-1,1]$ whose weights are products of the coordinates of two unit vectors. The total variation is at most one by Cauchy–Schwarz. The tie constraints say that $\mu$ annihilates $V$, giving the upper bound. Conversely, the exponential zero count shows that $V$ is a Haar subspace of dimension $d$. The error of its best approximant to $e^{\delta t x}$ alternates between positive and negative extremes on $d+1$ ordered points $x_0,\ldots,x_d$. The $d$-by-$(d+1)$ basis evaluation matrix at those points has a null vector with alternating signs, given by signed maximal minors. Every one of those minors has the same nonzero sign before the cofactor signs are applied, since the determinant is continuous and nonzero on the connected set of ordered $d$-tuples. Normalize the null vector to have absolute sum one and align its signs with the alternating error. The resulting atomic measure attains the uniform error. Because $1\in V$, its weights sum to zero. Their square roots and signed square roots give the same orthonormal-pair construction as above, now with eigenvalues $-\lambda+\delta x_r$. The norm condition implies strictly positive rates. The maximum is positive since the target exponential is linearly independent of $V$. All the prescribed ties are therefore simple by the zero count.

For a check with $d=2$, take the tie at $1$ and evaluate at $2$. The substitution $z=e^{\delta x}$ turns the approximation into that of $z^2$ by an affine function on $[e^{-\delta},e^{\delta}]$. The affine secant shifted down by half its maximum error has three alternating extremes, so the exact error is $(e^{\delta}-e^{-\delta})^2/8$. The script checks the generator made from those three points.

For fixed times and radius tending to zero, this yields the sharp leading coefficient
\[
M_\delta (t)=\frac{2^{1-d}}{d!}\delta^d\left|\prod_{\ell=0}^{d-1}(t-t_\ell)\right|+O(\delta^{d+1}).
\]
To prove the expansion, let $m_r=\int x^r\,d\mu(x)$ for a feasible normalized measure. Taylor expansion to degree $d$ has a uniform $O(\delta^{d+1})$ error at all the fixed times. Vanishing at the $d$ tied times, followed by inversion of their Vandermonde matrix, gives $m_r=O(\delta^{d-r})$ for $r<d$. Subtracting the degree-$(d-1)$ interpolant at the tied times from the Taylor polynomial gives the target value
\[
\frac{\delta^d m_d}{d!}\prod_{\ell=0}^{d-1}(t-t_\ell)+O(\delta^{d+1}).
\]
The monic Chebyshev polynomial $2^{1-d}T_d$ has uniform norm $2^{1-d}$, so integrating it gives $|m_d|\le 2^{1-d}+O(\delta)$. For the matching lower bound, take the $d+1$ extrema of $T_d$ as the fixed support and take the normalized signed null vector of $V$'s evaluation matrix on that support. Its weights alternate by the minor argument. Thus the integral of $2^{1-d}T_d$ has absolute value $2^{1-d}$ and $|m_d|=2^{1-d}+O(\delta)$. When $d=1$, the exact approximation is by a constant, and $M_\delta (t)=\sinh(\delta t)$.

## A three-state cyclic generator

On three states use a cyclic generator with clockwise rate $u>0$ and counterclockwise rate $v>0$, with $u\ne v$. It preserves the uniform distribution. Its eigenvalues away from stationarity are $-3(u+v)/2\pm i\sqrt3(u-v)/2$. For any three distinct $i,j,k$,
\[
F(t)=\pm (2/\sqrt3)e^{-3(u+v)t/2}\sin(\sqrt3(u-v)t/2),
\]
with sign depending on their cyclic order. There are infinitely many reversals even when the two rates are arbitrarily close. The gaps between the posterior probabilities decay as the horizon increases.

The zero count is the familiar Chebyshev-system property of real exponentials. Alternation on a Haar subspace is also classical. The inverse construction here fixes a specific signed observable in addition to the spectral data and translates a sharp approximation error into the strength of a retrospective ranking. I found standard ingredients and neighboring inverse-spectrum problems in a targeted search, without verifying publication priority for this particular formulation. [Beylkin and Monzón on exponential Chebyshev systems](https://amath.colorado.edu/faculty/beylkin/papers/BEY-MON-2002.pdf), [Cambridge approximation theory notes, Theorem 6.4](https://www.damtp.cam.ac.uk/user/na/PartIIIat/b06.pdf), [Gnacik and Kania on symmetric doubly stochastic inverse spectra](https://pure.port.ac.uk/ws/portalfiles/portal/18264622/SDIEP_revised_gnacik_kania.pdf).

Two discarded starts were exchangeable increments with a fixed endpoint, where the immediate effects were familiar microcanonical correlations, and positive polynomial rare-event perturbations, whose dominant terms led to normal fans. In the finished construction the radius controls what can be observed as well as what can exist. Many exact reversals coexist with a small score of order $\delta^{n-2}$ at fixed test times.
