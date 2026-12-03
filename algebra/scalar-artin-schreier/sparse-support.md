# A coefficient field can cost arbitrarily many monomials

The least degree for a Frobenius-stable flag is the same over the prime field and its algebraic closure. The least number of monomials at that degree can change by an unbounded amount. For instance, one characteristic-two family needs 15 terms over the binary field and 13 over the four-element field. Raising the degree budget never improves either count. [Degree theorem and coefficient reversal](NOTES.md)

## Two traces and their common kernel

**Theorem.** Take coprime odd integers \(3\le a<b\), set \(n=ab\), and let \(U=\mathbb F_{2^n}\). Let \(T_a,T_b\) be the traces of \(U\) to its subfields of degrees \(a,b\) over \(\mathbb F_2\), and set \(W=\ker T_a\cap\ker T_b\). Among linearized polynomials whose kernel on \(U\) equals \(W\), the exact minimum number of terms is

| Coefficient field | Minimum |
|---|---:|
| \(\mathbb F_2\) | \(b+2a-4\) |
| Any proper finite extension of \(\mathbb F_2\), or its algebraic closure | \(a+b-1\) |

Take \(a\) odd and \(b=a+2\). The difference \(a-3\) has no upper bound.

For the Artin–Schreier family, prescribe reduced pole order 5 outside \(U\), order 3 on \(U\setminus W\), and splitting on \(W\). The top chain costs two terms over every coefficient field, for instance \(x^{5\cdot 2^n}+x^5\). Reverse the coefficients of a lower-chain witness by the Frobenius rule in the degree theorem. Every construction below uses indices at most \(n-1\) before reversal, so it fits within the sharp degree \(5\cdot 2^n\). Adding two to each entry in the table gives the minimum for the whole family. On the connected strata the genera are two and one.

**The coefficient array.** On \(U\), combine powers \(x^{2^k}\) with the same \(k\bmod n\). This can only decrease support. The resulting polynomial is unique since its degree is less than \(2^n\). The trace pair has image the space of pairs \((u,v)\in\mathbb F_{2^a}\oplus\mathbb F_{2^b}\) with equal absolute trace. Indeed, under the nondegenerate trace pairings the adjoint is \((c,d)\mapsto c+d\), whose kernel is the common copy of \(\mathbb F_2\). The image has dimension \(a+b-1\), and trace transitivity gives the stated equality.

Any additive map on \(U\) killing \(W\) factors through that image and extends linearly to the direct sum. Write each summand map as a linearized polynomial, with coefficients in the algebraic closure. This representation follows by interpolation on a binary basis using the invertible Moore matrix. Index the \(n\) coefficients on \(U\) by the pair of residues \((i,j)=(k\bmod a,k\bmod b)\). Expanding the two traces gives the array
\[
                        M_{ij}=u_i+v_j .
\]
If the kernel is exactly \(W\), both lists are nonconstant. For example, a constant row list gives an array depending only on the column index and hence a map factoring through \(T_b\), of rank at most \(b<a+b-1\). Moreover \(1\notin W\), as both extension degrees are odd.

**The geometric minimum.** For nonconstant lists of lengths \(a,b\), the number of equal pairs is at most \((a-1)(b-1)+1\). To see this, write the count as the scalar product of the two lists of value multiplicities. Sorting both in decreasing order maximizes this product. Moving mass to the largest entry until the multiplicities are \((a-1,1)\) and \((b-1,1)\) maximizes it again. As both lengths are at least three, equality requires these two distributions and matching both their majority and minority values. In the equality case the \(a+b-2\) nonzero coefficients all have the same value. Their sum vanishes, so the map kills 1. The required lower bound follows.

Over \(\mathbb F_4\) the polynomial \(T_a+\alpha T_b\), with \(\alpha\notin\mathbb F_2\), has exactly \(a+b-1\) occupied entries, and its kernel on \(U\) is \(W\) since \(\alpha\notin U\). This witness also works with any coefficient field containing an element outside \(U\). For a proper extension \(E/\mathbb F_2\) inside \(U\), pick a prime divisor of \([E:\mathbb F_2]\). It divides \(a\) or \(b\). In the first case choose a nonzero \(\alpha\) of absolute trace zero in the corresponding prime-degree subfield of \(E\cap\mathbb F_{2^a}\). Its trace from \(\mathbb F_{2^a}\) to \(\mathbb F_2\) is zero, and \(\alpha\ne 1\) because that prime degree is odd. The relation \(T_a=\alpha T_b\) forces \(T_b\in\mathbb F_2\) by subfield intersection. The value 1 would violate trace transitivity. The second case follows by interchanging the roles of the traces.

**The binary minimum.** If the coefficient array is binary it admits binary row and column lists, by taking \(u_i=M_{i0}\), \(v_j=M_{0j}+M_{00}\). With \(r,s\) ones in the two lists, its weight is
\[
                         rb+sa-2rs .
\]
Geometrically this is the number of edges crossing the cut in the complete bipartite graph with sides of size \(a,b\). Nonconstant lists give \(1\le r<a\) and \(1\le s<b\). Since the polynomial survives at 1, its binary weight is odd and hence \(r+s\) is odd. Complement both lists if necessary to arrange \(r\le(a-1)/2\). For fixed \(r\) the expression increases with \(s\). If \(r\) is even, use \(s\ge1\), giving weight at least \(2b+a-4\). If \(r\) is odd, use \(s\ge2\), giving weight at least \(b+2a-4\) since \(b\ge5\).

