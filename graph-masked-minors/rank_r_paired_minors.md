# Arbitrary selections of paired minors

Let \(S\) be a nonempty set of pairs \((ij,ab)\), where \(ij\) is an unordered pair of row indices and \(ab\) is an unordered pair of column indices. For \(\|X\|_F=1\) consider
\[
 F_S(X)=\sum_{(ij,ab)\in S}|X_{ia}X_{jb}-X_{ib}X_{ja}|^2.
\]
The [Cartesian-product formula](rank_r_cliques.md) applies when \(S=E(G)\times E(H)\). For general \(S\), restricting \(X\) to weighted partial permutation matrices can decrease the maximum, even for real \(4\times4\) matrices. It gives the exact maximum for every selection on \(3\times3\) matrices.

## The weighted partial permutation maximum

Form a graph on the matrix positions \((i,a)\). Put an edge between \((i,a)\) and \((j,b)\) if \(i\ne j\), \(a\ne b\), and \((ij,ab)\in S\). Each clique is a partial matching of row and column indices. If \(X\) is supported on a partial matching, write \(p_{ia}=|X_{ia}|^2\) on its support. Then \(F_S(X)\) is the sum of \(p_{ia}p_{jb}\) over the graph edges in that support. Motzkin–Straus on the graph induced by the support bounds the sum by \((1-1/\omega)/2\), where \(\omega\) is the clique number of the full graph. Equal weights on a largest clique attain the bound. [Motzkin and Straus, Theorem 1](https://doi.org/10.4153/CJM-1965-053-6)

## A \(4\times4\) counterexample

Use indices \(0,1,2,3\) and take \(X=A/\sqrt{112}\), where
\[
 A=\begin{pmatrix}
 -3&3&-3&-1\\
 -3&1&3&3\\
 -1&-3&-3&3\\
 3&3&-1&3
 \end{pmatrix}.
\]

| Row pair | Selected column pairs | Sum of squared minors of \(A\) |
| :-- | :-- | --: |
| \(01\) | \(01,02,03,12,23\) | 684 |
| \(02\) | \(01,12,23\) | 612 |
| \(03\) | \(01\) | 324 |
| \(12\) | \(23\) | 324 |
| \(13\) | \(01,03,23\) | 612 |
| \(23\) | \(01,03,12,13,23\) | 684 |

A compatible triangle would assign distinct columns to three distinct rows. In each row triple, the two pairs incident to the shared row in the table force the remaining column pair, using only distinctness and the selected pairs above.

| Row triple | Shared row | Remaining row pair | Forced column pair |
| :-- | :-- | :-- | :-- |
| \(012\) | \(2\) | \(01\) | \(13\) |
| \(013\) | \(3\) | \(01\) | \(13\) |
| \(023\) | \(0\) | \(23\) | \(02\) |
| \(123\) | \(1\) | \(23\) | \(02\) |

Each forced pair is excluded for the corresponding remaining row pair. Thus \(\omega=2\), since \(S\) contains an edge. The unrestricted maximum is at least
\[
 F_S(X)=\frac{3240}{112^2}=\frac{405}{1568}>\frac14.
\]
The [exact check](rank_r_paired_minors_check.py) verifies both tables and the strict inequality using integer arithmetic. Shifted power iteration in the independent referee check found about \(0.258430\) over both real and complex matrices. The exact value \(405/1568\) certifies a lower bound. The maximum of this mask and the largest gap for \(\omega=2\) masks remain open here. Cauchy–Binet gives the all-minors bound \(3/8\) in dimension four. [Numerical check](rank_r_paired_minors_numeric.py)

## Exactness on \(3\times3\) matrices

This argument uses three rows and three columns. It does not establish exactness for arbitrary \(3\times n\) masks.

Index each minor by its omitted row and omitted column. A perfect matching in the resulting bipartite graph specifies a compatible triangle. In fact, if a row \(i\) matches column \(a\) as omitted indices, the selected minor uses precisely the row pair and column pair from the other two positions of that matching. A compatible triangle therefore exists exactly when the graph has a perfect matching. In that case, the matching attains \(1/3\). This is also an upper bound for the sum over all minors, by Cauchy–Binet and \(\sum_{\ell=1}^3 p_\ell^2\ge 1/3\) for the squared singular values \(p_\ell\).

Without a perfect matching, the bipartite graph has a vertex cover of size at most two by König's theorem. If the cover lies on one side, two omitted row indices, for example, correspond to minors that all use the third row. Writing \(p\) for the squared norm of that third row, the Lagrange identity bounds their sum by \(p(1-p)\le 1/4\). The column case follows by transposition.

For a cover with one row and one column, relabel them as the first indices and write
\[
 X=\begin{pmatrix}a&b^{\mathsf T}\\ c&D\end{pmatrix}.
\]
The sum over the full cover consists of \(|\det D|^2\), the sum of squared determinants formed by \(b^{\mathsf T}\) and each row of \(D\), and the sum formed by \(c\) and each column of \(D\). These three quantities are invariant under unitary transformations of the last two rows and last two columns. For example, transforming the last two columns multiplies every determinant from \(b^{\mathsf T}\) and a row of \(D\) by the same unit-modulus determinant, and transforming the last two rows rotates the two such determinants unitarily. We can thus assume \(D=\operatorname{diag}(s,t)\) with \(s\ge t\ge 0\). Then
\[
 F_S(X)\le s^2t^2+s^2(\|b\|^2+\|c\|^2)
 \le s^2(1-s^2)\le \tfrac14.
\]
A weighted partial permutation supported on one selected minor attains \(1/4\).

More generally, when \(X\) has rank at most two, Cauchy–Binet bounds the sum over all minors by the product of its two squared singular values, which is at most \(1/4\). Hence rank at most two suffices to attain \(1/4\) for any nonempty selection, and higher rank is needed to exceed it.
