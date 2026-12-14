# A spline remembers the scales of its diffusion

An unknown periodic spline undergoes several episodes of pseudoparabolic diffusion. One exact final profile determines both the original spline and the total exposure at every spatial scale. The exposures may even form a continuous finite measure. The episodes commute, so their temporal order is unobservable. The result assumes the full spatial profile, including its singularities.

On the circle of length \(2\pi\), a single episode solves
\[
 (1-\lambda\partial_{xx})u_t=\kappa\partial_{xx}u
\]
for time \(t\), where \(\lambda,\kappa>0\). Its multiplier at frequency \(k\) is \(\exp(-\kappa t k^2/(1+\lambda k^2))\). Associate mass \(\kappa t/\lambda\) to \(\lambda\). Adding episodes adds their measures. For any finite nonnegative measure \(\mu\) on the positive half-line, define the joint multiplier by
\[
 M=\mu((0,\infty)),\qquad
 S(s)=\int\frac{d\mu(\lambda)}{1+\lambda s},\qquad
 \widehat u(k)=e^{-M+S(k^2)}\widehat f(k).
\]
At frequency zero the multiplier is one. The input is a real nonconstant periodic spline of known degree \(m\ge0\) with \(D^{m+1}f\) a finite sum of point masses. This last condition gives ordinary jumps of the \(m\)-th derivative at its knots. Recovery of \(f\) is as a distribution, or equivalently up to arbitrary choices of point values at jumps.

## Read the surviving atoms (proved)

First suppose \(\mu\) is supported on \([c,C]\) with \(0<c<C<\infty\). The multiplier differs from \(e^{-M}\) by \(O(k^{-2})\). Since the Fourier coefficients of the finite signed measure \(D^{m+1}f\) are bounded, \(D^{m+1}u-e^{-M}D^{m+1}f\) has absolutely summable Fourier coefficients and is a continuous density. The atomic part of the observed derivative is therefore exactly
\[
                      J=e^{-M}D^{m+1}f .
\]
Taking the unique periodic mean-zero \((m+1)\)-fold primitive of \(J\) yields \(g=e^{-M}(f-\bar f)\). At every visible positive frequency, meaning \(\widehat g(k)\ne0\), the ratio \(\widehat u(k)/\widehat g(k)=e^{S(k^2)}\) is positive real. Thus the snapshot supplies exact Stieltjes samples \(S(k^2)\).

There are infinitely many visible frequencies. Indeed, if the signed knot strengths at the \(N\) distinct knots \(x_j\) are \(a_j\ne0\), the Fourier coefficients of \(J\) are proportional to \(\sum_j a_j e^{-ikx_j}\). Vanishing for any \(N\) consecutive integers would force every \(a_j=0\) by the Vandermonde determinant. Hence visibility holds somewhere in every block of \(N\) consecutive integers.

The function \(S(1/z)=\int z/(z+\lambda)\,d\mu\) is analytic for \(|z|<c\), with the removable value zero at zero. Its values on the visible sequence \(z=1/k^2\to0\) determine it there. Its Taylor coefficients give \(\int\lambda^{-j}d\mu\) for every \(j\ge1\). On \([1/C,1/c]\) the positive powers of \(x=1/\lambda\) span a dense subspace of the continuous functions, since one can approximate \(h(x)/x\) by polynomials and multiply by \(x\). This determines \(\mu\), including \(M\), and finally \(f=e^M g+\bar u\).

## Even scales arbitrarily close to zero are identifiable (proved)

Allow any finite \(\mu\) on \((0,\infty)\). For each \(\lambda>0\) the probability density \(q_\lambda\) obtained by wrapping \(e^{-|x|/\sqrt\lambda}/(2\sqrt\lambda)\) on the circle has Fourier multiplier \((1+\lambda k^2)^{-1}\), by a direct integral. Use the Fourier transform of measures with kernel \(e^{-ikx}\), so convolution multiplies transforms. The positive mixture \(Q=\int q_\lambda\,d\mu\) is an \(L^1\) density of mass \(M\). The kernel of the evolution is
\[
             e^{-M}\left(\delta_0+\sum_{j\ge1}Q^{*j}/j!\right).
\]
The series converges in \(L^1\) after the displayed point mass, by the bound \(M^j/j!\). Convolution against the finite knot measure therefore preserves exactly the same atomic part \(J\) as above. The remainder can now be merely integrable.

