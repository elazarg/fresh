# Five mathematics proposals

## 1. Linking in a stratified Stokes response

*76D50 Stratification effects in viscous fluids × 57K10 Knot theory. Brief B.*

Let \(K_1,K_2\) be oriented disjoint smooth closed curves in \(\mathbb R^3\), with tangent vector measures \(T_1,T_2\) of unit line strength. Set \(J_i=\rho_\epsilon*T_i\), where \(\rho_\epsilon\) is a smooth probability density supported in the \(\epsilon\)-ball and \(2\epsilon<\operatorname{dist}(K_1,K_2)\). For source \(J_i\), use the decaying steady viscous-diffusive Boussinesq response
\[
-\nu\Delta u_i+\nabla p_i-b_i e_z=J_i,\qquad
-\kappa\Delta b_i+N^2(u_i)_z=0,\qquad \nabla\cdot u_i=0.
\]
Here \(\nu,\kappa>0\) and \(N^2\ge0\). Define the symmetrized measurement
\[
 B_\lambda(J_1,J_2)=\frac{\nu}{2}\int_{\mathbb R^3}
    (J_1\cdot\operatorname{curl}u_2+J_2\cdot\operatorname{curl}u_1)\,dx,
 \qquad \lambda=\frac{N^2}{\nu\kappa}.
\]
The definition extends bilinearly to sums of regularized currents.

**Result.** For fixed smooth disjoint tubes, \(B_0=\operatorname{lk}(K_1,K_2)\) and \(\lim_{\lambda\to\infty}B_\lambda=\tfrac12\operatorname{lk}(K_1,K_2)\). Simultaneous dilation by \(L\) of the curves and mollifier widths gives \(B_\lambda(LK_1,LK_2;L\epsilon)=B_{L^4\lambda}(K_1,K_2;\epsilon)\), with the mollifier profile fixed. This compares the physical size of the fixture to the length \(\ell_s=\lambda^{-1/4}\). At every fixed \(\lambda>0\), every real response is attained by a smooth two-component unlink whose components share a positive mollifier width, allowed to depend on the fixture. Both stratification endpoint values for each such pair are zero, so the response need not be monotone in stratification.

**Fourier proof.** With \(\widehat f(k)=\int e^{-ik\cdot x}f(x)\,dx\), let \(P_k\) be projection onto \(k^\perp\). Eliminating buoyancy gives the positive transverse operator \(\nu|k|^2I+N^2(P_ke_z)(P_ke_z)^{\mathsf T}/(\kappa|k|^2)\). The velocity multiplier is \((P_t+wP_p)/(\nu|k|^2)\) where \(P_p\) projects onto \(P_k e_z\), \(P_t\) onto the orthogonal line in \(k^\perp\), and
\[
 w=\frac{|k|^4}{|k|^4+\lambda\sin^2\theta},
\]
with \(\theta\) the angle between \(k\) and the vertical. Ignore the vertical axis, which has measure zero. Curl is self-adjoint and swaps the two transverse lines, giving
\[
 B_\lambda=(2\pi)^{-3}\int
 \overline{\widehat J_1(k)}\cdot\frac{1+w}2
 \frac{ik\times\widehat J_2(k)}{|k|^2}\,dk.
\]
The integrand has a common integrable majorant by smoothness and the order \(-1\) of inverse curl. Dominated convergence gives the two limits. At \(\lambda=0\), the kernel \(\operatorname{curl}(-\Delta)^{-1}\) gives the Gauss numerator \((\tau_1\times\tau_2)\cdot(x_1-x_2)\) and denominator \(4\pi|x_1-x_2|^3\). Convolution averages the Gauss integral over independent translations. Every translated pair stays disjoint along the straight translation isotopy, giving exact normalization at positive width. Dilation sends \(J_i\) to \(L^{-2}J_i(\cdot/L)\), so the change of Fourier variables \(q=Lk\) cancels all scale factors except \(\lambda\mapsto L^4\lambda\).

