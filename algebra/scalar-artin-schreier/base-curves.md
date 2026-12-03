# The price of a single ramification jump on a pointed curve

A fixed genus-two curve can require an arbitrarily high pole order to make four prescribed scalars unramified while splitting only at zero. For each prime $n\ge5$, an explicit choice of marked point and four scalars forces the exact pole order $2^{n+1}$. Another four-element set at the same point costs only four. The [construction and finite check](#four-unramified-parameters-can-cost-arbitrarily-large-pole-order) follow from the classification below.

On an elliptic curve over the algebraic closure of a field of characteristic \(p\), prescribe a finite additive subspace \(U\) of multipliers for which a scalar Artin–Schreier cover splits. Require one pole at a marked point and generic upper ramification jump one. The smallest pole order of the input is \(p|U|\). On an ordinary elliptic curve one can also prescribe *any* additive subspace \(W\) containing \(U\) with index \(p\) as the unramified locus, at that same cost. On a supersingular elliptic curve the entire unramified locus equals \(U\). The smallest example already gives ramified, connected unramified, and split fibers of one equation.

## A check on the polynomial result

I checked the degree lower bound, coefficient reversal, finite-field descent and support criterion in the [original note](NOTES.md). In the chain with least and greatest occupied indices \(l,J\), its reversed polynomial has nonzero linear term and degree exactly \(p^{J-l}\). Thus its kernel has exactly that size over the algebraic closure, including when the original lowest coefficient vanishes. At a lower jump the previously surviving set is finite, which is exactly what the hyperplane-avoidance proof needs. The row test first finds a polynomial *supported in* the chosen subset. Taking a smallest feasible subset then gives equality of support sizes. I found the statements valid with the coefficient fields specified there.

For any finite set of poles on the projective line one may independently specify a local flag at each pole. In the local parameter \(u=x-a\), use the original construction in \(1/u\), and add the resulting rational functions. The terms from other points are regular and contribute no ramification at this point. Use a polynomial for a pole at infinity. The minimum degree of the polar divisor is the sum of the local sharp bounds. Positive genus introduces two issues. Global principal parts satisfy linear constraints, and a cover unramified at all points may still be connected.

## One pole on a curve of arbitrary genus

Let \(C\) be a smooth connected projective curve over \(K=\overline{\mathbb F}_p\), let \(P\in C(K)\), and fix a uniformizer \(u\) at \(P\). Write \(x=u^{-1}\) as a local Laurent series. A principal part is a polar Laurent polynomial modulo series regular at \(P\). Write \(\delta\) for its obstruction to coming from a rational function with all its poles at \(P\). Explicitly, on principal parts of order at most \(n\), this is the boundary map of
\[
 0\longrightarrow\mathcal O_C\longrightarrow\mathcal O_C(nP)
 \longrightarrow\mathcal O_C(nP)/\mathcal O_C\longrightarrow0 .
\]
Its target is the \(g\)-dimensional \(K\)-space \(H^1(C,\mathcal O_C)\). Taking \(p\)-th powers commutes with the obstruction via the semilinear Frobenius \(F\) on that space. Thus \(\delta(x^{p^j})=F^j v\) for \(v=\delta(x)\). Changing the uniformizer multiplies the principal part of \(x\) by a nonzero scalar. [Achter and Howe on Frobenius and Hasse–Witt matrices](https://arxiv.org/abs/1710.10726)

Choose the least \(m\ge0\) for which \(F^m v\) lies in the span of its predecessors (the empty span is zero). We have \(m\le g\). There is a unique monic additive polynomial
\[
 A(X)=\sum_{j=0}^m a_j X^{p^j},\qquad a_m=1,
 \qquad \sum_j a_j F^j v=0.
\]
Choose a rational function \(z\) with principal part \(A(x)\) and no other pole. Its ambiguity is an additive constant. Define \(B\) to be the set of all \(s\in K\) for which \(y^p-y=s z\) is unramified everywhere.

**Theorem.** Every nonconstant rational input \(f\) with only pole \(P\) whose scalar family has generic jump one is, up to a constant, of the form
\[
 f=\sum_{j=l}^J c_j z^{p^j},\qquad c_l c_J\ne0 .
\]
Every such expression qualifies. Distinct coefficients give distinct polar parts. The primitive pencil \(s z\) splits exactly at zero. Write
\[
 B=\ker\!\left(\sum_{j=0}^m (a_j T)^{p^{m-j}}\right).
\]
For an arbitrary finite additive subspace \(U\) of dimension \(r\), the least input pole order with split locus exactly \(U\) is \(p^m|U|\).

More precisely, prescribe also a finite unramified locus \(W\supseteq U\). Put \(S_U(T)=\prod_{v\in U}(T-v)\). The pair occurs exactly when for some integer \(J\ge r\),
\[
                S_U(W)=\lambda B^{p^J}\qquad (\lambda\in K^\times),
\]
where powers act elementwise. The minimum pole order is \(p^{m+J}\) for the least such \(J\). The test is finite up to periodicity because \(B\) lies in a finite field. In particular every pencil has \(|W|/|U|=|B|\). The shape condition can impose more than this ratio when \(B\) has dimension at least two.

**Proof.** The generic reduced jump equals the largest prime-to-\(p\) part among the exponents of the polar part. Indeed, reduction within a chain gives a nonzero additive polynomial in the parameter after a Frobenius power, as in the polynomial proof. Thus generic jump one means exactly that the polar part uses only powers \(x^{p^j}\). If its greatest index is \(k\), then \(k\ge m\) by the defining minimal relation. Subtract a scalar multiple of \(z^{p^{k-m}}\) to remove that term. Induction gives the displayed form and also proves uniqueness by the distinct pole orders. The form conversely has a nonempty polar part supported in powers of \(p\).

The local coefficient of \(x\) for the primitive pencil is \(\sum_j (s a_j)^{1/p^j}\). Vanishing of this coefficient is equivalent to membership of \(s\) in the displayed \(B\). A regular remainder defines a split extension of the completed local ring by Hensel's lemma and the algebraically closed residue field. Now assume \(s z=h^p-h\) for a rational \(h\) and some nonzero \(s\). Such an \(h\) would have just one pole. In its principal part, a chain with prime-to-\(p\) part greater than one would leave a nonzero highest term in that chain of \(h^p-h\). Thus \(h\) has a polar part supported in \(p\)-powers with leading order smaller than \(p^m\), contradicting minimality (for \(m=0\), the required pole order is already nonintegral). This proves the assertion about splitting.

Globally \(t f\) is Artin–Schreier equivalent to \(s(t)z\), where
\[
 s(t)=\sum_{j=l}^J (t c_j)^{1/p^j}.
\]
Constants can be removed over \(K\). The polynomial \(s(T)^{p^J}\) is separable, of degree \(p^{J-l}\), with root space exactly the splitting locus \(U\). It must be \(c S_U(T)\) for a nonzero scalar \(c\). Hence \(J-l=r\) and the unramified parameters satisfy \(c S_U(t)\in B^{p^J}\). Conversely given any \(J\ge r\) and \(c\ne0\), reverse the coefficients of \(cS_U\) with inverse Frobenius powers to construct the chain from \(l=J-r\) through \(J\). This realizes its full unramified preimage. Since \(U\subseteq W\) and \(\ker S_U=U\), the test on the image of \(W\) gives precisely the desired preimage. Finally the pole order is \(p^{m+J}\). Taking \(J=r\) suffices whenever only \(U\) is prescribed.

## Splitting factors out on any base curve

Fix any smooth projective connected base curve over \(K\), a polar support, and the generic local jumps at its points. Suppose a nonconstant scalar pencil with this generic data exists. Let \(D_0\) be the minimum degree of the polar divisor for this data among pencils splitting only at zero. For any finite additive subspace \(U\subset K\), the minimum for exactly that split locus is
\[
                               |U|D_0.
\]
In fact the *set of possible polar divisors* is \(|U|\) times the corresponding set with split locus zero. Here only the generic jumps and the splitting scalars are prescribed. Prescribing the nonsplit unramified scalars as well imposes the additional restrictions exhibited above.

To see this, for a nonzero splitting scalar \(b\) write \(b f=g^p-g\) globally. The polar divisor of \(f\) is \(p\) times that of \(g\), with the same support. At every scalar there is a global change of variable giving
\[
            t f\equiv \bigl((t/b)^{1/p}-t/b\bigr) g\pmod{h^p-h}.
\]
The map \(t\mapsto (t/b)^{1/p}-t/b\) is additive, surjective, and has kernel \(b\mathbb F_p\). It carries the splitting space of \(f\) onto that of \(g\), reducing its dimension by one. The generic jumps are preserved because preimages of finite exceptional sets are finite. A nonconstant input has finite split locus, as its splitting scalars must lie in the kernel of a nonzero coefficient of a reduced principal part at a pole. Iterating proves the lower bound and gives a primitive pencil for every realizable set of generic data.

Conversely start with any primitive \(g\). With \(r=\dim U\), choose coefficients \(c_j\) such that
\[
 \left(\sum_{j=0}^r (c_j T)^{1/p^j}\right)^{p^r}=S_U(T).
\]
They exist by coefficient reversal, and \(c_r\ne0\) since \(S_U\) has nonzero linear term. Take \(f=\sum_{j=0}^r c_j g^{p^j}\). Globally its class at \(t\) equals the class of \(S_U(t)^{1/p^r} g\). This surjective parameter change has kernel \(U\) and preserves the generic jumps. At every pole the largest summand has strictly highest order, multiplying the whole polar divisor by \(|U|\). The construction is over the algebraic closure.

## Elliptic curves in every characteristic

For genus one, \(v\ne0\) because there is no rational function with a single simple pole on an elliptic curve. Thus \(m=1\). On an ordinary elliptic curve Frobenius is bijective on \(H^1(\mathcal O_C)\); the polynomial \(A=X^p+a_0X\) has \(a_0\ne0\) and \(B\) is a line over \(\mathbb F_p\). Any \(W\supseteq U\) of index \(p\) has \(S_U(W)\) a line as well. All lines are scalar multiples of one another, so \(J=r\) qualifies. On a supersingular elliptic curve Frobenius vanishes, \(A=X^p\) and \(B=0\). The minimum for a prescribed unramified locus of size \(N\) is thus \(N\) in the ordinary case (where \(N\ge p\)) and \(pN\) in the supersingular case. Each ramified fiber has genus \(p\) by Riemann–Hurwitz and different exponent \(2(p-1)\); the connected unramified fibers have genus one. [Hasse–Witt and Cartier–Manin matrices](https://arxiv.org/abs/1710.10726)

**A pair over the binary field.** On \(E_o:Y^2+XY=X^3+1\), let \(u=X/Y\) at infinity. The equation gives \(X=u^{-2}+u^{-1}+1/X^2\), whose last term is regular. On \(E_s:Y^2+Y=X^3\) the corresponding formula is \(X=u^{-2}+1/(uX)\), again with regular last term. The primitive function on both curves is the global \(X\). At \(t=1\) the first equation \(Z^2-Z=tX\) gives a connected unramified double cover; the second gives a genus-two ramified cover. At zero each splits, and at all other scalars both are ramified. This example can be checked entirely by these expansions and the absence of a function with a single simple pole.

## Four unramified parameters can cost arbitrarily large pole order

Fix the smooth projective model of the binary curve
\[
 C:\quad Y^2+Y=X+1/X+1/(X+1).
\]
For each prime integer \(n\ge5\) one can choose a marked point \(P\) on this *same curve* and four scalars \(W\), including zero, such that a pencil with a single pole at \(P\), generic jump one, split locus \(\{0\}\) and unramified locus \(W\) has minimum input pole order
\[
                              2^{n+1}.
\]
The genus of the base, the local jumps, and the cardinalities of both loci stay fixed. The marked point and the actual four scalars vary. The cost measures the original rational function with the parameter labels fixed. When only zero splits, the classification forces every realizing input to be a scalar multiple of a Frobenius power of the primitive function, up to a constant. A Frobenius relabelling therefore identifies the individual geometric fibers across these examples at the same point. Even the cheapest profile with the same cardinalities at the *same* point costs just four.

**Calculation on the curve.** The three simple poles at \(0,1,\infty\) give genus two by Riemann–Hurwitz. The differentials \(dX/X\) and \(dX/(X+1)\) form a basis of regular differentials. At a finite branch point, the pullback of \(dX\) has order two by the different exponent. At infinity its order is \(-4+2=-2\), canceled by either denominator. Independence follows by taking the ratio of the two differentials.

Take \(a\in\mathbb F_{2^n}\setminus\mathbb F_2\) and either point \(P\) above \(a\). Use \(u=X-a\). By the residue pairing, the obstruction of \(u^{-2^j}\) has coordinates
\[
            (a^{-2^j},(a+1)^{-2^j})
\]
against this basis. This also follows by expanding the differentials in \(u\) and reading the coefficient of \(u^{-1}du\). Thus the primitive polynomial \(A\) from the theorem is \(S_L\), where \(L\) is the binary span of \(1/a\) and \(1/(a+1)\). These nonzero elements are distinct. The polynomial has degree four and \(m=2\).

There is also a direct formula for a primitive function. Put \(M=S_L(1/(X-a))\). At the other point above \(a\), take the polar part of \(YM\) in the parameter \(u\), representing it by a polynomial \(h\) in \(1/u\) with zero constant term. Then \(z=YM+h\) is regular there, and has principal part \(M\) at \(P\), since the two local branches of \(Y\) differ by one. The zeros of \(M\) at \(X=0,1,\infty\) cancel the poles of \(Y\) there. This produces \(z\) with pole order four at the one prescribed point.

**Why the four scalars cost so much.** The primitive unramified space \(B\) is a binary plane inside \(\mathbb F_{2^n}\). Indeed, on that finite field the linear map \(s\mapsto\sum_j (a_j s)^{2^{-j}}\), using the coefficients of \(A\), is the adjoint of \(w\mapsto A(w)\) for the nondegenerate absolute trace pairing. Their kernels have equal dimension two. The fourth power of the adjoint is the local polynomial defining \(B\), of degree four with nonzero linear term. Thus these four finite-field roots exhaust its geometric kernel.

The planes \(B,B^2,\ldots,B^{2^{n-1}}\) are pairwise distinct up to multiplication by any nonzero scalar. A homothety relating two of them would give a nontrivial stabilizer of the homothety class under the cyclic group of prime order \(n\). Then \(B^2=cB\) for some \(c\), which belongs to \(\mathbb F_{2^n}^\times\) by taking any ratio of corresponding nonzero elements. The plane \(c^{-1}B\) would be stable under squaring. The induced permutation of its three nonzero vectors has order dividing both \(n\) and 6, hence fixes all three. Only one nonzero element of \(\mathbb F_{2^n}\) is fixed by squaring.

Now set \(U=0\) and \(W=B^{2^{n-1}}\). The first qualifying exponent in the theorem is exactly \(J=n-1\); the function \(f=z^{2^{n-1}}\) attains the minimum. For \(n=5\), the checker tests all 30 eligible abscissas, the five candidate homothety classes at each, and the reduced local coefficients for all 32 parameter values in each resulting degree-64 example. Run `python3 -B algebra/scalar-artin-schreier/check_base_curves.py` from the repository root. [Checker](check_base_curves.py)

A four-element target can also be impossible at every pole order. At a point from the \(n=5\) example, take \(W\) to be the trace-zero plane of \(\mathbb F_8/\mathbb F_2\). The ratio of any two distinct nonzero elements lies in \(\mathbb F_8\setminus\mathbb F_2\). Every corresponding ratio for a scalar multiple of a conjugate of \(B\) belongs to \(\mathbb F_{32}\), and the two fields intersect in \(\mathbb F_2\). Thus no such multiple equals \(W\).

## Scope and prior work

The argument uses the usual principal-part obstruction, Frobenius on coherent cohomology, and reduction of Artin–Schreier equations. The unramified covers themselves are classical. Searches on these ingredients and on exponential sums on elliptic curves did not establish priority for the single-generator statement or the simultaneous minimum for the two scalar loci. A related geometric description to examine is the additive extension of the Jacobian associated with modulus \(2P\). The calculation above works directly on the curve. [Brion on anti-affine algebraic groups](https://www-fourier.univ-grenoble-alpes.fr/~mbrion/ag.pdf) · [Kohel and Shparlinski on exponential sums on elliptic curves](https://www.i2m.univ-amu.fr/perso/david.kohel/pub/character.pdf)
