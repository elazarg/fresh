# Pair refinement distinguishes graphs with identical witness trajectories

For every integer \(m\ge2\), there are two connected \(2m\)-regular graphs on \(4m+1\) vertices whose shortest-path metrics have the same initial histogram and the same **labelled** witness metric at every positive time. Joint two-dimensional Weisfeiler–Leman refinement distinguishes the graphs in one round. The smallest pair in this family is the square of the 9-cycle and its complement.

## How the witness update loses the distinction

Use unit mass on each vertex. For any graph with shortest-path diameter two, put \(A_{xy}=1\) on edges and 0 otherwise, and let \(c_{xy}=|N(x)\cap N(y)|\). For \(x\ne y\), the observers \(x,y\) both witness. Among the other observers precisely those adjacent to one of \(x,y\) witness. Thus on a regular graph of degree \(k\),
\[
(Fd)(x,y)=2+2k-2A_{xy}-2c_{xy}.
\]

Complementing a diameter-two graph whose complement also has diameter two exchanges the symbols 1 and 2 in its distance matrix and fixes 0. Every equality test in \(F\) survives this exchange, so the two first witness matrices agree on the given vertex labels. From there all matrices agree by iteration. Initially the unordered-pair histograms agree when the degree is \((n-1)/2\), because the graph and its complement then have the same number of edges. Both of these graphs have diameter two: for a nonedge the two neighborhoods are subsets of the \(n-2\) remaining vertices and their sizes sum to \(n-1\).

## What joint pair refinement retains

On \(\mathbb Z/(4m+1)\), let \(G\) join vertices of cyclic distance at most \(m\) and let \(H=\overline G\). Every edge of \(G\) belongs to a triangle. For cyclic displacement 1 take the next vertex along the cycle, which gives a triangle for \(m\ge2\). For displacement between 2 and \(m\) take an intermediate vertex on the short arc.

The pair \(0,2m\) is an edge of \(H\) with no common neighbor in \(H\). In \(G\) its two closed neighborhoods are the cyclic intervals \([-m,m]\) and \([m,3m]\), whose intersection is just \(m\) and whose union is the full vertex set. Every third vertex is therefore adjacent in \(G\) to at least one endpoint.

Joint 2-WL starts by coloring ordered pairs as diagonal, edge, or nonedge. Each new color retains its old color and its multiset of two colors through a common third vertex. In particular, the number of \((\mathrm{edge},\mathrm{edge})\) entries of that multiset is the common-neighbor count. The color of an edge with zero common neighbors occurs in \(H\) and cannot occur in \(G\). This uses the joint pair update, as in the [original Weisfeiler–Leman paper, English translation](https://www.iti.zcu.cz/wl2018/pdf/wl_paper_translation.pdf).

## Why a shared equilateral first step would fail here

For an equilateral first update from a regular two-distance graph metric, the formula forces \(A_{xy}+c_{xy}=s\) constant off the diagonal. The row sum of \(A^2+A\) gives \((n-1)s=k^2\). Thus common-neighbor counts are \(s-1\) on edges and \(s\) on nonedges. The initial three pair types already form a stable joint partition: on a pair its two degrees, adjacency and common-neighbor count determine the whole multiset of type pairs through a third vertex. Two such graphs on the same \(n,k\) therefore remain indistinguishable by 2-WL. For the separation above, the common first witness metric is non-equilateral. The mechanism is precisely the global permutation of off-diagonal distance symbols.

The following direct check constructs the two metrics, computes the first update from equality tests, and independently records the first joint pair colors.

```python
from collections import Counter
from itertools import product

for m in range(2, 9):
    n = 4*m + 1
    v = range(n)
    d = [[0 if i == j else 1 if min((i-j)%n, (j-i)%n) <= m else 2
          for j in v] for i in v]
    e = [[0 if i == j else 3-d[i][j] for j in v] for i in v]

    def histogram(matrix):
        return Counter(matrix[i][j] for i, j in product(v, repeat=2))

    def witness(matrix):
        return [[sum(matrix[i][z] != matrix[j][z] for z in v)
                 for j in v] for i in v]

    def pair_colors(matrix):
        return Counter((matrix[i][j], tuple(sorted(
            Counter((matrix[i][z], matrix[z][j]) for z in v).items())))
            for i, j in product(v, repeat=2))

    assert histogram(d) == histogram(e)
    assert witness(d) == witness(e)
    assert pair_colors(d) != pair_colors(e)
```