Equality is achieved by \(T_a+T_b+T_b^2\). Its two lists have one and two ones. If the map vanishes, \(u=T_a(x)=v+v^2\) for \(v=T_b(x)\). Their common value lies in both subfields, hence in \(\mathbb F_2\). Its absolute trace from \(\mathbb F_{2^b}\) is zero, forcing \(u=0\) and \(v\in\mathbb F_2\). Equal absolute traces of \(u,v\) now force \(v=0\). This proves the theorem.

The binary array space and its weight formula are known in coding theory as the code \(C_0(a,b)\) of Bienert and Klopsch. The trace problem adds the requirement that the restricted kernel equal \(W\). A single row already has smaller weight in the unrestricted code. I found the code and its existing weight calculation in their paper during the prior-art search. Priority for the exact kernel-constrained comparison remains unverified. [Bienert and Klopsch, §§2.2 and 3](https://doi.org/10.1007/s10801-009-0179-y)

## Checking and counting supports for a general flag

For a lower step \(W\subsetneq U\) and a proposed set of Frobenius exponents \(A\), write \(C_A\) for the space of coefficient vectors annihilating a basis of \(W\). Work first over the algebraic closure. Choose a basis \(L_1,\ldots,L_m\) of the corresponding polynomials and compute the evaluation vectors \((L_1(t),\ldots,L_m(t))\) on a basis of \(U/W\). The support works exactly when these vectors are linearly independent over \(\mathbb F_p\). Independence says that no nonzero coset vanishes identically on \(C_A\). One can then avoid all the finitely many proper hyperplanes simultaneously. The test requires two linear algebra computations on bases, polynomial in the matrix dimensions and the ambient field representation, for each chosen support. The optimization across supports remains combinatorial.

Over any finite coefficient field \(E=\mathbb F_q\), one can count all eligible coefficient vectors on a support by subspace-lattice inversion. For each intermediate binary (or more generally \(\mathbb F_p\)-linear) space \(W\subseteq S\subseteq U\), let \(m(S)\) be the dimension over \(E\) of the vectors with allowed support annihilating \(S\). Compute it by expanding the evaluation equations in a common finite extension in coordinates over \(E\). Writing \(j=\dim_{\mathbb F_p}(S/W)\), the count with exact restricted kernel is
\[
             \sum_{W\subseteq S\subseteq U}(-1)^j p^{\binom j2}\,q^{m(S)} .
\]
Indeed, \(q^{m(S)}\) counts all vectors whose restricted kernel contains \(S\). The displayed coefficients are the Möbius function of the subspace lattice, as follows by expanding \(\prod_{k=0}^{j-1}(1-p^k Z)\) at \(Z=1\). This includes coefficient vectors with zeros in the allowed support, as required when minimizing its size.

For the prime coefficient field, assume \(W,U\) stable under \(F(t)=t^p\). Write their monic subspace polynomials as \(g(F),h(F)\) by replacing \(T^{p^k}\) by the symbol \(z^k\). Their coefficients lie in \(\mathbb F_p\), so composition corresponds to ordinary multiplication. The kernel on \(U\) of a word \(L(F)\) is the root space of \(\gcd(L,h)(F)\), by Bézout. In particular \(g\mid h\), and the desired restricted kernel is equivalent to \(\gcd(L,h)=g\). These are standard properties of linearized associates. [Linearized polynomials and their algebras](https://arxiv.org/abs/1211.5475)

This gives a smaller counting formula. For each squarefree monic divisor \(s\) of \(h/g\), let \(r_s\) be the rank over \(\mathbb F_p\) of the remainders \(z^k\bmod gs\) for \(k\in A\). The exact number of successful words on the allowed support is \(\sum_s \mu(s)p^{|A|-r_s}\), where \(\mu(s)=(-1)^{\#\text{ irreducible factors of }s}\). Multiples of \(gs\) give the nullspace of that remainder matrix. Inclusion–exclusion over the additional factors proves the formula even when factors occur with multiplicity in \(h\).

## A bound from the rank of a trace map

Let \(U=\mathbb F_{p^n}\) and let \(W\) have codimension \(r>0\) in \(U\). Any linearized polynomial with kernel \(W\) on \(U\) uses at least \(\lceil n/r\rceil\) terms, over any coefficient field inside the closure. Indeed its map has the form
\[
              P(x)=\sum_{j=1}^r \beta_j\operatorname{Tr}_{U/\mathbb F_p}(\alpha_j x)
\]
with independent \(\alpha_j\) in the trace dual and independent \(\beta_j\) in its image. The coefficient at reduced index \(k\bmod n\) is \(\sum_j\beta_j\alpha_j^{p^k}\). Any \(r\) consecutive zeros would annihilate an invertible Moore matrix. Thus the circular gaps between occupied indices have lengths at most \(r\).

If \(r\mid n\), equality over the closure occurs exactly when \(W\) is a hyperplane over \(\mathbb F_{p^r}\). All gaps must then equal \(r\), giving indices in one residue class modulo \(r\). The resulting map obeys \(P(cx)=c^{p^k}P(x)\) on that subfield, so its kernel is a subspace over it. Conversely a multiple of the input inside the relative trace realizes any such hyperplane with \(n/r\) terms. In particular an additive hyperplane of \(\mathbb F_{p^n}\) always costs \(n\) terms. The Moore-matrix proof is an application of classical linearized interpolation. [Wu and Liu on linearized polynomials](https://arxiv.org/abs/1211.5475)

## Reproduction

Run `python3 -B algebra/scalar-artin-schreier/check_sparse.py` from the repository root. It checks the first strict example by ordinary polynomial arithmetic in the cyclic code, independently of the cut lower bound. It also checks the inclusion–exclusion counts against enumeration on small binary flags. [Checker](check_sparse.py)
