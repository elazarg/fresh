# Earlier scalar families and sums of polynomial values

## An explicit predecessor

Barreto-Castañeda, Jarquín-Zárate, Rzedowski-Calderón and Villa-Salvador exhibit a genus drop caused by a scalar in Example 4.6 of their 2016 preprint. For odd \(p\) and \(\mu\in\mathbb F_{p^2}\setminus\mathbb F_p\), their elementary abelian extension has an equation \(Y^{p^2}-Y=f(X)\) with
\[
f(X)=X^p+X+\mu(X^{2p}+X^2).
\]
Its degree-\(p\) quotient curves have equations \(Z^p-Z=tf(X)\), with the quotient character indexed by \(t\in\mathbb F_{p^2}^{\times}\) up to multiplication by \(\mathbb F_p^{\times}\). The authors use unequal jumps in these quotients to obstruct a change of generator to a right-hand side with prime-to-\(p\) pole order. Their Proposition 3.1 attributes the scalar description of all degree-\(p\) subextensions to Garcia and Stichtenoth. [Barreto-Castañeda et al., Proposition 3.1 and Example 4.6](https://arxiv.org/pdf/1606.02354#page=3)

We can identify their full geometric scalar profile. Put \(E=\{s:s^p+s=0\}\), a line over \(\mathbb F_p\) in \(\mathbb F_{p^2}\). The two reduced coefficients, raised to the \(p\)th power, are \((\mu t)^p+\mu t\) at \(X^2\) and \(t^p+t\) at \(X\). The lines \(\mu^{-1}E\) and \(E\) are distinct. Hence the jump is two away from \(\mu^{-1}E\), one on that line away from zero, and the zero fibre splits. Its ordinary degree \(2p\) attains our \(d_1|V_1|\) bound. The scalar mechanism, an exceptional additive line and an optimal example all have a concrete antecedent.

Two other neighboring literatures sharpen the scope of the question.

* Dalawat computes the relation between the pole filtration on Artin–Schreier classes and ramification groups in elementary abelian extensions of local fields. Applied to a scalar family, the character subspaces of bounded conductor arise by pulling this filtration back along \(t\mapsto[tf]\). [Dalawat, *Further remarks on local discriminants*](https://arxiv.org/abs/0909.2541)
* Rojas-León and Wan study precisely the cohomology of the varying multiplier in an exponential sum \(\sum_x\psi(tf(x))\). Their Section 2 assumes \(\deg f\) prime to \(p\) and obtains constant rank \(\deg f-1\) on the nonzero parameter line. In our family it is the reduced pole degree after specialization that controls this number. For \(b_f(t)>0\), the exponential-sum L-polynomial at \(t\) has degree \(b_f(t)-1\), by the classical polynomial case. This transfers every constructed flag to a degree profile of L-polynomials. [Rojas-León and Wan, Section 2](https://personal.us.es/arojas/files/artin-schreier.pdf#page=5) · [Lauder and Wan, Section 2](https://people.maths.ox.ac.uk/lauder/papers/LWASNov21.pdf#page=4)

The remaining priority candidate is the simultaneous prescription of arbitrary embedded exceptional subspaces over the algebraic closure, with the sharp ordinary-degree minimum. Searches under elementary abelian generators in normal form, ramification filtrations, scalar additive characters, trace adjoints and linearized polynomials located the preceding works. I did not find a statement of the full optimization in those sources. A result about the smallest pole of a generator of a fixed elementary abelian extension could overlap with it under different terminology.

## When three values fill an additive subspace

Let \(f\in\mathbb F_Q[x]\) be nonconstant with \(f(0)=0\) and \(Q\) a power of \(p\). Write \(b(t)\) for the geometric reduced pole degree of \(tf\), \(d=\max_t b(t)\), and set
\[
 W=\{t\in\mathbb F_Q:b(t)=0\},\qquad
 H=\{a\in\mathbb F_Q:\operatorname{Tr}_{Q/p}(ta)=0\text{ for every }t\in W\}.
\]
Thus \(W\) is the rational part of the last subspace in the prescribed flag.

**Consequence.** All values of \(f\) lie in \(H\). For \(a\in H\), the number \(R_3(a)\) of ordered triples with \(f(x)+f(y)+f(z)=a\) satisfies
\[
 \left| R_3(a)-|W|Q^2 \right|
 \le \sqrt Q\sum_{t\in\mathbb F_Q\setminus W}(b(t)-1)^3.
\]
In particular, \(3 f(\mathbb F_Q)=H\) whenever \(Q>(d-1)^6/|W|^2\), where \(3A=A+A+A\). This identifies both the attainable targets and an explicit field size from which the description holds. The bound with the sum also accounts for intermediate strata.

**Proof.** Use \(\chi_t(a)=\exp(2\pi i\operatorname{Tr}_{Q/p}(ta)/p)\) and \(S_t=\sum_x\chi_t(f(x))\). Reduction removes terms of the form \(g^p-g\) with \(g\in\mathbb F_Q[x]\), since this field contains unique \(p\)-th roots of its coefficients. For \(t\in W\) the whole reduced representative is zero, so \(\chi_t(f(x))=1\) for every \(x\), proving the containment. For every remaining \(t\), the classical one-variable Weil bound gives \(|S_t|\le(b(t)-1)\sqrt Q\), including the exact vanishing when \(b(t)=1\). Fourier inversion gives \(R_3(a)=Q^{-1}\sum_t\chi_t(-a)S_t^3\). Each of the \(|W|\) characters contributes \(Q^2\) on \(H\). Applying the triangle inequality to the rest gives the estimate. Bounding the sum by \(Q(d-1)^3\) gives the sufficient size condition. [Lauder and Wan, polynomial exponential sums](https://people.maths.ox.ac.uk/lauder/papers/LWASNov21.pdf#page=4)

**Three summands can be necessary over arbitrarily large fields.** Work over \(\mathbb F_{3^m}\) with \(m\) odd. Set \(h(x)=(x^2+1)^2-1\) and \(A(z)=z^3+z\). The value \(-2\) is absent from \(h(\mathbb F_Q)+h(\mathbb F_Q)\). Such a representation would yield two squares summing to zero. Since \(-1\) is a nonsquare, both summands would vanish, forcing \(x^2=-1\). The additive polynomial \(A\) is bijective on these fields for the same reason. Thus \(A(-2)\) is absent from the two-fold sum for \(f=A\circ h\). The reduced coefficient of \(h\) in \(tf\) is \(t^{1/3}+t\), and \(h=x^4+2x^2\) is already reduced. The geometric splitting space is \(\ker A\), a line. Its intersection with every field in this sequence is zero, so \(H=\mathbb F_Q\) and \(d=4\). Three values cover the entire field as soon as \(3^m>729\), in particular for every odd \(m\ge7\).

In fact the two-fold sum misses **exactly** the two nonzero prime-field elements for odd \(m\ge5\). In characteristic three, \(h(x)=x^4-x^2\). The invertible substitution \((x,y)\mapsto(x+y,x-y)\) sends \(h(x)+h(y)\) to its negative by the binomial formula. Thus both \(1\) and \(-1\) are absent. For any remaining nonzero target \(a\), the plane quartic \(h(x)+h(y)=a\) is smooth over the algebraic closure. In the affine chart its possible critical values are \(0,1,-1\), since \(h'(x)=x^3+x\) and \(h\) takes only \(0,-1\) at its roots. At infinity the two partial derivatives with respect to \(x,y\) cannot vanish together. Smoothness implies geometric irreducibility by Bézout, and its genus is three. The Hasse–Weil lower bound \(Q+1-6\sqrt Q\) is positive for \(Q\ge243\). Every rational point is affine because \(x^4+y^4=0\) has no projective solution over these fields. Target zero is already attained. The bijection \(A\) permutes \(\{1,-1\}\), giving the claim for \(f\). The three-fold sum fills the field here by counting as well. The image of \(h\) has at least \(Q/4>2\) elements, so some translate of any target by an image element avoids the two missing values.

## Finite check with nontrivial trace obstruction

Take \(f(x)=x^{12}+x^3+x^2+x\) over \(\mathbb F_{16}\). Jumps 3 and 1 have multiplicities 12 and 2, and the two scalars in \(\mathbb F_2\) split. The eight attainable targets form the absolute-trace-zero hyperplane. The refined bound gives \(|R_3(a)-512|\le384\) there. Exhaustion gives 384 at two targets, 512 at four, 608 at one and 672 at one. From the repository root run `.venv/bin/python -B algebra/scalar-artin-schreier/check_sums.py`. The second check tests the two-summand obstruction and three-summand coverage directly in the field with 2,187 elements. [Checker](check_sums.py)

The Fourier argument is a consequence of the classical Weil bound. The flag supplies the individual error terms and the trace constraints. The numerical threshold is sufficient and generally leaves room for improvement.
