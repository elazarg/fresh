# Moving one observer changes the sharp inverse heat bound

Heat evolves for a known time \(t>0\) on a circle of circumference \(2\pi\), with generator \(\partial_{xx}\). The initial condition is an arbitrary probability measure \(\mu\). Two observers at \(0,\alpha\) each obtain the distribution of **distance from their own location** under the heated law. These are separate marginal distributions. Write \(D_a\mu\) for the pushforward of \(H_t\mu\) by geodesic distance to \(a\), and measure ambiguity by
\[
 \omega_\alpha(\varepsilon)=
 \sup\left\{W_1(\mu,\nu):
  \max_{a\in\{0,\alpha\}}\operatorname{TV}(D_a\mu,D_a\nu)\le\varepsilon\right\}.
\]
Here \(W_1\) uses arc length along the shorter path, and TV is half the total variation norm of the difference. This is a deterministic resolution limit for noisy distributional data.

**Theorem.** If \(\alpha/\pi=a/q\) in lowest terms, the exact-data ambiguity is \(\omega_\alpha(0)=\pi/q\). If \(\alpha/\pi\) is irrational the exact data identify \(\mu\). Put
\[
 \Gamma(\alpha)=\limsup_{n\to\infty}\frac{\log(1/|\sin(n\alpha)|)}{n^2}.
\]
For every irrational separation,
\[
 \liminf_{\varepsilon\downarrow0}\sqrt{\log(1/\varepsilon)}\,\omega_\alpha(\varepsilon)
       =\pi\sqrt t,\qquad
 \limsup_{\varepsilon\downarrow0}\sqrt{\log(1/\varepsilon)}\,\omega_\alpha(\varepsilon)
       =\pi\sqrt{t+\Gamma(\alpha)} .
\]
Every value of \(\Gamma\) in \([0,\infty]\) occurs. The same pair of observers can therefore have arbitrarily poor upper asymptotic resolution while still attaining the ordinary heat constant along a sequence of error tolerances.

## A sharp cutoff inequality

Let \(\delta=\mu-\nu\), and write \(\widehat\delta(k)=\int e^{ikx}\,d\delta(x)\). Testing a folded difference by \(\cos(kr)\) bounds
\[
 \big|\operatorname{Re}(e^{-ika}\widehat\delta(k))\big|
    \le 2\varepsilon e^{tk^2}.
\]
Use \(a=0\) first and then \(a=\alpha\) to solve for the imaginary part. If \(\sin(k\alpha)\ne0\), one gets \(|\widehat\delta(k)|\le6\varepsilon e^{tk^2}/|\sin(k\alpha)|\). In the irrational case, exact data therefore determine all Fourier coefficients and hence the law.

