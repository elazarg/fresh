# Finite-noise bounds for the proofreader minimax problem

In the [binary proofreading model](local_correction.md), let \(P,Q\) have disjoint clean supports. Write \(a=1-2e\), \(\kappa=(1-e)/e\) and \(K=\kappa-\kappa^{-1}=4a/(1-a^2)\). Denote the maximum gap between their confidence scores by \(\delta\). Uniform complementary parity laws minimize \(\delta\) among all laws on complementary parity classes, and among all disjoint laws whenever \(0<a\le 1/(16n^2)\). The exact minimax value in these cases is
\[
\Delta_n=\frac{(1-a^2)a^{n-1}}{1-a^{2n}}.
\]
In two bits this holds at every noise level. The intermediate-noise minimax problem for general \(n\) remains open here.

## Pairing the positive and negative terms of the inverse channel

Let \(A\) be the \(n\)-bit noise matrix, and set \(p=AP, q=AQ, h=p/q\). For adjacent observations \(y,y^i\), set \(t=p(y^i)/p(y)\) and \(r=q(y^i)/q(y)\). The [adjacent-ratio identity](local_correction.md#what-is-hidden-in-the-confidence), applied in both directions, gives
\[
|t-r|\le d\min(1,rt),\qquad d=K\delta.
\]
Consequently \((t-r)^2/(rt)\le d^2\), so
\[
\frac{|h(y)-h(y^i)|}{h(y)+h(y^i)}
=\frac{|t-r|}{t+r}\le b,\qquad b=\frac{d}{\sqrt{4+d^2}}.
\]
For \(d>0\) equality requires \(rt=1\) and \(|t-r|=d\).

The inverse matrix has entries \(A^{-1}(x,y)=a^{-n}(-1)^{|x\oplus y|}A(x,y)\), by tensoring the two-by-two inverse. For \(x\) in the support of \(P\), expand \(q(y)=\sum_z A(y,z)Q(z)\) in \(A^{-1}(qh)(x)\). Each \(z\) in the sum differs from \(x\). Choose a differing coordinate \(i\) and pair \(y\) with \(y^i\). The weight \(A(x,y)A(y,z)\) is the same at both endpoints. The two likelihood factors at coordinate \(i\) multiply to \(e(1-e)\) whichever bit is observed. The sign from \(A^{-1}\) reverses. Thus the contribution of each pair is at most its unsigned weight times \(b[h(y)+h(y^i)]\). Summing over all pairs and \(z\) gives
\[
a^nP(x)\le b(A^2P)(x).
\]
Interchanging the roles of \(P,Q\) yields the same bound on the support of \(Q\).

Let \(R\) be the smaller of the two probabilities of returning to the source's own support after two independent applications of the channel. Summation gives \(bR\ge a^n\). Since \(R\le1\), this improves the general lower bound to
\[
D_n(e)\ge \frac{2a^n}{K\sqrt{1-a^{2n}}}
=\frac{(1-a^2)a^{n-1}}{2\sqrt{1-a^{2n}}}.
\]
In particular the ratio of this bound to \(\Delta_n\) tends to \(1/2\) for fixed \(e\) as \(n\) grows.

If the supports lie in complementary parity classes, each return probability is at most \((1+a^{2n})/2\). The parity bias of the two-step channel is \(a^{2n}\). We obtain \(b\ge 2a^n/(1+a^{2n})\), which is equivalent to \(\delta\ge\Delta_n\). Uniform parity attains equality. If either class is missing a vertex, strict positivity of \(A^2\) makes its return bound strict. For equality on full parity classes, every pairing term must attain its bound. For each coordinate \(i\), take \(x\) even and \(z=x^i\) odd, with \(P\) the even source. The sign in the inverse matrix forces \(h(y)>h(y^i)\) for every even \(y\). Then \(tr=1\) and \(t-r=-K\Delta_n\) give \(t=(1-a^n)/(1+a^n)\). The edge ratios determine \(p,q\) by connectivity and normalization, so these equal the noisy uniform parity laws. Inverting \(A\) gives uniqueness up to exchanging the two sources.

## High noise forces parity supports

Write \(s=a^n\) and suppose \(\delta\le\Delta_n\). Then \(b\le 2s/(1+s^2)\). On each edge \(|\log h(y)-\log h(y^i)|\le 2\operatorname{arctanh}(b)\le4\operatorname{arctanh}(s)\). The oscillation on the cube is therefore at most \(L=4n\operatorname{arctanh}(s)\).

For normalized \(p,q\) and \(m\le h\le M\), with \(m=min h\) and \(M=max h\), the convex function \((h-1)_+\) is bounded by its secant on \([m,M]\). Averaging against \(q\), which gives \(h\) mean one, yields
\[
\mathrm{TV}(p,q)\le \frac{(1-m)(M-1)}{M-m}
\le \frac{\sqrt{M/m}-1}{\sqrt{M/m}+1}.
\]
In the nonconstant case the second inequality follows by writing the first fraction as \([c+1-cm-1/m]/(c-1)\), with \(c=M/m\). Hence \(\mathrm{TV}(p,q)\le \tanh(L/4)\le n\operatorname{arctanh}(s)\).

Write \(F=P-Q\) and use Walsh coefficients \(\widehat F(S)=\sum_x F(x)(-1)^{\sum_{i\in S}x_i}\). Noise multiplies the coefficient at \(S\) by \(a^{|S|}\), so \(|\widehat F(S)|\le 2\,\mathrm{TV}(p,q)a^{-|S|}\). The constant coefficient vanishes. The sum \(T\) of the absolute values of the proper, nonconstant coefficients satisfies
\[
T\le 2n\,\frac{\operatorname{arctanh}(a^n)}{a^n}[(1+a)^n-1-a^n].
\]
For \(0<a\le 1/(16n^2)\), the inverse hyperbolic tangent ratio is at most \(2\), and \((1+a)^n-1\le \exp(na)-1\le 2na\). Thus \(T\le 8n^2 a\le 1/2\). Fourier inversion and disjointness give \(2=\sum_x |F(x)|\le T+|\widehat F([n])|\). The full-parity term dominates the others pointwise, so \(F\) has alternating, nonzero signs on the cube. Disjointness now puts \(P,Q\) on the full complementary parity classes, where the preceding bound and equality argument apply.

## Two bits and the low-noise limit

In two bits, if a source is a singleton, propose its antipode. That source has both confidences zero. Every clean word from the other source is at distance at most one from the proposal, so the other source has some confidence at least \(1/2>\Delta_2\). If both sources have at least two words, they partition into two pairs. Adjacent pairs fix one bit oppositely, giving gap one. The remaining partition is by parity and has minimum \(\Delta_2\) by the pairing bound. The one-bit value is one because the two clean sources must be distinct atoms.

For fixed \(n\), \(D_n(e)\to 1/n\) as \(e\downarrow0\). Choose a clean word \(y\) maximizing \(P(y)\), and use it as the proposal. For \(u=e/(1-e)\), each bit error under \(P\) is at most \(u(1+u)^{n-1}\), by bounding the posterior denominator below by the weight of \(y\) and each competing prior mass above by \(P(y)\). Under \(Q\), every posterior word differs from \(y\), so some bit error is at least \(1/n\). This gives \(D_n(e)\ge 1/n-u(1+u)^{n-1}\), and \(\Delta_n\to 1/n\) supplies the matching limit.

## A uniform constant factor

For every \(n\ge1\) and \(0<e<1/2\), the two bounds together give \(D_n(e)\ge 0.4\,\Delta_n\). First, \(\Delta_n=a^{n-1}/(1+a^2+\cdots+a^{2n-2})\le1/n\) by AM–GM. For \(x=ne/(1-e)\le0.35\), the low-noise bound gives \(nD_n(e)\ge1-x\exp(x)>0.50\). For \(x>0.35\), we have \(ne=x/(1+x/n)>0.35/1.35\), so \(a^{2n}\le\exp(-4ne)<0.355\). The pairing bound divided by \(\Delta_n\) is \(\sqrt{1-a^{2n}}/2>0.40\).

The [exact checker](proofreader_extrema_check.py) exercises the pointwise pairing inequalities and finite-noise bounds with rational weights and channel probabilities.
