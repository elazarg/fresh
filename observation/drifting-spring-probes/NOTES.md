# Recovering a periodic spring with an unknown reward profile

An experimenter can tell whether a mass benefits from leaving zero and returning to zero during a chosen interval. They can also vary the strength of a weak incentive to leave zero. The incentive per unit displacement squared may drift arbitrarily with time. Its profile is unknown. With a fixed free waiting time, the experimenter can recover the spring from arbitrarily many repeated phases. Every finite observation window still admits two different springs with exactly the same measurements.

## Experiment and theorem

On \([a,b]\), minimize
\[
 \frac12\int_a^b \bigl(u'(t)^2-(q(t)+\epsilon r(t))u(t)^2\bigr)\,dt
 \quad\text{over }u\in H^1_0(a,b).
\]
Let \(F_\epsilon(a)\) be the first threshold for attaining negative cost and report \(D(a)=-\partial_\epsilon F_\epsilon(a)|_0\). The gain \(r\) is a fixed unknown function of absolute time, common to all experiments. The data are the exact sensitivity curve, including its first two start-time derivatives through differentiation. We assume \(F_0(a)=a+L\) for every \(a\), \(|q|\le Q\), and \(0<m\le r\le M<\infty\). Continuous real \(q,r\) suffice for the reconstruction.

**Theorem.** From \(D|_{[0,NL]}\) and \(L\) one can reconstruct \(q\) on one period to uniform error at most \(C(L,Q,m,M)/N\). The estimate needs no bound on derivatives of \(r\), and \(r\) need not be periodic. In particular the full exact curve on \([0,\infty)\) determines \(q\).

The rate is sharp in a single fixed class. For \(L=\pi\), \(1/2\le q,r\le3/2\), and smooth \(q,r\), every \(N\ge1\) admits two pairs with the same free waiting time at all starts and exactly the same \(D\) on \([0,N\pi]\). Their stiffnesses differ by at least \(c/N\) in uniform norm for a positive constant \(c\) independent of \(N\). The statement concerns the exact differential response at zero reward. It gives no claim about measurements at nonzero reward or differentiating noisy data.

## First crossings and the weighted response

Let \(K(a,t)\) solve \(K_{tt}+q(t)K=0\) with \(K(a,a)=0,\ K_t(a,a)=1\). The first zero after \(a\) is the free threshold. Until that zero, the positive solution gives the nonnegativity identity \(\int(u'^2-qu^2)=\int K^2((u/K)')^2\) on compactly supported tests and hence nonnegativity by density. At the zero it is a Dirichlet ground state. Extending the interval strictly lowers the ground eigenvalue below zero, since the old zero eigenfunction extended by zero would otherwise be a ground eigenfunction vanishing on an open interval. The same reasoning applies locally in \(\epsilon\).

For a Wronskian-one pair of solutions \(w=(u,v)\), \(K(a,t)=\det(w(a),w(t))\) solves the same oscillator equation as a function of \(a\). At \(t=F_0(a)\), differentiating the zero relation and using the Wronskian gives \(F_0'=1/K_t(a,F_0(a))^2\). Here \(F_0'=1\), and the first zero has negative slope, so \(K_t(a,a+L)=-1\). Equivalently \(w(a+L)=-w(a)\): the two vectors are collinear by the zero relation, and the scalar relating them is reciprocal to \(K_t\). This implies \(q(a+L)=q(a)\), since \(w\) never vanishes as a vector.

The spectral perturbation equation gives
\[
 D(a)=\int_a^{a+L} r(t)K(a,t)^2\,dt.
\]
Indeed the \(\epsilon\)-derivative of the Wronskian of the unperturbed and perturbed solutions has \(t\)-derivative \(-rK^2\) and vanishes at \(t=a\). Implicit differentiation at the simple zero divides the resulting integral by \(K_t(a,a+L)^2=1\).

Keep \(q\) fixed, write \(H(a)\) for this integral with a generic continuous weight \(r\), and \(G(a)=2\int_a^{a+L} r(t)K_a(a,t)^2\,dt\). The first two derivatives have no boundary contributions because \(K\) vanishes at both ends, and \(H''+2qH=G\). At the endpoints \(K_a(a,a)=-1,\ K_a(a,a+L)=1\). Thus
\[
 G'=2(r(a+L)-r(a))-2qH'.
\]
This gives the integrated identity
\[
 \left(qH^2+\tfrac12 HH''-\tfrac14(H')^2\right)'
       = H\big(r(a+L)-r(a)\big).
 \tag{1}
\]
For smooth \(q\), the corresponding linear equation is
\[
 H'''+4qH'+2q'H=2\big(r(a+L)-r(a)\big).
 \tag{2}
\]
Only the combined expression in (1) needs to be differentiable when \(q\) is continuous.

## Combining repeated phases

For \(0\le a\le L\), set
\[
 U_N(a)=\frac1N\sum_{j=0}^{N-1}D(a+jL).
\]
By periodicity of \(q\), this is the weighted response for the averaged gain \(\bar r_N(t)=N^{-1}\sum_{j=0}^{N-1}r(t+jL)\). Its one-period drift telescopes to \((r(a+NL)-r(a))/N\), even if the gain itself never repeats. Put
\[
 J_N=qU_N^2+\tfrac12 U_N U_N''-\tfrac14(U_N')^2,\qquad
 c_N=\frac{\pi}{\int_0^L U_N(a)^{-1}\,da}.
\]
Equation (1) gives \(\operatorname{osc} J_N\le L(M-m)\max U_N/N\), where maxima and minima are taken over \([0,L]\).

To eliminate the remaining unknown constant, change variables in the true homogeneous oscillator on \([0,L]\). Write \(u(a)=\sqrt{U_N(a)}\,v(s(a))\) and \(ds/da=1/U_N(a)\). Then \(v_{ss}+J_N(a(s))v=0\). The first zero condition makes \(v>0\) between its zero endpoints. Compare with the first sine on that transformed interval. Integrating the equations against each other's positive solution and subtracting shows that \(c_N^2\) is a weighted average of \(J_N\), with weight \(v\) times the sine. Consequently the estimator
\[
 \widehat q_N=\frac{c_N^2}{U_N^2}-\frac{(\sqrt{U_N})''}{\sqrt{U_N}}
\]
satisfies
\[
 \|\widehat q_N-q\|_\infty
 \le \frac{L(M-m)\max U_N}{N(\min U_N)^2}.
\]
The extrema of \(U_N\) are uniformly bounded above and away from zero in the stated class. The upper bound follows by the first-order system estimate \(|K(a,a+t)|\le e^{\max(1,Q)L}\) for \(0\le t\le L\). For a uniform lower bound set \(\ell=\min(L/2,1/\sqrt{2\max(1,Q)})\). The integral equation \(K(a,a+t)=t-\int_0^t(t-s)q(a+s)K(a,a+s)\,ds\) gives \(K(a,a+t)\ge t/2\) for \(0\le t\le\ell\). In detail \(\sup_{0<s\le t}|K(a,a+s)|/s\le1+(Qt^2/6)\sup_{0<s\le t}|K(a,a+s)|/s\), so the supremum is at most two and the integral correction is at most \(Qt^3/3\). Thus \(\min U_N\ge m\ell^3/12\). The estimator converges uniformly without requiring \(U_N\) itself to have a limit. The uniform positive lower bound on \(r\) supplies this excitation bound. With a gain allowed to vanish identically the response can contain no stiffness information.

## Exactly identical data on every finite horizon

Take the benchmark \(q_0=r_0=1\), which has \(L=\pi\) and \(D_0=\pi/2=:h\). For small \(\eta\), let \(f_\eta(t)=t+\eta\sin(4t)\) and
\[
 q_\eta=f_\eta'^2+\tfrac12\{f_\eta,t\},\qquad
 \{f,t\}=\frac{f'''}{f'}-\frac32\left(\frac{f''}{f'}\right)^2 .
\]
Since \(f_\eta\) is increasing and advances by \(\pi\) on every interval of length \(\pi\), the solutions \(f_\eta'^{-1/2}\cos f_\eta\) and \(f_\eta'^{-1/2}\sin f_\eta\) give the same first-zero spacing. At zero,
\[
 q_\eta(0)=(1+4\eta)^2-\frac{32\eta}{1+4\eta}
          =1-24\eta+O(\eta^2).
\]

Choose a smooth cutoff \(\chi_N=1\) on \([0,(N+1)\pi]\), zero outside \([-\pi,(N+2)\pi]\), and between zero and one everywhere. Set
\[
 r_N(t)=1+p_\eta(t)+\chi_N(t)\frac{t}{\pi}h q_\eta'(t)
\]
with \(p_\eta\) a linear combination of \(1,\cos 2t,\sin 2t\). For every \(a\in[0,N\pi]\) the gain increment is \(r_N(a+\pi)-r_N(a)=h q_\eta'(a)\). Consequently the constant curve \(H=h\) satisfies equation (2) on the whole observation window. It remains to enforce its initial data.

Choose \(p_\eta\) so that the response at \(a=0\) has \(H=h,\ H'=H''=0\). In terms of the kernel for \(q_\eta\) this is the linear moment condition
\[
 \int_0^\pi r_N(t)\big(K(0,t)^2,\ K(0,t)K_a(0,t),\ K_a(0,t)^2\big)\,dt
       =(h,0,q_\eta(0)h).
\]
At \(\eta=0\) the three tests are \(\sin^2 t,-\sin t\cos t,\cos^2 t\), a basis of the correction space. The initial matrix is invertible, by the positive definite Gram pairing on that space. It remains invertible for small \(\eta\). All quantities on this interval depend smoothly on \(\eta\), with \(p_0=0\), so \(\|p_\eta\|_\infty=O(\eta)\) uniformly in \(N\). Uniqueness of the linear third-order initial value problem now forces \(D_N(a)=h\) exactly throughout the observed interval.

Set \(\eta=\delta/N\) with a single sufficiently small positive \(\delta\). The drift term in \(r_N\) is bounded by \((N+2)h\|q_\eta'\|_\infty=O(\delta)\), independently of \(N\), and the periodic correction is \(O(\delta/N)\). Hence the stiffness and gain both lie in \([1/2,3/2]\) on the whole line, for all \(N\). The stiffness separation is at least \(c/N\), while the measured baseline and sensitivity data are exactly equal. Any estimator from those data must make an error of at least half that separation on one pair. Since both curves agree on the entire window, allowing adaptive choices of starting times within it cannot separate the pairs.

## What carries over from known results

Constant-spacing free oscillators and their phase representation are classical. The perturbation formula is a weighted norm of a Dirichlet solution, related to ordinary eigenvalue sensitivity. The changed observation is an unknown time-dependent gain, and the construction uses cancellation across repeated phases to obtain the sharp finite-window versus infinite-window distinction. The cited inverse spectral literature concerns other data, such as complete spectra and norming constants on fixed intervals. The targeted search did not locate the finite-window matching theorem or the recovering estimator for this experiment. [Neuman on constant spacing and earlier work](https://dml.cz/bitstream/handle/10338.dmlcz/104641/ArchMath_003-1967-4_1.pdf) · [Staněk’s phase and dispersion formulas](https://dml.cz/bitstream/handle/10338.dmlcz/104596/ArchMath_001-1965-4_4.pdf) · [Kong–Zettl on eigenvalue sensitivity](https://doi.org/10.1006/jdeq.1996.0154) · [Hryniv–Mykytyuk on fixed-interval inverse spectral data](https://arxiv.org/abs/math/0211247)

The [numerical check](check.py) independently shoots the perturbed oscillator at positive and negative rewards, for the finite-horizon ambiguity examples. It integrates the kernel and weighted norms directly for a separate aperiodic gain, then applies the phase-averaged estimator. The proofs establish exact equality and bounds over the entire intervals.

~~~sh
.venv/bin/python -B observation/drifting-spring-probes/check.py
~~~
