# Three proposals in analysis, analytic geometry, and spacetime geometry

## 2. Reference by continuity and the regularity cost of changing role holders (42B35)

**Philosophical premise.** Sam Cumming distinguishes reading a definite description as referring to an individual from reading it as specifying a role that different individuals can fill. In the discussion of use theories, past applications to an independently identified individual can constrain later reference. This proposal gives independent identification an operational form, namely continuation from an already calibrated Fourier channel. It gives a role a different rule, namely choosing anew by probe gain in each context. The distinction comes from the entry. The continuity and gain rules are choices of model. [*Names*, §2.4](https://plato.stanford.edu/archives/fall2025/entries/names/#MeanNece), [§2.7](https://plato.stanford.edu/archives/fall2025/entries/names/#RefeWithMeanUseTheo)

**Experiment.** Use a context angle \(\theta\in\mathbb R/(2\pi\mathbb Z)\) and signals on \(\mathbb T_x\). Fix a Banach Besov space \(X=B^t_{u,v}(\mathbb T_x)\), with \(1\le u,v\le\infty\). Set

$$
A(x)=\sum_{j\ge1} a_j\cos(4^jx),\qquad
B(x)=\sum_{j\ge1} a_j\sin(4^jx),
$$

where \(a_1>0\) and \((4^{jt}|a_j|)_{j\ge1}\in\ell^v\). The lacunary annuli give the claimed spatial Besov regularity directly by the Littlewood–Paley norm. Each context presents the unordered pair \(\{F_\theta,-F_\theta\}\), where

$$
F_\theta=\cos(\theta/2)A+\sin(\theta/2)B.
$$

The two channels never coincide. Transport the one named at \(\theta=0\) as \(A\). Its continuation is \(F_\theta\), a smooth \(X\)-valued signal on the \(4\pi\) tracking cover. One tour of the context circle interchanges the two channels, so the tracked designation has no continuous single-valued realization on the context circle. Now stipulate instead that the name means the channel with the larger real cosine coefficient at \(4\). It agrees with the initial designation. Away from its ties the selected signal is

$$
R_\theta=\operatorname{sgn}(\cos(\theta/2)) F_\theta.
$$

This signal lives on the \(2\pi\) circle. At \(\pi\) it jumps from \(B\) to \(-B\). An independent sine-coefficient description agrees with the cosine description at \(\theta=\pi/2\) and disagrees at \(\theta=3\pi/2\). This gives a direct substitution test using the same pair of physical channels and two descriptions that coincide in the calibration context.

**Exact regularity test.** For \(1\le p<\infty\), \(1\le q\le\infty\), and \(0<s<1\), use the first-difference norm of \(B^s_{p,q}(\mathbb T_\theta;X)\). On an interval of angular length \(|h|\) the two difference endpoints straddle the switch, and there the norm of the difference tends uniformly to \(2\|B\|_X\). Away from that interval the difference is \(O(|h|)\). Thus

$$
\|R_{\cdot+h}-R\|_{L^p_\theta(X)}\asymp |h|^{1/p}.
$$

It follows that \(R\in B^s_{p,q}\) for \(s<1/p\), and at equality precisely when \(q=\infty\) and the endpoint is within the stated range \(0<s<1\). The same comparison holds on the double cover, where \(F\) has all positive angular smoothness. Taking the two rules on this common domain avoids attributing the regularity loss to changing the measurement domain.

**A continuum of thresholds from smooth probes.** Because the coefficients of \(A,B\) in \(F_\theta\) are independently recovered from low Fourier coefficients, there is a smooth, \(4\pi\)-periodic family \(\lambda_\theta\in X^*\) with \(\lambda_\theta(F_\theta)=1\) and \(\lambda_{\theta+2\pi}=-\lambda_\theta\). For example, use the two normalized coefficient functionals with weights \(\cos(\theta/2),\sin(\theta/2)\). Multiply this by a smooth antiperiodic scalar \(b(\theta)\), so the resulting probe lives on the \(2\pi\) circle. Near one context, on a one-sided interval with local angular coordinate \(h_0>0\), prescribe

$$
b(h_0)=e^{-1/h_0^2}\sin(\pi h_0^{-1/a}),\qquad a>0.
$$

Extend smoothly, with a positive flat function on the other side of \(0\), and with only finitely many additional switches per period. This can be done by truncating the oscillatory formula inside an interval of one fixed sign, then using smooth cutoffs with that sign. The selected channel becomes \(\operatorname{sgn}(b(\theta))F_\theta\). If \(S\) is the positive set of \(b\) on the tracking cover, the first \(N\) positive-side zeroes \(k^{-a}\) contribute at most \(O(N|h|)\) to \(|S\triangle(S-h)|\). The rest lie in a tail of length \(O(N^{-a})\). With \(N\asymp |h|^{-1/(a+1)}\), a fixed small fraction of the first \(N\) zeroes have successive spacings larger than \(2|h|\), giving the matching lower bound \(cN|h|\). Since \(\inf_\theta\|F_\theta\|_X>0\), each switch costs a uniformly positive norm for sufficiently small \(h\), while the non-switch cost is \(O(|h|)\). The same difference test now gives

$$
\|R_{\cdot+h}-R\|_{L^p_\theta(X)}
\asymp |h|^{\alpha/p},\qquad \alpha=\frac{a}{1+a}.
$$

The resulting critical index is \(\alpha/p\), with membership at the endpoint exactly for \(q=\infty\). Smooth measured gains and smooth channel trajectories can therefore generate any threshold in \((0,1/p)\) by changing the rule for which channel a description selects.

**Prior reduction and next question.** The analysis reduces to the classical first-difference norm and the translation modulus of a characteristic function. The contribution here is the channel pair and the controlled switch experiment. A broader primary treatment of characteristic-function regularity, including oscillatory domains, is Yuan, Sickel and Yang. For more than two channels on a higher-dimensional context space, ask when the Besov threshold is determined by the partition of contexts into role holders, with a separate weight for the \(X\)-distance between each pair of competing channels. A useful first case would allow branches to coincide to finite order along some switch strata. The two-channel proof above applies when that distance has a positive lower bound. [Yuan, Sickel and Yang, *Regularity of Characteristic Functions in Besov-Type and Triebel–Lizorkin-Type Spaces*](https://arxiv.org/abs/2411.19153)

## 5. How many explanation domains does a counterfactual menu save? (32K05)

**Philosophical premise.** Vincent C. Müller distinguishes the difficulty an affected person faces in understanding an output from broader problems of accountability and auditing a decision-making process. Wachter, Mittelstadt and Russell argue that useful counterfactuals can tell a person what to change while leaving the decision system internally opaque. Their proposal explicitly allows giving several counterfactuals. In the model below an individual reading requires a valid edit in a neighborhood of the current case. A further, institutional requirement asks the reporter to declare a cover of the case space on which its edit policy varies continuously. Both readings keep the same edits feasible. Continuity, exact feasibility in a synthetic model, and the required menu size are additional mathematical assumptions. [*Ethics of Artificial Intelligence and Robotics*, §2.3](https://plato.stanford.edu/archives/fall2025/entries/ethics-ai/#OpacAISyst), [Wachter, Mittelstadt and Russell, *Counterfactual Explanations Without Opening the Black Box*](https://ssrn.com/abstract=3063289)

**Banach analytic model.** Let \(X=\ell^\infty(\mathbb N,\mathbb C)\), fix \(0<a<1<b\), and let \(p\) be prime. A case \(w\) lies in the open Banach manifold

$$
\mathcal A=\{w\in X:\inf_j |w_j|>a,\ \sup_j |w_j|<b\}.
$$

An edit \(z\) is valid for \(w\) if the holomorphic map \(P(z)=(z_j^p)_j\) returns the target profile \(w\). The edit manifold is given by lower and upper bounds \(a^{1/p}\) and \(b^{1/p}\). Every \(w_0\) has valid edits, and the derivative of \(P\) over the edit manifold has uniformly bounded inverse, with bound \(1/(p a^{(p-1)/p})\). For any \(z_0\) over \(w_0\), the formula

$$
s(w)=z_0\big(1+(w-w_0)/w_0\big)^{1/p}
$$

defines an analytic branch on \(B(w_0,a)\cap\mathcal A\), using the principal root and coordinate operations in the Banach algebra. Different roots of a case have uniform sup-norm separation at least \(2a^{1/p}\sin(\pi/p)\), and coordinate multiplication by \(p\)-th roots of unity gives all branches. Thus \(P\) is a covering and each individual case permits even a uniformly conditioned local report.

**Finite-phase restrictions.** Let \(\mathcal A_n\) have its first \(n\) coordinates variable in the annulus and fix the remaining cases and edits at \(1\). It retracts radially to \(T^n\); the edit covering there is the product of the \(p\)-fold circle covers, with a monodromy group \(G=\mathbb F_p^n\) acting regularly on each fiber. A reporting domain is an open set on which the system continuously reports an unordered set of exactly \(k\) distinct valid edits, for \(1\le k\le p^n\). Continuity means continuity as a section of the covering whose fiber consists of \(k\)-subsets of \(G\). Its sections are locally unordered collections of analytic branches. Let \(M_p(n,k)\) be the least number of reporting domains covering \(\mathcal A_n\). Restriction to, and radial extension from, \(T^n\) give the same number.

For any connected component \(U\) of a domain, let \(H_U\le G\) be its monodromy image. Every orbit under \(H_U\) in a fiber has size \(p^{\dim H_U}\). A menu exists on \(U\) exactly when \(p^{\dim H_U}\) divides \(k\), since continuation of a subset is single-valued exactly when it is invariant under all the loops based in \(U\). Put \(r=v_p(k)\). This gives

$$
\left\lfloor\frac{n}{r+1}\right\rfloor+1
\ \le\ M_p(n,k)\ \le\ n-r+1.
$$

For the lower bound, on each component the restriction of the \(n\)-dimensional coordinate subspace of \(H^1(T^n;\mathbb F_p)\) has rank at most \(r\), as it is determined by \(H_U\). The restriction of every product of \(r+1\) coordinate classes vanishes. The product factors through an exterior power even for \(p=2\), since it comes from the exterior algebra of the torus. If \(q\) domains cover the torus and \(q(r+1)\le n\), choose \(q\) degree-\((r+1)\) products with disjoint coordinate supports. For the \(i\)-th product take a lift to cohomology relative to the \(i\)-th domain. Their product then comes from the cohomology relative to the full torus, hence vanishes. This contradicts the nonzero product of the \(q(r+1)\) distinct coordinate classes.

For the upper bound, leave \(r\) coordinates free and choose roots in the other \(n-r\) coordinates. Use \(n-r+1\) distinct rays as common branch cuts for those coordinates. At each case at most \(n-r\) cuts are hit. Each domain therefore has one consistent basic root tuple for the restricted coordinates and can keep \(k/p^r\) specified rotations of that tuple, using all \(p^r\) roots of the free coordinates for each. In particular, one edit needs \(n+1\) domains, while one domain requires a menu of all \(p^n\) edits. For \(p=2,n=3\), menus with 2 distinct choices save one domain over a singleton (three domains versus four), menus with 4 choices save two, and 8 choices save three.

**Two-domain obstruction for arbitrary menus.** The example \(n=3,k=2\) is exact by the following sharper result. If two domains suffice then \(n\le r+1\). Indeed, put \(Y={G\choose k}\), with \(G\) acting by translation. The two sections and a partition of unity on the base give a \(G\)-equivariant map from the root torus \(\mathbb R^n/p\mathbb Z^n\) into the graph \(Y*Y\). Each section supplies a label in one vertex class where its weight is positive. Lifting to the universal covering tree of the graph on \(\mathbb R^n\) gives an action of \(\mathbb Z^n\) on that tree. For \(u\in\mathbb Z^n\), take the lift of translation by \(u\bmod p\) on \(Y*Y\) that intertwines the lifted map with translation by \(u\) on \(\mathbb R^n\). Such a lift exists by choosing its value at one image point, and uniqueness gives the group law. The action preserves the vertex classes.

If all elements are elliptic, the finitely generated commuting group fixes a vertex. One proof uses nearest-point projection to an invariant subtree. At each induction step the next commuting elliptic generator preserves the common fixed subtree of the earlier generators, and projection of one of its fixed vertices gives a fixed vertex in that subtree. The image of \(\mathbb Z^n\) in \(G\) then stabilizes a menu, of stabilizer rank at most \(r\). If some element translates on an axis, all the others preserve that unique axis and act on it by translations since they commute with a nonzero translation. The homomorphism to the axis translation group has cyclic image, and its kernel fixes vertices and therefore has image of rank at most \(r\) in \(G\). Reduction modulo \(p\) is surjective, giving \(n\le r+1\). This proves \(M_p(n,k)=3\) when \(r=n-2\), since the common-cut upper bound gives three. [Rosendal, *Completely Metrisable Groups Acting on Trees*](https://homepages.math.uic.edu/~rosendal/PapersWebsite/GroupsActingOnTrees.pdf)

**An exact comparison under a declared equivalence.** Suppose an institution declares a rank-\(r\) deck subgroup \(H\le G\), and each allowed menu consists of one whole orbit under \(H\). This makes a menu a section of the quotient covering with fiber \(G/H\). Every one of the \(n-r\) independent classes corresponding to \(G/H\) vanishes on each reporting domain, and their product is nonzero, so there must be at least \(n-r+1\) domains. A basis adapted to \(H\) can be obtained from integral torus coordinates by elementary unimodular operations modulo \(p\). Equivalently, Smith normal form on the lattice above \(H\) represents the quotient covering as \(n-r\) factors of degree \(p\) and \(r\) trivial factors. The common-cut construction realizes the lower bound. This policy gives the exact curve \(q=n-r+1\) for \(k=p^r\). It is a testable consequence of the chosen meaning of a menu, since unrestricted menus may use a different subgroup on each domain component.

**Uniformity and robustness.** The finite tori of arbitrarily large dimension sit in the Banach case space. A finite open atlas with uniformly bounded finite menu size \(K\) cannot cover it. This stays true if the menu sizes vary by chart or component: on finite-phase restriction the monodromy acts freely on the edit fiber, even with the tail edits now allowed to range over all roots, so every component still has rank at most \(\lfloor\log_p K\rfloor\). For a single continuous approximate report satisfying \(\|(s(w)^p-w)/w\|_\infty<1\), multiply \(s(w)\) by the principal root \((w/s(w)^p)^{1/p}\) to obtain an exact report. The ratio belongs coordinatewise to the open right half-plane and has uniformly bounded inverse locally, so the correction is continuous and is holomorphic where the original report is holomorphic. Thus the singleton obstruction also holds for all such approximate reports. At relative tolerance \(1\) a global zero edit achieves the bound if arbitrary proposals in \(X\) can be reported.

**Prior reduction and next question.** These are classical genus questions for coverings. A menu turns the original cover into the associated \(k\)-subset cover and can change its genus. Burda's theorem characterizes the least dimension of a space that can induce a given torus covering. His example in §5.4 treats products of the degree-three circle cover. Inducing dimension and the number of domains supporting a menu are different invariants. McMullen's Theorem 2.1 for torus covers controls multiplicity by integral homology ranks of intersections. A subgroup of \(\mathbb Z^n\) can have full integral rank and zero image modulo \(p\), so its hypothesis does not supply the bounds above. The concrete next target is \(M_p(4,p)\), for which the arguments give \(3\le M_p(4,p)\le4\). Can an unrestricted menu that varies its rank-one stabilizer across chart components support a three-domain atlas? The equivalent formulation asks for a \(G\)-equivariant map from the root torus to the join of three copies of \(Y\). [Schwarz, *The Genus of a Fiber Space*](https://www.mathnet.ru/eng/mmo120), [Burda, *Coverings over Tori and Topological Approach to Klein’s Resolvent Problem*, §5.4 and Theorem 7](https://arxiv.org/abs/1107.3444), [McMullen, *Minkowski’s Conjecture, Well-Rounded Lattices and Topological Dimension*, Theorem 2.1](https://people.math.harvard.edu/~ctm/home/text/class/harvard/101/22/html/www/papers/home/text/papers/mink/mink.pdf)

## 8. Inferring spacetime geometry from constituencies at one threshold (51P05)

**Philosophical premise.** Jonathan Kuyper's exposition distinguishes inclusion based on being subjected to a rule from inclusion based on being significantly affected by its effects. Their WTO example has indirect effects reaching outside the jurisdiction of the rule. This proposal gives both principles binary constituency records for the same family of spacetime probes. A jurisdiction is assigned independently of the metric. Significant effect is idealized as future time separation at least one fixed calibrated \(\tau>0\). For instance, a candidate exposure is deemed eligible when some future-directed route from the intervention to the exposure has proper duration at least \(\tau\). This is a stipulated measurement model of significance and makes no claim that actual physical responses or political interests follow a proper-time test. [*Global Democracy*, §1.2](https://plato.stanford.edu/archives/fall2025/entries/global-democracy/#GloDemDef), [Goodin, *Enfranchising All Affected Interests, and Its Alternatives*](https://doi.org/10.1111/j.1088-4963.2007.00098.x)

**The same records under two premises.** Index interventions and prospective constituency members by events. For a law at \(u\), a simple jurisdictional record consists of the events in \(u\)'s assigned half-space \(x^1<0\) or \(x^1\ge0\). This record is identical for the continuum of metrics \(-dt^2+c^2\sum_i (dx^i)^2\), \(c>0\), on a fixed event set. For affectedness set

$$
F_\tau(u)=\{v:d_g(u,v)\ge \tau\},
$$

where \(d_g\) is the future Lorentzian time separation. In \(d\)-dimensional Minkowski space, \(d\ge3\), the binary records determine the full time-oriented metric up to affine isometry, even when the affine structure has been withheld. To see this, write \(F_\tau(u)=u+K_\tau\). In standard units the set \(K_\tau\) is the epigraph of \(\sqrt{\tau^2+\|x\|^2}\). Its recession cone is the closed future causal cone \(C\): the epigraph boundary is 1-Lipschitz, and spatial rays parallel to the translation direction have asymptotic slope 1. A vector \(w\) has \(K_\tau+w\subseteq K_\tau\) exactly when it belongs to that recession cone. Translation by nonnegative integers follows by iteration, and closure and convexity give all nonnegative scalars. Consequently \(F_\tau(v)\subseteq F_\tau(u)\) precisely when \(u\le v\). Zeeman’s causal-order theorem recovers the affine Poincaré geometry up to dilation, and dilating by \(\lambda\ne1\) changes the calibrated threshold membership, so only isometries survive. If the threshold value itself is unknown, its unknown common scale and the metric scale cannot be distinguished by membership. [Zeeman, *Causality Implies the Lorentz Group*](https://doi.org/10.1063/1.1704140)

**What exactly fails on curved products.** Let \(N\) be a proper geodesic metric space. This includes a connected complete Riemannian manifold with its intrinsic distance, by Hopf–Rinow. On \(\mathbb R\times N\) use the ultrastatic relations, writing \(f(r)=\sqrt{\tau^2+r^2}\),

$$
(t,x)\le(s,y)\iff s-t\ge d_N(x,y),\qquad
F_\tau(t,x)=\{(v,z):v-t\ge f(d_N(x,z))\}.
$$

For Riemannian \(N\) the formula comes from the Lorentzian product metric \(-dt^2+h\). Concavity of \(\sqrt{1-v^2}\) bounds the proper duration of a causal path in terms of its average spatial speed, which is at least the spatial distance divided by the time difference. A constant-speed minimizing spatial geodesic attains the bound. The incidence rule yields the exact inclusion criterion

$$
F_\tau(s,y)\subseteq F_\tau(t,x)
\quad\Longleftrightarrow\quad
s-t\ge D_\tau(x,y),
\qquad D_\tau(x,y)=\sup_{z\in N}\big[f(d_N(x,z))-f(d_N(y,z))\big].
$$

For \(x\ne y\), \(D_\tau(x,y)=d_N(x,y)\) **if and only if there exists a minimizing ray from \(x\) passing through \(y\)**. This is an oriented criterion, with the ray extending past the later event's spatial position \(y\). Write \(D=d_N(x,y)>0\). The triangle inequality and \(f'\le1\) give the upper bound \(D\). For the forward construction take \(z\) at distance \(R\) beyond \(y\) on such a ray. Then \(f(D+R)-f(R)\to D\) as \(R\to\infty\).

For the converse take \(z_j\) approaching the supremum. Put \(R_j=d_N(y,z_j)\). Bounded \(R_j\) on a subsequence would bound all relevant radii and force \(f'\le c<1\), a contradiction. Thus \(R_j\to\infty\), and the triangle and Lipschitz inequalities force

$$
\epsilon_j=D+R_j-d_N(x,z_j)\longrightarrow0.
$$

Parametrize minimizing segments from \(y\) to \(z_j\) by arclength. Properness and a diagonal Arzelà–Ascoli subsequence yield a minimizing limit ray \(\gamma\) from \(y\). For any fixed \(u\ge0\), a point \(z'_j\) at time \(u\) on the segment satisfies \(D+u-\epsilon_j\le d_N(x,z'_j)\le D+u\). Hence \(d_N(x,\gamma(u))=D+u\) for every \(u\). Concatenating any minimizing segment from \(x\) to \(y\) with \(\gamma\) gives the required ray. This proves the equivalence with actual ray extension, even when an escaping sequence only approaches the supremum.

For a compact \(N\), \(f'\) is uniformly below one on the realized radii, so any distinct spatial pair gives a strict gap. For antipodes \(x,y\) on a circle of diameter \(1\) and \(\tau=1\), the supremum is exactly \(\sqrt2-1\). This is the universal bound from the range of \(f\) on \([0,1]\), and \(z=y\) attains it. Thus \(F_\tau(1/2,y)\subseteq F_\tau(0,x)\) even though \((0,x)\not\le(1/2,y)\). On \(\mathbb R^m\), each segment extends through its endpoint into a ray, so nesting agrees with causality. With a declared product clock the full threshold relation still recovers \(d_N\) on any product, by reading off the onset time \(f(d_N(x,z))\) and applying \(f^{-1}\).

**Prior reduction and next question.** Metric constructions such as null distance encode causal structure using a time function and real-valued data. Here the new datum is one threshold of proper time and a family of yes/no lists. The flat theorem reduces to classical causal rigidity. The product calculation isolates a geometric obstruction to the simpler order-by-inclusion procedure. The next question asks whether the threshold lists alone, without a declared clock, determine the full ultrastatic geometry on products with compact connected spatial factor of positive dimension. One can work first with flat cylinders and allow a reconstruction method to use simultaneous rows and columns, since the nesting test already fails there. [Sormani and Vega, *Null Distance on a Spacetime*](https://arxiv.org/abs/1508.00531), [Sakovich and Sormani, *The Null Distance Encodes Causality*](https://arxiv.org/abs/2208.01975)