The analytic argument moves to the right half-plane. Put \(P(z)=\int z/(1+\lambda z^2)\,d\mu\). Each integrand has positive real part there, since it is \(1/(1/z+\lambda z)\). On compact subsets of the half-plane it is uniformly bounded in \(\lambda\) by \(1/\operatorname{Re}(1/z)\). Therefore \(P\) is holomorphic and its Cayley transform \((P-1)/(P+1)\) is bounded by one in modulus, including the zero-measure case. Two candidate measures give the same \(P(k)=kS(k^2)\) for all visible \(k\).

Here those sample points force equality throughout the half-plane. Their reciprocal sum diverges by the block bound above. If the difference \(H\) of the two bounded Cayley transforms vanishes at the visible \(k\), division by \((z-k)/(z+k)\) preserves the same supremum bound by the disk Schwarz lemma. At any fixed real \(a>0\) the resulting estimate is
\[
 |H(a)|\le 2\prod_{k\text{ in any finite visible set}}\left|\frac{a-k}{a+k}\right|.
\]
The product tends to zero because \(\sum 1/k=\infty\). Thus the transforms agree for every positive real argument, yielding all \(S(s)\). Derivatives of \(S\) at 1 give the moments \(\int (1-y)y^j\,d\mu\), up to \((-1)^j j!\), with \(y=\lambda/(1+\lambda)\in(0,1)\). Polynomial density on \([0,1]\) determines this weighted pushforward measure. Dividing by \(1-y>0\) on its support recovers \(\mu\). This proves exact identifiability without either scale cutoff.

## Exactly \(2r\) visible modes for at most \(r\) scales (proved)

After extracting \(J\) and the conserved mean, any \(2r\) distinct visible positive modes suffice. A measure on at most \(r\) scales gives \(S(s)\) as a rational function with denominator degree at most \(r\) and numerator degree at most \(r-1\). The numerator of the difference of two candidates has degree at most \(2r-1\). Agreement at \(2r\) distinct positive \(s=k^2\) forces equality. Rational interpolation followed by pole and residue extraction recovers the atoms, with the denominator normalized at zero and common factors canceled. A pole at \(-1/\lambda\) with residue \(b\) gives mass \(\lambda b\).

The count is sharp for this measurement scheme even if the chosen \(2r-1\) frequencies are specified in advance and the scale window \([c,C]\) is known. Take arbitrary \(2r\) distinct scales \(\lambda_j\) in that window in increasing order, and write \(s_i=k_i^2\). The real partial fractions of
\[
 B(s)=\frac{\prod_{i=1}^{2r-1}(s-s_i)}{\prod_{j=1}^{2r}(1+\lambda_j s)}
     =\sum_{j=1}^{2r}\frac{b_j}{1+\lambda_j s}
\]
alternate in sign. In fact \(b_j\) has numerator \(\prod_i(-1/\lambda_j-s_i)<0\) and denominator \(\prod_{\ell\ne j}(1-\lambda_\ell/\lambda_j)\), whose sign alternates. Splitting the signs gives two positive \(r\)-scale measures with identical chosen samples. Their masses differ since \(B(0)\ne0\). Choose a common mean-zero spline \(g\) with no Fourier dropouts, for example the mean-zero periodic primitive of order \(m+1\) of \(\delta_0-\delta_{2\pi\alpha}\) with irrational \(\alpha\). Starting the two evolutions from \(f_\pm=e^{M_\pm}g\) makes their observed atomic derivatives identical, and the selected Fourier coefficients and means agree as well. A further visible frequency distinguishes them because all positive zeros of \(B\) have been listed.

## Antecedents and next question

The pseudoparabolic filtration model and inverse problems for it arise in the theory of fissured media. The representation of a differentiated periodic spline by a stream of point masses is central to finite-rate-of-innovation sampling. Here the surviving atoms remove the unknown spline shape and turn the remaining inverse problem into recovery of a positive exposure measure. Priority of this combined result is unverified. [Pseudoparabolic filtration inverse problems](https://doi.org/10.1080/17415977.2011.569712) · [Vetterli, Marziliano and Blu on spline sampling](https://doi.org/10.1109/TSP.2002.1003065)

**Open here.** How accurately can separated finite scales and their masses be estimated from a noisy, band-limited snapshot when the knot locations and strengths are also unknown? The exact count above assumes access to the atomic part of the full observed derivative.

Run `python3 -B geometry-physics/spline-diffusion-history/check.py` from the workspace root. The checks use rational arithmetic for the sample budget and compare the episode formula directly with its Stieltjes representation.
