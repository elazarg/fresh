# Which scalars change the genus of a curve?

In characteristic two, fix the polynomial
\[
 f(x)=x^{28}+x^{10}+x^7+x^5+x^3.
\]
Vary just the multiplier in \(y^2-y=t f(x)\). The smooth projective curve has genus three for every \(t\) outside the four-element field, genus two at the two elements of \(\mathbb F_4\setminus\mathbb F_2\), and genus one at \(t=1\). At zero the cover splits into two components. These statements range over the entire algebraic closure. Degree 28 is the least possible in this scalar family for that pattern.

The exceptional scalars in this example happen to form fields. The construction works for arbitrary nested finite additive subspaces, including spaces with no multiplicative closure. The first drop alone fixes the least possible degree, however many further drops are prescribed.

## What the follow-up found

| Question | Result |
|---|---|
| Does the sharp degree determine how compact the equation is? | Changing coefficients from the binary field to the four-element field saves arbitrarily many monomials for the same prescribed flag. The proof goes through two field traces and cuts in a complete bipartite graph. [Exact sparsity theorem](sparse-support.md) |
| Can a fiber lose all ramification while staying connected? | On an ordinary elliptic base it can. A principal-part calculation classifies the one-pole scalar families of generic jump one on any smooth projective curve. [Classification and checks](base-curves.md) |
| Can four prescribed unramified scalars determine where the pole can be? | On one fixed genus-two curve, a target plane of nonzero invariant of degree $n$ allows exactly $12n$ marked points. Twelve have minimum pole order four, twelve have minimum eight, and so on through $2^{n+1}$. [Moving the pole](moving-pole.md) |
| How much does a second parameter buy? | Splitting at each of 256 first coordinates with a unique completion costs degree 96 in the example. A single scalar with the same generic jump needs at least 1,792. [Exact tradeoff for any number of parameters](several-parameters.md) |
| Do the strata control an observable over finite fields? | Three polynomial values added together fill precisely a trace-orthogonal subspace over sufficiently large fields. An explicit ternary example misses exactly two targets with two summands. [Bounds, example and prior art](related-work.md) |

