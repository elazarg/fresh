# Two four-sided dice from a spanning tree

Choose a uniform spanning tree of the four-dimensional cube. Let its counts of edges in the four coordinate directions be $A,B,C,D$. Return
$$
(B-D\bmod 4,\ C-D\bmod 4).
$$
These are two independent fair four-sided dice. Each ordered pair occurs on precisely 2,654,208 of the cube's 42,467,328 spanning trees. The same cube cannot roll a fair sixteen-sided die by summing direction labels modulo 16. It also cannot produce four independent fair bits by summing four-bit direction labels. The group law makes a difference even with the same sixteen possible outcomes.

Write $C_m=\mathbb Z/m\mathbb Z$. For a nontrivial finite abelian group $G$, let $d(G)$ be the least cube dimension for which some labels $a_1,\ldots,a_d\in G$ yield an exactly uniform edge sum $X=\sum_i N_i a_i$, where $N_i$ counts the direction-$i$ edges of one uniform spanning tree. All maps in the comparison use this additive readout. A subsequent arbitrary bijection between the sixteen outputs could of course display the pair of dice as one integer.

When directions have two different conductances, a five-cube can roll a fair five-sided die at exactly one positive ratio. [The golden-ratio construction](golden-ratio.md)

## Which characters can a spanning tree erase?

