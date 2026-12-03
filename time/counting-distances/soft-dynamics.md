# A sharp noise cutoff and a billion-tick Gaussian clock

Keep a probability measure \(\mu\) fixed and write \(q_s(u)=1-e^{-(u/s)^2}\), where \(s>0\). The averaged vote without a square root can fail the triangle inequality on a uniform three-point space. Start with the line metric on \(0,a,2a\), with \(a=s/4\). Both adjacent pairs update to \(q_s(a)\) and the endpoints update to \(2q_s(2a)/3\). Here \(q_s(2a)/q_s(a)=\sum_{j=0}^3e^{-j/16}>3\).

Use the project's [Gaussian Hellinger rule](smooth.tex), with \(s=\sqrt 8\,\sigma\) in its notation:
\[
 T_s d(x,y)=\left(\int q_s(d(x,z)-d(y,z))\,d\mu(z)\right)^{1/2},
 \qquad f_s(r)=\sqrt{q_s(r)}\quad(r\ge0).
\]
This is the Hellinger metric between the joint laws of observer and noisy reading. The same embedding gives a pseudometric even for a symmetric input array that violates a triangle inequality. With a genuine input metric and full support it separates every pair. On a compact measured metric space of full support it induces the same topology, since \(T_s d\le d/s\) and the continuous identity from the original space to the updated metric space is a bijection from a compact space to a Hausdorff space.

## Exact cutoff by observer mass

If \(C\) is a metric module at each tick, all outside observers give equal readings to every pair in \(C\). With \(p=\mu(C)>0\), each internal distance obeys the sharp comparison
\[
 d_{t+1}(x,y)\le \sqrt p\,f_s(d_t(x,y)).
\]
This uses the reverse triangle inequality inside \(C\). The same comparison bounds its diameter by iteration of the scalar map on the right. Its ratio to the input strictly decreases for positive inputs, from \(\sqrt p/s\) to zero, since \((1-e^{-u})/u\) strictly decreases. The scalar dynamics give three regimes.

- For \(s>\sqrt p\), the internal diameter contracts at least geometrically with ratio \(\sqrt p/s\).
- For \(s=\sqrt p\), the diameter tends to zero. The scalar comparison sequence \(r_t\) from any positive initial diameter has \(r_t\sim s\sqrt{2/t}\). In fact \(u_t=r_t^2/s^2\) satisfies \(u_{t+1}=1-e^{-u_t}\), and \(1/u_{t+1}-1/u_t\to 1/2\).
- For \(0<s<\sqrt p\), there is a unique positive scalar fixed point \(R_p\), and every positive scalar trajectory converges to it. Monotonicity of the scalar map gives convergence from either side. In particular the module diameter has \(\limsup\) at most \(R_p\).

Taking \(C=X\) gives a sharp global collapse threshold \(s=1\) even among finite genuine metrics. A two-point probability space attains equality in every tick. At \(s<1\), its positive fixed distance \(R_1\) is a genuine metric. As \(s\uparrow1\), \(R_1\sim\sqrt{2(1-s^2)}\), by substituting \(u=R_1^2/s^2\) into \(s^2=(1-e^{-u})/u\). At \(s\ge1\), collapse holds uniformly for every bounded start. At the critical noise and after the first tick, any such start has diameter at most the scalar trajectory starting at one. Consequently any two-symbol distance-gap trace with fixed positive separation eventually loses that separation, with a uniform \(O(g^{-2})\) cutoff for separation \(g\) at critical noise.

