# On three symmetric states, memory appears by two copies or never

[Program](../../research/README.md) · [Zero-memory problem](NOTES.md) · [Classifier](lib/quotients.py) · [Checks](tests/check_memory.py)

Let $P$ be a strictly positive **real symmetric** stochastic matrix of order three. Run $k$ copies independently and simultaneously. Define $a_+(P)$ as the least $k\ge1$ admitting a nonconstant indicator $f$ with
$$P^{\otimes k}f=\alpha+\beta f,\qquad \beta\ne0.$$
Use infinity if none exists. This asks for a binary observation whose two current values give different probabilities of seeing a one at the next step, at every starting word. Negative $\beta$ counts.

## Classification

**Theorem.** Apply the first matching row. Write $i,j,l$ for distinct states.

| Test | $a_+(P)$ | Witness or obstruction |
|---|---:|---|
| Some $P_{il}=P_{jl}=b$ with $b\ne1/3$ | 1 | Isolate $l$, with $\beta=1-3b$ |
| $\det P=0$ | $\infty$ | Low rank |
| $\operatorname{tr}P=1$ | 2 | Equality of the inputs |
| Some $3P_{ll}=\operatorname{tr}P$ | 2 | Apply the transposition fixing $l$ before comparing |
| Otherwise | $\infty$ | Reflection and rotation below |

