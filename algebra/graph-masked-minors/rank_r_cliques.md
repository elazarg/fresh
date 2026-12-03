# When one singular direction detects a maximum clique

The companion in `../../../rank-r` studies how much of a unit matrix's squared Frobenius norm can lie in its largest singular value in the complex double-skew space \(\mathfrak{so}(u)\otimes\mathfrak{so}(v)\). The value \((m-1)/(2m)\), for \(m=\min(u,v)\ge2\), was a conjecture at `8f6c90d` and is a theorem since `dbc84b2`. Zhu, Chen and Hayashi prove the equal-dimension value and also state the unequal-dimension value. The calculation below treats both. Restricting the allowed skew matrices to the edges of two graphs replaces the smaller dimension by the smaller clique number. [Companion derivation](../../../rank-r/paper/derivation-beta-k.tex) · [Zhu, Chen and Hayashi, §4.3, equations (66) and (71)](https://arxiv.org/pdf/1002.2511#page=33)

## The rank-one test measures squared minors

Give the rows of a complex \(u\times v\) matrix labels in a finite simple graph \(G\), and the columns labels in \(H\). Suppose each graph has an edge. For \(i<j\) put \(S_{ij}=(E_{ij}-E_{ji})/\sqrt2\). Take the complex span of the Frobenius-orthonormal matrices

\[
 B_{ij,ab}=S_{ij}\otimes S_{ab},\qquad ij\in E(G),\quad ab\in E(H).
\]

Let \(\kappa_k(G,H)\) be the maximum sum of the top \(k\) squared singular values over Frobenius-unit matrices \(K\) in this span, padding the list with zeros. Each \(K\) is complex symmetric. By the Takagi factorization, \(\|K\|_{\mathrm{op}}=\max_{\|x\|=1}|x^TKx|\). Reshape \(x\) into \(X\), ordered by the row and column labels. Multiplication gives \(x^TB_{ij,ab}x=X_{ia}X_{jb}-X_{ib}X_{ja}\). For a fixed unit \(x\), maximizing the squared modulus over unit coefficient vectors for \(K\) gives the sum of the squared moduli of these minors. Thus

\[
 \kappa_1(G,H)=\max_{\|X\|_F=1}
 \sum_{ij\in E(G),\,ab\in E(H)}
 |X_{ia}X_{jb}-X_{ib}X_{ja}|^2 .
\]

For complete graphs, the sum runs over every \(2\times2\) minor. By Cauchy–Binet it is \(\sum_{\ell<h}p_\ell p_h=(1-\sum_\ell p_\ell^2)/2\), where the \(p_\ell\) are the \(m\) squared singular values of \(X\). They sum to one. In particular the gap of this tester from the maximum is **exactly**

\[
 \frac12\sum_{\ell=1}^m\left(p_\ell-\frac1m\right)^2.
\]

A scaled rectangular identity makes the gap zero. In the companion's normalization this gives \(\beta_1=4\kappa_1=2(m-1)/m\). To see the literature identification, vectorize \(K\) and group its row labels together and its column labels together. The orthogonal projection onto the space of such vectors is a reshuffling of \(P_{u,2}\otimes P_{v,2}\), where \(P_{d,2}\) projects onto \(\wedge^2\mathbb C^d\). More explicitly, with \(\Pi\) the reshuffled projection, the product-state overlap is
\[
 \kappa_1=\max_{K,x,y}|x^T K y|^2
         =\max_{x,y}\|\Pi(x\otimes y)\|^2,
\]
where \(K\) has unit Frobenius norm and \(x,y\) have unit Euclidean norms. The second equality follows by maximizing first over the unit vectors in the projection's range, using complex conjugation of both test vectors if needed for the inner-product convention. This argument uses independent \(x,y\). The Takagi step above lets the same maximum be computed using just \(x=y\). Equation (66) proves the overlap formula in equal dimensions. Equation (71) states its extension to unequal dimensions, with projector traces accounting for normalization. The preceding Cauchy–Binet calculation supplies the proof for unequal dimensions. [Zhu, Chen and Hayashi](https://arxiv.org/pdf/1002.2511#page=33)

