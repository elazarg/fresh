# Q06 audit — when a hidden junction shows through

The equal three-spoke star has a pairwise boundary energy through first order and a genuinely nonpairwise coefficient at order ε². A finite voltage test detects the obstruction even if the proposed edge functions are arbitrary and depend on ε. In the positive weighted quadratic-plus-quartic class, a three-hub example exhibits cancellation of first-order obstructions, with the first surviving obstruction at ε². The same underlying graph admits weights for which the obstruction is at ε.

## The star and a voltage certificate

Write m = (v₁+v₂+v₃)/3, rᵢ = vᵢ − m, Sₖ = Σᵢ rᵢᵏ, and the hub voltage as m+s. The objective is S₂ + 3s² + ε Σᵢ(rᵢ−s)⁴. For ε ≥ 0 it is coercive and strictly convex in s. Its stationarity equation is 6s − 4ε Σᵢ(rᵢ−s)³ = 0. The implicit function theorem at ε = 0 gives s = (2/3)εS₃ + O(ε²) for each fixed voltage triple. Substitution gives

$$
E_ε(v)=S₂+εS₄-\tfrac43 ε²S₃^2+O(ε³).
$$

For three centered numbers, S₃ = 3r₁r₂r₃ and S₄ = S₂²/2. The latter follows by squaring Σᵢ<ⱼ rᵢrⱼ = −S₂/2, with the mixed terms vanishing because Σᵢrᵢ = 0. Expanding the differences gives Σᵢ<ⱼ(vᵢ−vⱼ)² = 3S₂ and Σᵢ<ⱼ(vᵢ−vⱼ)⁴ = 3S₄+3S₂² = 9S₄. Thus the displayed triangle matches the first two coefficients everywhere. At A = (−1,0,1), s = 0 exactly by symmetry and both energies are 2+2ε. At B = (−1,−1,2), the hub derivative at s = 0 is −24ε and the star gives 6+18ε−48ε²+O(ε³). A disagreement at B alone only tests the specified triangle.

For any function F of three voltages let Fˢ be its average over the six terminal permutations, and set

$$
\mathcal L(F)=F^s(A)-F^s(B/3)-\tfrac12 F^s(2B/3)+\tfrac12 F^s(0).
$$

If F(v) = Σᵢ<ⱼ fᵢⱼ(vᵢ−vⱼ), symmetrization gives Fˢ(v) = Σᵢ<ⱼ f(vᵢ−vⱼ) for one even f, the average of the three even parts. The magnitudes of the three differences are (1,1,2) at A, (0,1,1) at B/3, and (0,2,2) at 2B/3. These cancel exactly in the test, with the origin accounting for the constant. This argument uses finitely many values and requires no regularity of the edge functions.

The second coefficient F₂ = −(4/3)S₃² is symmetric and homogeneous of degree six, with F₂(A)=0 and F₂(B)=−48. Hence

$$
\mathcal L(F₂) = 48(1+32)/729 = 176/81.
$$

In particular, even ε-dependent pairwise energies cannot approximate E_ε with error o(ε²) at all the tested voltages. The same test proves failure of an exact global representation for sufficiently small ε > 0. By the scaling identity E_ε(λv)=λ² E_{ελ²}(v), applying the test to the scaled triples for sufficiently small λ proves failure near the origin for every ε > 0.

## Computing and delaying the obstruction

On a finite network put Q = Σₑ aₑ(dropₑ)² and P = Σₑ bₑ(dropₑ)⁴ with aₑ > 0 and bₑ ≥ 0. Assume each connected component meets the boundary, so the interior Hessian H of Q is constant and positive definite. Let x₀(v) be the quadratic minimizer and g(v) = ∇ₓP(v,x₀(v)), a cubic polynomial vector. Stationarity gives x_ε = x₀ − εH⁻¹g + O(ε²). Expansion around the quadratic minimum yields

$$
E_ε(v)=Q(v,x₀)+εP(v,x₀)-\tfrac12 ε² g^\top H^{-1}g+O(ε³).
$$

For each fixed v the stationary branch is analytic at ε = 0 and agrees with the global minimum for ε ≥ 0 near zero by coercivity and strict convexity. The quadratic coefficient is pairwise by the ordinary Laplacian Schur complement. At first order evaluate the quartics at the harmonic edge drops. At second order the inverse grounded Hessian couples the cubic interior forces. The negative sign describes the change in total energy at each voltage. Pairwise representability instead concerns the coefficient modulo the subspace of pairwise functions, so that sign alone cannot be used as a no-cancellation argument.

