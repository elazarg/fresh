# What can three states hide from any number of copies?

[Program and next tests](../../research/README.md) · [Definition, cycle family and generic impossibility](../../sources/missing-fields/copies.md) · [Exact implementation](lib/quotients.py) · [Tests](tests/check.py)

For a stochastic matrix $P$ on $n$ letters, let $a(P)$ be the least $k\ge1$ for which some nonconstant $f:[n]^k\to\{0,1\}$ satisfies
$$P^{\otimes k} f=\alpha+\beta f.$$
Use $\infty$ if there is no such $k$. All copies update together. The identity must hold at every input. The gap between the two conditional probabilities of a one is $|\beta|$. We allow $\beta=0$ unless we explicitly impose a memory floor.

The generic measure-zero argument in the survey cannot decide even one prescribed rational instance. Here are two ways to attack that gap. The first uses the arithmetic of three states. The second works for any finite alphabet with a memory floor. These are written proofs, pending independent review.

**Follow-up.** [Four states and five reversible states](fixed-size.md) suffice for arbitrarily large finite thresholds, even with fixed spectrum and uniformly positive entries.

**Persistent observations.** [Eight symmetric states](eight.md) realize every finite threshold with nonzero memory. The [complete three-state test](memory.md) covers all real positive symmetric chains with a nonzero memory requirement. On rational inputs use `classify(rows, persistent=True)`. The table below also allows zero memory.

[Four-state obstructions](four.md) show why a smaller example needs a different mechanism. [Memory at onset](gap.md) gives a sharp bound at full degree and reduces a question for symmetric readouts to a degree question on bits.

## Three states

**Partial classification.** Let $P$ be strictly positive, rational, symmetric and stochastic of order three. Apply the first matching row. Write $\lambda,\nu$ for the two eigenvalues on the plane perpendicular to the constants.