For indeterminates $x_i$ giving edge weights by direction, the weighted tree enumerator is
$$
\sum_T\prod_i x_i^{N_i(T)}
=2^{2^d-1-d}\prod_{\varnothing\ne S\subseteq[d]}\sum_{i\in S}x_i.
$$
Indeed the Walsh character indexed by $S$ is a Laplacian eigenvector of eigenvalue $2\sum_{i\in S}x_i$. Multiply the eigenvalues indexed by nonempty $S$ and divide by the vertex count $2^d$ by the matrix-tree theorem. First take positive real weights, then extend by polynomial identity. This is a specialization of the weighted Cartesian-product enumerator. [Martin and Reiner](https://arxiv.org/abs/math/0302213) · [Hypercube tree signatures](https://arxiv.org/abs/1807.11183)

Substitute $x_i=\chi(a_i)$ for a character of $G$ and divide by the value at all ones. Fourier inversion gives the following criterion. The roll is fair exactly when **for every nontrivial character, some nonempty subset of direction labels has character values summing to zero**. Translating all labels adds the constant $(2^d-1)t$ to the output, so we may always use $a_1=0$.

## The exact cost of independent four-sided dice

**Theorem.** For $2r+s>0$,
$$
d(C_4^r\times C_2^s)=1+\lceil3r/2\rceil+s.
$$

**Construction.** A block of four directions with labels $0,e_1,e_2,-e_1-e_2$ gives a uniform roll on $C_4^2$. The fourth-root exponents seen by any character are $0,u,v,-u-v$. If there is no antipodal pair, all four exponents lie in $\{0,1\}$ or all lie in $\{0,-1\}$ modulo four. The last three sum to zero modulo four, and a sum of at most three ones can be zero modulo four only when there are no ones. Thus every nontrivial character sees an antipodal pair.

For a single $C_4$, the three labels $0,1,2$ suffice. For a single $C_2$, use $0,1$. To combine blocks, embed them in disjoint factors and share their common zero label. Any nontrivial character restricts nontrivially to some block, preserving that block's cancellation. Pairing the $r$ four-sided dice gives the claimed upper bound.

**Lower bound.** Put $n=d-1$ after translating one label to zero. Evaluate each character on the remaining $n$ labels and record its exponents in $C_4^n$, writing $i^u$ for a character value. The evaluation must be injective, since a nontrivial kernel character would have no cancelling subset. Its image $H$ therefore has type $C_4^r\times C_2^s$.

A sum of fourth roots vanishes only if it contains antipodes, by counting real and imaginary parts. With the zero exponent adjoined, a nonzero row avoids antipodes exactly when its entries all lie in $\{0,1\}$ or all lie in $\{0,-1\}$. Negation preserves $H$. Fairness is therefore equivalent (under injectivity) to
$$
H\cap\{0,1\}^n=\{0\}.
$$
In the quotient $K=C_4^n/H$, the images of the $n$ coordinate vectors now form a sequence with no nonempty subsequence summing to zero. Since the elements killed by two in $C_4^n$ are precisely $2C_4^n$, the intersection $2C_4^n\cap H$ has order $2^{r+s}$. Consequently $|2K|=2^{n-r-s}$. Using also $|K|=2^{2n-2r-s}$ gives $K\simeq C_4^{n-r-s}\times C_2^s$.

For completeness, any zero-sum-free sequence in $C_4^b\times C_2^c$ has length at most $3b+c$. In its group algebra over $\mathbb F_2$, write each standard generator as $1+t_j$. The algebra is a truncated polynomial ring with $t_j^4=0$ or $t_j^2=0$ according to the factor. Thus every product of more than $3b+c$ augmentation-ideal elements vanishes by total degree. Yet for a zero-sum-free sequence $v_1,\ldots,v_n$, the identity coefficient of $\prod_j(1+[v_j])$ is one, contributed only by the empty subset. This is the classical $p$-group Davenport bound in the required case. Applied to $K$, it gives $n\le3(n-r-s)+s$, as claimed. [Group-algebra proof in Alon's survey](https://web.math.princeton.edu/~nalon/PDFS/tools1.pdf)

## Two comparison families

For every prime $p$ and positive $a$,
$$
d(C_{p^a})=d(C_p^a)=1+a(p-1).
$$

For a character of order $p^k$ on the cyclic group, write each direction's phase as $\zeta^b$ for $\zeta$ a primitive $p^k$-th root. A subset can cancel exactly when its available exponents contain all $p$ lifts of some residue modulo $p^{k-1}$. To see necessity, collect the multiplicities of a cancelling subset into a polynomial of degree below $p^k$. It is divisible by $\Phi_{p^k}(x)=\sum_{j=0}^{p-1}x^{j p^{k-1}}$. The quotient has degree below $p^{k-1}$, so multiplicities are constant across the lifts of each residue. Sufficiency comes from selecting one occurrence of every lift. Multiplying exponents by a unit merely permutes the complete sets of lifts.

Build the rooted tree of occupied residue classes from modulus $1$ down through $p^a$. Fairness requires some node with all $p$ children at each of the $a$ transitions. In any finite rooted tree the number of leaves is one plus the sum of (number of children minus one) over internal nodes. Hence there are at least $1+a(p-1)$ distinct direction labels. The labels $0$ and $j p^t$ for $1\le j<p$, $0\le t<a$ attain the bound.

For $C_p^a$, the same prime-root calculation says every nonzero linear functional must take all $p$ values on the labels. This is exactly the condition of meeting every affine hyperplane. A union of the coordinate lines through zero uses $1+a(p-1)$ labels. For the lower bound translate one label to zero. In variables $y\in\mathbb F_p^a$, form $P(y)=\prod_{v\ne0}(1-y\cdot v)$ over the distinct nonzero labels. It equals one at zero and vanishes at every nonzero $y$. Its reduced polynomial (each variable of degree below $p$, using $y_j^p=y_j$) must be $\prod_j(1-y_j^{p-1})$ by uniqueness of reduced representatives. Reduction cannot increase degree, so at least $a(p-1)$ nonzero labels occur. This is the prime-field case of the affine blocking theorem. [Brouwer and Schrijver](https://ir.cwi.nl/pub/9858/9858D.pdf)

## The next exponent

How does $d(C_8^r)$ grow with $r$? A pair of eight-sided dice uses six directions. One choice is $0,e_1,e_2,2e_1,2e_2,-2e_1-2e_2$. A character whose exponent vector has nonzero residue modulo four sees the four-sided block on the even labels, including zero. The remaining nontrivial characters take value $-1$ on $e_1$ or $e_2$. The checker rules out five directions by an exhaustive search. Modulo two, the translated labels must span both coordinates to erase the characters of order two, so two labels are a basis modulo eight (their determinant is odd). Changing basis fixes them to $e_1,e_2$, leaving only two unspecified labels. Repetitions cannot help because a vanishing sum of eighth roots contains antipodes, by the cyclic calculation above. Any smaller fair set could be enlarged to five.

**The three-die case.** The exact value is $d(C_8^3)=8$. Take $0,e_1,e_2,e_3$ and
$$
2(e_1-e_3),\qquad 2(e_3-e_2),\qquad e_2-2e_1,\qquad e_1+2e_2.
$$
The checker tests all 511 nontrivial characters on this set. For the lower bound, the order-two character condition again lets us fix $0,e_1,e_2,e_3$ by an affine change of coordinates. The checker exhausts the $\binom{508}{3}=21{,}720{,}556$ unordered ways of adding three distinct labels. It represents the surviving characters by bits. For each triple, it intersects the survivor sets for every pair of labels and verifies that a character still sees no antipodes. Repeated labels and smaller cubes are covered by the same enlargement argument as for two dice.

**How many directions per eight-sided die in high rank?** Sharing the zero label makes $d(C_8^r)-1$ subadditive in $r$, so its ratio to $r$ has a limit. Blocks of three give the upper bound $7/3$. Here is a lower bound of $7/4$. With $n=d-1$, the image $H$ of the character evaluation in $C_8^n$ must avoid $\{0,1,2,3\}^n$ except at zero, since none of those phases is antipodal to another, even after adjoining zero. Some $r$ evaluation coordinates form a basis modulo two and therefore modulo eight, so $H$ is the graph of a homomorphism $C_8^r\to C_8^{n-r}$ after reordering coordinates. The quotient is $C_8^{n-r}$. In the quotient, three copies of every coordinate vector form a zero-sum-free sequence of length $3n$, by the avoidance property. The same group-algebra degree argument gives $3n\le7(n-r)$. Is the limiting cost $7/3$, or can a larger block beat three dice on eight directions?

Run `python3 -B observation/cube-tree-dice/check.py` for exact histograms, a direct enumeration of the ordinary cube, and the finite obstructions. The results above combine classical tree enumeration, finite geometry and zero-sum theory. Priority of the dimension formulas for this readout has not been established.
