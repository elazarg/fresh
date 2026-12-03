# No finite PDD cutoff for periodic slabs

For every $h\ge 2$, there is a fixed $(h-1)$-periodic set $S\subset\mathbb R^h$ such that for each finite $k\ge 1$ a nonisometric $(h-1)$-periodic set $T_k\subset\mathbb R^h$ has $\mathrm{PDD}^{(h)}(S;k)=\mathrm{PDD}^{(h)}(T_k;k)$. Both sets have full affine span and the same maximal translation lattice. This disproves the finite-cutoff recovery in Conjecture 3.5 on the class of periodic sets in Definition 1.1. There an $\ell$-periodic set has a finite motif and a rank-$\ell$ lattice for any $1\le \ell\le h$. Definition 3.1 uses that class, Lemma 3.3 spells out the range of ranks, and Example 2.5 uses rank-one sets in the plane. [Widdowson and Kurlin, Definitions 1.1 and 3.1, Example 2.5, Lemma 3.3, and Conjecture 3.5](https://link.springer.com/article/10.1007/s40314-026-03905-z)

Fix the lattice $\Lambda=\mathbb Z^{h-1}\times\{0\}$. For a separation parameter $L>1$, set

$$
S=\mathbb Z^{h-1}\times\{0,1\},\qquad
T_L=\mathbb Z^{h-1}\times\{0,1,L,L+1\}.
$$

The last-coordinate projection of each set is finite, so every period has zero last coordinate. The horizontal periods of each set are exactly $\Lambda$. Any ambient isometry between the two sets would conjugate their translation groups and therefore induce a bijection of their point classes modulo $\Lambda$. These classes number two for $S$ and four for $T_L$. Both sets span $\mathbb R^h$ affinely because each contains $0$ and all $h$ standard unit vectors.

Fix $k$ and choose $L$ with $2(L-1)/(h+1)>k+h-1$. At any root $p$ of $T_L$, its copy of $S$ is the pair of layers with heights in $\{0,1\}$ or $\{L,L+1\}$ containing $p$. For every order $1\le j\le h$, that copy supplies at least $k$ distinct $j$-element neighbor sets whose distance averages are at most $k+j-1$. Take the points $p+e_1,\ldots,p+(j-1)e_1$ and one point $p+ae_1$, where $a$ ranges over $j,\ldots,j+k-1$. All pair distances in each such rooted tuple are at most $k+j-1$.

If a rooted tuple in $T_L$ contains a point $q$ from the other copy, then $|p-q|\ge L-1$. Its pair-distance sum includes $|p-q|$ and, for each of the other $j-1$ points $x$, the two distances $|p-x|+|x-q|\ge |p-q|$. Its average is therefore at least $2(L-1)/(j+1)>k+h-1$. Every order-$j$ list of the first $k$ averages at $p$ thus comes entirely from the copy of $S$ containing $p$, with multiplicities preserved.

Horizontal translations and the reflection $x_h\mapsto 1-x_h$ act transitively on $S$. Both sets consequently give the same single concatenated row of weight one for this cutoff. Taking $T_k=T_L$ with the chosen separation proves the claim.

The separation depends on $k$. The construction uses competitors of rank $h-1$ and refutes the existence of a finite cutoff for $S$ on the stated class. The fixed-pair question, in which two specific sets must agree at every cutoff, and the restriction to rank-$h$ period lattices are separate claims. In particular, for fixed $L$ the second copy changes the first-order count in a sufficiently large ball.