**Unlink construction.** The multiplier of the correction \(B_\lambda-B_0\) is bounded in norm by \(\tfrac12\min(|k|^{-1},\lambda|k|^{-5})\). It is integrable in three dimensions, so its spatial kernel \(C_\lambda\) is bounded, continuous and tends to zero at infinity. For bare disjoint currents define the readout by their Gauss linking plus \(\iint dT_1(x)\cdot C_\lambda(x-y)\,dT_2(y)\). The mollified readout is the mean of this bare pairing under independent translations of the two curves by the mollifier densities. This follows from convolution and exact Gauss normalization. In particular the mollified readout tends to the bare readout as the widths tend to zero at fixed \(\lambda\).

Choose smooth closures of the standard pure two-strand braids \(\sigma_1^{2}\) and \(\sigma_1^{-2}\), with linking \(+1\) and \(-1\). Their cross sections have the same lanes. In each slab with axial coordinate \(x\), both forward strands run from left to right inside a central cylinder. Each color uses one forward lane at transverse port \((\pm1,0)\), an exterior return lane at \((\pm3,0)\) of the same sign, and facing caps connecting these ports. Choose reference mollifiers narrow relative to the curve clearance. At the chosen fixed \(\lambda>0\), a suitably small dilation of the positive pair and its widths has readout \(>7/8\). A suitably large dilation of the negative pair and its widths has readout \(>-5/8\). The averaging identity selects individually translated bare examples satisfying those same one-sided inequalities. These tiny translations can be realized by cutting off rigid translations inside the components' disjoint tubular neighborhoods. The resulting ambient diffeomorphisms can carry any bands attached to the original curves.

Take \(n\) copies of each fixture, alternately placed in widely separated \(x\)-slabs. The cross-fixture Gauss terms vanish. The cross-fixture corrections tend to zero with separation since \(C_\lambda\) tends to zero and all current masses are fixed for this finite list. Choose separation so the total cross terms have magnitude \(<n/16\). The pairing of the resulting two unions is \(>3n/16\).

Across each slab gap, put disjoint untwisted strips between the facing caps of matching colors. The facing caps have opposite orientations, forward to return on the right face of one slab and return to forward on the left face of the next. Surgery along the strips splices forwards to forwards and returns to returns. One can see this by widening each strip in the cap direction up to its forward and return lane endpoints. The four lanes across each gap can keep fixed distinct transverse positions up to a positive interpolation of the two dilation factors. Thus the strips carry no braid between consecutive slabs, and the fused curves form the closure of \((\sigma_1^2\sigma_1^{-2})^n=1\), the two-component unlink. Carry the strips by the small supported translations for the selected bare fixtures. The ambient diffeomorphisms transport the surgery result unchanged.

As the strip widths tend to zero, their opposing long sides cancel as currents and the removed arcs have lengths tending to zero. The fused currents converge weakly to the unions on a fixed compact set with bounded masses. The \(C_\lambda\) pairings converge as well, by approximation of their continuous kernel by finite sums of products of continuous functions on that compact set. The linking term stays zero. Take positive sufficiently narrow strip widths, then a sufficiently small common positive mollifier width, to retain readout \(>n/9\). This proves unboundedness at the fixed strength. Continuous dilation of any one such unlink, including its width, brings the readout to zero in the small-size limit. The intermediate value theorem gives every positive real value. Reversing one orientation gives negative values. Two coaxial circles in distinct horizontal planes with radial mollifiers have readout zero. Reflection in a vertical plane through their axis reverses both currents and changes the sign of the Fourier pairing.

