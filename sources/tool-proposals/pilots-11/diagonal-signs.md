# A universal support relation and its signed test at five colors

The signed Fourier columns for the five-mode character product have a nontrivial linear relation modulo 2 in arity 10. The relation is an integer identity of the unsigned columns for every number of colors. Its six signed terms give a nonzero value over the integers at five colors. In fact, all 14 signed columns in the same arity-10 family are linearly independent over $\mathbb C$ by a mod-3 minor. The question of complex independence of **all** ordered trees remains open.

## Cherry substitution supplies the coarse boundary condition

For each ordered tree $T$ on $k$ leaves, replace every leaf with the same two-leaf subtree to obtain $\widehat T$ on $2k$ leaves. Let $s_i$ be the input prefix sums and set $x_i=s_{2i}$ for $0\le i\le k$. In the diagonal formula for $\widehat T$, the cherry factors are indexed by $(2i,2i+2)$ for $0\le i< k$. The root factor is indexed by $(0,2k)$. These are precisely the boundary sides of the coarse $(k+1)$-gon in the even prefix sums $x_i$. The other factors are the internal diagonals of the triangulation for $T$. The odd prefix sums enter none of the factors.

For a color assignment $x$ let $p_{ij}=[x_i\ne x_j]$ and $\delta_{ij}=1-p_{ij}$. The unsigned column for $\widehat T$ is the product of the common boundary indicator $B=\prod_{(i,j)\text{ boundary}}p_{ij}$ and $\prod_{(i,j)\in D(T)}p_{ij}$, where $D(T)$ is the set of internal diagonals. The reduction of each signed column modulo 2 has this form as well.

## An arity-10 relation with six terms

Use the coarse hexagon $0,1,\ldots,5$ and set $X=p_{15}p_{24}$, $Y=p_{02}p_{35}$ and $Z=p_{04}p_{13}$. On its proper boundary colorings,

$$
X(p_{25}-p_{14})+Y(p_{03}-p_{25})+Z(p_{14}-p_{03})=0.
$$

Indeed the left side is $\delta_{14}(X-Z)+\delta_{25}(Y-X)+\delta_{03}(Z-Y)$. On $x_1=x_4$, both $X$ and $Z$ equal 1 by the boundary inequalities at vertices 1 and 4. On $x_2=x_5$, both $Y$ and $X$ equal 1 by the boundary inequalities at 2 and 5. On $x_0=x_3$, both $Z$ and $Y$ equal 1 by the boundary inequalities at 0 and 3. Multiplying by $B$ gives the identity on arbitrary assignments. The six distinct terms are triangulations, since each has three pairwise noncrossing internal diagonals:

| Coefficient | Diagonals of the hexagon |
|---:|---|
| $+1$ | $(1,5), (2,4), (2,5)$ |
| $-1$ | $(1,4), (1,5), (2,4)$ |
| $+1$ | $(0,2), (0,3), (3,5)$ |
| $-1$ | $(0,2), (2,5), (3,5)$ |
| $+1$ | $(0,4), (1,3), (1,4)$ |
| $-1$ | $(0,3), (0,4), (1,3)$ |

Doubling those endpoints and adding the same six boundary factors in the even prefixes gives an explicit nontrivial relation among the arity-10 columns modulo 2. Grafting successive extra leaves above the root preserves that relation and keeps the six trees distinct. Consequently reduction modulo 2 cannot prove full signed rank in any arity $m\ge10$.

## The boundary rank bound

In any coarse polygon, expand the product of diagonal inequalities using $p_{ij}=1-\delta_{ij}$. The endpoints of selected equality edges give a noncrossing partition $P$ into connected components. The corresponding function is $B\delta_P$, where $\delta_P$ imposes equality inside each block. It vanishes if any block contains two cyclically adjacent vertices. The resulting span has dimension at most the number $R_{k+1}$ of cyclically spaced noncrossing partitions. Thus for $k=6$ the 42 coarse heptagon triangulations span dimension at most $R_7=36$ on proper boundary colorings over every coefficient field and for every color alphabet. Bernhart gives this family of noncrossing partitions in §3.2 and its use as a basis in the theory of ring colorings in §7. [Bernhart, *Catalan, Motzkin, and Riordan numbers*](https://oerior.uniud.it/wp-content/uploads/2018/12/Bernhart1999.pdf).

## The signs recover full rank in both families

On $x=(0,1,0,3,2,1)\in\mathbb F_5^6$ the boundary is proper, and replacing each $p_{ij}$ in the displayed six-term combination by $\chi(x_j-x_i)$ gives 2. The omitted common boundary product of signs is nonzero (in fact it is $-1$ on this assignment), so this is also a witness for the signed arity-10 family itself.

The checker enumerates rooted triangulations and the proper colorings of the coarse cycle with $x_0=0$ and $x_k=1$. Translation and scaling put any proper coloring in this form and multiply the signed weights by a common sign. Every row here is realized by actual input frequencies, since the even prefixes can be prescribed. The boundary factor is a common nonzero scalar on each such row. Row reduction of the diagonal-only weights gives the following ranks. A full mod-3 column rank supplies a nonzero integer minor and therefore proves complex independence for the indicated signed subfamily. [Exact checker](diagonal_signs_check.py).

| Coarse polygon | Fine arity | Columns | Support rank mod 2 | Signed rank mod 3 |
|---|---:|---:|---:|---:|
| Hexagon | 10 | 14 | 13 | 14 |
| Heptagon | 12 | 42 | 34 | 42 |

These two ranks concern the cherry-substituted families. A separate exhaustive calculation establishes that the first full support-rank failure modulo two at five colors occurs at arity nine, where the signed columns still have full complex rank. All-arity complex independence remains open here. [Arity-nine proof and certificate](arity-nine.md)
