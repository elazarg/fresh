# Rational weights that retain the order of updates

There are faithful positive rational weights for two directed cycles joined by arrows, including the pair of triangles where equal integer weights fail. The construction also works with many cycles, many connecting arrows, and acyclic vertices before or between cycles, under a depth condition on the cyclic components. If no walk meets two cycles, the same construction uses positive integer weights.

## Model and result

Let \(\Gamma\) be a finite simple oriented graph. Each vertex update overwrites its variable by \(\sum_{a\to b} w_{ab}x_b\), with one fixed scalar per arrow and zero for an empty sum. Updates apply in chronological order. We ask for injectivity as a representation of the Hecke–Kiselman monoid, so equivalent schedules must give the same matrix, and inequivalent schedules must give different matrices at **every** schedule length.

Call a strongly connected component cyclic if it has more than one vertex. Assume every cyclic component induces a simple directed cycle. Use the directed acyclic graph of components to interpret paths between components.

- **Integer theorem.** If no directed walk meets two cyclic components, there is a faithful positive integer assignment.
- **Rational theorem.** Suppose no directed walk meets three cyclic components, and a cyclic component reachable from a different cyclic component is always a sink component. Then there is a faithful positive dyadic rational assignment. The same conclusion holds under the reversed condition, with source in place of sink and the reachability direction reversed.

There is no restriction on cycle lengths, on the number of cycles within a layer, or on the number of arrows or acyclic routes between them. In particular the two-cycle theorem applies to any choice of arrows from one cycle to the other.

