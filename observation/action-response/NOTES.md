# Recovering a spring law by rewarding excursions

A mass is at rest in a time-dependent spring with smooth stiffness \(q(t)\). An experimenter can ask a binary question. On the interval from \(a\) to \(b\), can an excursion starting and ending at zero do better than staying at rest? The cost of an excursion \(x\in H^1_0(a,b)\), with a uniform reward \(\epsilon\) per unit of squared displacement, is
\[
 Q_\epsilon[x]=\tfrac12\int_a^b\bigl(x'(t)^2-(q(t)+\epsilon)x(t)^2\bigr)\,dt .
\]
Let \(F_\epsilon(a)\) be the infimum of the end times for which some excursion has negative cost. Assume \(q\) is real and smooth on the line and each starting time has a finite first conjugate point at zero reward. Write \(F=F_0\) and \(D(a)=-\partial_\epsilon F_\epsilon(a)|_{\epsilon=0}\). These data are two functions of starting time. In particular, a measurement at one starting time supplies only two numbers.

**Reconstruction.** The baseline threshold \(F\) and its response \(D\) to one uniform reward determine \(q\) uniquely. If the baseline gives every start the same waiting time \(L\), the inverse is explicit. Set
\[
 c=\frac{\pi}{\int_0^L D^{-1}(t)\,dt}.
 \qquad
 q(t)=\frac{c^2}{D(t)^2}-\frac{(\sqrt D\,)''(t)}{\sqrt{D(t)}} .
\]
In this case, any nonconstant response has at least two local maxima and two local minima in one interval of length \(L\), and this is sharp. Inferring fine features of \(q\) from noisy measurements of \(D\) can be arbitrarily unstable.

## What the threshold measures

Let \(K_\epsilon(a,t)\) solve \(y''+(q+\epsilon)y=0\) with \(y(a)=0,\ y'(a)=1\). Its first zero after \(a\) equals \(F_\epsilon(a)\). Indeed on an interval up to that zero, the positive solution on the interior gives
\[
 2Q_\epsilon[x]=\int K_\epsilon^2\big((x/K_\epsilon)'\big)^2\,dt
\]
first for compactly supported smooth tests and then nonnegativity by density. At the first zero the solution is a Dirichlet ground state of eigenvalue zero. On a strictly longer interval its zero extension has zero cost. If the enlarged ground eigenvalue were zero, this extension would be a ground eigenfunction vanishing on an open subinterval, contrary to uniqueness for the ODE. This proves the strict threshold assertion, including what happens at equality.

Use \(K=K_0\). Differentiation with respect to the calibrated reward gives
\((K\dot K_t-K_t\dot K)_t=-K^2\), where the dot is \(\partial_\epsilon|_0\). The first zero is simple and persists smoothly near zero reward. Implicit differentiation there gives
\[
 D(a)=\frac{1}{K_t(a,F(a))^2}\int_a^{F(a)} K(a,t)^2\,dt .
\]
This is the usual eigenfunction norm identity for variation of a zero. Choose solutions \(u,v\) with Wronskian 1 and put \(w=(u,v)^T\). Then \(K(a,t)=\det(w(a),w(t))\), so \(K\) also solves the oscillator equation in \(a\) for each fixed \(t\). At any first zero, \(w(F(a))=k(a)w(a)\) with \(k<0\). Wronskians give \(K_t(a,F(a))=1/k\), \(K_a(a,F(a))=-k\) and \(F'=k^2>0\).

Let \(\lambda_1(a,b)\) be the first Dirichlet eigenvalue of \(-d^2/dt^2-q\) on \([a,b]\). Its zero-level graph is \(b=F(a)\). Along that graph the endpoint derivatives are \(\partial_a\lambda_1=1/H\) and \(\partial_b\lambda_1=-1/D\), where \(H=D/F'\). Thus the probe gives the location and both endpoint derivatives of one eigenvalue along its zero set. The derivative formulas are classical. [Kong and Zettl, *Dependence of Eigenvalues of Sturm–Liouville Problems on the Boundary*](https://doi.org/10.1006/jdeq.1996.0056)

## Recovery for a moving threshold

The measured function \(H=D/F'\) is the squared norm \(\int_a^{F(a)}K(a,t)^2\,dt\). For fixed \(t\), the product equation for \(G=K^2\) is \(G_{aaa}+4qG_a+2q'G=0\). Both \(G\) and \(G_a\) vanish at both integration limits. The third derivative of \(H\) brings in the moving limits for the first time. Since \(G_{aa}=2K_a^2\) at a zero, \(K_a(a,a)=-1\), and \(K_a(a,F)^2=F'\), we get
\[
 H'''+4qH'+2q'H=2\big((F')^2-1\big).
\]
Fix a starting time \(a_0\). Multiplying by \(H/2\) and integrating gives \(q=q_*+C/H^2\), with the known function
\[
 q_*(a)=\frac{1}{H(a)^2}\left[
   \int_{a_0}^a H(s)\big(F'(s)^2-1\big)\,ds
   -\tfrac12 H(a)H''(a)+\tfrac14 H'(a)^2\right].
\]
The integrated identity also holds for continuous \(q\). In that case use \(H''+2qH=2\int_a^{F(a)}K_a^2\,dt\), whose derivative is \(2((F')^2-1)-2qH'\). It follows that \((qH^2+HH''/2-(H')^2/4)'=H((F')^2-1)\). The combined expression is differentiable even when its individual terms are only continuous.

The one remaining constant is the lowest weighted Dirichlet eigenvalue on \(I=[a_0,F(a_0)]\):
\[
 C=\min_{0\ne x\in H^1_0(I)}
 \frac{\int_I(x'^2-q_*x^2)\,dt}{\int_I H^{-2}x^2\,dt}.
\]
Indeed \(K(a_0,\cdot)\) is positive in the interior and attains the minimum. This construction proves uniqueness for any *realizable* smooth data in the stated model. It requires exact curves and up to two derivatives of the derived data. The projective ambiguity of the unperturbed experiment disappears even when \(F(a)-a\) varies.

## Which responses occur for a fixed waiting time?

Suppose \(F(a)=a+L\). Now \(k=-1\), so \(w(a+L)=-w(a)\) and \(q\) is \(L\)-periodic. There are many possible stiffness laws. Take any positive smooth \(L\)-periodic amplitude \(R\), let \(d=\pi/\int_0^L R^{-2}\), and choose \(\psi'=d/R^2\). The functions \(R\cos\psi,R\sin\psi\) solve the equation with \(q=\psi'^2-R''/R\). Their angle increases by exactly \(\pi\) in time \(L\), giving the same first zero for every choice of \(R\).

To invert the response, \(H=D\), and the general equation gives \(q=C/D^2-(\sqrt D\,)''/\sqrt D\). The substitution \(x=\sqrt D\,y(s)\), \(ds=dt/D\), turns \(x''+qx=0\) into \(y_{ss}+Cy=0\). Consecutive zeros at distance \(\int_0^L dt/D\) in \(s\) fix \(C=c^2\). Multiplying all reported sensitivities by the same positive gain leaves this reconstruction of \(q\) unchanged.

There is also an exact test for a proposed **calibrated** curve. Given smooth positive \(L\)-periodic \(D\), compute \(c\) as above and put \(\phi(t)=c\int_0^t D^{-1}\). Then \(D\) is realizable exactly when
\[
 \int_0^L D(t)\,dt=2c^2,\qquad
 \int_0^L D(t)e^{2i\phi(t)}\,dt=0 .
\]
To see both directions, use the reconstructed \(q\). Its kernel with unit initial derivative is
\[
 K(a,t)=\frac{\sqrt{D(a)D(t)}}{c}\sin(\phi(t)-\phi(a)).
\]
It first vanishes at \(a+L\). The response it generates, divided by the proposed \(D(a)\), equals \(c^{-2}\int_0^L D(t)\sin^2(\phi(t)-\phi(a))\,dt\). This is identically one exactly when its constant term is one and its two harmonic coefficients vanish. Only the first condition sets the overall gain.

### A curve hiding inside the spring experiment

Use \(\theta=2\phi(t)\) as an angular coordinate. Then \(\rho(\theta)=D(t(\theta))^2/(2c)\) satisfies
\[
 \int_0^{2\pi}\rho(\theta)e^{i\theta}\,d\theta=0 .
\]
Thus \(z(\theta)=\int_0^\theta \rho(u)e^{iu}\,du\) closes. It is a regular plane curve with positive curvature, one full turn of tangent, and radius of curvature \(\rho\). It is strictly convex: projection onto any fixed normal has just one maximum and one minimum as the tangent makes its turn. The classical four-vertex theorem now predicts at least two highs and two lows in every nonconstant spring response over length \(L\). This count uses \(L\), which can exceed the smallest period of \(q\). [DeTurck, Gluck, Pomerleano and Vick, *The Four Vertex Theorem and its Converse*](https://vela-vick.com/wp-content/uploads/2015/05/fourvertexNotices.pdf)

An elementary proof also handles flat extrema. The continuous function \(h=\rho-\bar\rho\) is orthogonal to \(1,\cos\theta,\sin\theta\). Its zero mean forces both signs unless it is identically zero. If the signs failed to alternate at least four times around the circle, two cut points could separate the positive values from the negative ones. The line through these two points on the unit circle gives a function \(A+B\cos\theta+C\sin\theta\) of matching sign on the two arcs. Its integral against \(h\) would be positive. The contradiction gives four alternating samples, and hence alternating local maxima and minima. In particular a single cosine wave on this interval is impossible at any positive gain.

### Sharpness and loss of fine detail

Set \(L=\pi\) and \(R_n(t)=1+\eta\cos(2nt)\), \(0<\eta<1,\ n\ge2\) integral. Here \(d=(1-\eta^2)^{3/2}\) by integrating \(R_n^{-2}\). Over each subperiod \(\pi/n\), the angle \(\psi\) gains \(\pi/n\), so the \(n\) rotations cancel in \(\int_0^\pi R_n^2 e^{2i\psi}\). Integrating the squared kernel gives
\[
 q_n(t)=\frac{d^2}{R_n(t)^4}-\frac{R_n''(t)}{R_n(t)},\qquad
 D_n(t)=\frac{\pi(1+\eta^2/2)}{2d^2}R_n(t)^2 .
\]
For \(n=2\) the response has exactly two maxima and two minima. Taking \(\eta\) small keeps the spring stiffness positive everywhere.

For a concrete instability take \(\eta=1/(32n^2)\). Then \(D_n\to\pi/2\) uniformly at rate \(O(n^{-2})\), while \(q_n(0)\to 1+1/8\). The limiting response \(\pi/2\) belongs to \(q=1\). All the \(q_n\) are positive and uniformly bounded, as follows directly from \(1-\eta\le R_n\le1+\eta\) and \(|R_n''|\le1/8\). Even perfect knowledge of the free waiting time gives no uniform-norm continuity of this inverse from sensitivity alone.

## What was already known

The unpriced ambiguity is the classical problem of oscillatory equations with the same fundamental dispersion, including exactly the case \(F(t)=t+\pi\). The squared-solution differential equation and the four-vertex theorem are also classical. The results derived here concern the extra information in the first derivative of the dispersion with respect to one uniform spectral shift, its calibrated range at constant waiting time, and the loss of stability. The sources located in this search do not establish priority for these statements. [Neuman on equations with the same fundamental dispersion and his 1964 constant-spacing paper, cited there](https://dml.cz/bitstream/handle/10338.dmlcz/104641/ArchMath_003-1967-4_1.pdf) · [Gel'fand and Dikii on the third-order equation](https://www.mathnet.ru/links/99fd8d9da17de9693053c20514e193e1/rm4238_eng.pdf)

The [numerical check](check.py) measures first-zero times by solving the original ODE at positive and negative rewards. It exercises the explicit inverse, the moving-limit identity and its integration constant, the range obstruction, and the sharp family.

Run the check from `fresh`.

```sh
.venv/bin/python -B observation/action-response/check.py
```
