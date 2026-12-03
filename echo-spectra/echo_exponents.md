# A fixed pair of echoes with every decay exponent

A signal hears what it said one unit ago and what it said \(a>1\) units ago. One echo returns with its sign reversed. The instrument takes their mean, with a response time \(\varepsilon>0\):
\[
\varepsilon x'(t)+x(t)=\tfrac12\big(x(t-1)-x(t-a)\big).
\]
Measure time in units of the first delay. For a mode \(e^{st}\), its decay rate is \(-\operatorname{Re}s\). Write \(g_a(\varepsilon)\) for the smallest modal decay rate. At every positive response time this minimum exists and is positive.

There is a single fixed, explicitly computable delay \(a\) for which the set of limits along subsequences \(\varepsilon\downarrow0\) of
\[
\frac{\log g_a(\varepsilon)}{\log\varepsilon}
\]
is the whole interval \([0,2]\). Each limit concerns the logarithmic exponent. In particular, limit zero allows a gap that still tends to zero.

There are two different senses in which a delay ratio is typical. For Lebesgue-almost every \(a\), the exponent tends to one. For a dense countable intersection of open sets of irrational \(a\), the set of limiting exponents is the entire interval. Both statements apply inside any open interval of possible ratios. These are assertions about characteristic roots. No assumption about which modes are excited by a particular initial history is required.

## A shortest-vector estimate with a parity constraint

For every fixed irrational \(a>1\), as \(\varepsilon\downarrow0\),
\[
g_a(\varepsilon)\asymp_a M_a(\varepsilon),\qquad
M_a(\varepsilon)=\min_{Q>0\ {\rm even},\;P\ {\rm odd}}
\big[(aQ-P)^2+\varepsilon^2Q^2\big].
\]
The two costs are the failure of the echoes to align and the cost of the frequency needed to align them. The constants can depend on the fixed delay ratio. The first term has arbitrarily small values by density of \(ma\bmod1\), so \(M_a(\varepsilon)\to0\). At each positive \(\varepsilon\) the minimum is attained. On any compact subinterval of positive response times only finitely many candidates can minimize, so the minimum is continuous there.

For the lower estimate take a near-axis root \(s=-\delta+i\omega\) with \(\omega\ge0\). The real and imaginary equations give, for an even \(Q\) and odd \(P\),
\[
|\omega-\pi Q|+|a\omega-\pi P|\lesssim_a\sqrt\delta,
\qquad \varepsilon|\omega|\lesssim_a\sqrt\delta.
\]
Indeed, the real equation bounds the nonnegative sum \(e^\delta(1-\cos\omega)+e^{a\delta}(1+\cos a\omega)\) by \(O_a(\delta)\), and the imaginary equation then bounds \(\varepsilon|\omega|\) by the two small sines. For sufficiently small \(\delta\), \(Q>0\). This pair gives \(M_a(\varepsilon)\lesssim_a\delta\). Roots farther left satisfy the same lower estimate on their decay for sufficiently small \(\varepsilon\).

For the converse let \((P,Q)\) achieve the minimum, and set \(r=|aQ-P|+\varepsilon Q\). At \(s_0=i\pi Q\), the characteristic function has real part \(O_a(r^2)\), imaginary part \(O_a(r)\), and derivative \((1+a)/2+\varepsilon+O_a(r)\). An imaginary shift of size \(O_a(r)\) cancels the linear imaginary residual. The second derivative is uniformly bounded nearby. Rouché's theorem on a circle of radius \(C_a r^2\) about the shifted point gives a true root at distance \(O_a(r^2)\) from the imaginary axis. The modulus equation puts all roots strictly in the left half-plane, and bounds their frequencies in any fixed vertical strip \(-D\le\operatorname{Re}s\le0\) for each fixed \(\varepsilon>0\). This proves the comparison for all sufficiently small \(\varepsilon\). For any fixed \(\varepsilon>0\), the characteristic function is entire of exponential type. If it had no roots, Hadamard factorization would make it the exponential of an affine function, which is incompatible with its growth \(1+\varepsilon s+o(1)\) as \(s\) tends to positive infinity on the real axis. The rightmost root therefore exists by the strip bound. The companion note gives the analytic details for arbitrary \(a>1\), then applies them to badly approximable and rational delays. [Two echoes](msc_delay.md)

