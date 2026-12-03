# What controlled witness readings recover

The Gaussian-overlap witness from [smooth.tex](smooth.tex) can read all **unordered** two-color intersection counts from a finite symmetric pair coloring. One generic metric palette suffices if the noise scale can vary. The only auxiliary counts needed are one distance-color histogram per vertex. An integer version uses hard witnesses after pairwise color merges. With the old color retained, these measurements give the established coherent Jordan refinement. A two-layer metric with role-dependent palettes reads **ordered** counts and works even for a pair `(x,x)` of original vertices.

Here a probe starts from an externally prescribed encoding of the same snapshot. The reader aligns its results by target pair and knows the palette and noise level. The original hard dynamics in [witnesses.tex](witnesses.tex) use a single equality test on the current readings and feed its output forward. An injective palette change leaves that hard test invariant. Color merges, changing noise, tagged layers and retention of old pair colors are additional operations in this experiment.

## Gaussian inversion

Let \(c(x,y)=c(y,x)\) have colors \(0,1,\ldots,k\), with \(0\) reserved for the diagonal. Let \(\mu\) be the observer probability measure on the finite vertex set. For fixed \((x,y)\), write
\[
 P_{ab}=\mu\{z:c(x,z)=a,\ c(z,y)=b\},\qquad
 S_{aa}=P_{aa},\quad S_{ab}=P_{ab}+P_{ba}\quad(a<b).
\]
The histogram supplied for a vertex is \(h_a(x)=\mu\{z:c(x,z)=a\}\). All results apply to unit observer counts by multiplying the probabilities by the population size.

Choose \(r_0=0\) and distinct positive radii \(r_1,\ldots,r_k\) in \((L,2L)\). For distinct vertices the sum of any two sides exceeds the third, so the recolored snapshot is a metric. Such a palette exists for every symmetric pair coloring. Outside finitely many hyperplanes in the radii, all squared gaps \(\lambda_{ab}=(r_a-r_b)^2\) for \(a<b\) are distinct. This is a genericity statement in the allowed open palette region and refers to calibrated radii on the colors, independent of the graph.

The squared Hellinger reading at \(t=1/(8\sigma^2)>0\), is
\[
 R_t(x,y)=(T_\sigma d_r)^2(x,y)
   =\sum_{a<b}(1-e^{-t\lambda_{ab}})S_{ab}.
\]
For \(m=\binom{k+1}{2}\), take \(t_j=jt_*\) for \(j=1,\ldots,m\), with any \(t_*>0\), so \(\sigma_j=\sigma_*/\sqrt j\). With \(b_{ab}=e^{-t_*\lambda_{ab}}\), column \(ab\) of the measurement matrix consists of \(1-b_{ab}^j\). Dividing it by \(1-b_{ab}\) gives the monic polynomials \(1+b_{ab}+\cdots+b_{ab}^{j-1}\) evaluated at distinct nodes. The change of basis to monomials is triangular with unit diagonal, so the determinant is a nonzero Vandermonde times the removed factors. This recovers every \(S_{ab}\) with \(a<b\), for arbitrary real observer masses. The equal-color entries are then
\[
 S_{aa}(x,y)=\frac{h_a(x)+h_a(y)-\sum_{b\ne a}S_{\min(a,b),\max(a,b)}(x,y)}2 .
\]
In particular, \(S_{aa}(x,x)=h_a(x)\) and all unequal-color counts on a diagonal target pair vanish. The squared witness of a vertex against itself is identically zero. Its histogram supplies the diagonal intersection data.

If the old color \(c(x,y)\) is retained, then for \(x\ne y\) the zero/positive bins already satisfy \(S_{0a}=(\mu(x)+\mu(y))\mathbf 1[c(x,y)=a]\). Subtract their known terms and use only \(\binom{k}{2}\) noise scales to recover the remaining bins by the same proof. If the old color is unavailable, the full inversion recovers it from the zero/positive bins whenever both targets have positive observer mass. Histograms need vertex alignment and the probe readings need pair alignment. Separate global histograms of the outcomes of each probe do not supply those correspondences.

