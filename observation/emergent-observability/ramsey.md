# Changing the clock preserves the Ramsey degree of noisy bits

[Original question and quadratic classification](../../sources/missing-fields/ramsey.md) · [Program](../../research/README.md) · [Finite checks](tests/check_ramsey.py)

Start with independent fair signs, each with one-step correlation $0<\rho<1$. A speed-$s$ quotient $Y$ from $n$ bits to $m$ bits is deterministic and has exactly the independent transition law with correlation $\rho^s$ from every input. Here $s,t$ are positive integers and $1\le t\le m$. A final binary observation of the $m$ bits has correlation $\rho^{st}$ relative to the original clock and symmetric transitions. Identify it with its negative.

Color **all** such binary observations on the original $n$ bits with a fixed finite palette. How few colors can always be arranged on those factoring through one speed-$s$ quotient, for sufficiently large $n$?

**Theorem.** The least bound is independent of $s$. It is
$$
 \sum_{r=t}^m N(t,r),
$$
where $N(t,r)$ counts homogeneous multilinear sign functions of degree $t$ on $r$ ordered signs using every variable, modulo overall negation. In particular the answer at $t=2$, $m\ge4$ is **13 at every speed**, including the speed-two question from the survey. The proof allows the intermediate bits to share input coordinates.

## Why overlap cannot hide a variable

Write $Y_A=\prod_{j\in A}Y_j$. In the Walsh basis, one noise step multiplies each degree-$d$ monomial by $\rho^d$. Thus the quotient condition is equivalent to $Y_A$ homogeneous of degree $s|A|$ for every nonempty $A$. Indeed all conditional moments determine a distribution on signs. Consequently $Y$ sends uniform inputs to uniform outputs and is onto. Final observations are exactly the degree-$t$ homogeneous sign functions $H$ of the outputs.

Let $I_i(g)$ be the uniform probability that flipping input $i$ changes the sign $g$. Then
$$
 I_i(H\circ Y)=\sum_j I_i(Y_j)\, I_j(H).
$$
To prove it, the sum of influences of a homogeneous sign function equals its degree, by summing squared Walsh coefficients over sets containing each coordinate. For $j\ne l$, the product $Y_jY_l$ has total influence $2s$, equal to the sum for its factors. A simultaneous flip of both factors subtracts twice its probability in each coordinate. Thus **no edge flips two outputs**.

For a fixed input coordinate $i$ the event that it flips output $j$ has indicator $A_{ij}=(\partial_i Y_j)^2$, using the half-difference between the two slices. Its degree is at most $2s-2$. The event that $j$ is pivotal for $H$ has indicator $B_j=(\partial_j H)^2$. This is even under global sign reversal, so every nonconstant Walsh term contains at least two variables. After composition with $Y$ each such term has degree at least $2s$. Orthogonality gives
$$
 \mathbb E[A_{ij}B_j(Y)]=\mathbb E[A_{ij}]\mathbb E[B_j].
$$
Summing over the mutually exclusive output flips proves the identity. In particular the support of a pullback is exactly the union of the supports of its relevant intermediate coordinates.

## Counting colors

