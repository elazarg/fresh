# Can topology rank a set of theories in any order?

Give each closed oriented surface the set of flat connections for a finite gauge group, up to gauge equivalence. A surface motion permutes the set. Count how many points stay fixed.

**Can three theories have equally many states on every surface, agree on the trace of every motion through genus three, then rank as follows?** Each column uses a single motion, the same for all three theories. The entries are ranks, with 1 the largest fixed-point count.

| Theory | Genus 4 | Genus 7 | Genus 10 |
|---|---:|---:|---:|
| A | 1 | 3 | 2 |
| B | 2 | 1 | 3 |
| C | 3 | 2 | 1 |

Yes. All three motions can even act as the identity on integral homology. Any finite table of rankings, including ties, works. Furthermore, if one row wins or ties against another in every column, its partition function is at least as large on **every closed oriented three-manifold**. A loss in any column disproves this universal inequality.

The mechanism is that a manifold can select a single column of a Young diagram statistic. The number of handles it takes to do so is sharp. Here are the construction and proof.

**Status.** Research result with a written proof, [exact computations](check.py) and [partial Lean formalization](GaugeOrder.lean). An independent AI referee checked the argument. Human review and priority remain open.

Two follow-ups go in different directions. [One motion, any finite sequence of rankings](covers.md) uses consecutive cyclic covers of one hyperbolic manifold. [What do particles reveal before the handles do?](fusion.md) reconstructs the group from the fusion coefficients in this family. Both are subsequent written deductions outside the original review.

## 1. Objects and theorem

For a finite group $G$ and connected $M$ use the untwisted finite gauge partition function
$$
Z_G(M)=|\operatorname{Hom}(\pi_1 M,G)|/|G|.
$$
For a closed oriented surface $\Sigma_g$, use the complex permutation representation on
$\operatorname{Hom}(\pi_1\Sigma_g,G)/G$, with $G$ acting by conjugation. For the mapping torus $M_\phi$ of an orientation-preserving homeomorphism $\phi$, $Z_G(M_\phi)$ is the trace of $\phi$. Indeed a surface homomorphism extends over the stable letter exactly when its conjugacy class is fixed. Its number of extensions is then its centralizer size. Summing over one fixed class gives $|G|$. The identity motion measures the dimension.

Fix an odd prime $p$, $F=\mathbb F_p$, and a monic irreducible $f\in F[t]$ of degree $m\ge3$. For a partition $\lambda$ of $D>0$ put
$$
 h_\lambda(k)=\sum_{j\in\lambda}\min(k,j),\qquad d=mD .
