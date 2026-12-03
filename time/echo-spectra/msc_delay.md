# Two echoes and a small cost for changing quickly

A signal has to agree with the average of two delayed copies of itself, one of them inverted. With delays of one and \(\varphi=(1+\sqrt5)/2\), no undamped sinusoid can satisfy both copies. There are nonetheless modes with arbitrarily slow decay. Adding a small cost for changing quickly forces a decay rate proportional to the cost parameter.

Take
\[
\varepsilon x'(t)+x(t)=\tfrac12[x(t-1)-x(t-a)],\qquad a>1.
\]
The cost parameter is \(\varepsilon\ge0\). Define the spectral gap \(g(\varepsilon)=-\sup\operatorname{Re}s\) over roots of
\[
F_\varepsilon(s)=1+\varepsilon s-\tfrac12(e^{-s}-e^{-as}).
\]
For every badly approximable \(a\), including \(a=\varphi\), the gap at \(\varepsilon=0\) is zero and is unattained. For small positive \(\varepsilon\), \(g(\varepsilon)=\Theta_a(\varepsilon)\), and the modes attaining the gap have frequency of order \(\varepsilon^{-1/2}\), with constants depending on \(a\). For comparison, at rational \(a=p/q>1\) in lowest terms the small-positive-parameter gap is of order \(\varepsilon^2\) if \(q\) is even, and of order one if \(q\) is odd.

## What a nearly undamped mode would have to do

For a root with \(\operatorname{Re}s\ge0\), the left side of \(1+\varepsilon s=(e^{-s}-e^{-as})/2\) has modulus at least one and the right side at most one. Equality requires \(s=i\omega\). If \(\varepsilon>0\), equality also requires \(\omega=0\), which fails the equation. If \(\varepsilon=0\), it requires \(\omega\in2\pi\mathbb Z\) and \(a\omega\in\pi(2\mathbb Z+1)\). Those conditions are incompatible for irrational \(a\).

Suppose \(s=-\delta+i\omega\) is a root with small \(\delta>0\) and \(0\le\varepsilon\le1\). Its real equation gives
\[
e^\delta(1-\cos\omega)+e^{a\delta}(1+\cos a\omega)
=e^\delta+e^{a\delta}-2+2\varepsilon\delta=O(\delta).
\]
Consequently there are integers \(q_0\) even and \(p_0\) odd with
\[
|\omega-\pi q_0|+|a\omega-\pi p_0|=O(\sqrt\delta).
\]
The imaginary equation now gives \(\varepsilon|\omega|=O(\sqrt\delta)\). For small enough \(\delta\), the approximations force \(q_0\ne0\) and \(|q_0|\asymp |\omega|\).

For badly approximable \(a\) there is a constant \(c_a>0\) with \(|a q-p|\ge c_a/|q|\) for all integers \(p,q\) with \(q\ne0\). For example, when \(a=\varphi\), the integer \(p_0^2-p_0q_0-q_0^2\) is nonzero. Its factor \(p_0-\varphi q_0\) is \(O(\sqrt\delta)\), and its other factor is \(O(|q_0|)\). For any such \(a\) the phase estimates and the approximation lower bound give \(1/|\omega|=O_a(\sqrt\delta)\). Combining with \(\varepsilon|\omega|=O_a(\sqrt\delta)\) gives \(\delta\gtrsim_a\varepsilon\). Roots with \(\delta\) bounded away from zero also satisfy this bound since \(\varepsilon\le1\).

## Constructing roots that nearly agree

Start at \(s_0=i\omega_0\) with \(\omega_0=\pi q_0\) for an even \(q_0\). Take an odd \(p_0\) and let \(\eta=\pi(aq_0-p_0)\). Put \(r=|\eta|+\varepsilon|\omega_0|\). Then
\[
F_\varepsilon(s_0)=i\varepsilon\omega_0+\tfrac12(1-e^{-i\eta}),\qquad
F_\varepsilon'(s_0)=A+O(|\eta|),\quad A=\tfrac12(1+a)+\varepsilon.
\]
The first value has imaginary part \(O(r)\) and real part \(O(r^2)\). Move the center by \(-i\operatorname{Im}F_\varepsilon(s_0)/A\), obtaining \(s_1\) on the imaginary axis with \(F_\varepsilon(s_1)=O(r^2)\) and \(F_\varepsilon'(s_1)=A+O(r)\). The second derivative is uniformly bounded near the imaginary axis. On a circle of radius \(Kr^2\) centered at \(s_1\), the linear function \(A(s-s_1)\) dominates the difference from \(F_\varepsilon(s)\) for a large fixed \(K\) and sufficiently small positive \(r\). Rouché's theorem gives a root with \(-\operatorname{Re}s=O(r^2)\).

For the golden ratio, use Fibonacci pairs \((p_0,q_0)=(F_{3j+1},F_{3j})\). Their parities are odd and even, and \(|\varphi q_0-p_0|=O(1/q_0)\) by the Fibonacci formula. At \(\varepsilon=0\), letting \(j\) grow gives roots approaching the imaginary axis. For positive \(\varepsilon\), choose \(q_0\asymp\varepsilon^{-1/2}\), possible since the successive selected denominators have bounded ratios. Then \(r=O(\sqrt\varepsilon)\), giving the required upper bound. For general badly approximable \(a\), the continued-fraction denominators \(q_n\) have bounded successive ratios: the convergent inequality \(|a q_n-p_n|<1/q_{n+1}\) gives \(q_{n+1}<q_n/c_a\). The two successive vectors \((p_n,q_n),(p_{n-1},q_{n-1})\) form a basis modulo two. One of them or their sum has odd numerator and even denominator. Its denominator is comparable to \(q_n\) by the bounded ratios, and its detuning is \(O_a(1/q_n)\) by the convergent inequalities. This supplies the same choices as above, taking \(q_n\to\infty\) at zero response time and \(q_n\asymp_a\varepsilon^{-1/2}\) at positive response time.

For fixed \(\varepsilon>0\), the roots in any strip \(\operatorname{Re}s\ge-D\) have bounded imaginary part by the modulus of the characteristic equation, and there are only finitely many in the strip. The gap is therefore attained, and both frequency bounds for the attaining roots follow from the nearly undamped estimates.

For rational \(a=p/q\) with even \(q\), take \(q_0=q,p_0=p\), so \(\eta=0\) and the construction gives \(g(\varepsilon)=O(\varepsilon^2)\). Any nearly undamped root has \(|\omega|\) bounded away from zero, giving the matching bound from the imaginary equation. With odd \(q\), \(|a q_0-p_0|\ge 1/q\) for even \(q_0\) and odd \(p_0\). This bounds the gap below by a positive constant. At \(\varepsilon=0\) the equation becomes a polynomial of degree \(p\) in \(e^{-s/q}\) with nonzero constant term. Choose any of its roots, take a logarithm, and use Rouché's theorem on a small fixed circle to continue a characteristic root. This bounds the gap above by a constant for all sufficiently small \(\varepsilon\).

The unregularized phase constraint belongs to the spectral theory of delay-difference equations. The estimate here tracks how the arithmetic restriction on approximate phase agreement interacts with the added derivative. [Michiels and Niculescu, *Characterization of Delay-Independent Stability and Delay Interference Phenomena*](https://doi.org/10.1137/050641223)