| Condition | $a(P)$ | Reason |
|---|---|---|
| Two of the three upper off-diagonal entries agree | 1 | Separate their common vertex |
| $\operatorname{tr}P=1$ | 2 | Test equality of two inputs |
| Some $P_{ii}=\operatorname{tr}P/3$ | 2 | Test a transposition |
| Irrational centered eigenvalues | $\infty$ | Conjugation and the diagonal test |
| Nonzero rational centered eigenvalues with multiplicatively independent absolute values | $\infty$ | Coprimality |
| Singular, with a primitive integral kernel vector having some entry divisible by three | $\infty$ | Denominators |
| Primitive kernel magnitudes 1, 4 and 5 | 7 | [Two cyclic blocks](#seven-copies-suffice) |
| Nonzero rational centered eigenvalues with dependent magnitudes | $\infty$ | [Reflection and rotation](memory.md) |
| Remaining singular cases | open here | See below |

One copy must isolate a singleton. The two other states must jump to it with equal probabilities, proving the first test in both directions. From now on the centered eigenvalues are distinct, since a scalar action on the plane would give equal off-diagonals. Their absolute values are strictly below one by positivity (apply the matrix to an extremal coordinate). Let $u,v$ be orthonormal real eigenvectors on that plane. A repeated entry would give a singleton partition. A zero entry would force a repeated entry in the other vector by orthogonality. In particular, absolute values within each vector are distinct, since opposite entries force a zero.

**Two copies.** Put $U=J/3$, with $J$ all ones. A readout represented by a matrix $S$ evolves to $PSP^{\mathsf T}$. When $\lambda=-\nu$, use $S=I$, since $P^2=U+\lambda^2(I-U)$.

For a transposition $S$ swapping $i,j$ and fixing $l$,
$$
\langle u,Su\rangle=1-(u_i-u_j)^2=3u_l^2-1.
$$
Thus $S$ exchanges the two centered eigenlines exactly when $u_l^2=1/3$. As $u_l^2+v_l^2=2/3$ and the eigenvalues differ, this is equivalent to $P_{ll}=\operatorname{tr}P/3$. Then $PSP^{\mathsf T}=U+\lambda\nu(S-U)$. Output one if the second letter is the image of the first by $S$.

**Diagonal test.** Let $\mu$ be the uniform mean of $f$. Then $0<\mu<1$ and $f-\mu$ is an eigenvector with eigenvalue $\beta$, rational by subtracting one output-zero row from one output-one row of the readout equation. Expand in the tensor basis with factors $\mathbf1,u,v$. Each term present has $r$ copies of $u$ and $s$ of $v$ with $r+s>0$ and $\lambda^r\nu^s=\beta$. If the counts are common to all terms, then
$$
 f(i,\ldots,i)-\mu=C u_i^r v_i^s
$$
with the same coefficient sum $C$ at all three letters. It cannot vanish. Two of the three products must coincide.

For irrational eigenvalues, the quadratic conjugation swaps them. Rationality of $\beta$ and unequal absolute values force $r=s$. The magnitude of the product determines this common positive count. So two entries of $(u_i v_i)_i$ agree in magnitude. They cannot be opposite because the sum is zero and the third entry is nonzero. But $v$ is proportional, in the order $i,j,l$, to $(u_j-u_l,u_l-u_i,u_i-u_j)$. Equality of the first two products gives $2u_iu_j+u_l^2=3u_l^2-1=0$. This was precisely the transposition case.

For nonzero rational eigenvalues with independent magnitudes, equality of two products forces equality of the counts by prime valuations. Rescale the vectors rationally and permute letters to get
$$u=(a,b,-a-b),\quad v=(a+2b,-2a-b,a-b),\qquad 0<a<b,\quad \gcd(a,b)=1.$$
If either count vanishes, the magnitudes are already distinct. Otherwise the second product in absolute value is divisible by $b>1$, while the first and third are coprime to $b$. The third is divisible by $a+b>1$ and the first is coprime to $a+b$. This rules out the required collision.

## Singular chains

Suppose $Pv=0$ and rescale the primitive kernel vector to $v=(a,b,-a-b)$ as above. A nonzero $\beta$ would use only the other centered eigenvector with a fixed positive count, impossible by the diagonal test. For $\beta=0$ the exact condition is
$$
 \mathbb E_{w_1\otimes\cdots\otimes w_k} f=\mu
 \quad\text{whenever each }w_i\cdot v=0,\quad \sum_j w_i(j)=1.
$$
Signed weights are allowed. This follows because the rows span $v^\perp$ and each such $w_i$ is an affine combination of rows. Conversely take the actual rows. Two distinct such weights suffice, chosen independently in each slot.

In particular $(a+b,0,a)/(2a+b)$ and $(0,a+b,b)/(a+2b)$ both work. Using each throughout, the reduced denominator of $\mu$ divides both $(2a+b)^k$ and $(a+2b)^k$. It also divides $3^k$. A primitive entry divisible by three makes the first two bases units modulo three, impossible for $0<\mu<1$.

### A lower bound at fixed alphabet size

Now all three entries are units modulo three. Choose any central letter $c$ and put $m=|v_c|>1$. Complement $f$ to make $f(c,\ldots,c)=0$ if necessary. Write $h=3^k\mu$ for its number of ones after this choice. Then
$$
 m^{\lceil\log_2 m\rceil}\mid h.
$$
Moreover $f$ vanishes on every word at Hamming distance less than $\lceil\log_2 m\rceil$ from the center.

**Proof.** Denote the other letters by $i,j$. For each coordinate choose $x=i$ or $j$ independently. Use weights proportional to $1$ at $c$ and $t_x=-v_c/v_x$ at $x$. Clearing the normalizations gives
$$
 \sum_{S\subseteq[k]} f(x_S,c_{S^c})\prod_{l\in S}t_{x_l}
 = \mu\prod_{l=1}^k(1+t_{x_l}).
$$
Here the notation keeps letters in their original slots. All denominators are units modulo $m$, by pairwise coprimality and the assumption on three. The constant term on the left vanishes, so $m\mid h$.

Assume all layers below distance $r$ vanish and $m^r\mid h$. Divide by $m^r$ and reduce modulo $m$. Only sets of size $r$ survive on the left. The right is constant in $x$. For $r\ge1$ take the alternating difference in any specified $r$ positions. Only the term indexed by exactly those positions remains. Since $v_i\equiv-v_j\bmod m$, the two values of $t_x/m$ are opposite units. The alternating signs therefore cancel and the resulting equation says the **number** of selected words among these $2^r$ choices is divisible by $m$. For $2^r<m$ this number is zero. With this layer gone the equation forces $m^{r+1}\mid h$. If the layers exhaust the cube, nonconstancy already fails. This proves both assertions.

Thus a possible first appearance requires $k>\lceil\log_2 m\rceil\log_3 m$. Take primitive $v=(1,m-1,-m)$ for $m\equiv2\bmod3$, $m\ge5$. To realize it use $P=U+t uu^{\mathsf T}$, with $u$ the vector of cyclic differences of $v$ and $t$ sufficiently small, positive and rational. Neither centered line has a repeated entry. The lower bounds grow at fixed dimension. The case $m=5$ below is finite. Whether this family realizes unbounded finite thresholds on three states remains open.

### The first outstanding instance

The following matrix has kernel $(1,4,-5)$.
$$
 P_*=\frac1{21}\begin{pmatrix}16&1&4\\1&11&9\\4&9&8\end{pmatrix}.
$$
Make the constant third word zero. Then $125\mid h$ and $16$ divides $h$ or $3^k-h$ according to the second center. There are no possibilities through six copies. At seven, $875$ and $2000$ survive. For $2000$ the second center is zero. Under $(0,5,4)/9$ only words with $2\le j\le5$ second letters can contribute by the two layer bounds. Their integer weights are $5^j4^{7-j}$ with multiplicities $\binom7j$. No subset sums to $2000\cdot3^7$, as checked by the bitset in `check.py`.

**The size-875 case.** Each of the $2^7$ products of $(5,0,1)/6$ and $(0,5,4)/9$ gives a weighted sum on a subcube. With $r$ second-type factors, clearing denominators gives target $875\cdot2^{7-r}3^r$. These equations on the same Boolean variables are necessary and sufficient. Restricting $f$ to be symmetric in its arguments could lose solutions.

### Count relaxation

A tempting shortcut fails. Write $c_{ij}$ for the number of accepted words with $i$ first and $j$ second letters. Sum the constraints with exactly $r$ second-type factors. Each word occurs once per compatible choice on its remaining positions, giving
$$
 \sum_{i\le7-r,\ j\le r}c_{ij}5^{i+j}4^{r-j}\binom{7-i-j}{r-j}
 =\binom7r875\cdot 2^{7-r}3^r.
$$
The eight equations have an integral solution obeying the orbit size bounds and forced layers. [The saved counts and direct check](experiments/seven.py) show that these equations alone cannot exclude size 875. A count can lie strictly between zero and the orbit size. This is a relaxation of the original problem.

Run `.venv/bin/python -B observation/emergent-observability/experiments/seven.py --opb` to emit all 128 original pseudo-Boolean constraints. Variable $x_{1+i}$ indicates acceptance of the seven-letter base-three expansion of $i$, using digits 0, 1, 2 in order. Summing the original product laws as a uniform mixture of the two rows with weights $2/5,3/5$ independently in each slot recovers the uniform law and forces the requested size. Complement orientation and the layer restrictions follow from the constraints themselves.

### Seven copies suffice

**Theorem.** $a(P_*)=7$. The same holds for every strictly positive rational symmetric stochastic matrix with kernel spanned by a permutation of $(1,4,-5)$. In fact the upper bound only needs all rows to annihilate this vector. The lower bound uses the exclusion of nonzero memory. For this kernel both centered lines have distinct entries, so the singleton exception is impossible.

Label the three states $A,B,C$ in kernel order. Split a seven-letter word into a four-letter prefix and a three-letter suffix. Rotate each block separately to its lexicographically smallest cyclic rotation. In [the 24-row certificate](experiments/seven.txt), find the line starting with the reduced prefix. Output one exactly if the reduced suffix appears later on that line. For example `BAAA BCA` reduces to `AAAB ABC` and gives one. Reversal is not allowed.

There are 24 cyclic types of four letters and 11 of three, hence just 264 Boolean choices. This is a sufficient symmetry for finding a witness. It is not assumed for any lower bound. In fact invariance under a single seven-cycle would be impossible. The 875 selected words would break into orbits of size seven plus between one and two selected constant words, since the second center is one and the third zero. But seven divides 875.

**Exact finite proof.** The certificate check expands the table and counts 875 ones. For each of the 128 products above it sums the products of the seven integer weights over selected words and checks the displayed target. The two single-coordinate rows span the kernel's perpendicular plane, proving the readout equation for every allowed matrix. As a second check, contract the tensor with $21P_*$ one axis at a time. All 2,187 entries equal $720600125=875\cdot7^7$. Dividing by $21^7$ gives the same probability $875/2187$ at every starting word. Together with the unrestricted lower bound this proves minimality.

~~~sh
.venv/bin/python -B observation/emergent-observability/experiments/seven.py
~~~

**Discovery.** We imposed the two block rotations, included the forced layers, and used three integer rows $(4,-1,0),(5,0,1),(0,5,4)$ in all pairs of bases. Additional congruences speed up the search. For any fixed set of $r$ noncentral positions, the number of selected words with exactly those positions different from $C$ is divisible by five. Use $(5,0,1)$ on the central positions and $(4,-1,0)$ elsewhere, reducing modulo five. The right side is a multiple of 875 and each surviving word has the same unit weight. For center $B$ and $r\ge2$, the analogous count is divisible by four. Use $(-4,1,0)$ at central positions and $(5,0,1)$ elsewhere, giving right side $875(-1)^{7-r}2^r$.

Optional rediscovery uses OR-Tools CP-SAT 9.15.6755 with one worker. Add `--search` to the command above in an environment with that package. It prints a valid table. Verification of the saved table uses only the standard repository dependencies.

### The next kernel

For $v=(2,5,-7)$ the same method gives **at least ten copies**. One example is $P=U+uu^{\mathsf T}/120$ with $u=(4,-3,-1)$. Normalize the third center to zero. The divisibility tests give $343\mid h$ and $125\mid h$ or $125\mid3^k-h$. The first possible sizes are 686 at eight and 2058 at nine. Both force the second center to one, along with its first two layers. Under the product of $(0,7,5)/12$ this forces
$$
 \frac{h}{3^k}\ge\sum_{j=0}^2\binom{k}{j}(5/12)^j(7/12)^{k-j}.
$$
Both candidates violate it. At ten the same tests leave 42875 and 49049. No witness is known here. The size tests do not prove eventual existence.

## Memory floor

For any positive stochastic $P$ on $n\ge2$ letters set
$$
 q=\max_{x,y}\tfrac12\sum_j |P_{xj}-P_{yj}|<1.
$$
Allow uniform error $\|P^{\otimes k}f-(\alpha+\beta f)\|_\infty\le\epsilon$, with $\alpha,\alpha+\beta\in[0,1]$ and $|\beta|\ge b>0$. These are conditions on the one-step law. At positive error the gap is a property of the fitted law.

**Finite reduction.** If any integer $d\ge1$ satisfies
$$b>q^d+2^d\epsilon,$$
then every qualifying readout depends on at most
$$\left\lfloor\frac{D n^{D+1}}{4(n-1)}\right\rfloor,\qquad D=d-1,$$
coordinates. Use the sharper bound one for $D=1$. The exact problem with rational data and a positive memory floor is always decidable since $\epsilon=0$ admits such a $d$. The reduction also allows a rational interval constraint on the stationary output mass.

**Proof.** Let $M_d(f)$ be the largest absolute alternating difference over a box with two choices in each of $d$ distinct coordinates and all others fixed. Use zero for $d>k$. Each row difference of $P$ is its total variation times the difference of two probability vectors, or zero. Expanding the product gives
$$
 M_d(P^{\otimes k}f)\le q^d M_d(f),\qquad
 (b-q^d) M_d(f)\le 2^d\epsilon .
$$
Indeed independent draws for both endpoints in each varied coordinate and one shared draw in each fixed coordinate average ordinary differences. The second bound uses the error at the $2^d$ corners. For binary $f$, $M_d(f)$ is an integer. The strict hypothesis forces zero.

Thus $f$ has degree at most $D$ in the product expansion into constants and centered one-letter functions under uniform inputs. To see this, subtract averaging in each coordinate of a given $d$-set. The product of these operators averages vanishing box differences and retains exactly the terms containing that set.

The remaining bound is the known [Hamming graph bound on relevant variables](https://arxiv.org/abs/2404.10418). Here is the argument for completeness. A nonzero function of degree at most $s$ is nonzero on at least $n^{-s}$ of the inputs. Take a nonzero difference of maximal order, at most $s$. It is constant in the remaining variables since one more difference is zero. Each remaining assignment therefore has at least one nonzero extension. For a relevant coordinate two slices differ by a nonzero function of degree at most $D-1$. On at least $n^{1-D}$ of the other inputs the conditional variance in this coordinate is at least $(n-1)/n^2$. Summing expected conditional variances counts each squared orthogonal component once per support coordinate, so gives at most $D\operatorname{Var}(f)\le D/4$. Division proves the bound. In degree one two nonconstant summands would give at least three values. Degree zero is constant.

Drop unused coordinates, preserving the readout and its stationary mass. Enumerate all binary functions through the bound. For each class intersect the intervals of radius $\epsilon$ around its next-one probabilities with $[0,1]$. Both intervals must be nonempty and their farthest endpoints at least $b$ apart. All tests use rational arithmetic, including solving for the stationary law if needed. The bound may be impractical. The code computes the cap and implements exhaustive testing only for small examples.

## Census

Run `.venv/bin/python -B observation/emergent-observability/tests/check.py` from the root. Each grid includes all labelled positive symmetric stochastic matrices whose entries are multiples of $1/d$. Smaller reduced denominators are included, so the grids can overlap.

| $d$ | Total | One | Two by equality | Two by transposition | Infinite by conjugation | Infinite by valuations | Seven |
|---|---:|---:|---:|---:|---:|---:|---:|
| 12 | 290 | 110 | 42 | 24 | 114 | 0 | 0 |
| 21 | 1855 | 415 | 162 | 126 | 1110 | 36 | 6 |

The six in the last column are exactly the labellings of $P_*$. Both grids are now completely classified. At each grid point direct enumeration of binary partitions up to complement checks existence through two copies independently of the classifier. Only the proofs justify infinity. For another test,
$$
 P=\frac1{252}\begin{pmatrix}143&62&47\\62&152&38\\47&38&167\end{pmatrix}
$$
has centered eigenvalues $1/2,1/3$ and no exact readout. Here $q=129/252$. Even at error $1/200$ and fitted gap at least $3/10$, the order-two contrast forces a one-coordinate readout and direct testing excludes all three partitions.

The original nonsingular collision example is $P=U+uu^{\mathsf T}/28+vv^{\mathsf T}/168$ for $u=(1,2,-3)$ and $v=(5,-4,-1)$. The eigenvalues $1/2,1/4$ allow different counts with the same $r+2s$. The diagonal argument no longer factors. The [reflection argument](memory.md#the-original-collision) rules out a binary readout at every power.