**One reading in exact arithmetic.** For uniform observers there is also an explicit single-scale encoding. Use integer radii \(r_i=C+2^{i-1}\) with \(C>2^{k-1}\) and take \(t=\log B\) for an integer \(B>n=|X|\). Positive/positive differences have distinct powers of two dividing them for different smaller indices, and are distinct for each fixed smaller index. The gaps to zero are larger and distinct. Thus the squared gaps are again distinct integers. Then
\[
 n(1-R_t)=\sum_a nS_{aa}+\sum_{a<b}(nS_{ab}) B^{-\lambda_{ab}}.
\]
Every coefficient is an integer less than \(B\), and the fractional digits at the specified positions recover the unequal-color counts. The remaining equal-color counts follow from the histograms. Likewise, at any fixed \(t>0\), a generic palette separates all possible unequal-color count vectors for a fixed \(n\). For two different vectors the difference between readings is an analytic function of the radii. If it vanished identically, taking the mixed partial in \(r_a,r_b\) for each pair of positive colors would force that pair's coefficient to vanish. Taking the partial in \(r_a\) would then eliminate each zero/positive coefficient. There are only finitely many pairs of count vectors, so the exceptional zero sets have union of measure zero and empty interior. The single-reading results are exact identifiability statements. The digit encoding can require absolute precision on the scale of \(B^{-\max\lambda_{ab}}/n\), and full-rank Gaussian inversion can also be ill-conditioned.

### A single reading has arbitrarily close values even with fixed marginals

Fix \(k\ge2\) positive colors, \(q\ge1\) and \(M=\binom{k}{2}\). For the distinguished pair \((x,y)\), reserve \(2q\) other vertices for each positive color pair \(a<b\). Start each block with \(q\) observations of \((a,a)\) and \(q\) observations of \((b,b)\). Independently choose \(t_{ab}\in\{0,\ldots,q\}\) and replace \(t_{ab}\) copies of each of these observations by \(t_{ab}\) copies each of \((a,b)\) and \((b,a)\). Each replacement preserves the histogram at \(x\) and the histogram at \(y\) separately. Realize these prescriptions by coloring the two edges from each observer to \(x,y\), keep \(c(x,y)\) fixed, and fill the remaining unordered pairs arbitrarily. Setting the diagonal to zero and choosing distinct positive radii in \([L,2L)\) makes every outcome a metric on \(n=2+2qM\) vertices. The two endpoint observers supply the same zero/positive terms in every outcome.

The unequal-color count for \(a<b\) in its block is \(nS_{ab}=2t_{ab}\). Thus there are \(N=(q+1)^M\) distinct local intersection vectors with the same two endpoint histograms and old pair color. Under any single scalar reading in \([0,1]\), two vectors tie or have readings separated by at most
\[
 \frac{1}{N-1}=\frac{1}{(q+1)^M-1}.
\]
Indeed, if the readings are distinct, their \(N-1\) consecutive gaps sum to at most one. This holds for every choice of palette and noise, even one selected using the shared endpoint data. Independent absolute errors of radius \(1/[2(N-1)]\) can therefore make unique local decoding impossible in the worst case. Even \(q=1\) requires resolution exponential in \(M\).

The same bound holds if a local decoder also receives the histograms at all other vertices, with one more vertex \(u\). Fix \(xu,yu\) and join \(u\) to each reserved vertex by the other color in that block relative to its edge to \(y\). Every replacement now preserves the histogram of each reserved vertex because it swaps its colors toward \(y\) and \(u\). The histogram at \(u\) also stays fixed because the swaps balance in each block. The extra observer contributes the same count in every outcome.

## Exact hard probes and coherent Jordan closure

Let \(F_*\) be the original hard reading on an injective encoding, in probability units. For distinct positive colors \(a,b\), let \(F_{a\sim b}\) use the same snapshot with just those colors merged. Every reading remains a metric input by the same radius interval argument. The only equalities added by the merge are the two orders of the same color pair, so
\[
 F_*-F_{a\sim b}=S_{ab}.
\]
The zero/positive bins use the retained old color as above. Then recover the equal-color bins from the histograms. In fact, if \(k\ge2\), omit any one merge and solve for that bin using \(F_*=\sum_{a<b} S_{ab}\). This takes \(\binom{k}{2}\) hard readings in total, baseline included. When \(k\le1\), the old color and histograms suffice. For uniform observer counts the hard version needs only integer arithmetic.

