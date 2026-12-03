# 2. Stable quadratic forms for limit-cycle bifurcations

**70K05 phase-plane analysis and limit cycles × 19G05 stability for quadratic modules.**

The project would use Witt residues to distinguish what stays unchanged at a planar bifurcation from what changes. The signed number of cycles can stay constant because an attractor and a repeller are born together. Hyperbolic stabilization of two natural quadratic forms distinguishes this cancellation from a genuine absence of cycles.

**Precise object and one-parameter result.** For a real analytic family of planar vector fields near an isolated periodic orbit, let D(u,t)=Π_t(u)−u be the displacement on an oriented transverse interval. Assume D(u,0) has finite positive order m at u=0. Write D=UP by Weierstrass preparation, with P monic of degree m in u and U an analytic unit. Assume P is separable over the fraction field K of B=ℝ{t}, and set A=B[u]/(P). Interpret U and derivatives in A through Weierstrass division. On A_K=A⊗_B K use the two symmetric nondegenerate forms

    q_total(a,b)=Tr_{A_K/K}(ab),
    q_signed(a,b)=Tr_{A_K/K}(ab/D_u).

For every sufficiently small t≠0, the nearby cycles are simple. The signatures at that parameter are respectively the total number N and the difference S of repellers minus attractors. Indeed a simple real root contributes +1 to q_total and the sign of D_u to q_signed. The return map has positive derivative, so these signs give the claimed stability labels. Each conjugate pair yields a real binary form of signature zero. The matrix for Tr_{ℂ/ℝ}(wab) in basis 1,i is twice [[Re w,−Im w],[−Im w,−Re w]], with negative determinant for w≠0. Changing transverse coordinate conjugates the return map, so the multipliers at its fixed points and these generic forms are unchanged up to induced algebra isomorphism.

The second residue ∂_t of a Witt class over K takes a diagonal entry t^k v with unit v to ⟨v(0)⟩ for odd k and to zero for even k. Diagonalize over the fraction field and compare signs on either side of t=0. This gives

    N(t>0)−N(t<0) = 2 sig ∂_t[q_total].
    S(t>0)−S(t<0) = 2 sig ∂_t[q_signed].

The second residue is invariant under hyperbolic stabilization. In fact the signed form always has a unimodular integral model in this setting. In A, let λ(a) extract the coefficient of u^{m−1} in the reduced representative. Lagrange interpolation over a splitting field gives Tr(g/P')=λ(g). Since D_u=UP' in A, the signed form is represented over B by λ(U^{−1}ab). The Gram matrix of λ(ab) in the power basis is anti-triangular with 1 on the antidiagonal, and multiplication by U^{−1} is invertible. Consequently its Witt residue vanishes. The total form can have nonzero residue, which proves that no adding of hyperbolic planes yields a unimodular integral model there.

**Worked specimen.** Take the polynomial vector field
\[
\dot x=-y+x((x^2+y^2-1)^2-t),\qquad
\dot y=x+y((x^2+y^2-1)^2-t).
\]
For \(u=x^2+y^2-1\), the equations are \(\dot u=2(1+u)(u^2-t)\) and \(\dot\theta=1\). The return displacement factors as \(U(u,t)(u^2-t)\) with \(U(0,0)=4\pi\). In the scalar flow for \(\dot u=f(u,t)\), the quantity \(f(u(s),t)\) equals \(f(u(0),t)\exp(\int_0^s f_u(u(v),t)\,dv)\). Integrating gives the displacement at \(s=2\pi\). For \(t>0\) the two radii given by \(u=\pm\sqrt t\) are respectively a repeller at \(+\sqrt t\) and an attractor at \(-\sqrt t\). There are none near \(u=0\) for \(t<0\). The total Gram matrix in \(1,u\) is \(\operatorname{diag}(2,2t)\), with second residue \(\langle 2\rangle\). The signed integral form is hyperbolic over \(B\) because its residue at \(t=0\) is an indefinite binary form and the relevant positive analytic units have square roots. Its second residue is zero. The total form obstructs stable extension and recovers the jump.

**Prior work and scope.** The signature ingredients are classical. The signed form is the one-variable Eisenbud–Levine local-degree pairing, the total form is the Hermite trace form, and the wall crossing uses the classical Witt residue over a discretely valued field. The one-parameter formulas above follow directly from these results. [Eisenbud and Levine, _An algebraic formula for the degree of a C∞ map germ_](https://annals.math.princeton.edu/1977/106-1/p02), [Springer, _Quadratic forms over fields with a discrete valuation_](https://doi.org/10.1016/S1385-7258(55)50050-3).

**Fundable question.** At a center, where D(u,0) vanishes identically, principalize the Bautin ideal of displacement coefficients and divide by a local generator. Can one assemble the two trace classes on the resulting charts into a resolution-independent set of Witt residues with normal directions, and recover the attracting and repelling counts in every nearby chamber in a compact subannulus? Principalization already supports one-parameter detection of cyclicity. The additional requirements are stable gluing of the signed form including the sign of the generator, and explicit treatment of chambers across intersecting discriminant components. [Gavrilov, _Cyclicity of period annuli and principalization of Bautin ideals_](https://arxiv.org/abs/0705.1112).

**First step.** Compute the trace forms on both blow-up charts of a two-parameter radial family with \(\dot u=2(1+u)(a u+b u^3)\). Its Bautin ideal is (a,b), and the ratio chart with normalized polynomial u(u²+a/b) has a multiplicity-three limiting root. Comparing the two signed classes on the overlap should identify how the transition sign interacts with the chamber labels. This would establish a sound chart test before any claim about more complicated Bautin ideals.

**What each seed did.** The phase-plane seed supplied the return map, the stability label as a multiplier sign, and the test oscillator. The quadratic-module seed supplied the actual stabilization operation and an obstruction, the second residue, which persists when hyperbolic summands are added.
