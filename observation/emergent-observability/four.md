# Two obstructions to a late first bit on four states

[Dimension question](eight.md#next-tests) · [Checks](tests/check_four.py) · [Research register](../../research/README.md)

Let $P$ be a strictly positive, invertible, real symmetric stochastic matrix of order four. Suppose there is no one-copy binary observation. For a nonconstant indicator $f$ on $k$ letters set $g=f-\mu$ with $\mu$ its uniform mean. Autonomy means $P^{\otimes k}g=\beta g$ for some $\beta$, necessarily nonzero.

The following results narrow the search for the smallest dimension permitting arbitrarily late first observations.

1. If averaging over **any one coordinate** annihilates $g$, then some binary observation exists by two copies. Thus the independence property of the eight-state construction cannot occur at a late four-state onset.
2. Suppose the three centered eigenlines have a rational orthogonal basis. If all tensor terms present in $g$ use the same counts of its three vectors, there is a one-copy observation, a contradiction. Consequently if the three centered eigenvalues have multiplicatively independent magnitudes, no power works. This result allows terms supported on proper subsets of the coordinates.
3. [Eight is minimal](#eight-is-minimal-for-constructions-using-disjoint-groups-of-states) for constructions using a centered local mode in every slot, even without assuming the modes are signs.

The second statement assumes an orthogonal eigenbasis consisting of rational vectors before normalization. A rational matrix need not have such a basis. These restrictions leave some four-state possibilities open.

## A common calculation with slices

Use three orthogonal balanced sign vectors
$$h_1=(1,1,-1,-1),\quad h_2=(1,-1,1,-1),\quad h_3=(1,-1,-1,1).$$
Any symmetric four-by-four matrix with zero row sums and constant diagonal is diagonal in these directions and the constants. Indeed entries on opposite edges agree by the four row sums. If such a matrix commutes with $P$ and is nonscalar on the three-dimensional centered subspace, at least one of its three centered eigenvalues has multiplicity one there. Since $P$ preserves that subspace, the corresponding balanced sign is a $P$-eigenvector. This gives a one-copy observable.

For each position $i$ flatten $g$ into a matrix $F_i$ with four rows indexed by that letter. The slice Gram matrix $C_i=F_i F_i^{\mathsf T}$ commutes with $P$, since
$$P F_i=\beta F_i(P^{\otimes(k-1)})^{-1}.$$
Its compression by $E=I-J/4$ also commutes with $P$. When $\mathbb E[f\mid x_i]=\mu$, $C_i$ has constant diagonal because the rows have equal numbers of ones before centering. The row sums of $C_i$ need not vanish. However $C_i$ commutes with $J/4$ since the constants are the simple stationary eigenspace of $P$. Thus $EC_iE$ has constant diagonal and must be scalar on the centered subspace.

## No late onset with independence from proper subsets

Suppose each line parallel to a coordinate has the same fraction $\mu$ of ones. This is exactly the vanishing of $g$ after averaging in any one slot. Up to complementation $\mu=1/2$ or $1/4$. We may assume $k\ge3$.

**Two ones per line.** Every column of $F_i$ equals $\pm h_j/2$ for one of the three directions. Hence $C_i$ has zero row sums and its three centered eigenvalues count columns of each type. They cannot agree, since there are $4^{k-1}$ columns and three does not divide this number. The preceding calculation forces a one-copy bit.

**One one per line.** Put $L=-\log |P|$ by spectral calculus, meaning its eigenvalues are the negative logarithms of the absolute eigenvalues of $P$ in the same eigenbasis. In particular $L\mathbf1=0$. As in the [three-state proof](memory.md#from-products-to-sums),
$$D_k(L)f=(-\log|\beta|)g,$$
where $D_k$ sums the operators acting on one slot at a time. At any accepted word $x$, every single-letter change gives a rejected word. The left side there equals $\sum_i L_{x_i x_i}$ and is independent of the accepted word.

Under a uniform accepted word, every pair of coordinates is independent uniform. Indeed fixing any $k-1$ positions gives exactly one completion. The variance of this constant sum is therefore $k$ times the variance of a uniform diagonal entry of $L$. Thus $L$ has constant diagonal. If it is nonscalar on the centered subspace we have a one-copy bit. Otherwise all centered eigenvalues of $P$ have the same absolute value $\rho>0$. Then
$$P^2=J/4+\rho^2(I-J/4),$$
so equality of two inputs gives a binary observation with memory $\rho^2$.

## One spectral count vector cannot work

Fix mutually orthogonal primitive integral centered eigenvectors $v_1,v_2,v_3$. Suppose all nonconstant terms of $f$ use counts $r_1,r_2,r_3$ in that basis, with total $d>0$. Terms may use different subsets of the $k$ slots.

**The counts must be equal.** At $d=1$, $f$ is a sum of single-letter functions and a constant. Two nonconstant summands would produce at least three values, so there would be a one-copy observation. For $d\ge2$ the conditional mean given one letter is $\mu$. By the slice calculation $EC_iE$ is scalar on the centered subspace for every $i$. If $\Pi_j$ projects onto $v_j$, then
$$
 \sum_i\operatorname{tr}(\Pi_j C_i)=r_j\|g\|_2^2 .
$$
Here the norm uses counting measure. Each projection in slot $i$ retains exactly the orthogonal terms using $v_j$ there. The left side is independent of $j$, proving $r_1=r_2=r_3=r>0$.

**Every entry of each primitive vector is odd.** Otherwise take an even entry and an odd entry in the same vector. A signed distribution on those two letters of total mass one can annihilate the vector with odd denominators, by dividing by the difference of the entries. Averaging $f$ in all slots against this signed distribution gives $\mu$, since every term of $g$ uses the annihilated vector. The result has odd denominator, impossible for a nonintegral number with denominator dividing $4^k$.

**Three reflections modulo two.** Express $v_j=\sum_l b_{lj}h_l$. All coefficients are integers because the entries of $v_j$ are odd and sum to zero, so each dot product with $h_l$ is divisible by four. Each column of $b$ has odd coordinate sum. The columns are pairwise orthogonal, including after reduction modulo two. None can be all ones modulo two, since its dot product with any other column would be odd. Thus after numbering the vectors, $b\equiv I\bmod 2$.

For $v=v_j$ put $N=v^{\mathsf T}v/4=\sum_l b_{lj}^2\equiv1\bmod4$. The matrix
$$
 S_j=2(J/4+\Pi_j)-I
$$
fixes constants and $v_j$ and negates both other centered directions. Hence $S_j^{\otimes k}f=f$ by equality of the counts. Its entries have odd denominators, since
$$
 (S_j+I)_{ab}=\frac{N+v(a)v(b)}{2N}.
$$
In fact $v(a)v(b)\equiv h_j(a)h_j(b)\bmod4$. To see this, write $v=h_j+2z$ with $z$ an integral combination of the three sign vectors. The entries of $z$ all have the same parity, so the cross term vanishes modulo four. It follows that $S_j$ reduces modulo two to the permutation $T_j$ which interchanges the two letters in each sign class of $h_j$. Because $f$ is binary,
$$T_j^{\otimes k}f=f$$
holds exactly. These three double transpositions and the identity form the Klein four group.

**Why that symmetry forces an immediate bit.** On a real vector $x$ of four indeterminates evaluate the homogeneous polynomial $\langle g,x^{\otimes k}\rangle$. By the count assumption it is
$$
 C\left(\sum_i x_i\right)^{k-3r}
 \left(\prod_{j=1}^3\langle v_j,x\rangle\right)^r .
$$
The coefficient sum $C$ is nonzero since evaluation at a coordinate unit vector gives $g$ on a constant word, never zero. The polynomial is invariant under the Klein four group. Uniqueness of linear factorization forces this group to permute the three centered lines. Any homomorphism from a group of order four to the permutations of three objects has a nontrivial kernel, since four does not divide six. Thus some $T_j$ preserves every centered line. Its unique centered fixed line is spanned by $h_j$, so one $v_l$ is proportional to $h_j$. This contradicts the absence of a one-copy bit.

## Eight is minimal for constructions using disjoint groups of states

The following restriction describes how the [eight-state construction](eight.md) uses its eigenvectors. Partition the alphabet into at least two nonempty groups. Call an eigenvector local if it is supported in one group and has sum zero there. Suppose $f-\mu$ is a linear combination of products of local eigenvectors, **one in every position**. Different products may make different choices in every slot. We impose no sign, orthogonality or uniqueness assumption on the chosen vectors, and there may be additional eigenvectors outside their span.

**Theorem.** For a symmetric strictly positive invertible chain, if such a binary observation exists at $k\ge2$ on fewer than eight letters, there is already a one-copy binary observation. Eight is therefore the exact minimum within this class for any delay beyond one.

**Group sizes.** On every one-coordinate line the average within each group equals the same $\mu$, independent of the other inputs. Hence the reduced denominator of $\mu$ divides every group size. Since $0<\mu<1$, every group has size at least two. Below eight letters, the only possibilities up to order are $(2,2),(2,4),(2,2,2),(3,3)$.

**A group of size two.** Call this group $A$. Then $\mu=1/2$. Its entire local subspace is one-dimensional and must occur, since the readout varies on every $A$ line. The sign on $A$ extended by zero is thus an eigenvector with some nonzero eigenvalue $\lambda$. In the expansion of $g=f-1/2$ retain only products with eigenvalue $\beta$. This is legitimate since the products are eigenvectors and components with other eigenvalues sum to zero.

Restrict all positions to $A$. Some term survives, so $\beta=\lambda^k$. Next let just one position range over any other group $B$ and fix all others to letters of $A$. Every surviving term has eigenvalue $\lambda$ at the $B$ slot since $\beta/\lambda^{k-1}=\lambda$. Twice the centered slice extended by zero is a sign on $B$ and a $\lambda$-eigenvector of the original matrix. Adding one such sign from each group gives a sign eigenvector on the whole alphabet. This is a one-copy bit.

**Two groups of size three.** Complement to make $\mu=1/3$. Restrict every slot to the first group. Every line has one accepted letter. Along the first coordinate all three singleton choices occur, as seen by fixing all but the first two positions and using the resulting permutation matrix. The centered line vectors therefore span the whole two-dimensional zero-sum space on that group. Since they are sums of local eigenvectors, that whole space is invariant. The same holds on the other group. Symmetry makes the orthogonal complement of the two spaces invariant. This complement consists of functions constant on each group. Its centered part is the line generated by the difference of the two group indicators. This again gives a one-copy bit.

This restriction applies to how the centered readout is expanded. It does not follow just from the existence of a partition or from independence of proper subsets. A smaller example must evade this form of expansion.

## Search consequences

For a rational symmetric matrix with rational eigenvalues, choose a rational orthogonal eigenbasis by solving linear systems and using Gram–Schmidt. A later binary observation needs a genuine equality
$$\prod_j \lambda_j^{r_j}=\prod_j\lambda_j^{s_j},\qquad r\ne s.$$
Prime valuations and signs give an exact test for such equalities at bounded lengths. A collision alone does not produce a bit. For example the [three-state calculation](memory.md#the-original-collision) shows why this implication can fail.

Run `.venv/bin/python -B observation/emergent-observability/tests/check_four.py`. The checks enumerate the sign-slice types, exercise the one-per-line variance identity on Latin squares, and check the reflection calculation on integral orthogonal frames. The all-powers results are written proofs awaiting independent review.
