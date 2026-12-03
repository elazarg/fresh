# Integral hinges on a finite star

Degree four is the first split for labeled leaves. Every odd prime degree has equality between legal reachability and the integral points of each real reflection-group orbit. Degree four has a complete classification, and every multiple of four admits a split.

## Model

Put $x_i=h_i-h_c$ for a star with $n\ge1$ leaves. These coordinates identify height configurations modulo translation with $\mathbb R^n$, and integral configurations with $\mathbb Z^n$. The energy is $\|x\|^2$. Leaf moves are coordinate sign changes and the center move is the orthogonal involution
$$
R x=x-\frac{2\sum_i x_i}{n}\mathbf 1.
$$
Let $G_n$ be the group of finite words in these generators, and let $C_n(x)$ be the set reached by words staying integral at every step. The center move at an integral point is legal exactly when $n\mid 2\sum_i x_i$. The two comparisons are
$$
 C_n(x)\ \subseteq\ (G_nx)\cap\mathbb Z^n\
 \subseteq\ \{y\in\mathbb Z^n:\|y\|^2=\|x\|^2\}.
$$
Only the first inclusion concerns intermediate integrality. Leaf labels are fixed and the group orbit uses finite words throughout.

## Degrees one, two and odd primes

For $n=1,2$ every generator preserves $\mathbb Z^n$, giving equality in the first inclusion. In degree two, $R(a,b)=(-b,-a)$, so the real orbit consists of signed permutations. The energy-25 point $(3,4)$ lies outside the real orbit of $(5,0)$.

**Odd-prime theorem.** Let $n=p$ be an odd prime. Among words taking one integral endpoint to another, choose one minimizing the number of center moves. Group leaf moves into diagonal sign matrices. Between consecutive occurrences of $R$, the sign matrix $S$ differs from $I$ and $-I$, since for those two matrices $RSR=S$.

All coordinates along the word are in $\mathbb Z[1/p]$. If a center move first leaves the lattice at integral $u$, then $pRu\equiv -2(\sum_i u_i)\mathbf 1\bmod p$, a nonzero constant vector. More generally, suppose the output $v$ of a center move satisfies $p^k v\in\mathbb Z^p$ and $p^k v\equiv a\mathbf 1\bmod p$ for $k\ge1$ and $a\not\equiv0\bmod p$. If there is another center move, then
$$
 p^{k+1}RSv=pS(p^kv)-2\left(\sum_i (S(p^kv))_i\right)\mathbf 1
 \equiv -2a\left(\sum_i S_{ii}\right)\mathbf 1\bmod p.
$$
The diagonal sum is $p-2j$ with $1\le j\le p-1$ and is nonzero modulo $p$. Hence the denominator exponent increases by one at each subsequent center move. Final sign changes preserve it. This contradicts the integral endpoint. Expanding any grouped sign matrix into separate leaf flips keeps all intermediate points integral.

**The J06 example.** From $(0,0,3)$ the center move gives $(-2,-2,1)$, and flipping the second leaf gives $(-2,2,1)$. In the normalized representative the center height is zero and the leaves are distinct. The whole component is the sign variants of $(0,0,3)$ and $(2,2,1)$. At a variant of $(2,2,1)$, a center move is legal exactly when the two magnitude-two entries share a sign and the magnitude-one entry has the opposite sign. It then returns to $(0,0,\pm3)$. In particular $(3,0,0)$ has the same energy and is outside the real orbit by the odd-prime theorem. If one tracks the actual center height without normalizing, center moves alternate between the two types of state and each changes the actual center by $\pm2$. Thus the actual center is $0\bmod4$ at axis states and $2\bmod4$ at the other states. With literal center height zero the distinct-leaf goal is impossible.

## Complete degree-four classification

Put $D=\{x\in\mathbb Z^4:\sum_i x_i\text{ is even}\}$. Each leaf move preserves $D$, and at $x\in D$ the center move is integral and negates the sum. All words from $D$ thus give legal paths.

For odd-sum $x$, let $H$ be the sixteen diagonal sign matrices and $K=\{1,(12)(34),(13)(24),(14)(23)\}$ the indicated permutations. Then
$$
 C_4(x)=Hx,\qquad (G_4x)\cap\mathbb Z^4=HKx.
$$
The center is blocked after every sign change of an odd-sum point, which proves the first equality. The number of legal components in the second set is the number of distinct ordered tuples obtained by applying $K$ to $(|x_1|,|x_2|,|x_3|,|x_4|)$. A nonidentity double transposition could fix this tuple only if the magnitudes were equal within both swapped pairs. That would make their sum even, whereas the magnitude sum has the same odd parity as the coordinate sum. Thus the four ordered tuples are distinct and every odd-sum real orbit has exactly four legal components in its integral intersection.

For the second equality, use the orthonormal basis
$$
 ((e_1+e_2)/\sqrt2,(e_1-e_2)/\sqrt2,(e_3+e_4)/\sqrt2,(e_3-e_4)/\sqrt2).
