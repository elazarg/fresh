# Reading the minimum pole order from differentials

For a scalar family of generic jump one, the pointed-curve calculation reduces the minimum pole order to \(p^{m(P)}|U|\), where \(U\) is the prescribed splitting space. Here is how to read that exponent as the marked pole \(P\) varies on a fixed curve. It connects the optimization to the classical Cartier points of a curve. [Pointed-curve theorem](base-curves.md) · [Baker, *Cartier points on curves*](https://academic.oup.com/imrn/article-abstract/2000/7/353/880928)

Let \(g\ge1\). On \(H=H^1(C,\mathcal O_C)\), decompose the semilinear Frobenius into its invertible and nilpotent parts \(H_s\oplus H_n\) by taking the image and kernel of a sufficiently high power. Let \(f=\dim H_s\) (the p-rank), and let \(\nu\) be the least integer such that \(F^\nu H_n=0\), with \(\nu=0\) when \(H_n=0\). At \(P\), take \(v=\delta(u^{-1})\) for any local uniformizer \(u\). Write \(v_s,v_n\) for its components and put \(h(P)=\min\{j:F^jv_n=0\}\).

Choose a Frobenius-fixed basis on \(H_s\). Such a basis exists over the algebraic closure by Frobenius descent (equivalently Lang's theorem for the general linear group). Write \(r(P)\) for the dimension over \(\mathbb F_p\) of the span inside \(K\) of the coordinates of \(v_s\) in this basis. Basis changes lie in \(\mathrm{GL}_f(\mathbb F_p)\), so this rank is intrinsic. Rescaling \(v\) by changing the uniformizer preserves both integers. [Achter and Howe on Hasse–Witt and Cartier–Manin matrices](https://arxiv.org/abs/1710.10726)

**Pointwise formula.** At a prescribed pole \(P\), write \(W\) for the unramified scalar locus of a realized family, and \(U\) for its split locus. Then
\[
 m(P)=r(P)+h(P),\qquad |W|/|U|=p^{r(P)} .
\]
In particular, for all but finitely many \(P\), the least pole order for a prescribed split space \(U\) is \(p^{f+\nu}|U|\), and every such family has exactly \(p^f|U|\) unramified scalars.

**Proof.** The first \(h=h(P)\) iterates of \(v_n\) are independent. In a putative dependence, apply a Frobenius power that takes the earliest nonzero term to the last nonzero iterate and kills all later terms. From iterate \(h\) onward the orbit is in \(H_s\). Its first \(r=r(P)\) vectors there are independent and span the whole tail. Indeed, in fixed coordinates the columns are successive Frobenius powers of the coordinate list. Choosing \(r\) independent coordinates gives an invertible Moore matrix: a nonzero additive equation of height less than \(r\) cannot vanish on the \(p^r\) elements they span. Every other coordinate is an \(\mathbb F_p\)-linear combination of these \(r\). The tail span is Frobenius stable, and Frobenius acts bijectively on it.

It follows that the first relation is at \(m=h+r\). If \(r>0\), its earliest nonzero coefficient is exactly at index \(h\), since consecutive blocks of \(r\) tail vectors are independent. For \(r=0\) the relation is the single term at \(h\). Consequently the reversed separable polynomial defining the primitive unramified locus has degree \(p^{m-h}=p^r\). The pointed-curve theorem now gives both assertions about the scalar loci.

For genericity, the residue pairing with \(v\) sends \(\omega=a(u)\,du\) to \(a(0)\). Thus \([v]\) is the canonical image of \(P\); its image spans \(\mathbb P(H)\) since a differential vanishing everywhere is zero. A failure of \(r=f\) puts \([v]\) in one of finitely many hyperplanes (one for each nonzero relation with prime-field coefficients, up to scalar). For \(\nu>0\), a failure of \(h=\nu\) puts it in the proper linear space defined by \(F^{\nu-1}v_n=0\). Each proper space cuts the curve in finitely many points, with empty intersection allowed. This proves the generic formula.

## An exact set of exceptions in ordinary genus two

Here \(f=2\) and \(\nu=0\). In a fixed Frobenius basis the canonical map sends \(P\) to \([a:b]\) on the projective line. The exponent is one if \([a:b]\in\mathbb P^1(\mathbb F_p)\) and two otherwise. Thus precisely the \(p+1\) canonical fibers over those directions support a pole of order \(p|U|\). Elsewhere the sharp cost is \(p^2|U|\). A fiber can be ramified, so the number of geometric points need not be twice the number of fibers. These exceptional points are Baker's Cartier points: the Frobenius orbit of their canonical line has dimension one. The interpretation as a drop in the minimum pole order follows from the scalar-family theorem above. [Baker](https://academic.oup.com/imrn/article-abstract/2000/7/353/880928)

In larger ordinary genus the exceptional locus for the *first* decrease in cost is the union of the zero divisors of the differentials corresponding to all \((p^g-1)/(p-1)\) prime-field projective directions in the dual fixed coordinates. Counting multiplicities across divisors gives exactly \((2g-2)(p^g-1)/(p-1)\), since each nonzero regular differential has a zero divisor of degree \(2g-2\). Intersections record further drops of rank. This is an application of the canonical linear system and Frobenius linear algebra to the one-pole optimization.

## A fixed four-element target picks out exactly twelve poles per price

Return to the genus-two example \(Y^2+Y=X+1/X+1/(X+1)\) in the pointed-curve note, in characteristic two. Prescribe splitting only at zero and prescribe the entire four-element unramified space \(W\) in advance. In this calculation \(W\) is an embedded additive plane, so its actual scalar values are part of the input.

For a binary plane \(L\) write \(S_L(T)=T^4+cT^2+eT\) and set
\[
 I(L)=c^3/e^2.
\]
This is a complete invariant for multiplication of the plane by a nonzero scalar. Under scaling by \(s\), the coefficients become \(s^2c,s^3e\). When \(c\ne0\), choose the unique \(s\) giving the desired new quadratic coefficient. Equality of the invariants then gives the desired linear coefficient by injectivity of squaring. When \(c=0\), a cube root matches the linear coefficient. This is the binary plane case of the known separating Dickson invariants for additive subgroups of fields. [Campbell, Chuai, Shank and Wehlau](https://arxiv.org/abs/1610.03709)

Let \(\theta=I(W)\ne0\) have degree \(n\) over \(\mathbb F_2\). Across the entire fixed base curve, **exactly \(12n\) geometric marked points** permit the requested one-pole, generic-jump-one family. For each \(j=0,\ldots,n-1\), exactly twelve of these points have least possible pole order \(4\cdot2^j\). All other points fail to realize this target. This counts both points above an unbranched abscissa separately.

To see this, let \(X(P)=a\notin\{0,1,\infty\}\). The obstruction plane \(L\) is spanned by \(1/a,1/(a+1)\). After a common scaling it is the span of \(1,a\). Direct multiplication of its four linear factors gives
\[
             I(L)=R(a)=\frac{(a^2+a+1)^3}{(a^2+a)^2}.
\]
The primitive unramified plane \(B\) is defined by the reversed equation \(e^4 T^4+c^2 T^2+T=0\), hence \(I(B)=I(L)^2\). The pointed-curve shape criterion now reads
\[
                          \theta=R(a)^{2^{j+1}} .
\]
The least admissible \(j\ge0\) gives the cost \(4\cdot2^j\). There are exactly \(n\) possible values of \(R(a)\), one for each position in the Frobenius orbit of \(\theta\). For each such nonzero value \(z\), clearing denominators in \(R(a)=z\) gives a degree-six polynomial. Its derivative is \((a^2+a+1)^2\), so all six roots are simple, and none is \(0,1,\infty\). The cover has two distinct points above each. At the three branch points the canonical direction is one of the three binary rational directions (the map off the branch points is \([a+1:a]\) and extends there). Thus \(r(P)=1\), which rules out a four-element unramified space when the split locus has size one. This proves the count. For \(\theta=0\), the two roots of \(a^2+a+1=0\) instead give four geometric marked points, all at cost four.

Every value of \(\theta\) occurs: take the roots of \(T^4+cT^2+T\) for a cube root \(c\) of \(\theta\). Thus the count gives arbitrarily long sequences of least pole orders. The order jumps arise because Frobenius moves the specified scalar plane. If multipliers may be relabelled by Frobenius, these cases describe the same fibers after that relabelling.

For a target of invariant degree five, polynomial arithmetic confirms five disjoint square-free sextics and 60 geometric marked points. A separate check compares the invariant with local reductions at all 30 nonbinary abscissas over the 32-element field. Run `.venv/bin/python -B algebra/scalar-artin-schreier/check_moving_pole.py` from the repository root. [Checker](check_moving_pole.py)
