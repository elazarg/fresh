# Witness clocks inside association schemes

Use unit observer weights. In a symmetric association scheme of rank \(r\), write \(A_0=I,A_1,\ldots,A_{r-1}\) for its relation matrices and \(n\) for its order. Suppose the starting metric is constant on each relation. For its partition \(\mathcal P\) of the relations by distance values, write \(B_C=\sum_{j\in C}A_j\). Then
\[
F(d)=nJ-\sum_{C\in\mathcal P} B_C^2.
\]
Indeed \((B_C^2)_{xy}\) counts observers seeing both targets in class \(C\). Closure under multiplication gives a deterministic update on partitions of the \(r-1\) off-diagonal relations, since the diagonal always has distance zero and off-diagonal distances are at least two. The eventual metric period is exactly the period of the partition cycle, because the next *numerical* matrix depends only on the current partition. The one-block partition is fixed, so the period is at most \(\max(1,\mathrm{Bell}(r-1)-1)\). Consequently schemes of rank at most 3 have period 1. No symmetric scheme of fixed rank admits unbounded periods as its order grows under this starting-metric hypothesis.

## Fusion obstruction

A partition is a fusion if the block sums, including \(I\), span a multiplication-closed algebra. The update formula says that once the partition is a fusion, all future matrices stay in this fused algebra. Hence their partitions can only coarsen that particular starting fusion. If the scheme is **amorphic**, every partition is a fusion, so the same statement applies at every tick: each step between distinct partitions removes at least one off-diagonal color. A repeated consecutive partition gives a fixed metric no later than the next update. Thus high rank alone is insufficient for long periods in this class. [Primary source on amorphic schemes and fusions](https://www.sciencedirect.com/science/article/abs/pii/S0097316525000408)

## A rank-four labelled period and a rank-six isometry period

On \(\mathbb Z/7\), take the three off-diagonal relation classes of differences \(\pm1,\pm2,\pm3\). These form a symmetric translation scheme because they are the sign orbits on an abelian group. Start with one shell \(S=\{\pm a\}\) at distance 6 and the other two at distance 4. For \(g\ne0\), write \(q(g)=\mathbf1_S(g)+(\mathbf1_S*\mathbf1_S)(g)\). The regular two-distance witness formula gives \(F(d)(0,g)=2(3-q(g))\). Here \(q\) is exactly 1 on the shells of \(a,2a\) and 0 on the remaining shell of \(4a\). The isolated color therefore rotates in three ticks. These three phases are isometric through multiplication on \(\mathbb Z/7\). Rank four permits period 3 and the general bound gives 4. Whether 4 is realized was not checked exhaustively.

For a genuine period up to isometry, replace each base vertex by a 16-point fiber of stationary diameter 10. Use the Shrikhande graph in fibers 0 and 1, and the \(4\times4\) rook graph in the other fibers. Both graphs have parameters \((16,6,2,2)\). They can be defined on \((\mathbb Z/4)^2\) by the difference sets
\[
S_{\mathrm{Sh}}=\{\pm(1,0),\pm(0,1),\pm(1,1)\},\qquad
S_{\mathrm{R}}=\{(i,0),(0,i):i\in\{1,2,3\}\}.
\]
In either graph every nonzero difference has exactly two common neighbors, as checked directly below. Put distance 8 on edges and 10 on nonedges. This is a metric and the regular witness formula returns 8 and 10, so it is stationary. The rook graph has a four-clique in every row; the six neighbors of the origin in the Shrikhande graph induce a cycle, so by translation it has no four-clique.

Use cross distances 16 times the base metric. The endpoint fibers contribute all their observers for a cross-pair, and every other fiber contributes exactly when its base vertex distinguishes the pair. Outer observers never distinguish an internal pair. Thus the displayed three phases obey the full exact update. The 8/10 pattern with all cross distances at least 64 identifies the fibers and distinguishes the two marked ones. Their mutual distance is 96 exactly once per three phases, so beginning at that phase gives least isometry period 3.

This construction has a homogeneous association scheme of rank 6. Its classes are the diagonal, the two within-fiber graph relations, and the three between-fiber shell relations. Multiplying two internal relation matrices is determined by the common strongly regular parameters. In a mixed product each contributing fiber only contributes a common internal valency, independent of graph type. In a product of two cross relations each intermediate fiber contributes all 16 vertices; the eligible fibers are counted by the base intersection numbers, including when both targets are in one fiber. These products have constant entries on each of the six stated classes. This is the usual wreath-product counting with algebraically identical, potentially nonisomorphic, fibers. [Wreath products of association schemes](https://doi.org/10.1016/j.laa.2015.11.030)

A further equal-size equilateral blow-up at every vertex adds one relation and allows arbitrarily large order with the same isometry period at rank 7.

## Exact checks

The code verifies the two internal graphs and directly updates all 112-point matrices; it also checks the full rank-six intersection table directly on all ordered pairs.

```python
from itertools import combinations, product

V = list(product(range(4), repeat=2))
S = {(1,0), (3,0), (0,1), (0,3), (1,1), (3,3)}
R = {(i,0) for i in range(1,4)} | {(0,i) for i in range(1,4)}

def sub(x, y):
    return tuple((a-b)%4 for a,b in zip(x,y))

for Q in (S,R):
    assert all(sum(sub(z,x) in Q and sub(z,y) in Q for z in V)==2
               for x,y in product(V, repeat=2) if x!=y)
assert all(sum(sub(x,y) in S for y in S)==2 for x in S)
assert not any(all(sub(x,y) in S for x,y in combinations(triple,2))
               for triple in combinations(S,3))

X = list(product(range(7), V))

def relation(x,y):
    i,u = x
    j,v = y
    if i != j:
        return 2+min((i-j)%7,(j-i)%7)
    if u == v:
        return 0
    return 1 if sub(u,v) in (S if i in (0,1) else R) else 2

M = [[relation(x,y) for y in X] for x in X]
profiles = {}
t = range(len(X))
for i,j in product(t, repeat=2):
    counts = [0]*36
    for z in t:
        counts[6*M[i][z]+M[z][j]] += 1
    assert profiles.setdefault(M[i][j], counts) == counts

def phase(high):
    values = [0,8,10,64,64,64]
    values[2+high] = 96
    return [[values[c] for c in row] for row in M]

for a,b in [(1,3),(3,2),(2,1)]:
    d = phase(a)
    actual = [[sum(d[i][z]!=d[j][z] for z in t) for j in t] for i in t]
    assert actual == phase(b)
```
