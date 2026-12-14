# A five-sided die that becomes fair at the golden ratio

Choose a spanning tree of the five-dimensional cube with probability proportional to the product of its edge conductances. Sum its direction labels modulo five. All edges in a given direction have the same label and conductance.

| Direction | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Label | 0 | 2 | 3 | 0 | 1 |
| Conductance | 1 | 1 | 1 | $x$ | $x$ |

**Theorem.** For $x>0$ the five outcomes are equiprobable exactly when $x=\varphi=(1+\sqrt5)/2$. Five is the smallest dimension that can roll a fair five-sided die at this setting using direction conductances in $\{1,x\}$ and additive labels.

## Why this die works

Put $z=\exp(2\pi i/5)$. For character $j$ the weighted tree enumerator from the [uniform cube note](NOTES.md) gives a product over all nonempty subsets of directions. Each factor sums the entries $w_i z^{j a_i}$ on that subset, where $a_i$ and $w_i$ are the labels and conductances. Fairness means that every nontrivial character has at least one vanishing factor. Conjugation leaves just $j=1,2$ to check. The factorization follows from the eigenvalues of the weighted cube Laplacian. [Martin and Reiner](https://arxiv.org/abs/math/0302213)

At $x=\varphi$, character one has the vanishing sum $z^2+z^3+x=0$. Character two has the vanishing sum $1+z^4+x z^2=0$ by rotating the first sum. Thus both tests pass.

Conversely, for character two a vanishing factor must use a nonempty fixed sum $A$ from $\{1,z^4,z\}$ and a nonempty variable sum $B$ from $\{1,z^2\}$, with $A=-xB$. Neither set contains a vanishing nonempty sum. A subset of fifth roots has sum on a given reflection axis only if that reflection preserves the subset (for the axes used here, reflection permutes the fifth roots). Indeed, equating the sum and its reflection gives an integer relation among the five roots. Every rational relation is a multiple of $1+z+z^2+z^3+z^4=0$, and the cardinalities of the two subsets agree. The multiple must be zero.

* For $B=1$, a real $A$ consists of the singleton $1$, the conjugate pair $z+z^4$, or their union. All three sums are positive.
* For $B=z^2$, reflection in its line interchanges $1$ and $z^4$ and sends $z$ outside the fixed set. The only possible $A$ is $1+z^4$. It gives $x=\varphi$.
* For $B=1+z^2=(z+z^4)z$, reflection in its line preserves only the singleton $z$ among nonempty subsets of the fixed set. This has the same direction as $B$.

This proves uniqueness for positive conductance. For a separate integer certificate, let $M_i(x)$ be the unnormalized weight of trees yielding residue $i$. The monic gcd of $M_i-M_0$ for $1\le i\le4$ is
\[
x^3(x+1)(x^2-x-1)(x^4-x^3+x^2-x+1).
\]
The last factor equals $(x^5+1)/(x+1)$.

**Finite minimality certificate.** For four directions put the $k$ variable ones first, $0\le k\le4$. Translate the labels so the first is zero, which adds a constant to the tree readout. This leaves $5\cdot5^3=625$ assignments. For each, the checker builds all subset sums for characters one and two in the exact basis $1,z,z^2,z^3$, substituting $x=-z^2-z^3$. In every assignment at least one character has no nonempty zero sum. A fair smaller cube would extend to a fair four-cube because adding a direction preserves every existing vanishing factor.

## Why a cube cannot do what a path can

Allow arbitrary finite abelian label groups and rational positive conductances of the form $c_i$ or $c_i x$ by direction. Every isolated fair setting lies in a **real cyclotomic field**, namely the real subfield of $\mathbb Q(\zeta_m)$ where $m$ is the exponent of the group. At an isolated setting there must be a nontrivial character whose product is not identically zero, since otherwise all positive settings would be fair. One of that character's subset factors $A+xB$ vanishes there, with $A,B\in\mathbb Q(\zeta_m)$ and $B\ne0$. Hence $x=-A/B$ belongs to that field and is real.

In particular, no such cube can be fair *only* at $\sqrt[3]{2}$, or even have it as one isolated fair setting. Every intermediate field of the abelian Galois extension $\mathbb Q(\zeta_m)/\mathbb Q$ is Galois over $\mathbb Q$, whereas $\mathbb Q(\sqrt[3]{2})$ misses the nonreal roots of its defining irreducible cubic. A [path with three adjustable edges](../fair-exit-path/NOTES.md) can realize this exact fair setting.

## Every positive real cyclotomic number occurs

**Converse.** Every positive real number $\alpha$ belonging to a cyclotomic field is an isolated fair setting of some weighted cube with cyclic labels and conductances $c_i$ or $c_i x$, $c_i\in\mathbb Q_{>0}$.

Enlarge the cyclotomic order to an even $m\ge2$ if needed. Write $z=e^{2\pi i/m}$ and use labels in $C_m$, with character $\chi_j(a)=z^{ja}$. Give each nontrivial character a block of directions whose full sum vanishes for that character at $x=\alpha$.

* For $\gcd(j,m)=1$, expand $-\alpha$ in a rational basis of $\mathbb Q(z)$ consisting of powers of $z$. Discard zero coefficients and absorb each negative sign into its root using $-1=z^{m/2}$. This gives $-\alpha=\sum_h c_h z^{b_h}$ with positive rational $c_h$ and rationally independent roots $z^{b_h}$. Give the fixed directions weights $c_h$ and labels $j^{-1}b_h\bmod m$. Add one direction of weight $x$ labeled zero. Under $\chi_j$ the full sum is $x-\alpha$. Under $\chi_1$ the fixed phases are still rationally independent by the Galois automorphism $z\mapsto z^{j^{-1}}$. Thus every nonempty subset gives a nonzero polynomial in $x$ under $\chi_1$.
* For a character of order $1<d<m$, use fixed unit weights on labels $0,\ldots,d-1$. The values under that character are the complete $d$th roots and sum to zero. Under $\chi_1$ they lie in an open semicircle because $d\le m/2$, so every nonempty subset has nonzero sum.

Number the blocks $b=0,1,\ldots$ and scale every weight in block $b$ by $M^b$. For any nonempty subset of all directions the $\chi_1$ sum is $\sum_b M^b(A_b+xB_b)$, with at least one block polynomial $A_b+xB_b$ nonzero. At least one coefficient in $x$ is therefore a nonzero polynomial in $M$. Choose a positive integer $M$ avoiding its finitely many roots for every subset. All designated full-block cancellations still hold at $\alpha$, and the product of the $\chi_1$ factors is now a nonzero polynomial in $x$. The fair settings form a finite set containing $\alpha$.

The construction allows other fair settings. Every positive algebraic conjugate of $\alpha$ must also be fair, since differences of the unnormalized outcome weights are rational polynomials in $x$. A further construction realizes exactly the positive conjugates and, more generally, every finite union of such sets. [Classification and small examples](fair-loci.md)

Run `.venv/bin/python -B observation/cube-tree-dice/check_golden.py` to rebuild the histogram polynomials and the minimality certificate.