The symbolic result for this matrix model gives faithfulness on all finite simple oriented graphs with only cycles or singleton strongly connected components. It keeps independent polynomial variables for the weights. The proofs below replace those variables by explicit scalars in the stated classes. For a graph that fails the symbolic criterion, the polynomial collision survives every rational or integer substitution. [Local symbolic theorem and numeric problem](../update-orders/conjecture/NOTES.md#5-side-question-numeric-weights-partly-proved-partly-open)

## Assigning the weights

Index the \(r\) arrows between different components by \(k=0,\ldots,r-1\), and put \(T=2^r\). Give arrow \(k\) weight \(2^{2^k}\). For the integer theorem, give every internal cycle arrow weight \(2^T\). For the rational theorem, give every internal arrow of a cyclic component from which a different cyclic component is reachable weight \(2^{-T}\). Give all other internal arrows weight \(2^T\).

For example, for two triangles and just one arrow between them, use \(1/4\) on the first triangle, \(4\) on the second, and \(2\) on the connecting arrow. The denominators are intentional. A diagonal change of basis can move the factors around a directed cycle, but preserves their product. The product on the upstream triangle is below one, so that change cannot turn this assignment into positive integers.

## Reading the matrix back into walks

For any schedule, start with distinct formal variables \(X_v\). Replace a firing of vertex \(a\) by the formal node \(N_a\) of the states of its out-neighbours. The entry at row \(a\), column \(z\) is a sum of weights of root-to-variable walks in this final term, ending at \(X_z\). A terminated node \(N_v()\) at a vertex with no out-neighbours contributes zero. The same walk cannot appear twice in a term because each node has exactly one child for each out-neighbour.

The root-to-variable walks determine the term. If they contain the empty walk, the term is the initial variable. Otherwise the root is an update node, and each of its children is determined by the walks with that first arrow, stripping off the arrow. An empty child walk set determines the unique variable-free term at that child if any. To see uniqueness, any finite variable-free term must update every descendant, so its shape is forced by the prescribed outgoing edges. In particular no reachable directed cycle from such a child can support a finite variable-free term. The local free-term theorem then gives faithfulness as soon as the numeric matrix recovers the walk sets. [Free-term proof](../update-orders/NOTES.md#theorem--proved-acyclic-case-known-graham-verified-see-below)

The weight of a walk is \(2^e\). In its exponent \(e\), the residue modulo \(T\) is the binary code of the subset of arrows used between different components. These arrows are never repeated. Their subset and the root and endpoint determine the ordered sequence of arrows between components, because the component path is acyclic. This sequence fixes the entry and exit vertex of every internal cycle segment. If no cycle is used, the walk is determined. If exactly one cycle is used, the integer quotient of \(e\) after removing the residue gives its internal length, with sign determined by the assignment. At a fixed entry vertex the internal continuation is unique, so this again gives the walk.

It remains to decode a component itinerary with two cyclic components. Fix its connecting-arrow subset and its final component, and combine the corresponding recovered digits from **all** columns of that final component. That final cycle is a sink by hypothesis. The acyclic path before the first cycle has exactly one possible realization in the term, since we follow prescribed children. Once we reach the first cycle, following internal children gives a single spine. If the chosen outgoing arrow leaves the first cycle at a vertex a distance \(\ell_0\) from the entry in the cycle orientation, the only possible exit lengths are
\[
\ell_0,\ \ell_0+m,\ \ell_0+2m,\ \ldots ,
\]
where \(m\) is the cycle length. Stop when the spine ends or when following the remaining prescribed arrows fails before reaching the second cycle.

Here successful exits form an initial segment of that list. In expanding the term backwards from a chronological cutoff, a child state is the state just before the last update of the parent prior to that cutoff. This last-update timestamp is a nondecreasing function of the cutoff. Therefore a fixed path of prescribed children remains feasible if one starts from a later cutoff. Along the first cycle's spine, the cutoff decreases as the internal length increases, proving the prefix property. The fixed path ends on entering the second cycle, without requiring its entry vertex to have fired.

Each successful exit contributes exactly one leaf walk for this itinerary. The destination cycle has only its internal arrows, so its entry state is a simple chain. Its depth at a fixed vertex is nondecreasing with chronological time. In fact each update replaces the depth by one plus the current depth of the next vertex, and successive updates use nondecreasing child depths. Thus the downstream internal lengths \(j_0,j_1,\ldots\) observed on the successive exits are nonincreasing, since the entry vertex is fixed and the cutoffs decrease. The quotient parts of the exponents are
\[
j_q-\ell_0-qm,
\]
strictly decreasing in \(q\). Sort them in decreasing order. The prefix property gives the corresponding \(\ell_0+qm\) for each exponent, which recovers \(j_q\) and hence the full walk.

To justify accessing the digits in the first place, the preceding arguments prove that no two walks in the same matrix entry have the same exponent. Different connecting-arrow subsets have different residues. For a fixed subset the exponent is unique in the zero- and one-cycle cases, and strictly ordered in the two-cycle case even across all columns of the destination cycle. Therefore every numeric entry is a finite sum of **distinct** integral powers of two, with no carries, and it has a unique finite binary expansion. Negative exponents pose no problem in exact dyadic arithmetic. This completes the decoding and both forward proofs.

## Reversing the criterion

Let \(W\) be the weighted adjacency matrix and \(K=I-W\). The update matrix is \(E_a=I-e_ae_a^\mathsf T K\). On the opposite graph with the reversed weights, the corresponding update \(E_a^{\mathrm{op}}\) satisfies
\[
E_a^\mathsf T=K^\mathsf T E_a^{\mathrm{op}}(K^\mathsf T)^{-1}.
\]
The inverse exists for the assignment used here. In component order, the singleton diagonal blocks of \(K\) equal one, and a cyclic diagonal block has determinant one minus the product of its internal weights. None of these products is one. Transposition reverses product order, and reversing a word identifies the two monoids with opposite multiplication. The reversed criterion therefore gives a rational assignment for the original graph. [Local transpose identity](../update-orders/conjecture/NOTES.md#1-three-lemmas)

## Why integer powers of a single base cannot handle the bridge

For exactly two directed cycles joined by a single arrow, consider arbitrary positive weights, with cycle products \(P\) upstream and \(Q\) downstream. If
\[
P^\Delta=Q^d
\]
for positive integers \(\Delta,d\), the representation has a collision. In particular any choice in which all arrows receive positive integer powers of one common base greater than one fails on this graph. This includes the large binary powers used successfully on DAGs.

Write \(a,b\) for the source and destination of the bridge and \(w\) for its weight. A sweep of a cycle visits its vertices in reverse cycle order, ending at \(a\) upstream or \(b\) downstream. After \(k\) downstream sweeps, the row at \(b\) is \(Q^k X_b\). During the \(j\)-th upstream sweep, let \(k_j\) be the number of downstream sweeps that have already run. The final row \(R_j\) at \(a\) after that sweep satisfies
\[
R_j=P R_{j-1}+wQ^{k_j}X_b,\qquad R_0=X_a.
\]
Every other row of the upstream cycle is then a fixed nonzero multiple of \(R_{j-1}\), since its update reads through the new sweep back to the old state at \(a\).

Perform \(\Delta+2\) upstream sweeps. In one schedule choose \(k_1=0\), \(k_2=\cdots=k_\Delta=d\), and \(k_{\Delta+1}=k_{\Delta+2}=2d\). In the other, choose \(k_1=\cdots=k_{\Delta+1}=d\) and \(k_{\Delta+2}=2d\). In both schedules insert the downstream sweeps as needed before each upstream sweep. In \(R_{\Delta+1}\) the differing contributions at positions 1 and \(\Delta+1\), after removing \(wX_b\), are \(P^\Delta\) and \(Q^{2d}\) in the first schedule and \(P^\Delta Q^d\) and \(Q^d\) in the second. These are the same pair in reverse order. Thus \(R_{\Delta+1}\), \(R_{\Delta+2}\), every other upstream row and the final downstream rows all agree. The free words differ because the earliest bridge event observes distinct downstream chain depths. The old record can be read by following exactly \((\Delta+1)\) full upstream laps in the root term at \(a\), then taking the bridge.

For two triangles, order the arrows with the upstream triangle first, then the downstream triangle, then the bridge. With weights \(2^{2^k}\) for \(k=0,\ldots,6\), the cycle products are \(P=2^7\), \(Q=2^{56}\). The construction with \(\Delta=8\), \(d=1\) gives two schedules of length 36 with equal numeric matrices and distinct symbolic matrices. This supplies a collision beyond the bounded tests in the earlier notes. Products on opposite sides of one, as in our rational construction, avoid the obstruction. The unit cases also collide over positive rational weights. If \(Q=1\), set the first downstream count to zero or one in two schedules, then use a shared count of one at the second upstream sweep. Their first and final numeric upstream rows agree and their first bridge records differ. If \(P=1\) and \(Q=A/B\) for positive integers \(A,B\), take a first list of \(A\) zeros followed by \(B\) twos, and a second list of \(A+B\) ones. The bridge sums agree by \(A+BQ^2=(A+B)Q\). Append a common last count of two to make all final rows agree. Thus a faithful positive integer assignment on this graph must have both products greater than one and multiplicatively independent. That necessary condition is insufficient. Take the independent products 2 and 3. The first downstream counts `(0,0,1,3)` and `(1,1,1,1)` give the same bridge sum, since `8+4+6+27=45=3(8+4+2+1)`. A final common count of three again hides the difference from every numeric row. Whether some other independent integer products give a faithful assignment is still open here.

## Limits and antecedents

The integer question for general graphs whose cycles feed one another remains open here, including the joined triangles. Also the dyadic proof has a real limitation. For two triangles with arrows \(0\to3\) and \(3\to6\) between components and with \(6\) a singleton sink, apply two \(5,4,3\) sweeps and then two \(2,1,0\) sweeps. In the term at \(0\), holding both connecting arrows fixed, internal lengths \((0,0)\) and \((3,3)\) give the same dyadic exponent. The second cycle is not a sink component, and the binary decoder has a carry. This example makes no assertion that the numeric matrices themselves have a collision.

These update matrices are the weighted representations introduced by Ganyushkin and Mazorchuk and studied by Forsberg. Their single-cycle numerical behavior and the general symbolic criterion are covered in the local notes. The search found related structural results for cyclic Hecke–Kiselman algebras, but did not establish priority for the specific one-scalar-per-arrow specializations here. [Ganyushkin and Mazorchuk](https://arxiv.org/abs/1006.0316) · [Forsberg](https://arxiv.org/abs/1205.0676) · [Okniński and Wiertel](https://arxiv.org/abs/1904.12202)

Run the exact checker from the workspace root.

    python3 -B update-order-weights/check.py
