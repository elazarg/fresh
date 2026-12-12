# One motion, any finite sequence of rankings

Can two finite gauge theories reverse their ranking every time one goes around the same loop again? Can we prescribe any finite history of rankings, ties included?

**Theorem.** Given a finite integer table $y_{rs}$ with columns $1\le s\le L$, there exist a closed hyperbolic surface bundle $M\to S^1$, finite groups $G_r$ of equal order, and constants $A_s,B_s$ independent of $r$ with $B_s>0$, such that
$$
 Z_{G_r}(M_s)=A_s+B_s y_{rs}.
$$
Here $M_s$ is the degree-$s$ cyclic cover along the base. The groups have equal state dimensions on every closed surface and isomorphic complex mapping class representations through genus four. The bundle, groups and affine rescalings may depend on the table. No infinite arbitrary sequence is possible for fixed data, since the traces of powers of a finite permutation are periodic.

Equivalently, use one surface motion $\phi$ in all the theories. At times $1,2,\ldots,L$, count the conjugacy classes of flat connections fixed by $\phi^s$. The rankings can be prescribed in advance. The affine freedom allows the actual counts to satisfy the divisibility and monotonicity constraints on periodic points.

This extension arose during the review of [the original theorem](NOTES.md). It is a written deduction with an [exact test of the arithmetic in an example](covers.py). The independent referee reviewed the original theorem only.

## 1. Turn time into divisibility

Use divisor Möbius inversion separately in each row. Put
$$
 u_{ri}=\sum_{e\mid i}\mu(i/e)y_{re},\qquad x_{ri}=u_{ri}+b_i
$$
with $b_i$ chosen so all $x_{ri}$ are nonnegative. Choose $N_i\ge\max(1,\max_r x_{ri})$ and put $N=\sum_i N_i$. Allocate $N_i$ blocks of order $i$. Write $i_j$ for the order assigned to block $j$. In each row mark the first $x_{ri}$ blocks of order $i$ as split, leaving the others nonsplit. Then
$$
 \#\{\text{split blocks with }i_j\mid s\}
 =y_{rs}+\sum_{i\mid s} b_i \quad(1\le s\le L).
$$

Choose a prime $p$ with $p-1>16N$ and $\operatorname{lcm}(1,\ldots,L)\mid p-1$. For instance take a large multiple $a$ of all primes up to the bound and of the desired modulus $q>1$. A prime divisor of the cyclotomic value $\Phi_q(a)$ avoids these primes and has $a$ of order $q$, by separability of $t^q-1$ there. For $q=1$ any sufficiently large prime works.

## 2. Separate the blocks

Over $F=\mathbb F_p$ choose $N$ monic irreducible quartics $f_j$ in distinct $\mathrm{PGL}_2(F)$-orbits, with stabilizers $H_j$ of a common size $h$. Here the action is on the sets of roots. There are $(p^4-p^2)/4$ quartics by counting the elements of degree four. Dividing by $p^3-p$ gives at least $p/4$ orbits. A fractional linear map fixing a root is the identity, since a nontrivial fixed-point equation has degree at most two. Thus each stabilizer has size at most four, giving enough orbits of one size.

Write $d_c(t)=ct$. Choose $c_j\in F^*$ so the sets $d_{c_j}H_j$ are pairwise disjoint. A previous choice $c_i$ forbids at most $|H_i||H_j|\le16$ new scalars by the equation $d_{c_j}=d_{c_i}h_i h_j^{-1}$. This step is essential. With all scalars one, the identity lies in every stabilizer, so a single term can measure several blocks at once.

