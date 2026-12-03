# A majority vote gives the shortest delayed reversal

In the [three-state clock](switching.md), reversible phases with the same equilibrium can make the likelier starting state alternate. Let \(\eta\) measure the change to the rates in each phase. Ask for a period whose rotation angle first appears at order \(\eta^r\), so the first contrary observation takes order \(\eta^{-r}\) periods. Every phase lasts one unit and has the same perturbation strength. Its axis in the two-dimensional contrast plane can be chosen freely.

**The minimum is exactly \(2r-1\) phases for each even \(r\ge2\).** The shortest period has a unique normalized trace as a function of strength. It is the polynomial for a majority vote of \(2r-1\) biased coins, evaluated at \(\cosh\eta\). The construction gives 3, 7, 11 and 15 phases at orders 2, 4, 6 and 8. Restricting the available rate choices to four specified rate choices is a different optimization problem.

## Which trace functions can be built?

Write \(H_j\) for a real symmetric traceless \(2\times2\) matrix with eigenvalues \(1,-1\). The normalized period is \(U(\eta)=\prod_{j=1}^b e^{\eta H_j}\). To make a physical three-state generator, extend \(H_j\) by zero on the constants and add \(-\lambda(I-\mathbf 1\mathbf 1^T/3)\) with fixed \(\lambda>0\). All off-diagonal rates are positive for small enough \(\lvert\eta\rvert\), and one full period damps the contrast plane by \(e^{-b\lambda}\).

The real lossless-filter factorization, expressed here as a quantum signal processing polynomial synthesis, gives precisely the half-traces \(p(\cosh\eta)\), where \(p\) is a real polynomial of degree at most \(b\) satisfying

\[
p(-x)=(-1)^b p(x),\qquad p(1)=1,\qquad |p(x)|\le1\quad(-1\le x\le1).
\]

For necessity put \(z=e^\eta\). Each factor is \(zP_j+z^{-1}(I-P_j)\) for a real rank-one orthogonal projection \(P_j\). The trace is a Laurent polynomial with exponents \(b,b-2,\ldots,-b\). Replacing \(z\) by \(1/z\) transposes and inverts the period matrix, which preserves its trace since its determinant is one. Pairing opposite powers gives the asserted polynomial in \((z+z^{-1})/2\). On the unit circle all the factors are unitary, so the half-trace has absolute value at most one.

For sufficiency put \(w=z^2\) and form the real polynomial

\[
A(w)=z^b p((z+z^{-1})/2).
\]

It has degree at most \(b\) and \(w^b A(1/w)=A(w)\). The trigonometric polynomial \(1-A(w)A(1/w)\) is nonnegative on the unit circle. Real Fejér–Riesz factorization gives a real polynomial \(B\) of degree at most \(b\) with \(1-A(w)A(1/w)=B(w)B(1/w)\). One obtains a real factor by grouping conjugate roots, taking one side of each reciprocal pair and half the even multiplicity at each unit-circle root. In particular \(B(1)=0\). Taking \(B=0\) also covers an identically zero residual. Form

\[
V(w)=
\begin{pmatrix}
A(w)&B(w)\\
-w^bB(1/w)& w^bA(1/w)
\end{pmatrix}.
\]

Then \(V(1)=I\), \(\det V=w^b\), and \(V(w^{-1})^T V(w)=I\). To factor it, choose a unit real vector in \(\ker V(0)\), which exists while the determinant has positive degree. If \(P\) projects onto that vector, \(V(w)(I-P+w^{-1}P)\) has polynomial entries because \(V(0)P=0\). It retains both identities for \(V(1)\) and \(V(w^{-1})^TV(w)\), and the exponent of the determinant drops by one. After \(b\) steps the inverse is polynomial by the determinant formula and has only nonpositive powers by the transpose identity. The remaining matrix is constant and equals \(I\). Undoing the steps realizes \(V\) as a product of factors \(I-P+wP\). Dividing each by \(z\) gives the desired \(e^{\eta(2P-I)}\), and the half-trace of \(z^{-b}V(z^2)\) is \(p(\cosh\eta)\).

