# How many integer rulers force a ternary cube?

For $P\subseteq\mathbb Z^d$, define its integer polar to be
$$
 P^{\circ_{\mathbb Z}}=\{q\in\mathbb Z^d: |p\cdot q|\le1\text{ for every }p\in P\}.
$$
Suppose $P$ is a union of opposite pairs of nonzero vectors and generates $\mathbb Z^d$ over the integers. The minimum number of pairs for which the second integer polar is $\{-1,0,1\}^d$ equals **$d+1$ for $d\ge2$**. In dimension one a single pair $\{\pm1\}$ suffices.

## What the first polar must contain

If the second polar is the ternary cube, each $q$ in the first polar has $\|q\|_1\le1$, by testing the coordinatewise sign vector of $q$. Also, $P$ is contained in its second polar by symmetry of the pairing. Thus all entries of its vectors are ternary, and the first polar contains $0$ and every $\pm e_i$. Conversely, the polar of those $2d+1$ points is precisely the ternary cube.

If there are exactly $d$ pairs, integer generation makes the matrix with one representative per row unimodular. Its inverse takes every ternary vector to an integer ruler. The first polar would have $3^d$ points rather than $2d+1$, so this cannot work for $d\ge2$. Fewer than $d$ pairs cannot generate.

## A signed binary construction

Take the opposite pairs of the $d+1$ rows
$$
 p_i=e_i-\sum_{j>i} e_j\quad(1\le i\le d),\qquad
 p_{d+1}=-\sum_{j=1}^d e_j.
$$
The first $d$ rows form an upper unitriangular matrix, so they generate the lattice. Write $M$ for the full matrix. Its columns satisfy the signed binary place-value equation
$$
 v_1+2v_2+\cdots+2^{d-1}v_d+v_{d+1}=0.
$$
The image $M\mathbb Z^d$ is exactly the integer section given by this equation. The first $d$ coordinates can be prescribed arbitrarily by unitriangularity, and they determine the last coordinate.

An integer ruler must map into the ternary cube in that section. If $v_{d+1}=0$, any highest nonzero place would outweigh the sum of all lower places, so $v=0$. Otherwise, change the overall sign if needed to make $v_{d+1}=-1$. The signed binary places must sum to $1$. If $j$ is the highest nonzero place, its sign must be positive and its contribution is $2^{j-1}$. The only way to leave $1$ is to use every lower place with negative sign, since all their magnitudes sum to $2^{j-1}-1$. This gives exactly the column $Me_j$. The only integer rulers are therefore $0,\pm e_1,\ldots,\pm e_d$.

## What the lattice changes

In dimension three the row representatives are
$$
 (1,-1,-1),\quad(0,1,-1),\quad(0,0,1),\quad(-1,-1,-1).
$$
Their section equation is $v_1+2v_2+4v_3+v_4=0$. The three highest-place choices are the familiar identities $1=1$, $1=2-1$, and $1=4-2-1$.

This example also distinguishes the integer polar from the continuous one. The real vector $q=(1,1/2,-1/2)$ passes all four inequalities. It rules out the ternary specimen $(1,1,-1)$ under a second *real* polar, since their dot product is $2$. With integer rulers alone that specimen passes. The signed binary construction uses elementary positional arithmetic to enforce this lattice restriction with the minimum number of pairs.