For fixed \(k\ge2\) and sufficiently large populations, this number of hard readings is optimal even if the reader adapts the next query to the earlier answers for the target pair. In the fixed-histogram construction above, a raw hard count has only \(n+1\) possible values. Hence \(r\) readings for that pair give at most \((n+1)^r\) transcripts. With \(n=3+2qM\), for every \(r<M\) this falls below the \((q+1)^M\) possibilities as \(q\) grows. This argument also allows the reader all vertex histograms as side information. A reader who obtains aligned measurements on other target pairs has additional information outside this query model.

For unit observers, let \(A_a\) be the symmetric indicator matrix of color \(a\). Ordinary multiplication gives \((A_aA_b)_{xy}=nP_{ab}\). For the Jordan product \(A\circ_J B=(AB+BA)/2\), this means
\[
 (A_a\circ_J A_b)_{xy}=\tfrac n2 S_{ab}\quad(a<b),
 \qquad (A_a^2)_{xy}=nS_{aa}.
\]
The hard identity is polarization in equality-kernel form. The equality matrix of any coarsened palette is the sum of the squares of its color matrices. Replacing \(A_a,A_b\) by \(A_a+A_b\) therefore adds \((A_a+A_b)^2-A_a^2-A_b^2\), exactly the polarization term. For nonuniform observers the matrix products have \(\operatorname{diag}(\mu)\) inserted between factors. The coherent-closure statements here use unit observer counts.

For iteration, retain the previous color and refine each pair by all the recovered product entries. A refinement may split the diagonal into several vertex colors. Encode all those marked diagonal classes by metric zero and carry their marks as vertex metadata. If \(D\) is the indicator matrix of one diagonal class, its interaction with any off-diagonal color matrix is \((D\circ_J A_a)_{xy}=A_a(x,y)(D_{xx}+D_{yy})/2\), known from the endpoints. Products of two diagonal indicators are pointwise intersections. This recovers the extra products introduced by splitting the diagonal without putting any positive distance on it.

The stable partition spans the **symmetric coherent Jordan closure** of the starting color matrices. At stability the products are constant on classes, hence lie in the span. Conversely, any symmetric coherent Jordan configuration refining the input has every round's color matrices in its span, by induction: it represents the previous matrices and products by class-constant entries, so refining by those entries never splits one of its classes. This is the Jordan counterpart of ordered joint 2-WL and is established as an algebraic closure. The witness interpretation provides measurement identities for it. [Muzychuk, Reichard and Klin, *On Jordan schemes*, §§1.2–1.3](https://arxiv.org/html/1912.04551).

## When this agrees with ordered joint 2-WL

Let \(\mathcal J\) be the resulting Jordan closure and \(\mathcal C\) the ordinary coherent closure of the same symmetric input. Then \(\mathcal J\subseteq\mathcal C\cap\mathrm{Sym}\). If the matrices in \(\mathcal J\) commute, their ordinary products already lie in \(\mathcal J\), and minimality gives \(\mathcal C=\mathcal J\). Conversely, equality makes all products of the symmetric matrices symmetric, so the matrices must commute. In particular if \(\mathcal C\) is commutative, then equality holds. Every symmetric input inside a symmetric association scheme has this property since its coherent closure is contained in that scheme. More generally, inside a commutative coherent algebra the symmetric part itself is a coherent algebra, so the same conclusion applies to any starting symmetric palette it contains.

Homogeneity alone gives only constancy on the diagonal and, for these symmetric relations, constant valencies. For example, color pairs in \(S_3\) by the inverse orbit of \(x^{-1}y\), with the three transpositions in distinct colors. The regular group permutations span an algebra, and its symmetric part is closed under Jordan products, so this palette is already Jordan-stable. For distinct transpositions \(s,t\), the product of their two color matrices is the permutation matrix for \(st\). The ordered \((s,t)\) intersection count at \((e,st)\) is one and at \((e,ts)\) is zero. The probes fuse those two pairs, and ordered 2-WL splits them. Left translations are transitive and preserve the palette, so even the ordinary closure is homogeneous.