For any smooth translation-invariant F, a direct test is to check ∂ᵢ∂ⱼ∂ₖF for every triple of distinct terminals. All these derivatives must vanish for pairwise F, even with arbitrary individual edge functions, by applying three coordinate finite differences before passing to the derivative. Conversely, if they vanish, ∂ᵢ∂ⱼF depends only on vᵢ,vⱼ and by translation invariance only on their difference. Choose fᵢⱼ with fᵢⱼ″ = −∂ᵢ∂ⱼF as a function of that difference. The residual has zero mixed second derivatives. Its Hessian also has zero row sums by translation invariance, so the residual is affine. Its linear part has coefficients summing to zero and can be written as a linear combination of pair differences, and a constant can be absorbed in any pair when there are at least two terminals. This gives a polynomial check on the displayed coefficients and on further coefficients computed by expanding stationarity.

For an explicit cancellation, use three independent hubs each joined to all three terminals, with aₑ=1. At hub i the spoke to terminal i has bₑ=2 and the other two have bₑ=1. Each hub alone contributes S₄+rᵢ⁴ at first order. Its mixed third derivative in the three distinct voltages is (16/9)rᵢ, since the three linear coefficients of rᵢ multiply to 2/27. Hence each hub individually fails the first-order test. With fixed terminal voltages the minimizations add, so the combined coefficient is 4S₄ and the mixed derivatives cancel identically.

The combined second coefficient is −(4/3)T with T = Σᵢ(S₃+rᵢ³)², by the formula with H = 6I. This is symmetric of degree six. Its T values at A and B are respectively 2 and 246, the latter from 5²+5²+14². The same voltage test gives \(\mathcal L(T)=2-33\cdot246/729=-740/81\), so the second coefficient fails. If instead all three hubs double the spoke to terminal 1, the same graph with positive weights has first-order mixed derivative (16/3)r₁ and fails one order earlier. This cancellation example uses independently weighted quartics. The equal-law star result holds with the common edge law in Q06.

A separate structural source of concealment is exact reduction when each connected component of the induced interior graph touches at most two distinct terminals. Conditional on the terminals these components minimize independently. Each minimized contribution is shift invariant and thus constant for one attachment or a function of the lone voltage difference for two attachments. Direct terminal edges are already pairwise. This gives infinite delay under the stated structural condition, including with identical edge laws.

## Precedents and priority limits

- Van der Schaft, Besselink and Huijzer, *Kron Reduction of Nonlinear Networks*, IEEE Control Systems Letters 8 (2024), 556–561. The version of record derives the reduced co-content and its voltage-dependent Hessian Schur complement. Theorem 1 treats acyclic **reduced** graphs under its standing assumptions. Theorem 2 handles cycles with additional integrability conditions (24). The three-spoke star has a reduced triangle because its mixed Hessian entries for i ≠ j are −wᵢwⱼ/Σwₖ with wᵢ = 2+12ε(vᵢ−h)² > 0. Our example illustrates the distinction between a pointwise reduced Laplacian and an independently integrable law for each reduced edge. Cite the version of record, since arXiv v1 states a broader cyclic result. [Published paper](https://pure.rug.nl/ws/portalfiles/portal/1000138950/Kron_Reduction_of_Nonlinear_Networks.pdf) · [Earlier preprint](https://arxiv.org/html/2403.00400v1)
- Will Johnson, *Circular Planar Resistor Networks with Nonlinear and Signed Conductors* (2012), studies recovery of nonlinear conductances from the boundary relation for circular planar networks. Its medial-graph Y–Δ moves and boundary-triangle recovery are part of an inverse problem, with a different conclusion from the perturbative order of pairwise boundary representability studied here. [Primary paper](https://arxiv.org/abs/1203.4045)

Nonlinear elimination and cyclic edge integrability have established precedents. Q06 has a concrete perturbative benchmark and a weighted cancellation example. The classification question that remains is how topology, harmonic extension, and edge laws constrain the first failing order, especially for identical edge laws and for finite delays beyond second order. This check establishes neither such a classification nor priority for the examples.
