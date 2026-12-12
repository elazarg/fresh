# What do particles reveal before the handles do?

In [the surface construction](NOTES.md), two theories can agree on all closed surface characters up to an arbitrarily high genus. What happens if instead we can name particle types and ask which types occur in their fusion?

**Claim.** Within the family of the paper the based fusion ring of the untwisted quantum double determines $\lambda$. In fact, allow $C$ to be any $d\times d$ matrix over $\mathbb F_p$ with no eigenvalue over $\mathbb F_p$, for odd $p$ and $d\ge3$. The fusion coefficients, given up to relabelling the simple objects, determine the group up to isomorphism within this enlarged family. No associators, braiding or twists are required.

This is a written deduction. It has not been independently refereed or formalized.

## 1. Read an additive space from fusion

Write $V=G/Z(G)$, of dimension $n=2d$, and $Z=Z(G)=G'$ of dimension two. Let $B_0,B_1$ be the two alternating components of the commutator, with upper right blocks $I,C$. Every nonzero combination is nonsingular. Put
$$
 U_v=\{x\in V:B_0(v,x)=B_1(v,x)=0\}.
$$
For $v\ne0$ this is a codimension-two subspace.

Use the standard description of the double by complex $G$-graded spaces with a $G$-action carrying degree $g$ to degree $hgh^{-1}$ under $h$. Tensor product multiplies degrees and uses diagonal action. A simple object is supported on a conjugacy class with an irreducible centralizer representation on a chosen component. This follows by transporting that component around the orbit. See [Coquereaux and Zuber](https://arxiv.org/abs/1212.4879). Dimensions are intrinsic to the based ring. The positive vector of simple dimensions is an eigenvector for each fusion matrix, so the corresponding dimension is its spectral radius.

The invertible simples form the elementary abelian group $A=Z\times V^*$, using a fixed primitive $p$th root to identify linear characters. In particular $p$ can be read from this group. A central degree contributes simples of dimension $1$ or $p^d$. Indeed a nontrivial central character forces the character to vanish off the center, since a noncentral element is conjugate to every central translate. Character orthogonality then gives squared dimension $|G|/|Z|$.

Every noncentral conjugacy class is an entire coset above a nonzero $v\in V$. The centralizer projects onto $U_v$ and has derived subgroup $Z$. Otherwise $U_v$ would be isotropic for a nonsingular alternating form, impossible since $2d-2>d$. Hence its linear characters are precisely $U_v^*$.

Consequently the dimension-$p^2$ simples are exactly the noncentral classes with linear characters. For each $v\ne0$ these form one $A$-orbit. Tensoring with $\xi\in V^*$ adds its restriction to $U_v$, and every restriction occurs. Tensoring with a central degree merely changes the chosen representative by conjugation, which acts trivially on these characters since they kill $Z$.

Adjoin one zero orbit consisting of the invertibles. Multiply any representatives of two orbits and take **any** constituent. Its orbit is the sum of the two vectors. Indeed the degrees project to their sum and $Z$ acts trivially on the product, so every constituent belongs to the specified collection. This reconstructs $V$ as an additive group, hence as an $\mathbb F_p$-space.

## 2. Read the pencil without identifying the dual

The kernel of the $A$-action on the dimension-$p^2$ simples is exactly $Z\times0$. Every vector belongs to some $U_v$ for $v\ne0$ since $v\in U_v$. Thus the fusion rules give another space $W=A/\ker$, abstractly isomorphic to $V^*$, and the stabilizers in it give the labelled planes
$$
 L_v=U_v^\perp=\langle B_0(v,-),B_1(v,-)\rangle\subset W,\qquad L_0=0.
$$
There is no need to recover a pairing between $V$ and $W$. Form the linear space
$$
 \mathcal P=\{D:V\to W\text{ linear}:D(v)\in L_v\ \forall v\}.
$$
It is exactly the desired two-dimensional pencil. Indeed let $\mathcal B$ be the span of the two original maps. For $D\in\mathcal P$ the $p^2$ kernels of $D-B$, $B\in\mathcal B$, cover $V$. If $D$ is outside $\mathcal B$ and every difference has rank at least two, their union has size strictly less than $p^n$ since all contain zero. If one has rank one, every other has rank at least $n-1$ by nonsingularity of differences of distinct $B$. Their union then has size at most $p^{n-1}+(p^2-1)p<p^n$. Both cases are impossible.

## 3. From the pencil back to the group

For an ordered basis $P,Q$ of $\mathcal P$ compute $P^{-1}Q$. In the original basis its similarity type is $C^T\oplus C$. In another basis it is the same doubled construction for
$$
 C'=(aI+bC)^{-1}(cI+d'C),\qquad ad'-bc\ne0 .
$$
The two copies have identical elementary divisors because a matrix is similar to its transpose. Halving all multiplicities determines the similarity type of $C'$. The ambiguity is harmless. Changing central coordinates by the indicated two-by-two matrix replaces the bilinear blocks $(I,C)$ by $(aI+bC,cI+d'C)$. An invertible substitution in $y$ normalizes these to $(I,C')$. Similarity is absorbed by dual changes in $x,y$. These are isomorphisms of the explicit multiplication law. For a single irreducible $f$, fractional linear substitution preserves the list of block lengths, recovering $\lambda$.

Thus the separation in genus $mk+1$ concerns what can be learned from closed surfaces without distinguished labels. The particle multiplication table already sees the whole group.
