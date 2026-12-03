# Rewriting a distance from its unique witness

Suppose two agents change their mutual distance only when exactly one third agent sees them at the same distance. The pair copies that agent's common distance. Even with just two available distances, the order of these edits can determine the outcome. On five points there are terminal outcomes with different numbers of equilateral triples. For every $m\ge 8$, one binary metric on $5m$ points has exactly $2^m$ terminal outcomes up to vertex relabeling and simultaneous exchange of the two lengths.

## The rule

Take a finite metric whose off-diagonal distances belong to $[1,2]$. For distinct $i,j$, let
$$
W(i,j)=\{k\ne i,j:d(i,k)=d(j,k)\}.
$$
If $W(i,j)=\{k\}$ and $d(i,j)\ne d(i,k)$, set $d(i,j)=d(j,i)=d(i,k)$. All other distances retain their values. Equivalently, the self-measurement $F_d(i,j)=\#\{k:d(i,k)\ne d(j,k)\}$ must read $n-1$ for the pair, and the new value is the distance reported by the unique agreeing observer. The interval $[1,2]$ guarantees the triangle inequality after every edit.

Each edit creates exactly one equilateral triple. A triple containing the edited pair can be equilateral before or after the edit only if its third vertex is in $W(i,j)$. The unique such triple was isosceles with a different base and is now equilateral. All other triples keep their previous status. Therefore every trajectory terminates, and its length equals the increase in the number of equilateral triples.

## Five points and two outcomes

Use lengths 1 and 2, and specify a state by its length-1 pairs. Start at $\{01,03,04,12\}$, with two equilateral triples. The reachable edits are as follows. The third branch is the second with vertices 3 and 4 exchanged.

| First edit | Witness | Next edit | Witness | Terminal length-1 pairs | Equilateral triples |
|---|---:|---|---:|---|---:|
| $02\gets 1$ | 1 |  |  | $01,02,03,04,12$ | 3 |
| $03\gets 2$ | 2 | $01\gets 2$ | 3 | $04,12$ | 4 |
| $04\gets 2$ | 2 | $01\gets 2$ | 4 | $03,12$ | 4 |

In every reachable state, the sole length-1 pair among $\{1,2,3,4\}$ is $12$, and all edits involve vertex 0. The first terminal takes one edit and the other two take two. An exchange of the lengths preserves the total number of equilateral triples, so the first and second terminals cannot be identified even if that exchange is allowed.

## Independent binary copies with no permutation of copies

Take $m\ge 8$ copies of the five-point start. Index the copies by the vertices of a tree $T$ with three paths of lengths $1,2,m-4$ meeting at one vertex. In each copy give vertex 0 bit 1 and the other four vertices bit 0. Use the cross distance
$$
d(x,y)=1+\left(b(x)\mathbin{\oplus} b(y)\mathbin{\oplus} \mathbf{1}_{AB\in E(T)}\right)
\qquad(x\in A,\ y\in B,\ A\ne B),
$$
where $\oplus$ denotes addition modulo 2.

For distinct copies $A,B$, some third copy $C$ is adjacent in $T$ to neither. The two degrees sum to at most five, since only the center has degree three, and there are at least six candidates for $C$. There is also a third copy adjacent to exactly one of $A,B$. To see this, first suppose $A,B$ are adjacent. They share no neighbor by acyclicity, so equal adjacency outside the pair would make them an isolated edge. If they are nonadjacent and have identical neighborhoods, connectedness gives a common neighbor, and a second common neighbor would make a cycle. Both would then be leaves with the same parent, which this tree has no pair of. These two choices of $C$ realize both values of $\mathbf{1}_{AC\in E(T)}\oplus\mathbf{1}_{BC\in E(T)}$. For any cross pair $x,y$, the choice whose value equals $b(x)\oplus b(y)$ supplies all five of its points as agreeing witnesses. Thus no cross pair can edit.

For a pair inside a copy, every outside point agrees if the bits are equal and disagrees if the bits differ. Hence the leaf–leaf pairs are frozen, and each pair involving vertex 0 has exactly the same witnesses as in the standalone copy. The local edit table therefore gives every possible move, independently in each copy. In particular the global trajectories have all lengths from $m$ to $2m$.

To compare the terminals without assuming the copies are marked, join pairs having fewer than five agreeing third points. This produces exactly the disjoint four-leaf stars on the copies. A cross pair has at least five agreements, a leaf–leaf pair inside a copy has at least $5(m-1)$, and every pair involving vertex 0 inside its copy has at most three. This recovery uses only equality, so any equivalence, with or without a length exchange, permutes the recovered stars and preserves their centers.

Between two recovered copies, $17$ cross pairs have equal endpoint bits and $8$ have different bits. The majority cross length is therefore 2 exactly when $AB\in E(T)$. Recovering via this majority gives $T$ with the displayed names of the lengths, and its complement if the lengths are exchanged. A global length exchange cannot identify two outcomes since $T$ has $m-1$ edges and its complement has a different number. The common center of the three paths is the unique vertex of degree three in $T$, and the three distinct path lengths make every automorphism fix each path pointwise. Thus an equivalence must preserve every copy. Within each copy, the two long branches are identified by swapping leaves 3 and 4, which have the same bit. The short branch and either long branch have distinct equilateral-triple counts within that copy. There are exactly $2^m$ equivalence classes of terminal states.

The [checker](unique_witness_edits.py) enumerates the five-point edit tree, checks the tree separation properties over several sizes, and recomputes the permitted moves and star recovery from full distance tables for the product. How large can the number of inequivalent terminal outcomes be for an $n$-point binary metric under this rule?