The minimization below uses the freedom to specify a trace supplied by this classical factorization. [Doğanata, Vaidyanathan and Nguyen](https://authors.library.caltech.edu/records/mv71c-vqj75) · [Related Laurent-product synthesis by Haah](https://arxiv.org/abs/1806.10236)

## Why the majority polynomial is forced

If the small positive eigenangle is \(\theta(\eta)\sim h\eta^r\) with \(h>0\), then \(1-p(\cosh\eta)\sim h^2\eta^{2r}/2\). Since \(\cosh\eta-1\sim\eta^2/2\), \(p'\) has a zero of order \(r-1\) at \(1\). Parity gives the same multiplicity at \(-1\). Counting roots of \(p'\) yields \(b\ge2r-1\).

At equality \(p\) is odd, \(p(0)=0\), and \(p(1)=1\). Their unique solution is

\[
p_r(c)=\frac{\int_0^c(1-u^2)^{r-1}\,du}{I_r},
\qquad I_r=\int_0^1(1-u^2)^{r-1}\,du.
\]

It increases from \(-1\) to \(1\) on \([-1,1]\), so synthesis applies. For even \(r\) it bends downward immediately past \(1\), producing a genuine oscillation with

\[
1-p_r(\cosh\eta)\sim\frac{\eta^{2r}}{2rI_r},
\qquad
\theta(\eta)\sim\frac{\eta^r}{\sqrt{r I_r}}.
\]

The one-period observed contrast can be oriented positive. Indeed the normalized period has nonreal eigenvalues at small positive strength, so its upper-right entry cannot vanish in a real basis. Reflection of the axes can flip its sign. The contrast at period \(m\) is proportional to \(e^{-b\lambda m}\sin(m\theta)/\sin\theta\), so the first negative observation is at \(\lfloor\pi/\theta\rfloor+1\). At order four the trace is \((35c-35c^3+21c^5-5c^7)/16\) and the first negative period is asymptotic to \(8\pi/(\sqrt{35}\,\eta^4)\).

For a direct interpretation, take \(2r-1\) independent coins of mean \(c\) with faces \(+1,-1\). Their majority has expected sign \(p_r(c)\). Indeed the derivative of the binomial majority tail with respect to the heads probability \(x=(1+c)/2\) is proportional to \(x^{r-1}(1-x)^{r-1}\). The endpoint values fix the normalization. The coin interpretation holds on \([-1,1]\). The reversible clock evaluates the very same polynomial just beyond \(c=1\). The shifted response \((1+p_r(c))/2\) also gives the maximally flat half-band polynomial of classical filter design. [Herrmann's maximally flat filter design](https://doi.org/10.1109/TCT.1971.1083275)

More generally take an odd number \(b\) of voters and any Boolean rule that flips its answer when all votes flip, and accepts an all-positive vote. The rule may be nonmonotone. Suppose the fewest dissents that can overturn it is \(r\), and \(h_r\) sets of \(r\) dissents do so. The mean decision has odd parity and obeys the three synthesis conditions. Near the unanimous point the probability of overturning the decision has leading term \(h_r((1-c)/2)^r\). For even \(r\) this gives a reversible clock with eigenangle \(2^{1-r}\sqrt{h_r}\,\eta^r+O(\eta^{r+2})\). Thus a combinatorial certificate size sets the delay exponent, and the number of minimum certificates sets its coefficient.

The [checker](switching_filter_check.py) builds the scalar response symbolically, removes its repeated root exactly, then numerically factors it and recovers the real axes. It multiplies the resulting matrices independently at real and imaginary strengths for orders 2, 4, 6 and 8. The filter synthesis and flat polynomial have established precedents. Priority for their application to posterior reversals in reversible three-state schedules is unverified.