The [seven-copy example](NOTES.md#seven-copies-suffice) has $a=7$ but $a_+=\infty$. For nonsingular $P$ the two minima always agree, since a zero-memory readout would be sent to a constant by an invertible stochastic matrix.

**First four rows.** A one-copy partition isolates a singleton. The off-diagonal test and the gap follow from the row sums. If $P$ has rank one, its image consists of constants. In rank two the image is spanned by constants and a centered eigenvector of nonzero eigenvalue. This vector takes three different values unless the first test succeeded. A nonzero-memory indicator lies in the image of $P^{\otimes k}$, so every one-coordinate slice lies in the image of $P$. A binary affine function of three distinct scalar values is constant.

In the remaining cases the centered eigenvalues $\lambda,\nu$ are nonzero and distinct. Equal eigenvalues would have made all off-diagonals equal. The two-copy tests are the [matrix witnesses](NOTES.md#three-states) with gaps $\lambda^2$ and $\lambda\nu$ respectively. In particular an exchange of the centered eigenlines by a letter transposition is equivalent to the diagonal test in the fourth row.

We now exclude all powers when none of these tests succeeds. In this case $|\lambda|\ne|\nu|$, and **no letter transposition preserves the unordered pair of centered eigenlines**. An exchange was just excluded. Preserving each line would make the transposition commute with $P$, forcing the first test since $P$ is invertible.

## From products to sums

Write $g=f-\mu$ for the indicator centered at its uniform mean. Then $P^{\otimes k}g=\beta g$. The mean has odd denominator because there are $3^k$ words. For a matrix $A$ write
$$
 D_k(A)=\sum_{i=1}^k I^{\otimes(i-1)}\otimes A\otimes I^{\otimes(k-i)} .
$$
Let $L$ have the same orthonormal eigenvectors as $P$, with eigenvalues $0,-\log|\lambda|,-\log|\nu|$ in the corresponding order. Expanding in products of eigenvectors gives
$$D_k(L)g=(-\log|\beta|)g.$$
Taking absolute values can only add possible solutions to this necessary condition.

**Rational reduction.** The equations $A=A^{\mathsf T}$, $A\mathbf1=0$, $D_k(A)g=\delta g$ are linear over the rationals in $(A,\delta)$ since $g$ is rational. Their solution space has a rational basis, so it contains rational points arbitrarily close to the displayed solution. Choose one with two distinct positive centered eigenvalues and no transposition preserving their unordered eigenlines. These conditions are open because the eigenlines vary continuously at a simple spectrum. The auxiliary $A$ need not be stochastic. This step is why the theorem also covers irrational $P$.

## A collision of products still leaves a parity

Write $u,v$ for orthonormal centered eigenvectors of $A$ with eigenvalues $a,b$. Every tensor term of $g$ has counts $r,s$ of these vectors satisfying
$$ar+bs=\delta,\qquad r+s>0.$$

If $a,b$ are irrational, they are quadratic conjugates. Since $\delta$ is rational, conjugation gives $r=s$ for every term.

If $a,b$ are rational, scale $A,\delta$ so $a,b$ are distinct positive integers. Then $\delta$ is an integer. We will force an exact permutation symmetry of $f$, even if many different counts occur.

Take a primitive integral vector $w$ on the $u$ line. Exactly two entries are odd since their sum is zero. Hence $w^{\mathsf T}w\equiv2\bmod4$ and the reflection
$$
 R=I-\frac{ww^{\mathsf T}}{w^{\mathsf T}w/2}
$$
has odd denominators. Modulo two it becomes the permutation matrix $T$ swapping the two odd positions. Indeed the odd-by-odd block becomes the two-letter swap, with the remaining letter fixed.

Write $|a-b|=2^t q$ with $q$ odd. Choose a primitive $2^{t+1}$-st root of unity $\zeta$, so $\zeta^{a-b}=-1$. With $U=J/3$ the uniform averaging matrix, set
$$
 B=U+\zeta^b(R-U).
$$
This fixes constants and acts by $\zeta^a,\zeta^b$ on $u,v$. The count equation gives $B^{\otimes k}g=\zeta^\delta g$. The choice of order matters when both weights are odd. An ordinary sign would then flip both centered lines together.

Reduce coefficients by sending $\zeta$ to one and odd-denominator rationals to their residues modulo two. This is a ring homomorphism since the cyclotomic polynomial $X^{2^t}+1$ vanishes at one in characteristic two. It sends $B$ to $T$ and $\zeta^\delta$ to one. The uniform mean also has odd denominator, so we obtain
$$
 T^{\otimes k}f\equiv f\pmod2.
$$
Both sides are binary, so **the two functions agree exactly**.

## A letter swap forces continuous rotations

Now $g$ is an eigenvector with eigenvalue $\delta$ for both $D_k(A)$ and $D_k(TAT^{\mathsf T})$. Their commutator kills $g$. Operators acting on different slots commute, so
$$
 D_k([A,TAT^{\mathsf T}])g=0 .
$$
The bracket is nonzero. Otherwise both symmetric operators would share the two simple centered eigenlines and $T$ would preserve the unordered pair, which we excluded. The bracket is skew-symmetric and kills constants. On the centered plane it therefore generates all rotations. Exponentiating the last identity gives $S^{\otimes k}g=g$ for every such rotation $S$, because exponentiating the sum over slots gives the tensor product of the exponentials.

In particular the quarter-turn exchanges $u$ and $v$ up to signs. It sends a basis word to another basis word, so for each term present we also have $as+br=\delta$. Hence $r=s$ since $a\ne b$.

## Last three evaluations

In either arithmetic case, all terms have the **same** positive counts $r=s=\delta/(a+b)$. Evaluate $g$ on the three constant words. The results are
$$
 C(u_i v_i)^r,\qquad i=1,2,3,
$$
where $C$ is the sum of the expansion coefficients. None can vanish because $0<\mu<1$. Two must coincide because $f$ is binary. The three numbers $u_i v_i$ sum to zero, so an opposite pair is impossible. Thus two are equal. As in the [diagonal test](NOTES.md#three-states), equality at $i,j$ implies $3u_l^2=1$ for the remaining position $l$, and swapping $i,j$ exchanges the centered lines. This contradicts the choice of $A$ and proves the theorem.

## The original collision

For $u=(1,2,-3)$, $v=(5,-4,-1)$ with their original lengths, put
$$
 P=J/3+uu^{\mathsf T}/28+vv^{\mathsf T}/168.
$$
The eigenvalues $1/2,1/4$ allow different counts with the same $r+2s$. The reflection is $I-uu^{\mathsf T}/7$, reducing to the swap of states one and three. The centered eigenlines are neither fixed nor exchanged by this swap. Thus $a_+(P)=a(P)=\infty$.

## Checks and limits

Run `.venv/bin/python -B observation/emergent-observability/tests/check_memory.py`. It compares the classification with direct binary partitions through two copies, tests the signed reflection on primitive integer directions and checks the commutator calculation for the original example. The all-powers exclusion is a written proof awaiting independent review. The reduction uses a uniform mean with odd denominator, a reflection that reduces to a letter permutation and a two-dimensional centered plane. None of these steps gives a general bound for arbitrary matrix size.
