# Four paired research proposals

## #3 · 57R95 × 14M35 · Exact Lagrangian representatives in a relative character variety

For \(t\in\mathbb C\setminus\{-2,2\}\), let
\[
X_t=\{x^2+y^2+z^2-xyz-2=t\}\subset\mathbb C^3.
\]
This is the one-holed torus \(\mathrm{SL}_2(\mathbb C)\) character surface with boundary trace \(t\). Use its standard exact affine symplectic structure. For which nonzero integers \(k\) does \(k\delta\) have a closed connected orientable embedded exact Lagrangian representative, where \(\delta\) generates the radical of the integral intersection form? The first case beyond known primitive representatives is \(2\delta\).

Goldman and Neumann compute \(H_2(X_t;\mathbb Z)\cong\mathbb Z^5\) with four outer vanishing spheres \(e_i\) and one central sphere \(c\), all of square \(-2\), with \(e_i\cdot c=1\) and \(e_i\cdot e_j=0\) for \(i\ne j\). In coordinates \((a_1,\ldots,a_4,b)\) the intersection form has square \(-2\sum_i(a_i-b/2)^2\) and \(\delta=(1,1,1,1,2)\). The Lagrangian normal bundle gives \(v^2=2g-2\) for an oriented embedded Lagrangian of genus \(g\). Hence radical representatives are tori, and the sole possible negative square is \(-2\), represented by spheres. [Goldman–Neumann, §§1 and 3](https://arxiv.org/abs/math/0402039).

Every square \(-2\) class admits an exact Lagrangian sphere. Use exact vanishing spheres and Dehn twists, which act by the corresponding integral reflections. The outer reflections send \(a_i\) to \(b-a_i\), and the central reflection sends \(b\) to \(\sum a_i-b\). Up to orientation take \(b\ge0\). If \(b=2j>0\), three \(a_i\) equal \(j\) and the fourth equals \(j\pm1\). Make the fourth \(j-1\), then reflect centrally to reach \(b'=2j-1\). If \(b=2j+1>1\), make all \(a_i=j\) by outer reflections and reach \(b'=2j-1\) centrally. If \(b=1\), make exactly one \(a_i=1\) and reflect centrally to reach \(b'=0\), where all square \(-2\) vectors are \(\pm e_i\). For example \(\delta+e_1=(2,1,1,1,2)\) is represented by applying the reversed reflection sequence to an outer sphere.

The four-holed-sphere traces \((0,0,0,\sqrt{2-t})\) give the same smooth cubic after negating the third trace coordinate. The smooth Fricke cubics with their fixed normal-crossing triangle at infinity are in one exact-deformation family in the affine polarization. The handle model for the smooth Painlevé VI cubic attaches index-two Weinstein handles to a cotangent torus domain. Its exact zero section generates a primitive subgroup by the relative cellular sequence, and square zero forces its class to be \(\pm\delta\). The cotangent projection of any closed exact Lagrangian entirely in the initial cotangent domain is a simple homotopy equivalence. A \(2\delta\) representative would therefore need to use the added handles. [Beimler–Hu–Olsen–Shende, Theorem 1.2 and §5.8](https://arxiv.org/html/2606.04965v1#S5.SS8). [Abouzaid–Kragh](https://arxiv.org/abs/1603.05431). [Varolgüneş, affine log Calabi–Yau models](https://arxiv.org/abs/2608.13779).

**Next step.** In the first unsettled case \(2\delta\), use Floer modules over the cocores of the attached handles to constrain a connected torus with rank-one brane coefficients. The known Painlevé VI mirror gives a route through self-extensions of compactly supported complexes and the image of \(k\delta\). The topology and local cotangent obstruction are established. The global existence question for \(2\delta\) remains open in this proposal.

**Seed roles.** Cycle realization specifies the embedded exact Lagrangian and its integral class. The character-variety seed supplies the affine surface, its affine \(D_4\) lattice and the explicit Weinstein and mirror models.

## #6 · 11L10 × 18M65 · A nonsymmetric operad from a quadratic character

For odd \(q\), let \(V=\mathbb C^{\mathbb F_q}\), let \(\chi\) be the quadratic character with \(\chi(0)=0\), and take a nontrivial additive character \(\psi\). Set \(G=\sum_t\chi(t)\psi(t)\ne0\) and
\[
 (Uf)(x)=G^{-1}\sum_y\chi(y-x)f(y),\qquad \mu(f,g)=U(fg).
\]
Determine the kernel of the morphism from the free nonsymmetric linear operad on one binary generator to \(\operatorname{End}(V)\) that sends the generator to \(\mu\). Quantify how well conditioned the tree operations are across field sizes. The binary generator is commutative, and inputs in the nonsymmetric problem always retain their order.

On the orthonormal Fourier basis \(e_a(x)=\psi(ax)\), \(Ue_a=\chi(a)e_a\). For a planar binary tree \(T\) with \(m\) ordered leaves write \(E(T)\) for the intervals \((i,j)\) indexing internal nodes, where \((i,j)\) represents leaves \(i+1,\ldots,j\). Set \(s_j=\sum_{r\le j}a_r\), \(s_0=0\). Operadic substitution gives
\[
 \mu_T(e_{a_1},\ldots,e_{a_m})=e_{s_m}\prod_{(i,j)\in E(T)}\chi(s_j-s_i).
\]
These are the internal diagonals of an \((m+1)\)-gon triangulation, together with the root side \((0,m)\). The other boundary sides carry no factor. On physical-basis combinations the entries are complete sums. For \(h_a(y)=\chi(y-a)\), one has
\[
 \mu(h_a,h_b)(x)= G^{-1}\sum_y\chi\big((y-x)(y-a)(y-b)\big).
\]
For \(q=7,(a,b,x)=(0,1,3)\) this is \(-4/G\). Iterating \(\mu\) contracts complete sums with the Jacobsthal kernel.

**Support result.** All bracketings over every odd \(q\ge5\) are pairwise distinct in all arities. Pick a diagonal of \(T'\) absent from \(T\). Properly 3-color the full triangulation \(T\) by propagating through its dual tree and recolor the two chosen nonadjacent endpoints with the same fourth color. Read the colors as field elements and translate so \(s_0=0\). The \(T\) coefficient is nonzero and the \(T'\) coefficient vanishes. Only the support enters this deduction, which also follows directly from Huang's result on the corresponding unsigned Norton algebra. Indeed on the nonzero Fourier modes of the complete graph Norton algebra, each Fourier product keeps a nonzero sum and kills a zero sum. The full proper coloring ensures all input frequencies in the separating assignment are nonzero. [Huang, *Norton algebras of the Hamming graphs via linear characters*, §2 and Proposition 33](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i2p30/pdf/).

**Signed complete-sum result.** Let \(\Gamma(T,T')\) be the Hilbert–Schmidt product normalized by \(q^{-m}\) in the Fourier bases. It is the expectation of a product of quadratic characters over the symmetric difference of edge sets and nonzero indicators over common edges. If \(b(T)\) is the number of nodes with two internal children, its diagonal is exactly
\[
 \Gamma(T,T)=(1-1/q)^{m-1-b(T)}(1-1/(q-1))^{b(T)}.
\]
Under the internal success conditions of a child subtree its sum is uniform on \(\mathbb F_q^\times\) by scaling, whereas a leaf gives an unrestricted uniform sum. The children are independent and yield the stated factors. The diagonal is also at least \(1-(m-1)/q\) by a union bound.

Let \(k=|E(T)\triangle E(T')|\), \(c=|E(T)\cap E(T')|\), and \(q>k\). Choose a direction where every differing form is nonzero. These interval forms are pairwise nonproportional, so each collision of roots along parallel lines imposes one nonzero linear equation on the quotient by that direction. The exceptional lines have fraction at most \(\binom{k}{2}/q\). On the others, the polynomial on the line is squarefree and Weil bounds its normalized absolute sum by \((k-1)/\sqrt q\). Restoring the \(c\) common masks changes the mean by at most \(c/q\). Thus distinct trees satisfy
\[
 |\Gamma(T,T')|\le(k-1)q^{-1/2}+\big(\tbinom{k}{2}+c\big)/q.
\]
There are at most \(4^{m-1}\) trees. Gershgorin gives complex linear independence for \(m\le(1/4-\varepsilon)\log_2q\) for any fixed \(0<\varepsilon<1/4\) and all sufficiently large \(q\). In arity three the two bracketings are exactly orthogonal. The sums \(a+b,b+c,a+b+c\) are independent uniform field elements, and the signed overlap is zero with both squared norms \((1-1/q)^2\). The estimate and small-field calculations are the pilot results here. Priority beyond the cited reductions was not established. [Paley, *On Orthogonal Matrices*](https://doi.org/10.1002/sapm1933121311). [Weil, *On Some Exponential Sums*](https://doi.org/10.1073/pnas.34.5.204).

**Small-field results.** At \(q=3\) use \(s_0=0,s_m=1\) in every column comparison for \(m\ge2\). The common root factor makes \(s_m=0\) vanish, and nonzero scaling multiplies every column by the same \(\chi(v)^{m-1}\). Exhaustive checks show that the first complex linear relations occur at arity 8 and the first equality of two bracketings at arity 10. For an arity-8 relation use the common set \(C=\{(0,8),(1,3),(3,5),(6,8)\}\) and add, respectively,
\[
\begin{aligned}
 &\{(1,5),(1,8),(5,8)\},&&\{(1,6),(1,8),(3,6)\},\\
 &\{(0,3),(0,5),(5,8)\},&&\{(0,3),(0,6),(3,6)\}.
\end{aligned}
\]
The four resulting operations satisfy \(\mu_{T_1}+\mu_{T_2}-\mu_{T_3}-\mu_{T_4}=0\). One direct check uses \(A,B,C',D,E,F=(s_0,s_1,s_3,s_5,s_6,s_8)\) and the common constraints \(A=0,F=1,B\ne C',C'\ne D,E\ne1\). The four residual terms all vanish for \(C'\ne1\). For \(C'=1\), their vectors in lexicographic order of \((B,D,E)\in\{0,2\}^3\) are
\[
(0,0,0,0),(0,-1,0,-1),(1,0,1,0),(1,-1,1,-1),
(-1,1,0,0),(-1,0,0,-1),(0,1,1,0),(0,0,1,-1).
\]
Its reflection gives an independent relation. The support-column rank modulo 2 is full through arity 7 and \(427\) out of \(429\) at arity 8, so these two relations give exact complex rank \(427\).

For a first exact equality at arity 10, draw a hexagon on vertices \(0,2,4,6,8,10\) of the 11-gon. Both triangulations use its six sides, including the root. Fill one hexagon with the triangle \(0,4,8\) and the other with \(2,6,10\). The nonvanishing labelings are the same proper three-colorings of the hexagon, up to color permutation of \((0,1,2,0,1,2)\). Each added triangle contributes \(+1\) on this labeling. Color permutations of \(\mathbb F_3\) are affine and preserve the ratio. In the full three-mode signed algebra all support signatures are distinct through arity 9. At arity 10 there are four duplicate pairs among 4,862 columns and each pair is a signed equality. This finite minimality check is separate from the known depth-parity identity driving this example. On the two active modes \(e_1,-e_2\) the operation is swapped coordinatewise multiplication, so the hexagon equality is the five-input depth-parity identity on five adjacent binary products. [Huang, *Nonassociativity of Norton algebras*](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v27i4p27/pdf/). [Bremner et al., *Higher Polynomial Identities for Mutations of Associative Algebras*](https://pmc.ncbi.nlm.nih.gov/articles/PMC10517047/).

**Next step.** Determine whether the linear maps are injective for every arity at \(q=5\), or find their first relation. Modulo 2 the signed Fourier columns become proper-coloring indicators of the rooted triangulation edge sets. Expanding these indicators produces coefficients of noncrossing equality-partition tensors, since the components of a noncrossing edge set give a noncrossing partition. The equality tensors for at least four colors are complex linearly independent. Try to prove a maximal mod-2 minor by studying the expansion of these particular triangulations. The ordinary complex independence is insufficient to give the mod-2 minor. Full mod-2 rank has been checked for \(q=5\) through arity 8. [Brannan–Chirvasitu–Freslon, quantum permutation invariant tensors](https://doi.org/10.1016/j.aim.2020.106982). [Fendley–Krushkal, chromatic algebra](https://arxiv.org/abs/0806.3484).

**Seed roles.** The first seed supplies Jacobsthal convolution and cancellation between tree operations using complete quadratic sums. The second supplies the ordered substitutions, the free nonsymmetric algebraic object and the distinction between equality of two trees and linear identities.

## #9 · 20-11 × 20K10 · A sharp benchmark for inferring abelian primary groups from orders

Fix a known prime \(p\) and known \(N\ge4\). A hidden finite abelian \(p\)-group of order \(p^N\) is accessible through independent uniform samples, each reported solely as the order of its element. Build a reproducible benchmark of exact generating distributions and near-indistinguishable types, starting from the following theorem. For \(0<\delta\le1/4\), the minimax sample size for recovering the isomorphism type with failure probability at most \(\delta\) is \(\Theta(p^{N-3}\log(1/\delta))\), with absolute constants uniform in \(p,N,\delta\).

For a partition type \(\lambda\), the cumulative probability of order at most \(p^k\) is
\[
 F_\lambda(k)=p^{\sum_i\min(k,\lambda_i)-N}.
\]
The consecutive differences of the exponent recover the conjugate partition. Let \(\tau=p^{3-N}\) and censor \(F_\lambda(k)<\tau\). The resulting code is injective. All values at \(k\ge3\) remain, a censored \(k=2\) occurs precisely for the cyclic group, and a noncyclic group with censored \(k=1\) has rank 2.

Censor empirical CDF values below \(3\tau/4\) and recover the others by matching the disjoint relative windows \([3F/4,5F/4]\) for powers \(F\ge\tau\). Assign a fixed output if the resulting vector has no compatible code. For small cutoffs the error is bounded by \(e^{-n\tau/24}\), since the counts are nested and it suffices to check the largest cutoff with true \(F\le\tau/p\) by binomial domination at \(\tau/2\). For high cutoffs, the multiplicative Chernoff bound gives error at most \(2e^{-nF/48}\) per distinct level \(F<1\). Before saturation the levels grow by factors of at least \(p\), so their summed error is at most \(2e^{-M}/(1-e^{-M})\) where \(M=n\tau/48\). For example \(n\ge48\tau^{-1}\log(8/\delta)\) suffices, with the estimate valid for arbitrarily small \(\delta>0\).

In the lower bound the types \((N-2,2)\) and \((N-2,1,1)\) have identical CDFs except at \(k=1\), where they take values \(p^{2-N}\) and \(p^{3-N}\). Their one-sample variation distance is \(d=(p-1)p^{2-N}=(1-1/p)\tau\). The common one-sample mass \(1-d\) gives an \(n\)-sample worst-case error at least \((1-d)^n/2\), including for randomized estimators. Since \(d\le1/2\), this requires \(n\ge (4\tau)^{-1}\log(1/\delta)\) in the stated range. At \(p=2,N=4\), the exact distributions on orders \(1,2,4\) are \((1,3,12)/16\) and \((1,7,8)/16\).

This is also the unique unordered closest pair in one-sample total variation. Censored codes differ for any distinct types, so their variation distance is at least the least gap between powers with larger one \(\ge\tau\), namely \(d\). Equality forces agreement at all \(k\ge3\), where any gap would have larger power \(>\tau\). A gap of size \(d\) at \(k=2\) can only compare cyclic with \((N-1,1)\), which disagree at \(k=N-1\) by more than \(d\). Thus equality requires agreement from \(k=2\) on and ranks 2 and 3 at \(k=1\). Their parts of size at least 3 agree. The rank-two type must have the part 2 that the rank-three type replaces with two parts 1. The exact CDFs and code injectivity were checked on 5,756 partitions of \(4\le N\le23\).

Exact recovery from noiseless order data is classical. Tărnăuceanu proved stronger noiseless recognition using just the sum of element orders at fixed group size. The proposal focuses on statistical resolution and hard benchmark fixtures in a restricted observation model. [Tărnăuceanu and Fodor](https://arxiv.org/abs/1805.09310). [GAP Small Groups Library, a precedent for reproducible finite-group data](https://gap-packages.github.io/smallgrp/doc/chap1.html).

**Next step.** Test the benchmark under an observation protocol that additionally reports the order of the sum of two independently selected elements along with both summand orders, and determine whether that changes the minimax rate.

**Seed roles.** The research-data seed supplies the observation protocol, labeled synthetic distributions and adversarial test fixtures. Finite abelian primary groups supply the underlying class, and the partition classification and torsion layers prove the sample bound.

## #10 · 49L20 × 97U60 · A movable information rule for a dynamic-programming board

Use a number-line board, a pawn and two pairs of opaque sign tiles. Two players choose \(a,b\in\{-1,+1\}\), and the board advances by \(hab\) each round. After the first player sets their tile, an independent physical leak card reveals it to the second with probability \(\alpha\). The game lasts \(n\) steps of size \(h=T/n\), with terminal payoff \(g(x)\) to the maximizer. Can students use the pieces to distinguish move orders? How well does the same material protocol approximate continuous differential game values?

For next-layer values \(F_\pm=F(x\pm h)\), the hidden stage is a 2×2 matching-pennies game with mixed value \((F_++F_-)/2\), and the revealed stage gives the second player their preferred successor. The Bellman updates are
\[
 \frac{1-\alpha}{2}(F_++F_-)+\alpha\min(F_+,F_-),\qquad
 \frac{1-\alpha}{2}(F_++F_-)+\alpha\max(F_+,F_-)
\]
for a minimizing or maximizing second player, respectively. At \(x=0\) for two unit steps with \(g(x)=|x|\) the values are \(1-\alpha\) and \(1+\alpha\). On the preceding layer the pawn is at \(\pm1\), with terminal payoffs \(0\) and \(2\).

For \(L\)-Lipschitz \(g\), the limiting min and max values are \(\inf_{|y-x|\le\alpha T}g(y)\) and \(\sup_{|y-x|\le\alpha T}g(y)\), and both discrete errors are at most \(LT/\sqrt n\) uniformly in \(x\) and \(\alpha\in[0,1]\). The Bellman updates equal those of a single controller who selects any conditional mean step in \([-\alpha h,\alpha h]\). Increments minus predictable means form a martingale with total variance at most \(nh^2\). The accumulated predictable displacement always lies in \([-\alpha T,\alpha T]\), and any desired constant displacement in that interval is attained in expectation using a constant mean step. The Lipschitz bound sandwiches both values within \(Lh\sqrt n\) of the corresponding interval extrema. The remaining-time Hamiltonians are \(-\alpha|\xi|\) and \(+\alpha|\xi|\).

The stage recursions and limiting PDE mechanisms belong to the standard theory of ordered moves and partitionwise hidden randomization. The board and its uniform interpolation estimate supply a worked prototype. The instructional transfer effect is an empirical hypothesis. [Evans–Souganidis](https://doi.org/10.1512/iumj.1984.33.33040). [Buckdahn–Li–Quincampoix](https://arxiv.org/abs/1202.1443). [Carbonneau–Marley, controlled work on manipulative design](https://doi.org/10.1080/00220973.2014.989306).

**Next step.** Test whether switching the reveal card and swapping roles helps learners predict the values of a new tabular game with the same move timing, compared with a version with identical payoffs and prompts but no manipulatives. A mathematical extension scales \(hab\) by a Lipschitz state-dependent speed and asks for the same uniform rate.

**Seed roles.** Dynamic programming supplies the operators, values and limit. The manipulative design defines what the player can physically see before acting and thereby changes the game's information structure.

## Verification

Run python3 verify.py and python3 inspect_equal.py in this directory. Both use only the Python standard library. The small-field minimality and exact rank claims rest on exhaustive enumeration. The algebraic and asymptotic arguments stand independently of those checks. Pair #6 is the preferred proposal because the same formulation gives sharp small-field identities, all-arity set separation, a quantitative large-field bound and a finite matrix reduction for the remaining linear question.
