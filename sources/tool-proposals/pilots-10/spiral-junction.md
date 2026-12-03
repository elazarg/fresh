# Energy at a spiraling two-material junction

Start with the four alternating material sectors that give the smallest angular exponent for anti-plane shear at fixed contrast and material fraction. At radius $r$, rotate the sectors by $\kappa\log r$. For sufficiently small twist speed, the least exponent increases quadratically in $\kappa$. The resulting power is sharp for the disk energy of general weak solutions. The first part gives explicit stability and sharpness calculations for straight interfaces. [Angular problem, notation and initial calculation](ramsey-junctions-heat.md) · [Wen and Zhou on the bounded-string problem](https://link.springer.com/article/10.1186/s13661-018-0991-1)

## Angular theorem

The stream convention is consistent with counterclockwise \(J\) in the oriented polar frame. The equations for \(w,q\) are \(w'=-\alpha q/a\), \(q'=\alpha aw\). The system has bounded measurable coefficients, so its real nonzero solution vector is absolutely continuous and never zero. The angular lift is increasing and bi-Lipschitz, with \(\alpha/L\le\phi'\le L\alpha\) almost everywhere. This validates the phase-set formulas for measurable \(A\), with null sets preserved in both directions. On each quarter-turn \(f\) is strictly monotone in the interior, so the optimizing sublevel set has four transverse boundaries per turn. The mass constraint and the signed level-set comparison give the exact deficit identity in the angular note. Repetition over \(m\) turns gives the bound \(\alpha\ge m\alpha_*\). The tangent product at \(\alpha=1\) is \(1\), so its monotone crossing of \(1/L\) gives exactly one root in \((0,1)\). Reflection at the high and low centers preserves displacement and flux and produces the mode at that root. Its high-phase and low-phase physical sector widths have the required lengths.

For the physical-angle comparison put \(\delta=|E\triangle E_*|\) and assume \(m=1\). With both angular origins at phase zero, the integral formula gives
\[
\|\theta_E-\theta_{E_*}\|_\infty
\le \frac{\delta}{\alpha_*}\left(L-1+\frac1{1-\eta}\right).
\]
Indeed, the unnormalized phase integrals differ pointwise by at most \((L-1)\delta\), and the normalization term is at most \(2\pi(\alpha-\alpha_*)/\alpha_*\le\delta/[(1-\eta)\alpha_*]\). The change from \(\theta_E(E)\) to \(\theta_E(E_*)\) costs at most \(L\delta/\alpha_*\). The next comparison moves four endpoints by the displayed uniform bound, including the pieces adjacent to the endpoints of the chosen period. This yields \(d(A)\le C_0\delta\) with \(C_0=[L+4(L-1)+4/(1-\eta)]/\alpha_*\). If \(|\{|g-g_0|\le s\}|\le C_gs\), a valid stability constant is
\[
c=\min\left\{\frac{1}{8\pi(1-\eta)g_0C_gC_0^2},\frac{\alpha_*}{4\pi^2}\right\}.
\]
The second term covers \(m\ge2\). The bound applies to arbitrary measurable phase sets.

For the classical argument the string length is \(2\pi(1-\eta+\eta/L)\), the density is between \(1\) and \(L^2\), and its total mass in string coordinates is \(2\pi(1-\eta+L\eta)\). Cutting a nonzero periodic mode at one zero gives a Dirichlet mode with an interior zero from weighted mean zero and periodicity. Its index is at least two by Sturm oscillation. Krein's second Dirichlet minimizer has two identical cells with a centered dense interval in each. The ground state on each cell is symmetric with opposite derivatives at its endpoints. Taking alternating signs in the two cells matches derivatives at the cut and internal junction. Reverting to physical angle gives the two antipodal high arcs. [Krein](https://doi.org/10.1090/trans2/001/08), [Wen and Zhou](https://link.springer.com/article/10.1186/s13661-018-0991-1)

### Exact coefficient for the sharp family

Keep the two high centers fixed with widths \(h+\varepsilon,h-\varepsilon\), where \(h=\pi\eta\). Each low width is \(b=\pi(1-\eta)\). For small \(\varepsilon\) the distance to the rotation orbit is exactly \(2|\varepsilon|\). At zero rotation the centered arc pairs are nested, and for all rotations in a fixed small neighborhood of the coincidence rotations, the two pairs occupy separate neighborhoods, where individual length discrepancies give the same lower bound. Other rotations are a fixed positive distance away by compactness and the triangle inequality.

Let \(T_a(x,\ell)\) transfer the state \((w,aw'/x)\) across material \(a\) and width \(\ell\). Let \(S=T_1(x,b)T_L(x,h)\),
\(J_L=\left(\begin{smallmatrix}0&1/L\\-L&0\end{smallmatrix}\right)\), and
\(R_\pm=\cos(\varepsilon x)I\pm\sin(\varepsilon x)J_L\). An angular monodromy is \(M_\varepsilon=S R_- S R_+\). Cyclic invariance cancels the cross terms in the trace. Since \(S\) and \(SJ_L\) are unimodular, their squared traces give
\[
\operatorname{tr}M_\varepsilon(x)
=\operatorname{tr}M_0(x)
-\sin^2(\varepsilon x)\big[(\operatorname{tr}S)^2+(\operatorname{tr}(SJ_L))^2-4\big]
=\operatorname{tr}M_0(x)-(L-L^{-1})^2\sin^2(bx)\sin^2(\varepsilon x).
\]
For the second equality, \(\operatorname{tr}S=2\cos(hx)\cos(bx)-(L+L^{-1})\sin(hx)\sin(bx)\), and \(\operatorname{tr}(SJ_L)\) is its derivative with respect to \(hx\) holding \(bx\) fixed. The trace derivative \((\operatorname{tr}M_0)'(\alpha_*)\) is positive by the calculation in the angular note. The implicit function theorem gives the exact leading deficit
\[
\alpha_1(A_\varepsilon)-\alpha_*
=\frac{(L-L^{-1})^2\alpha_*^2\sin^2(b\alpha_*)}
{(\operatorname{tr}M_0)'(\alpha_*)}\varepsilon^2+O(\varepsilon^4).
\]
The local root is first, since every positive root is at least \(\alpha_*\) and the implicit root is unique in its neighborhood. This also provides an alternative to the draft's valid Dirichlet-to-Neumann argument for sharpness.

## Logarithmic spiral and the first separated exponent

In \(t=\log r\) and \(\phi=\theta-\kappa t\), a nonzero separated solution \(e^{\beta t}w(\phi)\) satisfies
\[
(1+\kappa^2)(aw')'-\kappa\beta[(aw)'+aw']+\beta^2aw=0.
\]
The transmission state is \(w\) and \(p=a[(1+\kappa^2)w'-\kappa\beta w]\), both periodic and continuous. Put \(x=\beta/(1+\kappa^2)\), \(w=e^{\kappa x\phi}y\). Then \(p=(1+\kappa^2)e^{\kappa x\phi}ay'\), and \(-(ay')'=x^2ay\). This verifies the Floquet condition for complex as well as real \(\beta\). Its entire characteristic function in \(x\) is
\[
F(x,\kappa)=\operatorname{tr}M(x)-2\cosh(2\pi\kappa x).
\]
The positive trace derivative at \(\alpha_*\) gives a simple analytic branch \(x(\kappa)\) for small real \(\kappa\). Real coefficients and evenness in \(\kappa\) make the branch real and even. Expanding \(F=0\) gives the angular note’s quadratic coefficient in \(\beta=(1+\kappa^2)x\).

To exclude complex roots that could precede it, take the weak equation against \(\bar w\). With
\(N=\int a|w|^2\), \(K=\int a|w'|^2\) and \(iJ=\int a(w\bar w'-w'\bar w)\), this yields
\[
(1+\kappa^2)K=\beta^2N+i\kappa\beta J,
\qquad J\in\mathbb R,\quad |J|\le2\sqrt{NK}.
\]
For \(\beta=b+ic\) with \(b\ne0\), the imaginary part gives \(2cN+\kappa J=0\), and the real part then gives \((1+\kappa^2)K=(b^2+c^2)N\). Consequently \(|c|\le|\kappa|\,|b|\). If \(b=0\) and \(c\ne0\), the same identity implies \((1+\kappa^2)K+c^2N\le2|\kappa c|\sqrt{NK}\), impossible by completing the square and \(c^2N>0\).

Near zero, Volterra expansion of the first-order system \((y,ay')'=(a^{-1}ay',-x^2ay)\) gives \(\operatorname{tr}M=2-(\int a)(\int a^{-1})x^2+O(x^4)\). Indeed, in the \(x^2\) derivative each trace term is \(-a(s)\int a^{-1}\) after cyclically moving the zero-frequency transfers. Thus \(F/x^2\) is analytic and nonzero in a joint neighborhood of \((0,0)\). If a sequence of real twists tended to zero with another root whose positive real part in \(\beta\) were at most \(\beta(\kappa)\), the cone bound gives a subsequence converging to a real untwisted root in \([0,\alpha_*]\). The uniform zero exclusion eliminates zero. Simplicity and local uniqueness at \(\alpha_*\) eliminate the other possibility. This proves that for all sufficiently small \(|\kappa|\), the real branch is the unique separated exponent of smallest positive real part.

## Interpretation for general finite-energy weak solutions

The separated analysis alone is sufficient for the statement about separated exponents. Exact spirals also admit a disk energy argument. Let \(g_sx=e^{-s}R_{-\kappa s}x\) and \(H=H^{1/2}(\partial B_1;\mathbb C)/\mathbb C\). Given a boundary class \(f\) with weak Dirichlet solution \(u_f\), set \(T_sf=[u_f\circ g_s|_{\partial B_1}]\). The disk energy of the extension defines an equivalent Hilbert trace norm. Coefficient invariance under \(g_s\) and uniqueness of the Dirichlet problem give the semigroup property and
\[
\|T_sf\|_H^2=\int_{B_{e^{-s}}}a|\nabla u_f|^2\le e^{-2\alpha_*s}\|f\|_H^2.
\]
The estimate follows from the slice inequality in the angular note. At almost every \(r\), subtract the \(a\)-weighted boundary mean of \(u_f\) using the zero total boundary flux. Apply angular Poincaré, Cauchy–Schwarz and \(2\sqrt{XY}\le X+Y\). Radial cutoff testing justifies the boundary identities for weak solutions and measurable coefficients. Smooth approximation in \(H^1(B_1)\) and the trace theorem prove strong continuity at \(s=0\). For compactness at \(s>0\), take a bounded sequence of Dirichlet solutions, choose mean-zero representatives, apply Rellich in \(B_1\), then use Caccioppoli to upgrade strong \(L^2\) convergence to strong \(H^1\) in a disk strictly between \(B_{e^{-s}}\) and \(B_1\). Apply trace on the inner circle.

Every finite-dimensional generalized eigenspace of \(T_s\) for a nonzero eigenvalue is invariant under all \(T_t\). On it \(T_t=e^{tG}\) for a matrix \(G\). A generator eigenvector with eigenvalue \(-\beta\) gives a separated solution by co-rotating dilation. Subtract \(u(0)\), which exists by interior Hölder continuity, to turn equality modulo constants into equality of solutions. The contraction bound gives \(\operatorname{Re}\beta>0\). Conversely each separated mode with positive real part extends as a finite-energy solution through the origin and gives such a semigroup eigenvector. Hence the spectral radius of \(T_s\) is \(e^{-s\beta(\kappa)}\). Taking powers proves all uniform energy bounds with exponent \(2\gamma\) for \(\gamma<\beta(\kappa)\), and the real leading mode excludes \(\gamma>\beta(\kappa)\).

The endpoint and a leading-mode energy expansion also follow from simplicity. In angular transmission variables write
\[
z'=A_\beta z,\qquad
A_\beta=\frac{1}{1+\kappa^2}
\begin{pmatrix}\kappa\beta & a^{-1}\\-\beta^2a & \kappa\beta\end{pmatrix}.
\]
If \(Q(\beta)\) is this monodromy minus the identity, its determinant is \(-e^{2\pi\kappa x}F(x,\kappa)\), so its zero at the leading branch is simple. A generator Jordan chain would give a solution \(e^{\beta t}(w_1+t w_0)\) in co-rotating coordinates. The angular transmission state has the form \(e^{\beta t}(z_1+t z_0)\), where the second component is obtained from \(a[(1+\kappa^2)\partial_\phi-\kappa\partial_t]\). Substitution gives \(z_1'=A_\beta z_1+(\partial_\beta A_\beta)z_0\). Periodicity of both states implies \(Q(\beta)z_1(0)+Q'(\beta)z_0(0)=0\). Since \(z_0(0)\) spans the kernel of \(Q(\beta)\), this contradicts the simple zero of \(\det Q\) by applying a nonzero left null vector to the relation. The leading eigenspace is one-dimensional because the angular kernel has dimension one. The separated-root theorem also rules out every other generator eigenvalue with real part \(-\beta(\kappa)\). For fixed \(s>0\), let \(P\) be the spectral projection and fix \(\delta>0\) such that the spectral radius of \(T_s\) on \((I-P)H\) is less than \(e^{-s(\beta(\kappa)+\delta)}\). Compact spectral decomposition and the spectral radius formula give, for some \(C_s<\infty\) and every integer \(n\ge0\),
\[
\|T_s^n-e^{-ns\beta(\kappa)}P\|_{\mathcal L(H)}
\le C_s e^{-ns(\beta(\kappa)+\delta)}.
\]
For \(\tau\in[0,s)\), one has \(T_\tau P=e^{-\tau\beta(\kappa)}P\) and \(\|T_\tau\|_{\mathcal L(H)}\le1\). Writing \(t=ns+\tau\) proves the corresponding bound for \(T_t\) with \(C=C_se^{s(\beta(\kappa)+\delta)}\). Thus for \(0<r\le1\), \(u=u_f\), and \(U=u_{Pf}\), the uniform endpoint energy and the one-term remainder estimate are
\[
D_u(r)\le(\|P\|_{\mathcal L(H)}+C)^2r^{2\beta(\kappa)}D_u(1),
\qquad
D_{u-U}(r)\le C^2r^{2(\beta(\kappa)+\delta)}D_u(1).
\]
The leading separated mode achieves the exponent \(2\beta(\kappa)\). This result concerns disk energy and a single leading-mode expansion. An expansion through all angular modes and pointwise stress estimates are separate questions.
