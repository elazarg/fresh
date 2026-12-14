# How many equations must a solution count enforce at once?

Two groups of order $3^{34}$ give exactly the same number of solutions to **every single group equation**, regardless of its length or number of variables. They also agree on the solution count of **every simultaneous system in seven variables**, regardless of how many equations it contains. Two equations on eight shared variables distinguish them. The difference in the two probabilities of joint success is exactly
\[
                         \frac{4\,250\,880}{3^{64}}.
\]

Both thresholds can be made arbitrarily large at the same time. For each even $s\ge2$ there are arbitrarily large $D$ and two finite groups of nilpotency class two and exponent three such that a system can distinguish them only if it uses **at least $s$ equations and at least $D$ variables**. An explicit system using exactly $s$ equations and $D$ variables does. This concerns equations built from multiplication, inverses, variables and the identity. A query counts all simultaneous solutions with each variable ranging over the whole group. The groups have the same order, so counts and uniform-input success probabilities contain the same information.

## Building the group from the relations between commutators

Take $V=\mathbb F_3^D$, and let $K$ be a subspace of the exterior square $\bigwedge^2 V$. Write $W=(\bigwedge^2 V)/K$ and $\pi$ for the quotient map. On $V\oplus W$ use the multiplication
\[
       (v,z)(u,t)=(v+u,z+t+\tfrac12\pi(v\wedge u)).
\]
Bilinearity gives associativity, the inverse is $(-v,-z)$, and cubes are the identity. With $[x,y]=xyx^{-1}y^{-1}$, the commutator of the displayed elements is $(0,\pi(v\wedge u))$. Thus a basis of $K$ specifies precisely which linear combinations of basic commutators are trivial on the standard generators. This is the usual alternating-map construction for class-two groups. [Baer's correspondence and alternating matrix spaces](https://drops.dagstuhl.de/storage/00lipics/lipics-vol200-ccc2021/LIPIcs.CCC.2021.16/LIPIcs.CCC.2021.16.pdf)

A bivector is represented in a basis by a skew-symmetric matrix. Its rank is unchanged under $M\mapsto gMg^{\mathsf T}$. Suppose $K_+,K_-$ have the same dimension $s$, with parametrizations $k_\pm:U=\mathbb F_3^s\longrightarrow K_\pm$. We use three properties.

1. Every nonzero bivector in either space has rank $D$.
2. On every proper subspace $T$ of $U$ a single $g_T\in GL(V)$ takes $k_+(u)$ to $k_-(u)$ for every $u\in T$ under the exterior-square action.
3. No $g\in GL(V)$ takes $K_+$ onto $K_-$ as unlabelled subspaces.

**Fewer than $D$ variables.** A uniform input of $b$ group elements consists of a random linear map $L:\mathbb F_3^b\to V$ specifying their first coordinates, and $b$ independent uniform elements of $W$. Every commutator expression in those inputs comes from $\bigwedge^2(\operatorname{im}L)$. If $b<D$, that space meets each $K_\pm$ only at zero by property 1. This is enough even when equations also have nonzero exponent sums, as the calculation below shows.

**Fewer than $s$ equations.** In a system of $t$ words, let $A$ be the $t\times b$ matrix of their exponent sums modulo three. The $j$th word evaluates to
\[
   \bigg(L A_j^{\mathsf T},\ \sum_i A_{ji}z_i+\pi\big((\bigwedge^2 L)\beta_j\big)\bigg)
\]
for a fixed bivector $\beta_j\in\bigwedge^2\mathbb F_3^b$. To obtain it, read the word from left to right and add half the wedge of the accumulated exponent vector with the next signed letter. Condition on $L A^{\mathsf T}=0$. This event has the same probability for both groups and leaves a $GL(V)$-invariant distribution of $L$.

Averaging over the $z_i$ gives a factor $|W|^{-\operatorname{rank} A}$ whenever the central equations are consistent, and zero otherwise. To test consistency, choose a basis of the left kernel of $A$ and form the corresponding $t-\operatorname{rank} A$ linear combinations of the bivectors $(\bigwedge^2L)\beta_j$. Each combination must lie in $K$. For $b<D$ this just requires every combination to be zero, independently of the choice of $K$.

For $t<s$, write the tuple of required elements in $K_\pm$ as $(k_\pm(u_1),\ldots,k_\pm(u_{t-\operatorname{rank}A}))$. Its parameters lie in a proper subspace of $U$. By property 2 the positive and negative tuples are congruent under one change of basis, which can depend on this tuple. The conditional law of the combination tuple is invariant under the same change. Sum the matching probabilities over all choices of the $u_i$ to obtain identical success probabilities.

**At both thresholds.** Use $D$ input variables and identify their formal horizontal space with $V$. For each basis element $\beta$ of $K_+$ impose the word
\[
             \prod_{i<j}[x_i,x_j]^{\beta_{ij}}=1 .
\]
These $s$ equations test whether $(\bigwedge^2 L)K_+\subset K_\pm$. If $L$ is singular, property 1 forces every image in this inclusion to be zero, so the singular maps contribute equally in both groups. If $L$ is invertible, property 3 rules out success in the minus group. In the plus group the successful invertible maps form the stabilizer of $K_+$. All $3^{D^2}$ linear maps are equally likely. The excess probability is therefore $|\operatorname{Stab}_{GL(V)}(K_+)|/3^{D^2}>0$. In particular the groups are nonisomorphic. Taking direct powers of the two groups retains both lower thresholds and raises the ratio of success probabilities for this witness to arbitrarily large powers.

## An eight-variable example with specified equations

Use $D=8$ and write
\[
        A(M)=\begin{pmatrix}0&M\\-M^{\mathsf T}&0\end{pmatrix}.
\]
Put $K_+=\langle A(I_4),A(C)\rangle$ where $C$ is the matrix of multiplication by $x$ in $\mathbb F_3[x]/(x^4+x+2)$ in the power basis. The quartic $f=x^4+x+2$ is irreducible over $\mathbb F_3$. For $K_-$ replace $C$ by a block diagonal matrix with two copies of multiplication by $x$ in $\mathbb F_3[x]/(x^2+1)$. Every nonzero $aI+bC$ and its minus counterpart are invertible. Any two alternating matrices of the same full rank over $\mathbb F_3$ are congruent, by the symplectic basis theorem. This supplies property 2 on each line of the parameter plane.

The formal determinant $\det A(aI+bC)$ is an irreducible binary quartic squared up to a unit; for the other space it is an irreducible quadratic to the fourth power. Congruence of subspaces would carry these polynomials into each other by an invertible linear substitution in $a,b$ and multiplication by a nonzero constant. The factor degrees rule this out. Both groups have order $3^{8+\binom82-2}=3^{34}$. The two basis matrices $A(I_4),A(C)$ give the promised two equations.

For the numerical gap let $E=\mathbb F_{81}=\mathbb F_3(\theta)$ with $f(\theta)=0$. On $E^2$ the two alternating forms can be represented as
\[
   \omega_z(v,w)=\operatorname{Tr}_{E/\mathbb F_3}\!\left(z\det_E(v,w)\right),
   \qquad z=1,\theta .
\]
Use a trace-dual basis of $E$ on the first coordinate and the power basis on the second to obtain exactly the two matrices above. Bivector and form congruence have the same stabilizer cardinality by transposition. Stabilizing both forms pointwise is equivalent to being $E$-linear with determinant one: preserving both forces commutation with multiplication by $\theta$ from $\omega_\theta(v,w)=\omega_1(\theta v,w)$, and the trace pairing is nondegenerate. This group has $81(81^2-1)$ elements.

A basis change on the parameter plane sending $(1,\theta)$ to $(a+b\theta,c+d\theta)$ is induced by a stabilizer element exactly when $(c+d\theta)/(a+b\theta)$ is a conjugate of $\theta$. Necessity follows since the ratio operator determined by the two transformed forms must be similar to multiplication by $\theta$. For sufficiency that ratio is a Frobenius power of $\theta$. Coordinatewise inverse Frobenius on $E^2$ induces the desired Frobenius on the form parameters under pullback, and an $E$-linear change of determinant $a+b\theta$ supplies the scalar factor, in the appropriate composition order. Of the 48 invertible two-by-two matrices over $\mathbb F_3$, exactly eight satisfy this test, by polynomial remainder modulo $f$. Multiplying by the pointwise stabilizer gives $8\cdot81(81^2-1)=4\,250\,880$.

## A construction with arbitrarily many required equations

Fix even $s\ge2$. Choose a prime $m>s$ coprime to $|GL_s(3)|$, put $E=\mathbb F_{3^m}$, and take $\theta$ of degree $m$. On $U=\mathbb F_3^s$ set $\ell(u)=\sum_{j=0}^{s-1}u_{j+1}\theta^j$. It is injective. For $g\in GL_s(3)$ let $B_g(u)=A(M_{\ell(gu)})$, where $M_z$ acts by multiplication by $z$ on $E$. Each block has size $2m$ and is invertible for every $u\ne0$.

For $k_+(u)$ take the block sum over all $g$ of determinant $+1$. For $k_-(u)$ use the matrices of determinant $-1$. Add **one more copy of $B_I(u)$ on both sides**. Thus $D=2m(|GL_s(3)|/2+1)$, and property 1 holds. On a proper subspace $T$, choose $h$ of determinant $-1$ fixing $T$ pointwise, by negating one vector of a complementary basis. The pairing $g\leftrightarrow gh$ matches every block on $T$; the extra copies also match. Permuting the blocks gives property 2.

For property 3 keep the determinant as a *formal polynomial*, including the multiplicities of its factors. The factor contributed by $B_g$ is $N_g(u)^2$, where
\[
     N_g(u)=N_{E/\mathbb F_3}(\ell(gu))
           =\prod_{j=0}^{m-1}\ell(gu)^{[3^j]} .
\]
Here the brackets mean Frobenius on the coefficients of the linear form, leaving the variables untouched. These $m$ linear factors are projectively distinct. For $g=I$ the ratio of the first two coefficients gives $\theta$ or its reciprocal, so the projective Frobenius orbit has length $m$. Right multiplication of the coefficient row by $g$ preserves orbit length. Since Frobenius acts transitively, $N_g$ is irreducible over $\mathbb F_3$.

Two such norms are associates only when $g$ and $g'$ differ by a scalar. Indeed a projective linear transformation over $\mathbb F_3$ relating the coefficient rows up to Frobenius commutes with Frobenius. If it advances the orbit by $j$, its projective order times $j$ is divisible by $m$. That order divides $|GL_s(3)|$, so $j=0\pmod m$. The original row $(1,\theta,\ldots,\theta^{s-1})$ is therefore a left eigenvector of an $\mathbb F_3$ matrix with eigenvalue in $E$. The eigenvalue has degree at most $s$, so it lies in $\mathbb F_3$ since $m$ is prime and $m>s$. Independence of the row entries over $\mathbb F_3$ forces the matrix to be scalar.

The two representatives $g,-g$ of a projective matrix have the same determinant since $s$ is even. Before the extra block, every irreducible factor present has multiplicity four in the determinant, and the plus and minus factor lists are disjoint. The extra block raises one multiplicity to six on the plus side. On the minus side it introduces a new factor of multiplicity two. Invertible variable substitution preserves the multiplicity list, proving property 3. Omitting that extra block would allow an invertible parameter change to exchange the two constructions. Taking larger allowed prime degrees $m$ gives arbitrarily large variable thresholds for each even equation threshold.

The same construction realizes **every** exact equation threshold $s\ge2$ if the group exponent is allowed to vary. Pick a prime divisor $q$ of $s$ and an odd prime $p\equiv1\pmod q$. Such a $p$ can be taken as a prime divisor of $1+q+\cdots+q^{q-1}$: it differs from $q$, and $q$ modulo $p$ has order $q$ (if $q\equiv1\pmod p$, the sum is $q\not\equiv0$). Replace $\mathbb F_3$ by $\mathbb F_p$. In place of the two signs use two distinct cosets of $(\mathbb F_p^*)^q$ for the determinant, one of them the identity coset. A map fixing a proper subspace pointwise can have any specified nonzero determinant, so the local block pairing still works. Every scalar matrix has determinant $\lambda^s\in(\mathbb F_p^*)^q$. Thus all $p-1$ representatives of a projective matrix lie in a single coset. With the common extra block the maximum multiplicities in the formal determinants are $2p$ and $2(p-1)$. The norm proof uses a prime $m>s$ coprime to $|GL_s(p)|$ as before. The witness reaches both thresholds at $D=2m(|GL_s(p)|/q+1)$ and $s$.

## Sources and reproduction

Alternating matrix spaces and polynomial invariants of their pencils are standard tools for class-two groups. The matrices above describe the **relations** among commutators. Earlier constructions give nonisomorphic groups with matching profiles of subgroups generated by few elements, and work on single-word maps studies probabilities of returning to the identity. Here the observation is the total solution count of an entire unmarked system, and the same pair has independent lower bounds on the number of equations and the number of variables. Priority of the simultaneous thresholds has not been established. [Brooksbank, Maglione and Wilson on alternating pencils](https://arxiv.org/abs/1508.03033) · [Brachter and Schweitzer on matching subgroup profiles](https://arxiv.org/abs/2003.13745) · [Levy on single-word probabilities](https://arxiv.org/abs/1101.4286)

Run `.venv/bin/python -B algebra/word-equation-counts/check.py` from the repository root. The checker verifies the eight-variable pencils, their stabilizer count, the local block matchings in the first family member, and the word-count reduction against direct enumeration in a 27-element group.

## Related experiment

[A register comparison](../../complexity/foundations/shears.md#two-older-constructions-give-exact-numbers)
uses the full-rank relation spaces above. The two order-$3^{34}$
groups have the same number of independent register decompositions
on every regular direct power, even where the joint equation counts
distinguish the groups.