Use the group multiplication of [§1](NOTES.md#1-objects-and-theorem) with one common two-dimensional center. The matrix $C$ is block diagonal. In block $j$ it is multiplication by $t$ on $(F[t]/f_j)^2$ if split, or $F[t]/(f_j^2)$ otherwise. In both cases the dimension is eight. Thus $d=8N$ and the group order is $p^{16N+2}$. As before, all groups are directly indecomposable.

In formula (1) the Smith contribution for a nonzero entry $D(t)$ becomes
$$
 4\sum_j h_{\lambda_j}\big(v_{f_j}(D)\big),
 \qquad \lambda_j=(1,1)\ \text{or}\ (2).
$$
The profiles differ only at order one, where the split block contributes four more to the exponent. The original dimension argument and degree bound apply separately to every quartic. In particular all traces agree through genus four.

There is also a simpler experiment here. Test a single quartic using (3) of the original proof with $k=1$. Only its own block can contribute a positive order. Thus **every finite ranking table can be measured entirely in genus five** by different motions, taking enough blocks of each quartic to represent a score as in §5 of the original proof. This variant uses one quartic per column with multiple copies, and needs no time coding.

## 3. A motion with the required powers

Use a genus-$4N+1$ surface. Its first cohomology is the orthogonal sum of an extra handle and eight-dimensional symplectic spaces $X_j$. Choose dual coordinates $z_1,w$ on the extra handle. On $X_j$ use $\omega_{0,j}$ and $\omega_{1,j}$ from (3) for the single block $f_j$, $k=1$. In particular $\omega_{0,j}$ is symplectic and $\omega_{1,j}$ has cross block the companion matrix of $f_j$.

Take a mapping class $R$ fixing a disk, acting trivially on the extra handle and by $\operatorname{diag}(r_j I_4,r_j^{-1}I_4)$ on $X_j$ modulo $p$, with $r_j$ of order $i_j$. These diagonal actions preserve both forms. They lift handle by handle since the elementary generators of $\mathrm{SL}_2(F)$ lift to twists. Choose a disk-fixing Torelli motion $\tau$ with Johnson form
$$
 z_1\wedge\sum_j c_j\omega_{1,j}
$$
modulo $p$, by the [same integral lift as before](NOTES.md#4-one-motion-reads-exactly-one-entry). Set $\phi=R^p\tau$.

For any disk-fixing motion $h$, uniquely extend each $h$-invariant fiber class to the mapping torus with value zero on the disk section. Write $J_h$ for the evaluation of triple cups of these extensions. On classes fixed by both $h$ and $g$ one has
$$
 J_{hg}=J_h+J_g .
$$
Indeed form the surface bundle over a pair of pants with monodromies $h,g$ and the common section. Each common invariant homomorphism from the fiber group to $F$ extends by zero on the base group in the semidirect product. The triple cup of the extensions evaluates to zero on the total oriented boundary. Its three restrictions give the displayed identity. Conjugation transports $J$ by the corresponding change of fiber coordinates.

At time $s$, the invariant fiber subspace consists of the extra handle and exactly the $X_j$ with $i_j\mid s$, since $r_j^p=r_j$. Factor $\phi^s$ into $R^{ps}$ and $s$ conjugates of $\tau$ by powers of $R$. On this subspace $J_{R^{ps}}=pJ_{R^s}=0$. Each conjugate contributes the same form since $R$ preserves the displayed tensor. With $z_0$ reading the base coefficient, duality with the fiber gives the full triple form
$$
 T_s=z_0\wedge\left(z_1\wedge w+\sum_{i_j\mid s}\omega_{0,j}\right)
       +s z_1\wedge\sum_{i_j\mid s} c_j\omega_{1,j}.
$$
The first Betti number over $F$ is $n=3+8\#\{j:i_j\mid s\}$. If $p\mid s$ the second term vanishes and all rows tie. This cannot occur in the requested interval.

## 4. The contributions add

Let $p\nmid s$. As in (3) contract with $u+tv$ with first coordinates $a,b$. For $a=b=0$ the rank is at most four, so no quartic divides a nonzero maximal Pfaffian. For $(a,b)\ne(0,0)$ the unit pair and radical split off as before. On each active $X_j$ the remaining cross block is
$$
 aI+b s c_j C_{f_j,(1)} .
$$
The generic rank of the entire contraction is $n-1$. Proportional $a,b$ give units at every quartic. Otherwise put $L(t)=-a/b$. A hit on $f_\ell$ requires $L$ to take its roots onto $s c_j$ times the roots of $f_j$. Distinct orbits force $\ell=j$. Precisely the maps $L\in d_s d_{c_j} H_j$ work. These sets are disjoint and each gives $(p-1)h$ coefficient quadruples. Each hit supplies just two Smith orders one at that quartic. All other coordinates of $u,v$ are free.

Consequently each active split block adds the same amount relative to the all-nonsplit group,
$$
 B_s=(p-1)h\,p^{2n-4}\,p^{d(n+1)}(p^{16}-p^8)/p^{2d+2}>0 .
$$
The remaining terms are common. This proves the affine assertion by §1.

## 5. Make the base hyperbolic

The joint permutation action on all the finitely many state sets of this surface has finite image. Every coset of its kernel contains a pseudo-Anosov mapping class. Indeed a lazy symmetric random walk from a finite generating set becomes uniform on the finite image, while the probability of a pseudo-Anosov tends to one by [Maher's theorem](https://arxiv.org/abs/math/0604433). Choose such a $\psi$ inducing exactly the action of $\phi$ in all rows. Every power still has the same counts. The mapping torus of $\psi$ is hyperbolic by [Thurston's fibered hyperbolization theorem](https://www.maths.gla.ac.uk/~mpowell/Aschenbrenner-Friedl-Wilton-3-manifold-groups-final-version-031115.pdf#page=29), and its cyclic covers are mapping tori of the powers. This last step is existential. The triple forms computed above belong to the original construction and need not be preserved by this replacement.

## 6. Infinite reversals in one example

Use $p=7$, orders $(1,2,2)$, scales $(1,2,3)$, and
$$
 t^4+t^3+1,\qquad t^4+2t^3+t^2+1,\qquad t^4+t^3+2t^2+1 .
$$
Here the general prime bound can be bypassed by direct verification. Row A splits only the first block. Row B splits the other two. The groups have order $7^{50}$, the fiber genus is 13, and the result for all positive degrees is

| Degree $s$ | Larger partition function |
|---|---|
| Odd, $7\nmid s$ | A |
| Even, $7\nmid s$ | B |
| $7\mid s$ | tie |

Run `.venv/bin/python -B geometry-physics/gauge-orders/covers.py` from the root. It checks irreducibility and all $7^4-1$ nonzero coefficient choices for each relevant residue modulo 14. Each active block gets twelve hits, always separate. The unscaled control exhibits a simultaneous hit.
