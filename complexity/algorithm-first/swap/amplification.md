# How far can one changed letter spread in parallel?

Fix a finite alphabet of size \(n\ge2\), a swap graph \(D\), and disjoint two-wire gates within each parallel layer. Two runs start on the same constants except for one wire holding two different letters. Let \(A_D(t)\) be the largest number of unequal output wires after \(t\) layers, with arbitrary width, constants and choice of the input letter pair. Every wire in both runs follows the same circuit. This measures physical disagreement, including garbage.

**Sharp bounds.** For every directed cograph,
\[
 A_D(t)\le S_{n-2}(t),\qquad
 S_k(t)=\sum_{i=0}^{k}\binom ti .
\]
Use zero for binomial coefficients with \(i>t\). For each \(n\), one fixed partial order on \(n\) letters attains equality for **every** \(t\). Moreover, if a reduced decomposition tree of \(D\) has height \(h\), then \(A_D(t)=\Theta((1+t)^{h-1})\). For every swap graph outside the directed cographs, \(A_D(t)=2^t\) at every depth. Thus every nonnegative integer occurs as a polynomial exponent, and its minimum alphabet size is exactly two more than the exponent. [Fanout classification and eight finite certificates](NOTES.md)

For example, a chain of two comparable letters plus an isolated third letter gives exactly \(t+1\) disagreements at depth \(t\), even though copying the input in its original code is impossible at any depth. A fixed four-letter partial order gives exactly \(1+t+\binom t2\). With enough letters a noncopying rule can even reach all \(2^t\) wires for the first \(n-2\) layers.

## Finite-depth upper bound

In a binary decomposition tree let \(H_j(s)\) count wires whose letters at time \(s\) belong to different blocks at depth \(j\) in the two runs. Retain singleton blocks below the ends of shorter paths. Take \(H_0=0\). If the parent labels at both inputs agree between runs, the gate either routes both letters identically or acts inside one parent as a binary comparator, identity or swap. The contribution to \(H_j\) cannot increase. Every other gate contains a mismatch already counted by \(H_{j-1}\), hence at least one mismatch counted by \(H_j\), and has at most two unequal outputs. Its increase is at most one. Disjointness gives
\[
 H_j(s+1)\le H_j(s)+H_{j-1}(s).
\]
Initially \(H_j(0)\le1\). Pascal's identity gives \(H_j(t)\le S_{j-1}(t)\). Every binary tree on \(n\) leaves has height at most \(n-1\).

## Exact exponent from the graph

Flatten consecutive joins of the same kind into a single multiway join. The three kinds are disjoint union, bidirectional join, and ordered sum. At an ordered sum, arrange the children in their total order so that flattening preserves arc directions. Height counts internal nodes on the longest root-to-leaf path.

For the upper bound, modify \(H_j\) to a sum \(E_j\) of per-wire distances. Assign zero for identical depth-\(j\) blocks. Assign one if the parents disagree. For different children of the same parent assign their absolute rank difference at an ordered sum and one at a symmetric join. Thus positive distances lie between one and \(n\). For a gate with matching parents across runs, its contribution cannot increase: inside an ordered parent, sorting two ranks is nonexpansive for the sum of absolute differences. This follows from the elementary uncrossing inequality for two ordered pairs of real numbers. Inside a symmetric parent the child labels undergo a fixed routing. Every other gate can increase the distance by at most \(2n\) and contains a disagreement counted by \(E_{j-1}\). Therefore
\[
 E_j(s+1)\le E_j(s)+2n E_{j-1}(s).
\]
With \(E_0=0\), induction gives \(E_j(t)=O((1+t)^{j-1})\), and the leaf-level sum bounds physical Hamming distance.

For the lower bound, follow a longest path. Label its innermost leaf 0 and choose one representative from a sibling block at each successive level, labelled \(1,\ldots,h\) from the bottom up. The relation between \(j\) and any earlier representative is fixed by level \(j\). Successive levels have different join kinds.

Start with disagreement \((0,h)\). At level \(j\ge2\), maintain a wire of type \(\{u,j\}\), with \(u\in\{0,j-1\}\). Compare this wire to a fresh constant \(v\), the other element of \(\{0,j-1\}\). The two-bit signature of how \(u\) and \(v\) compare in the two input orders has zero, one or two swap orientations according to the join kind at level \(j-1\). The signature of \(j\) with \(v\) comes from a different kind at level \(j\). Choose an orientation where the signatures differ. Exactly one run swaps. The two resulting disagreement types are \(\{v,j\}\) and \(\{u,v\}=\{0,j-1\}\). Either wire and either input polarity can be used at the next step. Thus each level-\(j\) signal survives and emits one level-\(j-1\) signal *in one layer*. At level one, simply carry the signal forward.

