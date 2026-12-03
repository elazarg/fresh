# Weighted lattice paths and integer faithfulness

For every pair of cycle products \(P,Q>1\), full downstream sweeps detect every failure of faithfulness. The resulting scalar test is symmetric in the products and is equivalent to freeness of \(x\mapsto Px+1\) and \(x\mapsto x/Q\) under composition.

## Full sweeps suffice

Use the [integer-product criterion](INTEGER-PRODUCT-TEST.md) and define
\[
S_{P,Q}(k)=\sum_{j=1}^n P^{n-j}Q^{k_j},
\qquad 0\le k_1\le\cdots\le k_n.
\]
Two distinct lists of the same length with equal sums give a schedule collision via full downstream sweeps, padding both runs to a common terminal sweep count.

Conversely, let \(d,e\) be distinct eligible lists with equal residue sums \(B_r\) for all \(r\). Both lists are nondecreasing since downstream depths never decrease. For \(s=1,2,3\), set
\[
f_s(3k+r)=k+\mathbf{1}_{r\ge s}\qquad(0\le r<3).
\]
Each \(f_s\) is nondecreasing. Together they determine the input because \(f_3(3k+r)=k\) and the other two values determine \(r\). For each \(s\),
\[
S_{P,Q}(f_s(d))=\sum_{r<s} B_r(d)+Q\sum_{r\ge s}B_r(d).
\]
Thus the projected scalar sums agree for every \(s\) and the projected lists differ for at least one \(s\). These lists can be realized by full sweeps. This proves scalar injectivity at every fixed length is equivalent to faithfulness.

## Ferrers diagrams and symmetry

Reverse a list to get column heights \(h_i=k_{n-i}\) for \(0\le i<n\). These nonincreasing heights specify a finite order ideal \(I\subset\mathbb{N}^2\), with indices starting at zero. Its weight is
\[
W_{P,Q}(I)=\sum_{(i,t)\in I}P^iQ^t
=\frac{S_{P,Q}(k)-\sum_{i=0}^{n-1}P^i}{Q-1}.
\]
Any two diagrams fit in a common width after appending zero-height columns. Faithfulness is therefore equivalent to unique weights for finite Ferrers diagrams. Transposition exchanges \(P\) and \(Q\). In the equivalent boundary-path formulation, a collision requires regions of both signs, since the difference is signed weighted area and all cells have positive weights.

Replacing each cell by an \(a\)-by-\(b\) rectangle turns its weight at \((P^a,Q^b)\) into its weight at \((P,Q)\) times the common factor \((\sum_{i=0}^{a-1}P^i)(\sum_{t=0}^{b-1}Q^t)\). A collision at \((P^a,Q^b)\) therefore gives one at \((P,Q)\). Faithfulness at one pair implies faithfulness at all its positive powers, independently in each coordinate.

## Congruences for coprime products

Write \(R_\ell(z)=1+z+\cdots+z^{\ell-1}\). Let \(\gcd(P,Q)=1\) and suppose two distinct ideals have equal weight. At the first differing column \(i\), let the heights be \(v\) and \(v+\ell\). After factoring out \(P^i\), that column contributes \(\pm Q^vR_\ell(Q)\) to the difference. Later columns contribute multiples of \(P\). Thus
\[
P\mid R_\ell(Q)
\quad\Longleftrightarrow\quad
\operatorname{ord}_{P(Q-1)}(Q)\mid \ell.
\]
If the next differing column is \(g\) columns later, the same argument replaces \(P\) by \(P^g\). Such a later column must exist, as a single differing column has nonzero weight. The modulus is coprime to \(Q\), so the order exists. Transposition gives the same obstruction for rows. A collision requires height at least \(\operatorname{ord}_{P(Q-1)}(Q)\) and width at least \(\operatorname{ord}_{Q(P-1)}(P)\), regardless of the size of the coprime products.

At any prescribed width \(n\ge1\), there is also a finite height cutoff. Group the scalar difference by distinct levels appearing in either list. The sum of the absolute values of the grouped coefficients is at most \(C=2R_n(P)\). Shift all levels down by their common minimum. If successive levels \(t,t+g\) satisfy \(Q^g>C\), split the difference at this gap. The lower part has absolute value at most \(C Q^t\), but is divisible by \(Q^{t+g}\) since the whole difference vanishes and the upper part has that factor. Both parts therefore vanish separately. Shift all upper levels down by \(g-1\), retaining the collision and the strict order of the distinct levels. Iterating gives a witness of height at most
\[
(2n-1)\max\{1,\lfloor\log_Q(2R_n(P))\rfloor\}.
\]
This makes the search finite at any fixed width. The width required for a witness remains unbounded by this argument.

## Affine semigroups and contracting blocks

Read a word chronologically, applying \(A(x)=Px+1\) at a horizontal step and \(B(x)=x/Q\) at a vertical step. If the step counts are \(n,m\), and \(k_j\) vertical steps precede horizontal step \(j\), the composed map is
\[
x\longmapsto \frac{P^n}{Q^m}x+Q^{-m}S_{P,Q}(k).
\]
Each step \(A\) contributes one to the translation, scaled by every subsequent step. The data \(n,m,k\) recover the word, including any vertical steps at the end. Equal slopes force equal counts for multiplicatively independent products. For dependent products \(P^r=Q^s\) with \(r,s>0\), the words \(U=A^rB^s\) and \(V=B^sA^r\) induce translations, which commute. The distinct words \(UV,VU\) give a balanced collision. Thus freeness is equivalent to scalar injectivity in both cases.

Bergelson, Misiurewicz and Senti study the action of an affine pair with one contraction and one expansion and distinct fixed points. Their ergodic results concern the action by words. Rational independence of the logarithms separates slopes for different step counts, leaving equal-count words to be tested. The integer-product note already gives dependent and independent examples with relations. [Bergelson, Misiurewicz and Senti, *Affine actions of a free semigroup on the real line*](https://arxiv.org/abs/math/0601473)

For a formulation with strictly contracting maps, fix counts \(n,m\) with \(P^n<Q^m\) and take the word-indexed family of all blocks with these counts. All have the same rational contraction ratio. Every balanced relation appears as equal maps in some such family after appending enough common \(B\)'s. Conversely, an exact overlap between different sequences of blocks gives a relation between different original words, since the block lengths are fixed. Hochman's dimension-drop theorem for algebraic contracting systems can establish an exact overlap given an independent estimate establishing the dimension defect. The blocking construction supplies the form of the system, while the dimension estimate remains to be proved. [Hochman, *On self-similar sets with overlaps and inverse theorems for entropy*](https://annals.math.princeton.edu/2014/180-2/p07)

It remains open here whether any integer pair gives distinct weights to all finite Ferrers diagrams. The full-sweep reduction makes the scalar problem definitive for each pair. The boundary congruences and height cutoff constrain hypothetical relations for large coprime bases, but leave the existence of such a relation unresolved.