$$
A leaf flip swaps the two basis vectors for its pair with either two or zero minus signs. The center move swaps the first and third basis vectors with two minus signs and fixes the others, since its normal is proportional to the sum of those two vectors. Thus $|G_4|\le 2^3\,4!=192$ by the even-sign signed-permutation group in this basis.

Both $D$ and $L=\mathbb Z^4+\mathbb Z(\mathbf 1/2)$ are invariant under the generators. Indeed, each element of $L$ has integer coordinate sum and all coordinates have the same fractional part. The quotient $L/D$ has four cosets. The $G_4$-orbit of the odd integral coset $A=e_1+D$ has size three. The zero coset is fixed, $Re_1=(1,-1,-1,-1)/2$ lies in one half-integral coset, and flipping its first sign reaches the other because the difference is $-e_1$. The stabilizer of $A$ has order at most $192/3=64$.

This stabilizer contains $H$. If $S$ flips exactly two coordinates, write $R=I-J/2$, where $J=\mathbf 1\mathbf 1^{\mathsf T}$. Expansion using $JSJ=0$ gives $RSR=S-(JS+SJ)/2$. This swaps coordinates within each of the two same-sign pairs of $S$, with output signs $+$ in the negative pair and $-$ in the positive pair. Multiplying by a sign matrix yields the unsigned double transposition. The stabilizer therefore contains $HK$, of order 64, and equals it. Any integral endpoint from $A$ must belong to $A$, since the zero coset is fixed and the other nonzero cosets are half-integral. Its word therefore lies in the stabilizer. The count also gives $|G_4|=192$.

For the simplest witness, $e_1$ and $e_2$ are in the same real orbit. Apply $R$, flip signs 1 and 2, then apply $R$. All legal states from $e_1$ are $\pm e_1$. Its real orbit has eight integral points and four legal components. Free leaf relabeling identifies every degree-four split by the formula $HKx$.

## Higher-degree family

For $n$ divisible by four, put $a=n/4$ and $x=a e_1$. Its legal component consists of $\pm x$ because the center shift from either point is $\pm1/2$. Let $S$ flip a set $B$ of $n/2$ coordinates containing 1. Now $JSJ=0$ and $R=I-2J/n$, so
$$
 RSR\,x=\left(S-\frac{2}{n}(JS+SJ)\right)x=\mathbf 1_B-ae_1.
$$
This gives an integral endpoint with a nonzero entry off coordinate 1. For $n\ge8$, it has $n/2>1$ nonzero entries, so the split persists even with free leaf relabeling. This establishes existence for multiples of four. Apart from degree four, the result for this family gives no classification of its components. The note leaves the other composite degrees open.

## Primary references and priority

- The real moves agree with the linear firing formulas in the numbers game. For any connected graph use $z_v=h_v-\operatorname{avg}_{w\sim v}h_w$. This linear coordinate map on heights modulo constants is injective by the maximum principle. A hinge at $v$ negates $z_v$ and adds $2z_v/d_w$ to $z_w$ at a neighbor $w$, giving the directed firing amplitude $-2/d_w$. Donnelly studies firing with $z_v>0$ and compatibility restrictions on the amplitudes. The star's opposite amplitude product $4/n$ falls below the least positive E-GCM edge product $4\cos^2(\pi/3)=1$ for $n>4$. Here the firing criterion is $2z_v\in\mathbb Z$ on the image of the height lattice. [Donnelly, *Eriksson’s numbers game and finite Coxeter groups*, §§1–2](https://arxiv.org/pdf/0710.0173).
- The degree-four group is the classical $D_4$ reflection group in changed coordinates. The signed coordinate axes and signed half-sum vectors form the 24 Hurwitz units, described as a $D_4$ root system by Dechant. Leaf flips supply the axis reflections and the sign conjugates of $R$ supply the half-sum reflections. The component calculation uses the lattice cosets and the admissibility of the original generators. [Dechant, *Clifford Algebra Unveils a Surprising Geometric Significance of Quaternionic Root Systems of Coxeter Groups*, Proposition 4.6](https://arxiv.org/abs/1205.1451).
- Successive over-relaxation is precedent for local updates of multiquadratic actions. Adler studies Monte Carlo evaluation and convergence. The present question concerns deterministic path reachability under an integrality criterion. [Adler, *Over-relaxation method for the Monte Carlo evaluation of the partition function for multiquadratic actions*](https://doi.org/10.1103/PhysRevD.23.2901).

The proofs above establish the stated endpoint and component results. The references establish precedent for the transformations and the finite group. Priority for the endpoint and component results remains unverified. The checker exhausts the finite degree-four matrix group, tests bounded examples against the degree-four formulas, and verifies the concrete witnesses. The arbitrary-degree and arbitrary-input claims follow from the proofs.