For symmetric input matrices, Proposition 1.6 gives the exact comparison after fusing transpose pairs of ordinary 2-WL colors. Write \(\widetilde{\mathcal C}=\mathcal C\cap\mathrm{Sym}\) for that symmetrization. Then \(\mathcal J=\widetilde{\mathcal C}\) if and only if \(\mathcal J\) is the symmetrization of some coherent algebra. The converse uses minimality. If \(\mathcal J=\widetilde{\mathcal A}\) for a coherent algebra \(\mathcal A\), then \(\mathcal A\) contains the input matrices, hence \(\mathcal C\subseteq\mathcal A\) and \(\widetilde{\mathcal C}\subseteq\mathcal J\). Here the input color matrices are symmetric, and the measured Jordan products generate precisely the Jordan closure to which the proposition applies. [Muzychuk, Reichard and Klin, *On Jordan schemes*, Proposition 1.6](https://arxiv.org/html/1912.04551#S1.Thmtheorem6.1).

For a concrete strict example, assign distinct metric radii to the off-diagonal classes of the published proper 15-point rank-five symmetric Jordan scheme. Every Jordan round is already stable. A coherent algebra whose symmetrization is this scheme would have the same diagonal partition, hence would be homogeneous. Properness rules out that association scheme, so Proposition 1.6 shows that even symmetrized ordered 2-WL strictly refines the probe partition. [Muzychuk, Reichard and Klin, *On Jordan schemes*, §5](https://arxiv.org/html/1912.04551#S5).

## Ordered intersection counts from two layers

For the symmetric input \(c\), make left and right copies of the vertex set and observe only from the right copy, with observer masses \(\mu\). To query an ordered color pair \((a,b)\), set the cross-layer distance \(d(x_L,z_R)=\alpha(c(x,z))\), and set \(d(z_R,y_R)=\beta(c(z,y))\) for \(z\ne y\). Choose the two injective positive palettes in \((L,2L)\) with exactly one cross-palette equality, \(\alpha(a)=\beta(b)\). Use any symmetric left-layer distances in the same band off its diagonal and zero self-distances throughout. The right-layer prescription is symmetric because \(c\) is symmetric. Thus this is a metric, including when \(x=y\) in the original vertex set, since \(x_L\) and \(y_R\) are distinct copies.

For an observer \(z_R\) with \(z\ne y\), the two readings from \(x_L,y_R\) agree exactly on the ordered event \((c(x,z),c(z,y))=(a,b)\). At \(z=y\), the right reading is zero and the left reading positive, so that observer always votes for disagreement. The correction uses the old pair color and the right endpoint's diagonal mark:
\[
 P_{ab}(x,y)=1-F_{a,b}^{\mathrm{layers}}(x_L,y_R)
       +\mu(y)\mathbf 1[c(x,y)=a]\mathbf 1[c(y,y)=b].
\]
The measured matrix remains symmetric as a matrix on the doubled space. The two source roles are encoded by their layers, so \((x_L,y_R)\) and \((y_L,x_R)\) are separate queries. The observer restriction is a chosen measure, as allowed in the weighted definition. With unit observers everywhere, give every off-diagonal left-layer distance a common fresh radius disjoint from both palettes. All left observers then disagree, including \(x_L\), so their contribution is a known additive count.

After one ordered refinement the input colors may be directed. The same construction works for arbitrary directed \(c\) with separate left targets, right targets and observer copies. Set the distances from \(x_L\) to \(z_O\) by \(\alpha(c(x,z))\) and those from \(y_R\) to \(z_O\) by \(\beta(c(z,y))\), extend each block by metric symmetry, and fill the other nonzero distances in the band. All probes are from the observer copy, so the correction disappears. This implements the ordered tensor used by joint 2-WL when combined with retention of the previous color. The result is an observation protocol that uses a prescribed coloring as input to its palette controllers.

The accompanying [refinement_probes_check.py](refinement_probes_check.py) checks the integer color-merge and layered formulas, the single-scale digit extraction, and the homogeneous six-point separation.