The local root calculation gives a sharper formula for an individual pair. Put \(\theta=\pi(aQ-P)\) and \(u=2\pi\varepsilon Q\). For the root near \(i\pi Q\), write \(\omega=\pi Q+\xi\). The imaginary equation gives \(\xi=-(\theta+u)/(1+a)+O_a(r^2)\). The real equation gives \((1+a)\delta=(\xi^2+(a\xi+\theta)^2)/2+O_a(r^3)\). Thus its decay is
\[
\delta=\frac{(\theta-au)^2+(\theta+u)^2}{2(1+a)^3}+O_a(r^3).
\]
This positive definite quadratic form can rank candidate pairs differently from \(M_a\), which gives the gap up to multiplicative constants. The location of the rightmost root requires the actual characteristic equation.

The parity restriction is responsible for exponents below one. If all integer numerators and positive denominators are allowed, Dirichlet's theorem with \(N=\lfloor\varepsilon^{-1/2}\rfloor\) gives \(Q\le N\) and \(|aQ-P|\le1/(N+1)\). The resulting cost is at most \(2\varepsilon\), so all limiting exponents of the unconstrained proxy are at least one.

## Programming a single delay

Let \(p_n/q_n\) be the convergents to \(a=[1;A_1,A_2,\ldots]\). Set \(q_{-1}=0,q_0=1,A_1=2\), and for \(n\ge1\) choose
\[
A_{n+1}=2q_n^{\,n}.
\]
All partial quotients after the integer part are even. The denominator recurrence \(q_{n+1}=A_{n+1}q_n+q_{n-1}\) alternates odd and even denominators, and \(\log q_n/\log q_{n+1}\to0\). Consider the response times
\[
\varepsilon_n=(q_nq_{n+1})^{-1}.
\]

**When \(q_n\) is even**, \(p_n\) is odd. The convergent inequality \(|a q_n-p_n|<1/q_{n+1}\) gives \(M_a(\varepsilon_n)\le2/q_{n+1}^2\). Every candidate also costs at least \(4\varepsilon_n^2\), since \(Q\ge2\). These bounds squeeze the logarithmic exponent to two along the even subsequence.

**When \(q_n\) is odd**, every allowed pair has \(p_nQ-Pq_n\) odd. If \(Q\le q_{n+1}/2\), then
\[
q_n|aQ-P|
\ge |p_n Q-Pq_n|-Q|a q_n-p_n|\ge\tfrac12 .
\]
For \(Q>q_{n+1}/2\), the frequency cost gives \(\varepsilon_n Q>1/(2q_n)\). Thus \(M_a(\varepsilon_n)\ge1/(4q_n^2)\). Together with \(M_a\to0\) and the rapid denominator growth, this forces the logarithmic exponent to zero along the odd subsequence.

The continuous function \(\log M_a(\varepsilon)/\log\varepsilon\) on \(0<\varepsilon<1\) must pass arbitrarily close to every intermediate value. Its limiting exponents lie in \([0,2]\) by \(4\varepsilon^2\le M_a(\varepsilon)\to0\). Comparability changes the quotient by \(O_a(1)/|\log\varepsilon|\), giving exactly the same cluster set for the spectral gap.

For the explicit continued fraction, the plotted bounds sharpen the two subsequences slightly. At an even denominator, \(Q\ge q_n\) incurs frequency cost at least \(1/q_{n+1}\). A smaller denominator has nonzero determinant against the reduced convergent and hence detuning at least \(1/(2q_n)\ge1/q_{n+1}\), using \(q_{n+1}\ge2q_n\) from the choice of partial quotients. Thus \(q_{n+1}^{-2}\le M_a(\varepsilon_n)\le2q_{n+1}^{-2}\). At an odd denominator with \(n\ge2\), the preceding convergent has even denominator and gives \(M_a(\varepsilon_n)\le2q_n^{-2}\), to accompany the lower bound \(1/(4q_n^2)\). Each mark in the figure gives the resulting interval for the arithmetic proxy. Since \(\log q_{n+1}=(n+1)\log q_n+O(1)\), the even-denominator exponents are \(2(n+1)/(n+2)+O(1/|\log\varepsilon_n|)\) and the odd-denominator exponents are \(2/(n+2)+O(1/|\log\varepsilon_n|)\). [Figure](echo_exponents_figure.pdf) · [Figure source](echo_exponents_figure.py)