Sharpness for a proper module also holds inside a genuine three-point space. Give two atoms mass \(p/2\) each and the third mass \(1-p\), where \(0<p<1\). Set the internal distance of the twin pair to \(r>0\) and both cross distances to \(c\ge r/2\). Symmetry preserves this form and the exact recurrences are
\[
 r' = \sqrt p\, f_s(r),\qquad
 (c')^2=(1-p/2)q_s(c)+(p/2)q_s(c-r).
\]
If \(s<\sqrt p\), take \(r=R_p\). At \(c=r/2\), the cross update is \(f_s(c)>c\), since \(r/2<R_1\). At \(c=R_1\), the cross update is at most \(R_1\), since \(r\le R_1\). Continuity gives a fixed genuine metric. If \(\sqrt p\le s<1\), start at \(c_0=R_1\) with \(r_0\) so small that \(r_0<a=R_1/2\) and \(f_s(a-r_0)>a\). Then \(a\le c_t\le R_1\) by induction, using \(f_s(c_t-r_t)\le c_{t+1}\le f_s(c_t)\). Since \(r_t\to0\), the lower inequality gives \(\liminf c_t\ge f_s(\liminf c_t)\), so \(c_t\to R_1\). Every finite tick is a genuine three-point metric. The limit identifies precisely the twins, and the surviving two-point metric carries the pushed-forward observer weights \(p,1-p\). At \(s=\sqrt p\) the collapsing distance attains the critical asymptotic above.

The mass obstruction has a version without modules. Set \(p_t(x,y)=\mu\{z:d_t(x,z)\ne d_t(y,z)\}\). For every off-diagonal pair of a genuine labelled \(P\)-cycle,
\[
 \left(\prod_{t=0}^{P-1}p_t(x,y)\right)^{1/P}>s^2.
\]
Indeed \(d_{t+1}(x,y)<\sqrt{p_t(x,y)}\,d_t(x,y)/s\) and the distance ratios telescope. In particular each permanent module that supports persistent internal distances requires more than \(s^2\) of the observer mass. A collection of disjoint modules carrying clocks therefore has size strictly less than \(1/s^2\). For the [hard gap-word construction](scripted-distance-gap.md), the distinguished stationary pair consists of equal-mass twins with total mass \(3/[4(L+1)]\). Its swap is a measure-preserving isometry of the seed, so under the soft rule the pair is a two-point module forever and obeys the scalar recurrence exactly. At fixed \(s\), this particular pair loses its positive limiting internal distance once \(3/[4(L+1)]\le s^2\), so the stationary delimiter mechanism cannot be copied at that mass. The estimate concerns persistence of the pair. It leaves open finite words read from other features of a soft orbit.

## Near the global cutoff, most phases concentrate near two points

This gives an obstruction to recurrent shapes even when the space has no known modules. Let \(d_t\) range over a nonzero periodic orbit of finite measured metric spaces with full support. A cycle defined only up to measure-preserving relabeling also suffices by taking a multiple of its period. Write \(D_t=\operatorname{diam}d_t\). At phase \(t\) take \(x_t,y_t\) realizing \(D_{t+1}\) in the *next* metric, and put
\[
 u_t(z)=\frac{|d_t(x_t,z)-d_t(y_t,z)|}{D_t},\qquad
 \delta_t=1-s^2(D_{t+1}/D_t)^2.
\]
Here \(0\le u_t(z)\le1\), and \(q_s(v)\le v^2/s^2\) gives \(\int u_t^2\,d\mu\ge1-\delta_t\). Assign each observer to its nearer representative in the current metric, writing \(\pi_t(z)\in\{x_t,y_t\}\) for that representative. Since the larger of its two distances is at most \(D_t\),
\[
 \int \frac{d_t(z,\pi_t(z))}{D_t}\,d\mu(z)
 \le \int (1-u_t(z))\,d\mu(z)\le\delta_t.
\]
The diameter ratios around the cycle multiply to one. Their squared values therefore have arithmetic mean at least one, and the mean of \(\delta_t\) is at most \(1-s^2\). By two applications of the triangle inequality, the normalized mean absolute change in pair distances when both endpoints are replaced by their representatives is at most \(2(1-s^2)\), averaged over phases.

For example, at a uniformly sampled phase, the probability that three independent observers form a triangle with all sides at least \(\eta D_t\) is at most \(6(1-s^2)/\eta\) for \(\eta>0\). If all three observers are strictly closer than \(\eta D_t/2\) to their assigned representatives, two of them have the same representative and their mutual distance is less than \(\eta D_t\). The estimate follows by Markov's inequality and a union bound. It is independent of the number of atoms, the period and the smallest atom mass.

## An explicit persistent clock at one fixed positive noise level

Use the uniform [232-point hard clock](long-clock.tex), with integer distances \(a_t\) and first return up to isometry at \(P=1{,}782{,}700{,}920\). Set \(N=232\) and let \(h_t=\sqrt{a_t/N}\) entrywise. The square root preserves metrics and comparison patterns, so these centers form a periodic orbit for the zero-noise Hellinger rule. Use the explicit hard seed \(h_0\) and fix
\[
 s=\frac1{12N},\qquad \rho=s^3,\qquad b=\sqrt{2/N}.
\]
Every center has positive entries at least \(b\). Across all centers, distinct possible entry values \(\sqrt{k/N}\), \(0\le k\le N\), are separated by at least \(1/(2N)=6s\). This includes gaps in observer comparisons and separation of any two centers after any permutation when they differ.

Work on symmetric zero-diagonal arrays with the entrywise maximum norm. At a center, votes for unequal readings differ from one by at most \(e^{-36}\). Consequently \(\|T_s h_t-h_{t+1}\|_\infty\le e^{-36}\), using \(1-\sqrt{1-\epsilon}\le\epsilon\). Throughout the closed ball of radius \(\rho\) about \(h_t\), formerly zero gaps have magnitude at most \(2\rho\) and formerly nonzero gaps have magnitude greater than \(5s\). On these two ranges \(|q_s'|\) is bounded by \(4s\) and \((10/s)e^{-25}<4s\), respectively. Off-diagonal outputs are at least \(b\sqrt{1-e^{-25}}>b/2\) from the originally nonzero votes. A perturbation of size \(\epsilon\) changes each gap by at most \(2\epsilon\). After taking the square root the Lipschitz bound on each ball is \(8s/b<0.04\). Since \(e^{-36}+0.04\rho<\rho\), each ball maps inside the next.

The hard centers have a finite labelled period \(Q\). The \(Q\)-tick return on the first ball is a contraction, so the soft orbit starting at the hard seed converges phase by phase to a periodic orbit. All phases of that periodic orbit are genuine metrics by the Hellinger embedding and the positive lower bound on outputs. If two soft phases are isometric, the corresponding hard centers must be isometric by the entry separation. Conversely, any permutation relating two hard phases maps the unique smooth \(Q\)-return point in one phase ball to the unique such point in the other, because \(T_s\) commutes with all permutations under uniform measure. Thus the first return up to isometry is exactly \(P\) on the soft periodic orbit. On the orbit from the explicit hard seed, nearest-alphabet rounding recovers the hard clock at every tick. This uses the same fixed probability measure and the same positive noise for arbitrarily many ticks.

The underlying hard period and the seed can be checked with `python3 -B time/counting-distances/long_clock.py`. The contraction argument uses the local persistence proof in [smooth.tex](smooth.tex) with bounds uniform across all phases of the larger clock. The mass cutoff strengthens the shrinking-module estimate in [zoom-rigidity.md](zoom-rigidity.md) and includes its critical endpoint.