**Lower bound.** Color by the truth table on the increasing list of relevant inputs, modulo overall negation. This uses a finite palette independent of $n$. Indeed a degree-$d$ sign function has total influence $d$ when homogeneous, and each relevant coordinate has influence at least $2^{1-d}$ by applying the [nonzero support argument](NOTES.md#memory-floor) to its half-difference.

For every $r$ take all $N(t,r)$ representatives on the **first** $r$ intermediate bits. Their pullbacks all have the same support $S_r=\bigcup_{j\le r}\operatorname{supp}(Y_j)$. The $S_r$ are nested. If two compressed tables match, the support sizes agree, so by nesting the actual supports coincide. Then the pullbacks coincide up to sign on the entire input space. Surjectivity forces the original observations to coincide up to sign, including their relevant coordinates. Thus every representative requires a different color. This argument even allows $S_r=S_{r+1}$.

**Upper bound.** Divide the input coordinates into ordered disjoint blocks of $s$ bits, ignoring any remainder. Their parities form a speed-$s$ quotient. For each $r$ color every $r$-subset of blocks by the vector of colors of the $N(t,r)$ observations on their parities in increasing order. Successive applications of finite Ramsey give $m$ blocks homogeneous for every vector coloring once there are enough blocks. Each ordered type now contributes at most one color.

## Overlapping example

On four signs take
$$Y_1=(ab+bc+cd-da)/2,\qquad Y_2=abcd\,Y_1.$$
Both are quadratic signs and their product is the fourfold parity. They form an exact speed-two pair on the same support. Use a second copy on four fresh inputs. The check enumerates the 13 quadratic observations on four outputs, verifies the Walsh conditions on the four intermediate bits and the influence identity on every input coordinate, and counts compressed pullbacks. It also checks a mixture of a shared pair and two disjoint parities.

## An error gap independent of dimension

**Rigidity.** Suppose a deterministic intermediate map has one-step law within total variation $\epsilon$ of the target from every input. It is already exact if
$$
 \epsilon < \frac{\rho^{2s}(1-\rho)}{2^{2s+1}} .
$$
It even suffices to have this accuracy for each one- and two-output marginal separately. The bound is uniform in both $n$ and $m$. Thus allowing this amount of error in the intermediate map leaves the same Ramsey answer.

Take one output sign or the product $G$ of two distinct output signs. Put $d=s$ or $2s$, respectively. The probability of $G=1$ after one step differs from $(1+\rho^d G)/2$ by at most $\epsilon$. The [contrast bound](NOTES.md#memory-floor) with $q=\rho$ at order $d+1$ forces degree at most $d$, since $2^{d+1}\epsilon<\rho^d(1-\rho)$.

All Walsh coefficients of this sign are multiples of $2^{1-d}$. Indeed the indicator $(1+G)/2$ as a multilinear polynomial in zero-one inputs has integer coefficients by inclusion-exclusion. Substituting $(1+x_i)/2$ for each input introduces denominators dividing $2^d$. A nonzero coefficient in degree $j<d$ would therefore give a coefficient in the sign expectation error of magnitude at least
$$2^{1-d}(\rho^j-\rho^d)\ge 2^{1-d}\rho^{d-1}(1-\rho)>2\epsilon.$$
This contradicts the uniform error bound on signs. Thus singles and pairs are homogeneous of the prescribed degrees.

By the no-simultaneous-flip argument each input edge flips at most one output. At each vertex exactly $s$ incident edges flip any given output. Indeed summing the sign over all neighbors multiplies it by $n-2s$, as is seen on each Walsh monomial. Hence for the parity of any $r$ outputs exactly $rs$ edges flip it at every vertex. Applying the same neighbor operator in reverse proves homogeneity of degree $rs$. This recovers the full joint transition law.

**How sharp is it?** A product of disjoint parities using $s+1$ inputs for the first output and $s$ for all others has uniform total variation error $\rho^s(1-\rho)/2$. Only the first marginal changes.

**Overlap improves the upper bound.** Let $M(a,b,c)=(a+b+c-abc)/2$ be majority. Use $M(a,b,c)$ and $M(a,b,-c)$, each multiplied by its own parity on $s-1$ fresh bits. Their product is $ab$ times both parities, so its transition moment is exactly right. The two individual sign expectations each miss by magnitude $\delta=\rho^s(1-\rho^2)/2$ from every starting point, by the two Walsh levels in the formula. Of the four joint probabilities two change by $\pm\delta/2$ and the other two do not change, by expansion of the two-bit indicators. The total variation error is therefore
$$\rho^s(1-\rho^2)/4<\rho^s(1-\rho)/2.$$
Further independent exact outputs preserve the discrepancy. For $s=1$ and $\rho=1/2$, exhaustive integer arithmetic on the $4^8$ maps from three bits to two gives 24 exact maps and smallest positive error $12/128$, attained by this construction. Is it optimal over **all** dimensions?