$$
Count parts with multiplicity. This counts boxes in the first $k$ columns. Let $C_\lambda$ be multiplication by $t$ on $\bigoplus_{j\in\lambda} F[t]/(f^j)$ in power bases. Define $G_\lambda$ on $F^d\times F^d\times F^2$ by
$$
 (x,y,z)(x',y',z')=
 (x+x',y+y',z+z'+(x^T y',\,x^T C_\lambda y')).
$$
Bilinearity gives associativity. These are class-two groups of exponent $p$ and order $p^{2d+2}$. In fact every noncentral element has commutators filling the center $F^2$. Otherwise some nonzero linear combination of the two commutator forms would be singular, impossible since $aI+bC_\lambda$ is invertible for $(a,b)\ne(0,0)$. Thus none is a direct product of nontrivial groups. A noncentral element from one factor would miss the other factor's nontrivial center, and an abelian direct factor is also excluded.

**Theorem.** Keep $p,f,D$ fixed and write $Z_\lambda=Z_{G_\lambda}$. For every $K\ge0$ the following are equivalent.

1. $h_\lambda(k)\le h_\mu(k)$ for $1\le k\le K$.
2. $Z_\lambda(M)\le Z_\mu(M)$ for every connected closed oriented three-manifold with $\dim_F H^1(M;F)<2m(K+1)+2$.
3. The trace inequality holds for every surface motion in genera $g<m(K+1)+1$.
4. It holds for the $K$ specified Torelli motions below, one in each genus $mk+1$ for $1\le k\le K$. Torelli means acting trivially on integral first homology.

All these theories have equal state dimensions at **every** genus. If the first unequal profile entry is $k$, the first distinguishing genus is exactly $mk+1$ and the smallest distinguishing mod-$p$ first Betti number is $2mk+2$. Below that genus the complex representations are isomorphic, genus by genus. They factor jointly through a finite group of permutations, where equality of characters suffices.

Taking all $K$ gives the usual dominance order on conjugate partitions. There is even an equivalent fifth test for this unrestricted comparison, namely
$$
 |\operatorname{Hom}(\Gamma,G_\lambda)|\le|\operatorname{Hom}(\Gamma,G_\mu)|
 \quad\text{for every finitely presented group }\Gamma .
$$
So a finite list of surface bundles decides this whole comparison. Entries $k\ge D$ coincide automatically.

## 2. Why a Smith form counts flat connections

Take a connected finite complex $M$. Set $H=H^1(M;F)$, $n=\dim H$, $b=\dim H^2(M;F)$. A map to the horizontal quotient gives $x_i,y_i\in H$ for $1\le i\le d$. Its obstruction to lifting is the pair in $H^2(M;F)^2$
$$
 \left(\sum_i x_i\smile y_i,\ \sum_{i,j} C_{\lambda,ij} x_i\smile y_j\right).
$$
For example, label oriented edges of a triangulation by the horizontal cocycles. On each ordered triangle $012$, the correction to addition of central edge labels is the displayed bilinear product on edges $01,12$, exactly the cup cochain. Central edge labels exist precisely when both entries are coboundaries. With a spanning tree fixed to identity, flat labels give based homomorphisms by path multiplication. Any lift can be put in this gauge by central vertex changes once the horizontal labels are normalized. Two lifts of the same horizontal homomorphism differ by an arbitrary homomorphism to $F^2$, giving $p^{2n}$ choices.

For $u,v\in H^2(M;F)^*$ let $A_u$ be the matrix on $H$ of $(x,y)\mapsto u(x\smile y)$, and form
$$
 P(t)=A_u+t A_v .
$$
It is alternating since $p$ is odd. Test the obstruction by additive character orthogonality over $u,v$. For fixed $u,v$, the character has exponent $X^T(I_d\otimes A_u+C_\lambda\otimes A_v)Y$ with $X,Y\in F^{dn}$. Summing over $X$ gives $p^{dn}$ for $Y$ in the kernel and zero otherwise.

Let $r$ be the rank of $P$ over $F(t)$ and $e_1,\ldots,e_r$ the $f$-adic orders of its nonzero Smith entries. A polynomial change of basis with constant nonzero determinant stays invertible modulo $f^j$. On $F[t]/(f^j)$ multiplication by an entry of order $e$ has kernel dimension $m\min(j,e)$. A zero entry contributes $mj$. Thus
$$
 \boxed{\displaystyle
 |\operatorname{Hom}(\pi_1 M,G_\lambda)|=
 p^{2n-2b}\sum_{u,v}
 p^{d(2n-r)+m\sum_{\ell=1}^r h_\lambda(e_\ell)}.}
 \tag{1}
$$
The rank and orders depend on $u,v$. Every term is positive. For the unrestricted comparison, apply (1) to a finite presentation complex. The converse follows from the mapping tori.

For a closed oriented three-manifold, Poincaré duality gives $b=n$, identifies both dual variables with elements of $H$, and turns $P$ into contraction of the triple cup form $T$ with $u+tv$. This particular kernel vector constrains the degree estimate.

## 3. How many handles can see an entry?

Suppose $T$ is an alternating three-form on an $n$-space, $P=\iota_{u+tv}T$, and $r=2s>0$. The kernel contains $u+tv$, so $2s\le n-1$. Over the local ring $F[t]_{(f)}$ the alternating matrix splits by congruence into pairs
$$
 \begin{pmatrix}0&f^{a_i}\\-f^{a_i}&0\end{pmatrix}
$$
and a zero block. To see this, pivot on an entry of least valuation. It divides all the others, so simultaneous row and column elimination clears both pivot indices. Absorb the unit and repeat. Thus each $a_i$ contributes twice to the Smith list. Every nonzero principal Pfaffian of size $2s$ is divisible by $f^{\sum a_i}$, as is seen by squaring it and using divisibility of maximal minors.

Write $a=\sum a_i$. A nonzero principal Pfaffian of size $2s$ exists by selecting a basis modulo the radical from the given basis over $F(t)$. Its degree is at most $s$, giving $ma\le s$. If $2s\le n-2$, we are done. In the remaining case $2s=n-1$, dependent $u,v$ give a constant matrix times a scalar of degree at most one, hence $a=0$. For independent $u,v$ we must have $T(u,v,-)\ne0$, since otherwise both are in the radical. Use a constant basis containing $v$. Its row is constant and nonzero. Extend its image to a basis modulo the radical using the other basis vectors. The resulting Pfaffian has degree at most $s-1$ since each term uses the constant row.

Thus any **positive** order $e$ in (1) satisfies
$$
                        2me+2\le n. \tag{2}
$$
This proves 1 implies 2. A genus-$g$ mapping torus has $n\le 2g+1$ since the surface generators and stable letter generate its fundamental group. Hence 2 implies 3, and 3 implies 4.

For the identity motion in any genus, $T=z\wedge\omega$ where $z$ reads the circle coordinate and $\omega$ is the surface symplectic form. When $z(u+tv)\ne0$ it is a unit at $f$. The surface block is invertible there and already reaches maximum rank. Otherwise the only possible nonzero entries are in the circle row and column and any nonzero entry is a unit. All orders are zero. This proves equality of dimensions.

## 4. One motion reads exactly one entry

Fix $k\ge1$. On $X=F^{mk}\oplus F^{mk}$ define alternating forms
$$
 \omega_0=\begin{pmatrix}0&I\\-I&0\end{pmatrix},
 \qquad
 \omega_1=\begin{pmatrix}0&C_{(k)}\\-C_{(k)}^T&0\end{pmatrix}.
$$
Adjoin three coordinates with duals $z_0,z_1,w$. Our three-form is
$$
 T_k=z_0\wedge(\omega_0+z_1\wedge w)+z_1\wedge\omega_1 . \tag{3}
$$

**Realization.** Take a surface of genus $mk+1$ with symplectic form $\omega_0+z_1\wedge w$ on its first cohomology. Lift the coefficients of $z_1\wedge\omega_1$ to integers. For a surface with one boundary circle the Johnson homomorphism from the Torelli group onto $\bigwedge^3 H_1(\Sigma;\mathbb Z)$ is surjective. Choose a preimage of this lift and cap the boundary by a fixed disk. In the mapping torus the disk center gives a section. Extend the fiber classes to vanish on the section. By the mapping-torus definition of the Johnson homomorphism their triple cups evaluate to the chosen trivector. Indeed the map to the homology torus killing the section pushes the fundamental class to that trivector. Cupping two fiber classes with the base class evaluates to their symplectic pairing by duality with a fiber. The section and fiber give the full integral first homology since the action is Torelli. This gives (3) modulo $p$, with $z_0$ reading the base coefficient. See [Putman, Lecture 2, pp. 10–11](https://www3.nd.edu/~andyp/papers/TorelliLectures.pdf#page=10). Any such preimage works, so the cohomology prescription specifies the measurement without choosing a word in Dehn twists.

**Recipe using twists.** Write $\omega_1=\sum C_{ij} e_i\wedge f_j$ in the indicated symplectic coordinates on $X$. Each $z_1\wedge e_i\wedge f_i$ comes from a genus-one bounding pair map with common homology class $z_1$ and handle basis $e_i,f_i$. For $i\ne j$ use
$$
 z_1\wedge e_i\wedge f_j =
 z_1\wedge e_i\wedge(f_i+f_j)-z_1\wedge e_i\wedge f_i .
$$
The new handle pair still has intersection one and is orthogonal to the last handle. Complete it to an integral symplectic basis there and transport a standard bounding pair by a change of marking. Take the inverse for a negative sign. This uses the symplectic action and bounding pair formula in [Putman, Lemmas 1.11 and 2.2](https://www3.nd.edu/~andyp/papers/TorelliLectures.pdf#page=9). Multiply the indicated maps raised to the integer lifts of the coefficients. The Johnson map is additive and a companion matrix has at most $2mk-1$ nonzero entries, so fewer than $4mk$ bounding pair powers suffice.

**Computation.** Write $u+tv=(a,b,c,x)$ in these coordinates. Work over $R=F[t]_{(f)}$. All coordinates have degree at most one.

* If $(a,b)\ne(0,0)$, at least one is a unit. Replace the corresponding basis vector by $u+tv$, a radical vector. In the remaining coordinates the $w$ index pairs with the other $z$ index by a unit and with $X$ by zero. Clear that pair using $w$, leaving the $X$ block unchanged. The matrix is now a zero, a unit alternating pair and the alternating block with upper right entry $aI+b C_{(k)}$.
* The latter square matrix has determinant
  $$
      \big((-b)^m f(-a/b)\big)^k
  $$
  interpreted by homogenization. For proportional $a,b$ it is a unit by irreducibility, including $b=0$. Otherwise the expression inside the power is a fractional linear substitution in the irreducible binary form. It has degree $m$ and is irreducible, so its order at $f$ is zero or one. When it is one, the cokernel over $R$ is cyclic. Indeed it is $R[s]/(f(s)^k,a+bs)$, generated by $1$ since $b$ is a unit. Thus just one Smith entry of the square block has positive order, exactly $k$. The alternating block duplicates it. The choice $(a,b)=(-t,1)$ guarantees a hit.
* If $a=b=0$, the only entries are in the two $z$ rows and columns. The rank is at most four. Any nonzero maximal principal Pfaffian has degree at most two, strictly below $m$. Hence no order is positive.

In (1) every term for (3) therefore either ignores the partition or contains exactly the factor $p^{2m h_\lambda(k)}$. The second case occurs, proving 4 implies 1.

**The smaller three-manifold.** Delete the $w$ coordinate and its term from (3). This alternating three-form is realized with torsion-free first homology by lifting integrally and applying [Sullivan's realization theorem, as stated by Massuyeau, Theorem 6.1 and its proof](https://massuyea.perso.math.cnrs.fr/papers/Pau.pdf#page=26). The proof matters here. It starts with a connected sum of copies of $S^1\times S^2$ and uses surgeries preserving integral first homology. Specifying integral first cohomology alone would leave possible extra mod-$p$ classes from torsion. Now $n=2mk+2$. For the contraction $(-t,1,0_X)$ the two $z$ indices are radical and the $X$ block still gives orders $k,k$. Other contractions may see earlier entries as the remaining $z$ column can couple to $X$. By (2) none sees a later one. If $k$ is the first difference, all nonzero differences of summands have the same sign and at least one is strict. This proves sharpness for $n$. The extra coordinate in (3) makes the test independent of earlier entries.

## 5. Programming the rankings

Replace two parts $(i-1,i+1)$ by $(i,i)$, omitting zero parts. This changes no total size and
$$
 2\min(k,i)-\min(k,i-1)-\min(k,i+1)=[k=i].
$$
So changing one pair adds a box to the cumulative count at a single index.

Given any table of scores $x_{ri}\in\{0,\ldots,B\}$, with $B\ge1$ and columns $1,\ldots,L$, start every row with $B$ copies of each pair $(i-1,i+1)$. In row $r$ change $x_{ri}$ of the pairs for $i$. All partitions have size $D=BL(L+1)$. Rows tied in every column use the same group. Relative to the common starting profile the change at $i$ is exactly $x_{ri}$, and all entries beyond $L$ agree. With $p=3$ and $f=t^3-t+1$, which has no root modulo three, the motion in genus $3i+1$ ranks the theories exactly by column $i$. The earlier table uses scores $3$ minus the displayed rank and $B=2$. The groups have order $3^{146}$.

For any finite partial order, take its elements as both rows and columns and set $x_{ri}=[i\le r]$. The row for $r$ is coordinatewise at most that for $s$ exactly when $r\le s$. Hence **every finite poset occurs as the universal partition-function order**, even with directly indecomposable groups at the same prime, of the same order, and with center of order nine.

The experiment can also be delayed. For any $g\ge4$ use $m=g-1$, $D=2$, and $(2)$ versus $(1,1)$. Irreducibles of every such degree exist over $F$. Alternatively keep the cubic fixed and use $(k-1,k+1)$ versus $(k,k)$ for genus $3k+1$. The latter pair minimizes $D$ within this fixed-$f$ family for a first difference at $k$. Indeed the first $k-1$ column heights agree. One diagram must have at least two boxes left after those columns, since with zero or one the remaining shape is forced. One of the two heights at $k$ must be at least two for the same reason. Thus each earlier column has height at least two and $D\ge 2k$.

## 6. A numerical prediction

For the cubic over $\mathbb F_3$, exactly six quadruples of coefficients of $a,b$ give a hit. Among invertible linear substitutions the projective stabilizer of the three roots has size three. Indeed $\mathrm{PGL}_2(\mathbb F_3)$ acts freely on the 24 degree-three elements of $\mathbb F_{27}$, since a nonidentity fixed-point equation has degree at most two. Its order is 24, so it acts transitively. There are three target conjugates and two scalar lifts per substitution. Equivalently, test $-a^3+ab^2+b^3$ modulo $f$ for the 81 quadruples, excluding $(0,0)$.

Put $n=6k+3$ and $Q=3^{2n-4}$. For the bundle (3), group all $3^{2n}$ summands of (1) as follows.

| Condition | Number | Generic rank $r$ | Positive orders |
|---|---:|---:|---|
| $a=b=c=x=0$ | $1$ | 0 | none |
| $a=b=x=0,\ c\ne0$ | $8$ | 2 | none |
| $a=b=0,\ x\ne0$ | $Q-9$ | 4 | none |
| $(a,b)\ne(0,0)$ without a hit | $74Q$ | $n-1$ | none |
| hit | $6Q$ | $n-1$ | $k,k$ |

In the third row $\omega_0(x,-)$ and $\omega_1(x,-)$ are independent over $F(t)$. Dependence would give an eigenvalue of $\omega_0^{-1}\omega_1$ in $F(t)$, where $f$ has no root. In the last two rows the $X$ block is generically invertible by the same fact.

For $D=2$, $k=1$, $n=9$, $d=6$, only the last row changes. After division by $3^{14}$, the exact difference in counts of fixed conjugacy classes is
$$
 Z_{(1,1)}(M_\phi)-Z_{(2)}(M_\phi)
 =6\cdot 3^{14}\cdot 3^{60}(3^{12}-3^6)/3^{14}
 =4368\cdot 3^{66}.
$$
All smaller genera tie. The same groups already separate on a closed three-manifold with mod-three first Betti number eight.

## 7. Relation to earlier work and checks

The finite gauge model is classical. See [Dijkgraaf and Witten](https://www.ias.edu/sites/default/files/sns/%5B126%5DCommMathPhys129-1990.pdf). [Mignard and Schauenburg](https://arxiv.org/abs/1708.02796) constructed modular categories with identical modular data. [Wen and Wen](https://arxiv.org/abs/1908.10381) distinguish examples by higher-genus representations. Here the comparison concerns unpunctured surface characters and partition functions. Isomorphism as complex representations need not preserve a distinguished basis, and does not by itself give identical labelled modular data or compatibility with gluing. For the relation between triple cups, resonance and Pfaffians see [Suciu](https://arxiv.org/abs/1901.01419). The prior [group-equation project](../../algebra/word-equation-counts/NOTES.md) uses alternating forms as relations among commutators. Here two forms give the commutator values and the question is universal order across topologies. A targeted search found no proof of this order criterion or ranking construction. That search cannot settle priority.

Run from the workspace root.

~~~sh
.venv/bin/python -B geometry-physics/gauge-orders/check.py
.venv/bin/python -B geometry-physics/gauge-orders/orbits.py
(cd programs/bit-arithmetic/lean && lake env lean ../../../geometry-physics/gauge-orders/GaugeOrder.lean)
~~~

The Python check uses prime-field ranks of the actual matrices. For $k=1,2,3$ it checks every choice of the four coefficients of $a,b$ with representative remaining entries and block lengths one through four. It checks exact ranks for the bundles and exact ranks or the stated bounds for the smaller spaces. It also counts commuting triples by direct linear constraints and by the dual sum in a group of order $3^8$, and evaluates the table and genus-four gap. The large traces use the proved multiplicities above. The program does not enumerate the surface actions.

**Independent numerical review.** [The orbit check](orbits.py) avoids the multiplicity table of §6. For $k=1$ identify $X$ with $E^2$ over $E=\mathbb F_{27}$ using the trace-dual basis on one factor. The forms are $\operatorname{Tr}(\det)$ and $\operatorname{Tr}(\theta\det)$, where $f(\theta)=0$. Both are preserved by $\mathrm{SL}_2(E)$. An ordered pair of $X$ coordinates is zero, has rank one with one of 28 projective ratios, or has rank two with one of 26 nonzero determinants. In rank one the nonzero vector can be transported to any other by completing it to a determinant-one basis. In rank two two bases are related by a determinant-one map exactly when their determinants agree. Hence the orbit sizes are respectively $1$, $728$ and $27\cdot728$. The other six coordinates stay free. Computing both matrix ranks on $55\cdot3^6=40{,}095$ representatives covers all $3^{18}=387{,}420{,}489$ summands. Both traces agree with §6. The nonsplit matrix uses the dual-number description below.

Lean checks the termwise comparison of (1) given the Smith orders, the exact comparison when the lists are empty or $[k,k]$ with a hit, and the arbitrary score construction. Use $H(k)=m h_\lambda(k)$ in the sum lemmas. It also proves a separate kernel explanation for the first example. Over $E=F[t]/(f)$ with $\theta=t\bmod f$, the module $F[t]/(f^2)$ is $E[\epsilon]/(\epsilon^2)$ via $t\mapsto\theta+\epsilon$ since $f'(\theta)\ne0$. Evaluation of the pencil there gives a triangular block with diagonal $P(\theta)$ and off-diagonal $A_v$. The split module gives two independent copies of $P(\theta)$. Each kernel vector that lifts has exactly one kernel's worth of lifts. Strict loss occurs precisely when some kernel vector fails to lift. The topology, the derivation of (1), the Smith calculations and the genus bound are written proofs outside Lean.

## Related experiment

The same groups give two experiments about computation. Their
[register decomposition counts](../../complexity/foundations/shears.md#two-older-constructions-give-exact-numbers)
ignore the partition parameter. The two-dimensional center also
allows [positive rational walks](../../complexity/foundations/class-readers.md#rational-ambiguity-beyond-any-relabelling)
that agree on every class history without any relabelling of the
steps identifying their probabilities. These applications concern
the groups themselves, outside the surface theorem.