Run this operation simultaneously on every live wire with distinct fresh constants. After \(t\) layers there are exactly \(\binom ti\) signals at level \(h-i\) for each \(0\le i<h\). Hence \(A_D(t)\ge S_{h-1}(t)\), proving the exact exponent. For sharpness on \(n\) letters start from 0 and adjoin \(j=1,\dots,n-1\) as a new maximum for odd \(j\) and as an isolated point for even \(j\). The reduced tree is already binary with height \(n-1\). Both bounds then agree at every depth.

For a non-cograph, take any minimal obstruction in the classification. Every live ordered code on that obstruction has a gate against a constant producing two live outputs. Indeed, its graph of one-constant conversions is strongly connected and contains more than one code. By conservation of the two input multisets, a gate producing a single live wire must preserve its original ordered code on that wire. Thus a conversion to a different code splits. All live wires can split again immediately, giving \(2^t\), the unrestricted maximum.

## Exact depth recurrence for any chosen pair

Let \(M_q(t)\) be the optimum for a particular unordered pair of distinct initial letters \(q\). Reversing their order just exchanges the two runs. Form productions \(q\to u\,v\) by running a gate against each constant in each orientation and recording both unequal output pairs. Omit equal outputs, and include the identity production \(q\to q\). Then
\[
 M_q(0)=1,\qquad M_q(t+1)=
 \max_{q\to R}\ \sum_{u\in R} M_u(t)
\]
where \(R\) is a multiset. In particular, optimizing over arbitrary interactions of already changed wires gives precisely the same answer as branching independently against fresh constants.

For the upper bound, only the gate incident to the original changing wire can create differences in the first layer. If two wires now differ, compare the remaining two runs by inserting a third run which changes just the first of those two wires. The Hamming triangle inequality bounds the final distance by the sum of the two individual optima, since all other inputs in each comparison are common constants. For the reverse inequality attach disjoint optimizing continuations to the two children. Pass through extra preinitialized constants to supply both continuations. This proves equality. Building the productions takes \(O(n^3)\) elementary operations, and each depth update takes time linear in the number of productions, apart from integer arithmetic costs.

There is also a direct exponent test for a specified input pair. Build a dependency arc to each live child of each production. In a strongly connected component \(C\), a production with two children in \(C\) yields exponential growth: follow short return paths from both children, pad with identity steps, then iterate. Components that can reach such a component also have exponential growth. In all remaining components compute an integer degree in reverse reachability order. Start at zero. For each production in \(C\), take the maximum downstream child degree, adding one if the production also has a child in \(C\). Take the maximum of all these candidates and zero; a production with no downstream children contributes no candidate. The optimum from each pair in the component is \(\Theta((1+t)^{\mathrm{degree}(C)})\).

Indeed, a derivation remaining in \(C\) has at most one continuing branch there. It emits lower-component children along this branch for at most \(t\) steps and can exit once at the end. This bounds the exponent by the stated rule. A pure exit attains its downstream degree. For an emission with a continuing branch, repeat a fixed return path to the emitter and allow each of the first linearly many emissions at least a fixed positive fraction of the time to grow. This adds one power. The source-specific test also applies when the full rule contains obstructions that the given pair cannot reach.

The recurrence belongs to the established setting of nonnegative matrix-product growth. Form one matrix for each simultaneous choice of a production for each row. Row choices are independent, so at every depth a single matrix realizes all coordinatewise optima. Polynomial-versus-exponential growth and polynomial growth degrees for nonnegative integer matrix products have classical algorithms. The circuit-specific claims here are the hybrid equality, the exact exponent from the decomposition tree, and the sharp finite-depth bound attained by partial orders. [Jungers, Protasov and Blondel, *Efficient algorithms for deciding the type of growth of products of integer matrices*](https://perso.uclouvain.be/vincent.blondel/publications/08JPB.pdf)

Run `python3 -B complexity/algorithm-first/swap/amplification.py` from the repository root. The checker compares direct two-layer circuit evaluation to the recurrence on nine three-letter rules, verifies cotree height against the independent component-degree algorithm on all three- and four-letter rules, and checks the sharp comb bounds through nine letters and twelve layers. [Checker](amplification.py)
