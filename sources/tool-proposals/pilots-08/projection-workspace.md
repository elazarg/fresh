# Workspace for three reusable projections

Let $A$ be a set of $n\ge3$ named states in a set $X$ of size $n+s$. Choose three idempotent maps $X\to X$. A return word maps $A$ onto itself and acts there as a permutation. Ask how many spare states are needed for the return permutations to be all of $S_n$.

Round 9 settled the unrestricted question. The minimum is $n$. More generally, for any noncyclic two-generated permutation group, the minimum equals the number of named states moved by at least one group element. [Proof by following consecutive instructions](../pilots-09/three-idempotents.md)

There is a construction with $s=n$. On $X=A\sqcup A'$, one projection sends each $a$ to its copy $a'$ and fixes $A'$. For each of two generators $\pi_i$ of $S_n$, a projection sends $a'$ to $\pi_i(a)$ and fixes $A$. Shuttling to the copy and using a chosen return projection implements the corresponding generator.

## Sharp bound when every projection has rank $n$

If the three projections have rank exactly $n$, then $s\ge n$.

Every prefix of a return is injective on $A$. After a nonempty prefix its occupied set therefore equals the image of the last projection. In particular, a nonempty return implies that $A$ itself is one of the images. A projection fixes its image pointwise, so every point in the intersection of all three images is fixed by every word.

If two projections have the same image and the third has a different image, these two images are disjoint: their intersection would be a nonempty set of named points fixed by all three, since $A$ is one of the two images. Their union has size $2n$. If all images coincide, every return is the identity.

For three distinct images, form the directed graph on them with an arc $I\to J$ when the projection onto $J$ is a bijection on $I$. Keep the strongly connected component containing $A$, since every return stays there, and delete self-arcs, which act as identities. If no vertex has two incoming arcs, the component is a directed cycle or a single vertex, and all returns form a cyclic group. As $S_n$ is noncyclic, some image $J$ instead receives arcs from both other images $I,K$. Their triple intersection is empty by transitivity. The projection onto $J$ sends $I\cap K$ injectively into $J\setminus(I\cup K)$: a target in $I\cap J$ or $K\cap J$ would collide with itself, which is fixed. It follows that
$$
|X|\ge |I\cup K|+|J\setminus(I\cup K)|
\ge |I\cup K|+|I\cap K|=2n.
$$

## A bound with unrestricted ranks

For arbitrary ranks, $\lfloor n/2\rfloor+1\le s\le n$. A letter of rank less than $n$ can never occur in a return, and two idempotent letters give only a cyclic return group. Indeed, a nontrivial return ends in a letter fixing $A$. If both letters fix $A$ the action is trivial. Otherwise, after deleting repeats and initial identity actions on $A$, every nontrivial return is a power of the same alternating pair. Return exponents are multiples of the smallest positive return exponent, by division with remainder and the fact that the first return permutes $A$.

Each usable letter moves at most $s$ states, since an idempotent fixes exactly its image. At least one letter $e$ fixes $A$ pointwise, because the last letter of any nonempty return does. If two letters fix $A$, the third must move every named state for transitivity, which gives $s\ge n$. Otherwise the other two letters $f,g$ between them must move every named state, giving $2s\ge n$.

If $2s=n$, the moved supports of $f,g$ are disjoint blocks $B,C$ of size $s$ partitioning $A$, and $f,g$ fix all spare states. At least one first effective letter can act injectively on $A$. Say it is $f$. It sends $B$ bijectively to the spare states, since every target of an idempotent is fixed and an occupied fixed target would collide. All spare states remain occupied until $e$ is used. If $g$ can act injectively before $e$, it sends $C$ bijectively to the now empty block $B$. At this point $f$ cannot move any element of $B$ into the occupied spare states.

If an effective return has begun, every spare state must be movable by $e$, since the other two letters fix them and the return must vacate them. Hence $e$ sends each spare state to $A$. Whenever it acts injectively from the positions just described, it returns the occupied set to $A$. Its fixed target set on the spare states must be $B$ for the pattern $f,e$ or $C$ for the pattern $f,g,e$, so at most one of those patterns works. If both $f$ and $g$ are legitimate first moves from $A$, each of their moved blocks maps to the spare states, so neither can follow the other's effective first move. The target set of $e$ again allows at most one of the two starting patterns to return. The whole return group is thus cyclic in the equality case, excluding $S_n$.

These arguments leave only the case where some projection has rank higher than $n$ and exactly one letter fixes $A$ pointwise. The round 9 proof covers this case as well.

A nearby classical result measures the length of a word for a single transformation in an alphabet containing all defect-one idempotents. Here the alphabet has three fixed letters and must serve all permutations. [Howie, *Products of idempotents in finite full transformation semigroups*](https://www.cambridge.org/core/journals/proceedings-of-the-royal-society-of-edinburgh-section-a-mathematics/article/abs/products-of-idempotents-in-finite-full-transformation-semigroups/EE74A9B8FA6A6C6570961158895437A7).