**Nearest reduction and next test.** The Green operator is the stratlet, and \(B_0\) is classical mutual helicity. At zero linking the correction yields \(|B_\lambda|\le C\lambda^{1/2}\ell_1\ell_2\) with filament lengths \(\ell_i\), because the radial integral of \(\min(|k|^{-1},\lambda|k|^{-5})\) scales as \(\lambda^{1/2}\). What is the sharp normalized coefficient for unlinks? A first tractable optimization uses the two core circles of a split link, translated and tilted relative to gravity. [Ardekani and Stocker, *Stratlets*](https://stockerlab.ethz.ch/wp-content/uploads/2014/03/27.-Ardekani-Stocker_PRL2010.pdf), [Moffatt, *The degree of knottedness of tangled vortex lines*](https://doi.org/10.1017/S0022112069000991).

## 2. Isometric minimal surfaces with different heat drift

*35B99 Other qualitative properties of solutions of PDEs × 53B25 Local submanifolds. Brief A.*

Compare the catenoid \(X(v,\theta)=(\cosh v\cos\theta,\cosh v\sin\theta,v)\) and helicoid \(Y(v,\theta)=(\sinh v\cos\theta,\sinh v\sin\theta,\theta)\) near parameter \((0,0)\). Both are minimal and induce \(\cosh^2 v(dv^2+d\theta^2)\). Extend the local oriented signed distance \(d\) smoothly with compact support and heat it once by \(u(t)=e^{t\Delta}d\). With unit waist radius and diffusivity the catenoid's nearby zero moves inward by \(16t^3/3+O(t^4)\) at the waist. The helicoid's zero at the corresponding point has zero displacement to every algebraic order. A half-turn about the ruling through the point preserves the helicoid and reverses the signed distance. With an invariant cutoff, the initial data are odd under the half-turn and heat preserves the zero at that point exactly. A different extension changes the local heat solution by an exponentially small term.

**Calculation.** On a smooth oriented minimal surface take \(A=Dn\) tangentially and \(K=\det A\). Use the parallel metrics \(g_s=g((I+sA)\cdot,(I+sA)\cdot)\) in coordinates \(y+s n(y)\). The Laplacian is
\[
 \Delta=\partial_s^2+h_s\partial_s+\Delta_{g_s},\qquad
 h_s=\Delta d=\frac{2Ks}{1+Ks^2}=2Ks-2K^2s^3+O(s^5).
\]
The first variation of \(\Delta_{g_s}\) is \(D=-2\operatorname{div}(A\nabla\,\cdot)\), since \(\operatorname{tr}A=0\). It follows that
\[
 \Delta^2d=s(2\Delta_g K-8K^2)+2s^2 DK+O(s^3),\qquad
 \Delta^3d|_{s=0}=4DK=-8\langle A,\nabla^2K\rangle
\]
by \(\operatorname{div}A=0\) from Codazzi. The initial normal derivative is one. The heat Taylor expansion and implicit function theorem give displacement \(\tfrac43\langle A,\nabla^2K\rangle t^3+O(t^4)\). At the waist the radial outward normal gives axial and azimuthal eigenvalues \(-1,+1\), and \(K=-\operatorname{sech}^4 v\) has Hessian eigenvalues \(4,0\) in those directions.

**Nearest reduction and next test.** Signed-distance diffusion and redistancing are established, and the helicoid symmetry also appears in stationary heat problems with indicator initial data. The cubic jet detects the extrinsic distinction. Its identical vanishing is \(\operatorname{div}(A\nabla K)=0\) by Codazzi. This is precisely the known rigidity condition that Bisterzo and Savo derive from indicator-data heat flow, and their §6 reduces it locally to planes and helicoids. Their Theorem 5.4 also gives the related parallel-surface Laplacian derivative. For a minimal hypersurface in \(\mathbb R^4\) the quadratic displacement is \(-\operatorname{tr}(A^3)t^2\), by the \(s^2\) term of \(\Delta d\) in parallel coordinates. Its vanishing forces the principal curvatures to have the form \(\kappa,-\kappa,0\). Classify these rank-two patches when the cubic defect also vanishes. Test the same parallel-metric computation on helicoid products and the cone over the Clifford torus. [Esedoğlu, Ruuth and Tsai, *Diffusion generated motion using signed distance functions*](https://websites.umich.edu/~esedoglu/Papers_Preprints/esedoglu_ruuth_tsai_2009.pdf), [Magnanini, Prajapat and Sakaguchi, *Stationary isothermic surfaces and uniformly dense domains*](https://flore.unifi.it/handle/2158/214138), [Bisterzo and Savo, *Rigidity of an overdetermined heat equation and minimal helicoids in space-forms*](https://arxiv.org/html/2507.08389v1).

## 3. An outage polynomial for pooling local reserves

*05C90 Applications of graph theory × 05C31 Graph polynomials. Brief B.*

A vertex carries an integer net demand \(w_v\), with negatives denoting spare supply. Edges survive independently with probabilities \(p_e\). Each network island freely pools its supply against its demand. For surviving set \(F\), let \(L(F)=\sum_C(\sum_{v\in C}w_v)_+\) over its components. Define \(Z_G(x)=\mathbb E x^{L(F)}\), whose derivatives at \(1\) give factorial loss moments. A Whitney twist swaps the two terminals of one side of a two-vertex gluing and preserves the cycle matroid. Give the terminals zero weight.

**First exact result.** Couple the surviving edges before and after the twist. If either side connects its own terminals, the losses agree. Otherwise let \(a,b\) and \(c,d\) be the four terminal-component demands. The excess of straight over crossed loss is
\[
 (a+c)_++(b+d)_+-(a+d)_+-(b+c)_+.
\]
For \(a\ge b\) and \(c\ge d\) this is the length of \([b,a]\cap[-c,-d]\), by integrating \(\mathbf 1_{s>-c}-\mathbf 1_{s>-d}\) over \([b,a]\). Reversing one terminal ranking reverses the sign. Thus consistent rankings give a stochastic ordering by a pointwise coupling for arbitrary edge probabilities.

Glue two copies of the four-vertex path with weights \(0,+1,-1,0\) along the terminals. Both underlying graphs are six-cycles. Each side's first terminal demand is at least the second's whenever disconnected, and there is no excess unless both middle edges fail. Given those failures, the overlap contributes one unit for each choice of one positive terminal and the opposite-side negative terminal whose outer edges both survive. For common survival probability \(p\), the straight gluing has mean loss exceeding the crossed gluing by exactly \(2p^2(1-p)^2\).

**Nearest reduction and next test.** The \(V\)-polynomial specializes to this loss distribution using component variable \(x_m=x^{m_+}\), edge weight \(p_e/(1-p_e)\) and normalization \(\prod_e(1-p_e)\), with \(p_e=1\) obtained by continuity. Contraction adds vertex weights. For three terminals, can the vectors of terminal demands and the induced terminal partitions give a samplewise best permutation by pairwise exchanges? Test first with two three-terminal trees and minimal counterexamples to applying the two-terminal rule independently. [Ellis-Monaghan and Moffatt, *The Tutte-Potts connection in the presence of an external magnetic field*](https://arxiv.org/abs/1005.5470), [Fomin and Golovach, *Kernelization of Whitney Switches*](https://arxiv.org/abs/2006.13684).

## 4. A countable hypergraph space whose local character is the continuum

*54D70 Base properties of topological spaces × 05C65 Hypergraphs. Brief A.*

Let \(V\) be the union of disjoint finite blocks \(B_n\) of size \(2^n\), with a hyperedge on each triple in a block. Write \(\chi(F)\) for the weak chromatic number of the induced hypergraph on \(F\), where each hyperedge must use at least two colors. Finite-colorable sets form an ideal \(\mathcal I\), by using disjoint palettes after partitioning a union. Make \(V\) discrete and add a point \(\infty\) with neighborhoods \(\{\infty\}\cup(V\setminus F)\) for \(F\in\mathcal I\).

**First exact result.** For any \(A\subseteq V\) with \(\infty\in\overline A\), the character at \(\infty\) in \(A\cup\{\infty\}\) is \(2^{\aleph_0}\) and no sequence from \(A\) converges there. Indeed \(\chi(F)=\sup_n\lceil |F\cap B_n|/2\rceil\). Thus closure at \(\infty\) means unbounded section sizes, and a local base is a cofinal family of bounded-section sets. Any infinite set of sequence values has an independent selector from infinitely many blocks, which a neighborhood can omit. Finite value ranges can also be omitted. For the character lower bound choose distinct blocks with at least \(2^j\) available elements in \(A\) and label these by the binary words of length \(j\). Each infinite binary branch defines one selector using its prefixes. A set of width \(k\) contains at most \(k\) full branch selectors, since any \(k+1\) branches eventually have distinct prefixes. Cofinality therefore needs continuum many sets, which also suffices on a countable ground set.

**Nearest reduction and next test.** This is the classical \(\mathcal{ED}_{\rm fin}\) bounded-section ideal restricted to the chosen block sizes. Does the character stay continuum if the blocks are the successive Mycielski graphs starting from a single edge, so that block chromatic numbers grow but all blocks are triangle-free? The no-sequence proof still applies. Seek a replacement for branch selectors using finitely colorable witnesses whose unions force larger chromatic numbers as the number of distinct branches grows. [Hrušák, Meza-Alcántara and Minami, *Pair-splitting, pair-reaping and cardinal invariants of \(F_\sigma\)-ideals*, §3](https://matmor.unam.mx/~michael/preprints_files/pair-splitting_pair-reaping.pdf).

## 5. An HJB switching front under variance-preserving jump refinement

*35Q90 PDEs in connection with mathematical programming × 60J76 Jump processes on general state spaces. Brief B.*

A controller at a real state chooses jump length \(h\in\{a,b\}\), \(0<a<b\). Jumps are symmetric \(\pm h\) at total rate \(h^{-2}\). Each action has zero local drift and unit local variance rate. The time-to-go value for terminal payoff \(f(x)=x_+\) solves
\[
 \partial_t V=\max\{L_aV,L_bV\},\qquad
 L_h F(x)=\frac{F(x+h)+F(x-h)-2F(x)}{2h^2},\qquad V(0)=f .
\]
Define the switching front by the zero of \(\Gamma=L_aV-L_bV\) near its positive transverse zero at \(t=0\). Refinement changes \(a\) to \(a/2\) and quadruples its rate, preserving local drift and variance.

**First exact test.** The positive front starts at \(x_0=ab/(a+b)\). For \((a,b)=(1,2)\) it is \(2/3+(5/36)t+O(t^2)\). Refining to \((1/2,2)\) changes it to \(2/5+(179/300)t+O(t^2)\). Near the front the finer action is optimal below it and the coarser action above it.

Let \(g=\max(L_af,L_bf)\). The tent profile \(L_h f=(h-|x|)_+/(2h^2)\) gives the crossing and the slope \(-m\), with \(m=1/(2a^2)-1/(2b^2)\). The equation on \(f+C_b(\mathbb R)\) has a Lipschitz right-hand side in the bounded correction, giving \(V=f+tg+O(t^2)\). The value interpretation follows from verification by the maximizing feedback for bounded jump rates. Coupling controls under a common initial translation gives \(\operatorname{Lip}V\le1\), and integration gives \(\operatorname{Lip}(V-f)=O(t)\). This makes the front locally unique and transverse for small \(t\). Expanding the gap gives \(x_\ast(t)=x_0+t(L_a-L_b)g(x_0)/m+O(t^2)\). The two generator gaps on \(g\) at the crossing are \(5/96\) and \(179/160\).

**Exact short-time ties beyond the front.** For \((a,b)=(1,2)\), the operators commute, so \(\partial_t\Gamma=L_1\Gamma_++L_2\min(\Gamma,0)\). Fix \(0<r<2/3\) and write \(G_j(t)=\Gamma(t,r+j)\). For a short interval \(G_0>0\) and \(G_1<0\) by the initial tent profile. On \(j\ge2\) all \(G_j(0)=0\). The positive-part maximum principle prevents positive values on this ray: whenever \(G_j\ge0\), the derivative of its positive part is bounded above by the supremum of the positive parts on the ray, since the boundary positive part at \(j=1\) vanishes and the \(L_2\) off-diagonal terms are nonpositive. Grönwall gives \(G_j\le0\) throughout the ray. The even subray then follows the homogeneous \(L_2\) equation with zero initial values and zero boundary datum \(\min(G_0,0)=0\), so \(G_{2j}=0\) for every \(j\ge1\). In particular both policies are exactly tied at \(2+r\) for small positive times.

**Nearest reduction and next test.** This is a bounded-rate jump-Markov HJB equation. Both generators agree on polynomials through degree two. For \((a,b)=(1,2)\), does the positive front remain the only strict sign change at every finite horizon? The lattice evolution above gives a direct way to test whether the ray stays tied after its inner boundary changes sign, and whether this produces any additional strict switches. [Confortola and Fuhrman, *Backward stochastic differential equations associated to jump Markov processes and applications*](https://arxiv.org/abs/1302.0679).
