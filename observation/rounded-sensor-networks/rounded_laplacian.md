# Rounding can hide arbitrarily many levels of an integer potential

Give each vertex of a finite graph an integer label $z(v)$ and report the
nearest integer to $(Lz)(v)/3$, where $Lz(v)=\sum_{w\sim v}(z(v)-z(w))$.
The report is zero everywhere exactly when $\|Lz\|_\infty\le 1$.
There are no rounding ties.

**Theorem.** For every $m\ge 3$ and $k\ge 2$, a finite connected simple
graph has the following properties.

- A nonconstant labeling can give a zero report, and every such labeling
  takes exactly $m$ distinct values.
- The minimum of $\|L\mathbf 1_A\|_\infty$ over nonempty proper vertex sets
  $A$ is $k$.
- For $k=2$, the graph is 6-regular, independently of $m$.

In the Laplacian lattice $L\mathbb Z^{V}$, the shortest nonzero vectors for
the ordinary $\ell_\infty$ norm have length 1. Restricting to vectors
$L\mathbf 1_A$ raises the shortest length by an arbitrary factor $k$.
The case $k=2$ gives a graph without a matching cut for every $m$.

## Construction and proof

Set $N=2k-1$. Arrange $m$ cliques $C_0,\ldots,C_{m-1}$ in a line.
The two ends have $kN$ vertices each, and each interior clique has $N$.
Join adjacent interior cliques by a $k$-regular bipartite graph, for
instance with offsets $0,\ldots,k-1$ modulo $N$. At an end, assign
each end vertex one neighbor in the adjacent interior clique, giving
each interior vertex $k$ end neighbors. There are no other edges
between cliques. The graph is connected and simple. At $m=3$, the
single interior clique is joined to both ends and has no interior neighbor.
In all cases the degree is $kN$ at an end and $N-1+2k$ in the interior.
Both are 6 for $k=2$.

Suppose $\|Lz\|_\infty\le 1$. Let $S$ be the largest spread of $z$
inside any clique, and choose vertices $u,v$ in the same clique
$C$ with $z(u)-z(v)=S$. The edges within $C$ contribute $|C|S$
to $Lz(u)-Lz(v)$. In any other clique $C'$, both $u$ and $v$
have the same number $d$ of neighbors. The difference between their
two neighbor-label sums is at most $dS$, because the labels
within $C'$ lie in an interval of length at most $S$. The contribution
from $C'$ to $Lz(u)-Lz(v)$ is therefore nonnegative. Thus

$$
 |C|S\le Lz(u)-Lz(v)\le 2.
$$

Every clique has size at least 3, and $S$ is integral, so $S=0$.

Write $a_i$ for the common label on $C_i$. At an interior vertex the
Laplacian equals $k(2a_i-a_{i-1}-a_{i+1})$, which must vanish because
it is divisible by $k\ge 2$. Hence all consecutive slopes
$a_{i+1}-a_i$ are the same integer $s$. At the two ends the
Laplacian takes the values $-s$ and $s$, respectively, so $|s|\le 1$.
Conversely, all labelings $a_i=a_0+si$ with $s\in\{-1,0,1\}$
meet the bound. The two nonzero slopes give exactly $m$ distinct labels
and produce the only two nonzero length-1 lattice vectors.

For a cut, $|L\mathbf 1_A(v)|$ counts the crossing edges at $v$.
If a cut splits a clique, a vertex on its smaller side has at least
$\lceil N/2\rceil=k$ crossing edges within that clique. Otherwise,
the cut separates a pair of consecutive cliques, at least one of which
is interior. Each vertex of that interior clique has $k$ neighbors
across the cut. Taking $A=C_0$ attains $k$.

## Related results and check

Manjunath's Theorem 9 gives a shortest-vector formula in terms of
one-sided cut degrees for the simplicial distance on the Laplacian
lattice. The ordinary $\ell_\infty$ norm bounds both signs of the
residual. The construction above separates the two-sided cut minimum
from the ordinary $\ell_\infty$ shortest-vector length. A two-sided
cut bound is the quantity used in the $d$-Cut problem.
[Manjunath, Section 5](https://arxiv.org/pdf/1111.7246#page=12) ·
[Gomes and Sau, Finding Cuts of Bounded Degree](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.IPEC.2019.19)

The number of levels can also grow without bound on 4-regular graphs.
[Sharp degree bound](rounded_degree.md)

From this directory, run `python3 -B rounded_laplacian_check.py`.
The checker searches vertex-level assignments in a finite window and
computes cut bounds without assuming clique-constant labels.
The proof gives the classification over all integer labels.
