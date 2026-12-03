# Jackson beta transfers from subgroup chains

Fix \(0<q<1\) and \(\alpha,\beta>0\). The normalized Jackson beta law on nodes \(q^j\), \(j\geq0\), has masses
\[
w_j=Cq^{\alpha j}\frac{(q^\beta;q)_j}{(q;q)_j},\qquad
C=\frac{(q^\alpha;q)_\infty}{(q^{\alpha+\beta};q)_\infty},
\qquad
(a;q)_j=\prod_{i=0}^{j-1}(1-aq^i).
\]
Here \((a;q)_\infty\) is the infinite product. The target formal transfer series is
\[
F(z)=\sum_{j\geq0}\frac{w_j}{1-zq^j}
=\sum_{n\geq0}\frac{(q^\alpha;q)_n}{(q^{\alpha+\beta};q)_n}z^n.
\]
The masses come from the normalized Jackson integral for \(B_q(\alpha,\beta)\). The coefficient of \(z^n\) follows by shifting \(\alpha\) by \(n\). [DLMF 5.18.12](https://dlmf.nist.gov/5.18.E12), [DLMF 17.5.2](https://dlmf.nist.gov/17.5.E2).

## One chain and finite probes

Let \(G=\bigcup_{j\geq0}H_j\) be the union of a strict ascending chain of finite subgroups with \(H_0=\{e\}\). Let \(E_j\) average over right multiplication by \(H_j\) on \(\ell^2(G)\) with counting measure. The \(E_j\) are nested orthogonal projections. They converge strongly to zero, since \(\|E_j\delta_g\|_2=|H_j|^{-1/2}\) and finite linear combinations of point masses are dense. The differences \(D_j=E_j-E_{j+1}\) form an orthogonal resolution of the identity. Define the positive self-adjoint contraction \(T=\sum_{j\geq0}q^jD_j\). The transfer from input \(b\) to output \(c\) is \(\langle c,(I-zT)^{-1}b\rangle\), with \(z^n\) coefficient \(\langle c,T^nb\rangle\). The complementary operator \(I-T=\sum_{j\geq1}(q^{j-1}-q^j)E_j\) is a convex mixture of Haar averages.

**Obstruction.** A single chain with finite-support input and output realizes \(F\) exactly if and only if \(\beta=1\) and \(q^{-\alpha}\) is an integer \(d\geq2\).

The layer masses \(\langle c,D_jb\rangle\) are absolutely summable by Cauchy–Schwarz. Equality of formal transfers gives equality of all moments of two finite measures on \([0,1]\). Polynomial density in \(C([0,1])\) identifies the measures. Choose \(J\) such that \(H_J\) contains both supports. For \(j\geq J\), all their coordinates lie in the same coset, so the layer tail is
\[
\sum_{k\geq j}\langle c,D_k b\rangle
=\langle c,E_j b\rangle
=\frac{\overline{\sum_g c(g)}\sum_g b(g)}{|H_j|}.
\]
For exact realization, these tails equal \(S_j=\sum_{k\geq j}w_k>0\). Hence \(S_{j+1}/S_j=1/[H_{j+1}:H_j]\) for \(j\geq J\). Each target tail ratio is a weighted average of the mass ratios \(w_{k+1}/w_k\) for \(k\geq j\), which converge to \(q^\alpha>0\). The reciprocal integer indices must therefore be eventually constant. This makes the mass ratios eventually constant, and their exact formula
\[
\frac{w_{j+1}}{w_j}=q^\alpha\frac{1-q^{\beta+j}}{1-q^{1+j}}
\]
forces \(\beta=1\). Conversely, take \(G=\bigoplus_{i\geq1}\mathbf Z/d\mathbf Z\) and \(H_j\) the product of its first \(j\) factors. The probe \(b=c=\delta_e\) gives masses \((1-1/d)d^{-j}\).

Allowing arbitrary \(\ell^2\) probes realizes every probability vector on the layers: choose a unit vector \(u_j\) in each \(\operatorname{ran}D_j\) and take \(b=c=\sum_j\sqrt{w_j}u_j\). These ranges are nonzero because \(\|D_j\delta_e\|_2^2=|H_j|^{-1}-|H_{j+1}|^{-1}>0\).

Bendikov, Bobikau and Pittet compute the identity-probe spectral distribution for Haar mixtures on locally finite groups in Proposition 4.2. Their formula gives the subgroup-order tail used here, and Example 6.2 treats geometric scales. The finite-probe obstruction imposes the exact Jackson masses at the geometric nodes. [Spectral properties of a class of random walks on locally finite groups](https://doi.org/10.4171/GGD/206).

## Positive parallel mixtures with constant indices

Each channel has a constant subgroup index \(d\geq2\), nodes \(q^j\), and probe \(\delta_e\). Allow a probability distribution \(\mu_d\) over these channels. The aggregate realizes \(F\) under the following conditions.

| Parameter range | Necessary and sufficient condition |
| --- | --- |
| \(0<\beta<1\) | Both \(q^{-1}\) and \(q^{-\alpha}\) are integers. Infinitely many distinct indices are required. |
| \(\beta=1\) | \(q^{-\alpha}\) is an integer at least two. A single index suffices. |
| \(\beta>1\) | No positive mixture exists. |

The aggregate mass at \(q^j\) is \(\sum_{d\geq2}\mu_d(1-1/d)d^{-j}\), a moment sequence of a positive measure on reciprocal integers. By Cauchy–Schwarz its consecutive ratios are nondecreasing. The Jackson ratio is strictly decreasing for \(\beta>1\).

For \(0<\beta<1\), rewrite the finite products as ratios of infinite products and apply the \(q\)-binomial series with \(a=q^{1-\beta}\) and argument \(q^{\beta+j}\). This gives
\[
w_j=K\sum_{k\geq0}\frac{(q^{1-\beta};q)_k}{(q;q)_k}q^{\beta k}(q^{\alpha+k})^j,\qquad
K=C\,\frac{(q^\beta;q)_\infty}{(q;q)_\infty}.
\]
All coefficients are strictly positive. Polynomial density again gives uniqueness of the moment measure on \([0,1]\), so every \(r_k=q^{\alpha+k}\) must be a reciprocal integer. The first two points give \(q^{-\alpha}\in\mathbf Z\) and \(q^{-1}\in\mathbf Q\). Writing \(q^{-1}=a/b\) in lowest terms, integrality gives \(b^k\mid q^{-\alpha}\) for every \(k\), hence \(b=1\). Conversely, assign the channel \(d_k=1/r_k\) its series coefficient divided by \(1-r_k\). Summing the \(w_j\) shows that the channel masses sum to one. For \(\beta=1\) the moment measure has its single atom at \(q^\alpha\). [DLMF 17.5.2](https://dlmf.nist.gov/17.5.E2).

For \(q=1/4\) and \(\alpha=\beta=1/2\), the mixture uses the indices \(2\cdot 4^k\) for all \(k\geq0\). The single-chain obstruction still applies.

## Random indices at different depths

Allow a probability law over variable-index chains, with the probe \(\delta_e\) in each chain and the same nodes \(q^j\). A positive probability vector \((w_j)\) is realizable if and only if its tails satisfy \(S_{j+1}\leq S_j/2\) at every depth. Necessity follows pathwise from strict subgroup inclusion. For sufficiency, choose independent integer indices \(d_j\) so that \(\mathbb E[1/d_j]=S_{j+1}/S_j\), mixing the two neighboring reciprocal integers that bracket the desired value. Add a cyclic factor of order \(d_j\) from level \(j\) to level \(j+1\). Then the expected tail at depth \(j\) is \(\mathbb E[\prod_{i<j}1/d_i]=S_j\). This construction uses a probability law on infinite sequences of indices.

The tail ratios have the same monotonicity as the Jackson mass ratios. In fact \(S_j/w_j=1+\sum_{k\geq1}\prod_{i=0}^{k-1}(w_{j+i+1}/w_{j+i})\), and \(S_{j+1}/S_j=1-w_j/S_j\). The tail ratios converge to \(q^\alpha\), as above. Thus the condition is \(q^\alpha\leq1/2\) for \(\beta\leq1\) and \(1-C\leq1/2\) for \(\beta>1\).

For \(q=1/2\) and \(\alpha=\beta=2\), the exact tails are \((7/4)4^{-j}-(3/4)8^{-j}\). The largest tail ratio is \(S_1/S_0=11/32\), so varying the indices realizes the law. With the same \(q,\beta\) and \(\alpha=1\), the first tail is \(5/8\), so the condition fails.

Run `python3 algebra/subgroup-filters/check.py` from the repository root. It compares the positive series and normalized channel masses with finite products in the first example, and checks the first seven randomized transitions by exact rational arithmetic in the last example.