## Measure and category give different answers

For fixed \(k,N\) and a prescribed denominator parity, consider irrational \(a>1\) with some \(n\ge N\) of that parity for \(q_n\), satisfying \(q_{n+1}>q_n^k\). This is open relative to the irrationals because a finite continued-fraction prefix witnesses it. It is dense because any prefix can be extended with ones until a denominator of the required parity and index occurs. Consecutive denominators are coprime, and the Fibonacci recurrence modulo two visits both parities. An arbitrarily large next digit gives the desired jump. Intersect over all positive integers \(k,N\) and both parities. Every resulting ratio admits both rapid-growth subsequences used above, hence has all limiting exponents. These ratios are Liouville numbers by the convergent inequality. This dense \(G_\delta\) has Hausdorff dimension zero and hence Lebesgue measure zero. Indeed, on a bounded interval the approximations \(|a-p/q|<q^{-k}\) give \(O(q)\) intervals of length \(2q^{-k}\) for each \(q\), and the sum of their \(s\)-powers converges when \(ks>2\).

For the measure statement fix \(\eta>0\). On any bounded interval, the set where \(|aQ-P|<Q^{-1-\eta}\) for some integer \(P\) has measure \(O(Q^{-1-\eta})\). Summing over \(Q\) and using Borel–Cantelli, for almost every \(a\) one has \(|aQ-P|\ge c_{a,\eta}Q^{-1-\eta}\) for all positive \(Q\) and all \(P\). In particular \(q_{n+1}\le C_{a,\eta} q_n^{1+\eta}\). Minimizing \(c^2Q^{-2-2\eta}+\varepsilon^2 Q^2\) over positive reals gives the lower bound
\[
M_a(\varepsilon)\gtrsim_{a,\eta}
\varepsilon^{2(1+\eta)/(2+\eta)}.
\]

For the upper bound choose \(n\) with \(q_n\le\varepsilon^{-1/2}<q_{n+1}\). The two consecutive numerator-denominator vectors \((p_n,q_n),(p_{n-1},q_{n-1})\) form a basis modulo two. One of them or their sum therefore has the required parity \((1,0)\). Its denominator is at most \(2q_n\) and its approximation error at most \(2/q_n\) by the convergent inequalities. It follows that
\[
M_a(\varepsilon)\lesssim q_n^{-2}+\varepsilon
\lesssim_{a,\eta}\varepsilon^{1/(1+\eta)}+\varepsilon .
\]
Take \(\eta\downarrow0\) through a countable sequence. The upper and lower logarithmic exponents agree at one for almost every ratio.

## Known tools and the remaining scope

The minimization is a shortest-vector problem in a prescribed parity class. Best rational approximants with constrained parities have their own continued-fraction theory. Diophantine estimates for zeros near a vertical line also occur in fractal-string spectra, and the stability of filtered delay-difference equations has an established literature. Here the parity comes from the inverted echo. The measure and category arguments use classical continued-fraction and metric approximation tools. The spectral link is the two-sided estimate for the regularized gap, which transfers the arithmetic exponents to the device. The equation is a scalar instance of (1.2) in Michiels, Auriol and Bribiesca-Argomedo. Their Theorems 3.8 and 3.10 compute the limiting filtered spectral abscissa, which is zero here for irrational \(a\). The estimates above quantify the approach to that limit at fixed \(a\). Priority for these rate statements remains unverified. [Kim, Lee and Liao on prescribed parities](https://arxiv.org/abs/2403.12341) · [Lapidus and van Frankenhuysen on complex dimensions](https://doi.org/10.1080/10586458.2003.10504711) · [Michiels, Auriol and Bribiesca-Argomedo on filtered spectral abscissae, §3](https://hal.science/hal-05513212/document)