## The graph profile

Write \(\omega(G)\) for the size of a largest clique and \(t=\min(\omega(G),\omega(H))\). Then

\[
 \boxed{\displaystyle
 \kappa_1(G,H)=\frac{t-1}{2t},\qquad
 \kappa_k(G,H)=\frac{\min(k,4)}4\quad(k\ge2).}
\]

**Upper bound at rank one.** For rows \(X_i,X_j\), let \(p_i=\|X_i\|^2\). Enlarging the sum to all column pairs and applying the complex Lagrange identity gives

\[
 \sum_{ab\in E(H)} |X_{ia}X_{jb}-X_{ib}X_{ja}|^2
 \ \le\ p_ip_j-|\langle X_i,X_j\rangle|^2\ \le\ p_ip_j.
\]

The \(p_i\) form a probability vector. Summing over row edges and applying Motzkin–Straus bounds the objective by \((1-1/\omega(G))/2\). Transposing \(X\) gives the column graph's bound as well. [Motzkin and Straus, Theorem 1](https://doi.org/10.4153/CJM-1965-053-6)

**Attainment.** Choose a \(t\)-clique in each graph and pair their vertices. Put \(1/\sqrt t\) at the \(t\) matched positions of \(X\) and zero elsewhere. Exactly \(\binom t2\) permitted minors have modulus \(1/t\), which gives the claimed value.

**Higher levels.** Inclusion in the full double-skew space gives the upper bound from `eq:pair` and `thm:kappa` of the companion. [Companion derivation](../../../rank-r/paper/derivation-beta-k.tex) A single allowed \(B_{ij,ab}\) already has four nonzero singular values, each \(1/2\), attaining the bound at every \(k\ge2\). If a graph has no edges, the space is zero and its projection has norm zero at every level. The maximum over unit matrices in that space is undefined.

For example, fix \(H=K_3\). A five-cycle on the row side gives \(\kappa_1=1/4\), and adding a diagonal creates a triangle and raises it to \(1/3\). At both graphs \(\kappa_2=1/2\). More generally, taking \(H=G\) recovers \(\omega(G)=1/(1-2\kappa_1(G,G))\). This identifies an exact maximum-clique problem inside the rank-one constant. The rank-two value used by the main lifting theorem is uniform on this entire family. The graph invariant here concerns the singular values of a restricted Kraus space. The sibling paper also studies a distinct quantity, the correction required for \(r\)-positivity. I found the graph formula by reduction to Motzkin–Straus. Its publication history in this form is unverified.

## Two local corrections to the companion

- With decreasingly ordered singular values, \(s_1^2+s_2^2\le 1/2\) already implies \(s_a^2+s_b^2\le1/2\) for every distinct pair. The all-pairs averaging argument therefore works directly from the top-two bound, including odd \(k\).
- The identity for \(K_m=\sum_\alpha L_\alpha\otimes L_\alpha\) uses a **real** Frobenius-orthonormal basis of skew matrices, as in the displayed proof. Multiplying every basis element by \(i\) negates the sum. For an arbitrary complex orthonormal basis the invariant expression is \(\sum_\alpha L_\alpha\otimes\overline{L_\alpha}\).

## Checks

The complete-graph value and graph profile above have paper proofs. The independent numerical check uses explicit Kronecker matrices and their singular values, verifies the minor identity with complex entries in five dimension pairs, and checks clique witnesses for all \(63^2=3969\) ordered pairs of labeled four-vertex graphs having edges. It also checks the flagship partial-trace inequality at equality on \(C=I_r\otimes E_{01}\) for \(1\le r\le8\), where each side is \(r^2\). Run `../../.venv/bin/python -B rank_r_cliques_check.py` from this directory. [Check script](rank_r_cliques_check.py) · [Lean statement of the partial-trace inequality](../../../rank-r/RankR/Core/PartialTrace/Main.lean)