A 2016 predecessor already exhibits a scalar-dependent drop and an optimal single exceptional line. The general prescribed-flag optimization and the subsequent sharp bounds are the priority questions. [Barreto-Castañeda et al., Example 4.6](https://arxiv.org/pdf/1606.02354#page=4)

## How the project survey led here

I used the project maps, the eight MSC draw reports and the proposal-round summaries to identify recurring *questions* as well as subject names. The survey is qualitative. A new MSC label often leads back to a familiar problem. [Project index](../../INDEX.md) · [Research map](../../RESEARCH.md) · [Eighth draw](../../sources/msc-draws/msc_draw_eight.md) · [Proposal round 12](../../sources/tool-proposals/12-proposals.md)

| Existing work | Recurring question |
|---|---|
| Bit arithmetic, update orders, Fitch algebras, splitting grammars | When do expressions or histories agree under every interpretation? |
| Cyclic and adic observers, current recovery, crystal distance lists | Which hidden objects yield identical measurements? |
| Self-measuring distances, looped numerals, max-affine operating points | What persists or recurs when a rule acts on its own output? |
| Queueing, packing, scheduling, auction relaxations | Which resource bound or relaxation gap is sharp? |
| Knots in constrained realizations, elastic junctions, Hopf states, high-order heat flow | Which geometric or analytic effects survive a constraint or limit? |

I selected three fields by changing the primitive object and the admissible operation in each. These are deliberate samples. The third led to the inverse problem below.

* **Point-free topology.** Take the regular open subsets of Cantor space. A join takes the interior of the closure of the union. Could a point consistently say which opens contain it? At each binary split it must choose one clopen half. The sibling cylinders along its chosen branch all receive “no”, yet their union misses only one sequence and their join is the whole space. Thus this nontrivial locale has no points. The infinite join is essential. Any finite collection of cylinder splits admits a consistent choice. This example belongs to the classical theory. [Johnstone, *The point of pointless topology*](https://pages.jh.edu/rrynasi1/FoundationsOFMath/Literature/Frames%2BLocales/Johnstone1983ThePointOfPointlessTopology.pdf)
* **Scissors congruence.** Can positive copies of solids with a dissection obstruction cancel each other? For regular tetrahedra and octahedra of the same edge length the answer is exactly two tetrahedra per octahedron. Their interior dihedral angles are supplementary. In the Dehn invariant each of the six tetrahedral edges contributes the opposite of each of the twelve octahedral edges. The tetrahedral invariant is nonzero in a rational vector space, so \(m\) tetrahedra and \(n\) octahedra have zero total invariant precisely at \(m=2n\). By the Dehn–Sydler theorem those batches are scissors congruent to a cube of matching volume. This sample resolves into a classical invariant. [Dehn–Sydler–Jessen and the Euclidean scissors groups](https://arxiv.org/abs/2502.03380) · [Dehn invariant zero tetrahedra](https://arxiv.org/abs/2312.01282)
* **Wild ramification.** Multiplication by a scalar preserves the displayed degree of a nonzero polynomial. It can nonetheless change the pole order after Artin–Schreier reduction, and hence the genus. Here the question is which *prescribed sets of parameters* can trigger each change when every coefficient must move in fixed proportion. [Scholten and Zhu, *Slope estimates of Artin–Schreier curves*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/1EE0D67ACA726509D155C5D302B405B1/S0010437X03100425a.pdf/slope-estimates-of-artin-schreier-curves.pdf)

## Scalar families and the sharp degree theorem

Work over \(K=\overline{\mathbb F}_p\). Take \(f\in K[x]\) with zero constant term. For each \(t\in K\), let \(b_f(t)\) be the degree after reducing \(tf\) modulo polynomials \(h^p-h\) to a representative containing only positive exponents prime to \(p\). Set \(b_f(t)=0\) for the zero representative. For positive \(b_f(t)=d\), the cover is connected, its only pole has upper ramification jump \(d\), and its smooth projective model has genus \((p-1)(d-1)/2\). At zero reduced degree the cover is a disjoint union of \(p\) rational components. This convention distinguishes the split case from the connected genus-zero case \(d=1\). [Artin–Schreier genus formula](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/1EE0D67ACA726509D155C5D302B405B1/S0010437X03100425a.pdf/slope-estimates-of-artin-schreier-curves.pdf)

**Theorem (proved here).** Choose positive integers \(d_1>\cdots>d_s\) prime to \(p\), and a strict chain
\[
 K=V_0\supsetneq V_1\supsetneq\cdots\supsetneq V_s
\]
in which each \(V_i\) for \(i\ge1\) is a finite \(\mathbb F_p\)-vector subspace. There is an \(f\) with \(b_f=d_i\) on \(V_{i-1}\setminus V_i\) and \(b_f=0\) on \(V_s\). Every nonconstant scalar family gives a profile of this form. Among all polynomials realizing the specified profile,
\[
                     \min\deg_x f=d_1\,|V_1|.
\]

**Reduction.** Write the monomials of \(f\) in disjoint chains with exponents \(d p^j\), one chain per \(d\) prime to \(p\). In a fixed nonempty chain write \(a_j\) for the coefficient and \(J\) for the last occupied index. The substitution in \(y\) that removes a term \(c x^{p e}\) replaces it by \(c^{1/p}x^e\). Thus the final coefficient at \(x^d\) is
\[
 C_d(t)=\sum_{j=0}^J (a_j t)^{1/p^j},\qquad
 P_d(T)=C_d(T)^{p^J}=\sum_{j=0}^J (a_j T)^{p^{J-j}} .
\]
Here the second expression defines an ordinary polynomial. Its linear coefficient is \(a_J\ne0\). It is additive, separable, and has degree at most \(p^J\). The reduced representative is unique since the highest power in a nonconstant \(h^p-h\) has exponent divisible by \(p\).

The largest surviving \(d\) determines \(b_f(t)\). Reading chains in decreasing order of \(d\), intersect their kernels successively and discard any step leaving the intersection unchanged. This gives the asserted flag. The largest chain label is attained generically since its kernel is finite. At that label the full root set of \(P_{d_1}\) is exactly \(V_1\), so \(|V_1|\le p^J\) and \(\deg_x f\ge d_1p^J\ge d_1|V_1|\).

**Construction.** For a finite space \(V\) of size \(p^r\), put \(S_V(T)=\prod_{v\in V}(T-v)\). This is a linearized polynomial \(\sum_{k=0}^r b_k T^{p^k}\) with \(b_0\ne0\). Indeed \(S_{\{0\}}=T\), and adjoining an independent vector \(u\) replaces \(S\) by \(S^p-S(u)^{p-1}S\), by multiplying over the \(p\) cosets. In the chain labelled \(d_i\), take \(V=V_i\) and set
\[
 a_{r-k}=b_k^{1/p^k}\quad (0\le k\le r).
\]
Then \(P_{d_i}=S_{V_i}\). A scalar in \(V_{i-1}\setminus V_i\) kills every higher chain and leaves this one alive. The degree contributed is \(d_i|V_i|\), maximized by the first chain. This proves sharpness. If coefficients must lie in \(\mathbb F_q\), the same construction works exactly for flags stable under \(t\mapsto t^q\). Necessity follows by applying Frobenius to the reduction formula. For sufficiency, stability fixes every coefficient of \(S_{V_i}\), and taking a \(p\)-th root stays inside \(\mathbb F_q\).

**A rigidity consequence.** Even raising the degree budget cannot reduce the number of monomials in the highest labelled chain. Its separable polynomial \(P_{d_1}\) has exactly the roots \(V_1\) in \(K\), hence equals a nonzero scalar times \(S_{V_1}\). The number of occupied exponents in that chain is therefore the number of nonzero coefficients of \(S_{V_1}\). For example, both \(\mathbb F_4\) and the trace-zero plane of \(\mathbb F_8/\mathbb F_2\) have four elements. The first has subspace polynomial \(T^4+T\), the second \(T^4+T^2+T\). They cost the same degree and force different numbers of terms.

## Example and check

In the opening example, raising the three reduced coefficients at exponents 7, 5 and 3 to powers 4, 2 and 1 gives \(t^4+t, t^2+t, t\), respectively. Their kernels prove the genus claims globally. Over \(\mathbb F_{16}\) the four strata have sizes 12, 2, 1 and 1. The checker also constructs all 105 incident plane–line pairs in \(\mathbb F_{16}\) viewed as a four-dimensional binary vector space. It expands the root products, then reduces each resulting polynomial by successive substitutions at all 16 scalars. This gives 1,680 exact comparisons, including planes and lines that are not fields. The general lower bound follows from the root count in the proof.

Run from the repository root with `python3 -B algebra/scalar-artin-schreier/check.py`. [Checker](check.py)

## How many terms does a lower drop really cost?

A smaller formula can use roots that are invisible after the first drop. Take \(p=2\), let \(W\) be the trace-zero plane in \(\mathbb F_8\), and put \(U=W+\mathbb F_2 u\) for any \(u\notin\mathbb F_8\). Ask for jump 7 off \(U\), jump 5 on \(U\setminus W\), and splitting on \(W\). The optimal degree is 56. The direct construction takes three monomials in the chain labelled 5. Within the same degree budget, \(x^{40}+x^5\) suffices for that chain. Its reduced coefficient vanishes on all of \(\mathbb F_8\), whose intersection with \(U\) is exactly \(W\). One term cannot vanish at a nonzero scalar, so two is optimal.

**Finite criterion (proved here, over the algebraic closure).** To minimize the total term count at the sharp degree bound \(D\), use the forced top-chain count above. For each lower label \(d_i\), put \(H=\lfloor\log_p(D/d_i)\rfloor\). For each subset \(A\subseteq\{0,\ldots,H\}\), form rows
\[
                    R_A(v)=(v^{p^k})_{k\in A}.
\]
Keep \(A\) if every \(v\in V_{i-1}\setminus V_i\) has row outside the \(K\)-span of the rows of a basis of \(V_i\) over \(\mathbb F_p\). The minimum size of a kept subset is exactly the lower chain's minimum cost. Add these costs across labels.

Indeed, raising the reduced coefficient to \(p^H\) turns the allowed chain into an arbitrary linear combination of the indicated powers, by the same coefficient reversal as in the construction. Vanishing on \(V_i\) puts the coefficient vector in the nullspace of the basis rows. A surviving scalar must impose a nonzero linear functional on that nullspace, precisely the row-span test. Finitely many proper hyperplanes cannot cover a vector space over the infinite field \(K\), so one vector makes every required evaluation nonzero simultaneously. The chain choices are independent. A chain with a label never attained by the profile can be deleted, since it never provides a highest surviving term at any scalar.

## Prior art and remaining question

Artin–Schreier reduction and the genus formula are classical. Subspace polynomials and their coefficient patterns are established objects. Van der Geer and van der Vlugt also use linear spaces of Artin–Schreier functions and the genera of constituent covers to construct fibre products. The narrower question here fixes one polynomial, allows every geometric scalar, prescribes the entire nested sequence of jumps, and minimizes the degree before reduction. Searches for scalar Artin–Schreier families, exceptional additive characters, ramification filtrations, fibre products and subspace polynomials located the ingredients and related constructions. I did not locate this precise optimization statement. Its short derivation leaves independent rediscovery quite plausible. [Subspace polynomials and cyclic subspace codes](https://arxiv.org/abs/1404.7739) · [Van der Geer and van der Vlugt, *Constructing curves over finite fields by solving linear equations*](https://citeseerx.ist.psu.edu/document?doi=e3e396d58c1a84a02e416fc6fff6efc5bb3e3357&repid=rep1&type=pdf)

**Status after the follow-up.** A proposed support over the algebraic closure now has a test using linear algebra on bases. Over a finite coefficient field, subspace-lattice inversion counts its valid coefficient choices. Finding a smallest support for a general flag without enumerating candidate supports remains open here. [Support tests and the exact two-trace family](sparse-support.md)