For \(n\ge1\), every real 1-Lipschitz function \(f\) on this circle has a trigonometric approximant \(P\) of degree at most \(n-1\) with \(\|f-P\|_\infty\le\pi/(2n)\), the first Favard inequality. Here is a short proof of the constant. Take \(B(x)=\pi-x\) on \(0<x<2\pi\), extended periodically. Interpolate \(B\) at \(j\pi/n,\ 1\le j<2n\), by a trigonometric polynomial \(S\) of degree at most \(n-1\). Uniqueness holds by the zero bound for trigonometric polynomials; the interpolant is odd by symmetry. On the open interval \(B'-S'=-1-S'\) has at most \(2n-2\) zeros, already needed between the interpolation nodes. Hence \(B-S\) crosses at each node and has no additional zeros. It starts positive, so its sign is that of \(\sin(nx)\). This sign is orthogonal to \(S\). With normalized arc measure, integration on the \(2n\) equal intervals gives \(\|B-S\|_1=\int B\,\mathrm{sign}(\sin(nx))\,dx/(2\pi)=\pi/(2n)\). Finally \(f-\bar f=f'*B\) by integration by parts for periodic convolution with normalized arc measure. Replacing \(B\) by \(S\) proves the approximation bound. [Best trigonometric approximation and Favard sums](https://doi.org/10.3390/axioms12080763)

Normalize \(f(0)=0\), so \(\|f\|_\infty\le\pi\) and the Fourier coefficients of \(P\) are bounded by \(3\pi/2\). Kantorovich–Rubinstein duality, the approximation bound, and the two cosine measurements give, for an absolute constant \(C\),
\[
 \omega_\alpha(\varepsilon)\le
 \frac{\pi}{n}+ C n\varepsilon\max_{1\le k<n}\frac{e^{tk^2}}{|\sin(k\alpha)|}
 \tag{1}
\]
whenever the displayed denominators are nonzero. For \(n=1\) the second term is zero.

## The pair that hides a displacement

Let \(\mu_n,\nu_n\) put equal masses on the two \(n\)-point grids \((2\pi j+\pi/2)/n\) and \((2\pi j-\pi/2)/n\). Each point's distance to the opposite grid is \(\pi/n\), attained by matching corresponding points. Thus \(W_1=\pi/n\). Reflection across zero exchanges the grids, so the first observer sees identical laws even before heating. The difference of the \(k\)-th Fourier coefficients is zero unless \(k=\ell n\), when it equals \(2i\sin(\ell\pi/2)\).

The second folded profile depends only on the even part of the rotated heated density. Its Fourier cosine coefficients at \(k=\ell n\) are bounded in absolute value by \(2e^{-t\ell^2n^2}|\sin(\ell n\alpha)|\) in the integrated-cosine convention. The absolutely convergent series and \(|\sin(\ell v)|\le\ell|\sin v|\) then give
\[
       \operatorname{TV}(D_\alpha\mu_n,D_\alpha\nu_n)
        \le C_t e^{-tn^2}|\sin(n\alpha)|,\qquad
       C_t=4\sum_{\ell\ge1}\ell e^{-t(\ell^2-1)} .
 \tag{2}
\]
For rational separation take \(n=q\) in (2), and take \(n=q\) in (1) at zero error. This proves the exact positive ambiguity, including \(q=1\).

## The two asymptotic constants

For every small \(\varepsilon\), take \(n=\lceil\sqrt{\log(C_t/\varepsilon)/t}\rceil\) in (2). It gives \(\omega_\alpha(\varepsilon)\ge\pi/n\) and thus the liminf lower bound. Taking instead the individual tolerances \(C_t e^{-tn^2}|\sin(n\alpha)|\) gives the stated limsup lower bound, including infinity.

For the limsup upper bound when \(\Gamma<\infty\), fix \(\eta>0\). There is a constant \(A_\eta\) such that \(1/|\sin(k\alpha)|\le A_\eta\exp((\Gamma+\eta)k^2)\) at every \(k\). Use (1) with \(n=\lfloor\sqrt{\log(1/\varepsilon)/(t+\Gamma+2\eta)}\rfloor\). The error term decays faster than \(1/n\). Sending \(\eta\) to zero gives the desired constant.

For the liminf upper bound, let \(q_j\) range over convergent denominators of the irrational \(\alpha/\pi\). By the continued-fraction best-approximation property,
\[
 \min_{1\le k<q_j}\|k\alpha/\pi\|_{\mathbb R/\mathbb Z}
    \ge \|q_{j-1}\alpha/\pi\|_{\mathbb R/\mathbb Z}
    > (q_j+q_{j-1})^{-1}.
\]
Since \(|\sin(\pi x)|\ge 2\|x\|_{\mathbb R/\mathbb Z}\), use \(n=q_j\) and \(\varepsilon_j=e^{-t q_j^2}\) in (1). The error term is \(O(q_j^2 e^{-t(2q_j-1)})\). This gives the universal \(\pi\sqrt t\) along that subsequence regardless of \(\Gamma\).

For completeness, the convergent bounds \(1/(q_j+q_{j+1})<\|q_j\alpha/\pi\|<1/q_{j+1}\), and best approximation on \(q_j\le k<q_{j+1}\), give \(\Gamma=\limsup_j\log q_{j+1}/q_j^2\). Choose bounded partial quotients for zero. To obtain a prescribed \(\gamma>0\), choose successive partial quotients so that \(q_{j+1}=a_{j+1}q_j+q_{j-1}\) is within \(q_j\) of \(e^{\gamma q_j^2}\) for all sufficiently large \(j\). Use \(e^{j q_j^2}\) for infinity. Every one of these irrational placements has vanishing unscaled ambiguity, by taking \(n\) arbitrarily large in (1) before sending the error to zero.

## An experiment with finitely many particles

Take \(N\) independent particles per observer. Let \(\Omega_\alpha(N)\) be the largest initial \(W_1\) separation with total variation at most \(1/2\) between the two joint data laws \((D_0\mu)^{\otimes N}\otimes(D_\alpha\mu)^{\otimes N}\) and their counterparts for \(\nu\). Equivalently even the optimal equal-prior test has error at least \(1/4\). For irrational separation,
\[
 \liminf_{N\to\infty}\sqrt{\log N}\,\Omega_\alpha(N)=\pi\sqrt{2t},\qquad
 \limsup_{N\to\infty}\sqrt{\log N}\,\Omega_\alpha(N)
       =\pi\sqrt{2(t+\Gamma(\alpha))}.
\]
For rational separation \(\Omega_\alpha(N)\to\pi/q\).

For the upper bounds, let \(\rho_a=\int\sqrt{dD_a\mu\,dD_a\nu}\) denote the affinity with respect to any common dominating measure. The joint affinity \((\rho_0\rho_\alpha)^N\) is at least one minus joint TV, hence at least \(1/2\) for indistinguishable pairs. Thus each \(\rho_a\ge 2^{-1/N}\), and Cauchy–Schwarz gives \(\operatorname{TV}(D_a\mu,D_a\nu)\le\sqrt{1-\rho_a^2}\le B/\sqrt N\) for \(B=\sqrt{2\log2}\). Apply (1) at this tolerance. The irrational liminf upper bound uses \(N_j=\lceil B^2 e^{2t q_j^2}\rceil\); the rational upper limit uses \(n=q\).

Conversely the grid pair has identical first-observer data. For the second observer the same cosine series used in (2) bounds its density difference in supremum norm, relative to the uniform law on \([0,\pi]\), by \(C_t e^{-tn^2}|\sin(n\alpha)|\). Both densities are at least a constant \(m_t>0\): the wrapped Gaussian heat kernel is continuous and strictly positive on the whole circle, and taking a weighted mixture and then folding preserve its lower bound relative to uniform measure. For densities \(f,g\ge m_t\),
\[
 1-\rho=\tfrac12\int(\sqrt f-\sqrt g)^2
       \le \|f-g\|_\infty^2/(8m_t)
\]
with the uniform reference probability. Product TV is at most \(\sqrt{1-\rho^{2N}}\le\sqrt{2N(1-\rho)}\). The pair therefore passes the indistinguishability test whenever \(\sqrt N e^{-tn^2}|\sin(n\alpha)|\le b_t\) for some fixed \(b_t>0\). For each \(N\) choose \(n=\lceil\sqrt{\log(\sqrt N/b_t)/t}\rceil\) to obtain the liminf lower bound. For each \(n\) choose \(N=\lfloor b_t^2 e^{2tn^2}/|\sin(n\alpha)|^2\rfloor\) to obtain the limsup lower bound. At rational separation the \(q\)-grid pair has exactly the same product law for every \(N\).

The logarithmic rate of Gaussian deconvolution in Wasserstein distance is classical. Arithmetic sensitivity to spatial position also appears in time-dependent point observations of heat. The folded single-time profiles here lead to an exact pair of lower and upper constants for arbitrary probability measures. Priority of this formulation is unverified. [Dedecker and Michel on supersmooth deconvolution](https://arxiv.org/abs/1302.6103) · [Letrouit on arithmetic sensitivity of heat observations](https://arxiv.org/abs/2002.02398)

**Open here.** Given a finite number of independently diffused particles observed by each of the two distance sensors, what are the sharp minimax constants for estimating the initial law in \(W_1\)? The particle result controls two-point testing. A full estimator must act on all possible initial distributions at once.

Run `python3 -B observation/folded-heat-snapshots/check.py` from the workspace root. The checker exhausts folded observations for small rational placements and verifies the interleaved-grid transports, the sawtooth integral, and the finite continued-fraction bounds with rational arithmetic.
