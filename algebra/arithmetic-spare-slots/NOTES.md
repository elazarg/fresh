# How many spare slots does an integral basis change need?

A basis change can always proceed in place over one residue field. Testing the same live columns over two fields sometimes requires a spare slot, and one always suffices. Three fixed primes already force a number of spare slots proportional to the rank, even for integer unimodular changes of basis with uniformly sparse, bounded matrices and inverses. The middle case is a simultaneous pivot argument. The last case realizes large vertex separation by congruences.

## The update model

Start with the standard basis \(e_1,\ldots,e_n\) in \(n\) live slots. The goal is to install the labeled columns of \(A\in\mathrm{SL}_n(\mathbb Z)\). Operations are installing one target column in a free slot, deleting one original column, or atomically replacing one original column with one uninstalled target column. The replacement need not use matching row and column labels. Each original is deleted once and each target is installed once. No other column values may be written, including temporary linear combinations. An interrupted update must leave the live columns spanning under all the required tests.

For a nonempty finite prime set \(S\), a test means spanning in each \(\mathbb F_p^n\), \(p\in S\), with one common schedule. Equivalently, the live columns span over the localization of \(\mathbb Z\) inverting exactly the primes outside \(S\). For this equivalence, the cokernel of the live-column map is finitely generated, and a nonzero cokernel has a nonzero reduction at some maximal ideal. Spanning over \(\mathbb Z\) checks every prime at once. Capacity is the maximum number of simultaneously live slots minus \(n\), counting only realized states across atomic replacements.

If \(I\) is the set of original labels deleted and \(J\) the set of target labels installed, the test at \(p\) is full row rank of \(A[I,J]\bmod p\). Indeed, quotient first by the surviving original basis vectors. A schedule can always use at most \(n-1\) spares if it installs \(n-1\) targets, replaces one original by the remaining target, then deletes the remaining originals.

## One field or two arbitrary fields

For one field, choose a nonzero entry in the remaining Schur complement at each step. The current square submatrix \(A[I,J]\) is invertible, so the full matrix's invertibility implies the remaining Schur complement is invertible. The chosen entry extends the live square submatrix by one row and column with nonzero determinant. This is a replacement, requiring no spare.

For two fields, first install any one target in a spare slot. Maintain \(|J|=|I|+1\) and full row rank of \(A[I,J]\) over both fields. Unless all targets are installed, choose an \(i\notin I\) whose restriction to \(J\) increases row rank in the first field. Such an \(i\) exists because the complete columns indexed by \(J\) are independent. In the second field, if the same \(i\) increases rank already, choose any missing column \(j\). Otherwise its restriction to \(J\) is a unique linear combination of the rows of \(I\). Full row independence of the original matrix implies that this equality fails at some column \(j\notin J\). In either case \(A[I\cup\{i\},J\cup\{j\}]\) has full row rank in each field, so atomically replace old \(i\) by target \(j\) and keep one spare live. When \(J\) is full, delete the last original. This proof works for any pair of invertible reductions and uses no permutation hypothesis.

The one-spare argument also applies to any two rank-\(n\) matroids on the live labels, when both groups of \(n\) labels are bases in both matroids. With \(n+1\) live labels, the installed targets are independent in the first matroid. Extend them to a basis using surviving originals and choose an original outside that basis for deletion. The resulting live set still spans the first matroid, and loses at most one rank in the second. If it loses rank there, some missing target restores it because the full target basis spans. Otherwise choose any missing target. This gives the same atomic replacement rule through arbitrary simultaneous rank tests coming from two matroids.

The bound is sharp. The matrix \(\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\) has determinant one and reduces to a diagonal matrix modulo two and an antidiagonal matrix modulo three. There is no legal first replacement because no entry is nonzero in both fields.

## Permutation reductions give an exact layout formula

Suppose each \(A\bmod p\) is a monomial matrix, meaning it has exactly one nonzero entry per row and per column. Let \(\pi_p(i)\) be the target column of the nonzero entry of row \(i\). An original \(i\) is eligible for deletion exactly when all its neighbors
\[
N(i)=\{\pi_p(i):p\in S\}
\]
are installed. For any fixed order of target installation, write \(J\) for a prefix of the order. The minimum spare capacity for that order is
\[
\max_{\text{prefix }J}\left(|J|-|\{i:N(i)\subseteq J\}|\right).
\]
The expression is a lower bound because an ineligible original must remain live. It is attained by deleting every eligible original after each target installation. When a new target unlocks at least one original, do one of those deletions atomically with that installation, then delete the others. The immediate count never exceeds the larger of the two neighboring fully cleared counts. If it unlocks nobody, the count after the installation already equals its fully cleared count. Minimize over target orders for the optimal capacity.

Relabel targets so that one of the \(\pi_p\) is the identity. The expression is now the maximum number of vertices in the current prefix with an outgoing neighbor outside it in the graph of the remaining permutations. Its minimum is the directed vertex-separation number in the outgoing convention. For just two permutation reductions, the graph splits into cycles. Finishing one cycle at a time in cyclic order costs one spare on each nontrivial cycle and zero on each fixed point. The first installation from a nontrivial cycle contributes at least one to the capacity in any order.

For a small three-prime example use
\[
A=\begin{pmatrix}-15&-20&-24\\-18&-15&20\\20&18&-15\end{pmatrix}.
\]
The determinant is one. Modulo \(2,3,5\), its respective support permutations are the identity and the two opposite three-cycles. Each original requires all three targets before deletion. Exactly two spares are necessary and sufficient, both over the three-prime localization and over \(\mathbb Z\).

## Three fixed primes force linear capacity

Take \(n\) a sufficiently large multiple of sixteen. Prescribe \(\pi_2\) to be the identity and pick \(\pi_3,\pi_5\) independently uniformly from all permutations. If a half-set \(J\) of targets has at least \(7n/16\) eligible original labels, it contains a set \(I\) of size \(7n/16\) with both \(\pi_3(I),\pi_5(I)\subseteq J\). A union bound over \(J\) and \(I\subseteq J\) gives probability at most
\[
\binom{n}{n/2}\binom{n/2}{7n/16}^{3}\big/\binom{n}{7n/16}^{2}.
\]
The base-two exponential rate is \(1+\tfrac32H_2(1/8)-2H_2(7/16)<0\), where \(H_2\) is binary entropy. Its sign also follows by comparing \(9^{18}<2^{40}7^7\). Thus there exist permutations for which every half-set has fewer than \(7n/16\) eligible labels. Every schedule then needs at least \(n/16\) spares at some step. This lower bound survives even if original restorations and target removals are allowed, since some realized state must have exactly half the targets installed.

These reductions lift to bounded sparse **integer** unimodular matrices. Every permutation can be written as a product of two involutions by reflecting each cycle in two ways. For either prime \(p\in\{3,5\}\), choose \(m=10\) or \(6\) respectively, congruent to one at that prime and zero at the other two. For each paired transposition \(i,j\) of an involution, use the determinant-one block
\[
E_{ij}(m)E_{ji}(-m)E_{ij}(m),\qquad E_{ij}(c)=I+c\,e_i e_j^{\mathsf T}.
\]
It implements a signed swap modulo \(p\) and the identity at the other two primes. Disjoint transpositions use disjoint blocks, so one involution costs one block-diagonal layer and two permutations cost four layers. The resulting \(A\) and \(A^{-1}\) each have at most sixteen nonzero entries in every row and column. All entries are bounded independently of \(n\), since there are four layers of fixed \(2\times2\) blocks, whose inverses also have fixed size and bounded entries. The lower bound automatically holds for integral spanning because that implies all three residue tests.

The rank bound relies on the one-write model. In particular, allowing arbitrary intermediate column values would allow a unimodular matrix to be performed by elementary column operations in place over \(\mathbb Z\). This alternative changes which writes are authorized, even though the final linear presentation can be identical.

## Relation to prior work

The live cokernels are examples of matroids over a ring in the sense of Fink and Moci. The single-field result is ordinary basis exchange. Common-basis reconfiguration instead stays at exactly rank many live labels. Directed vertex separation itself and its relation to directed pathwidth are established, as is the use of separation to analyze temporary buffers for physical object rearrangement. The claims here concern the simultaneous two-field pivot bound and the sparse integral realization of linear obstruction for three fixed tests. The search did not establish priority for those claims. The update model is inspired by crash-consistency semantics, where the permitted atomic operations must be fixed before discussing guarantees. It gives an algebraic scheduling theorem, without an implementation claim about any file system. [Fink and Moci](https://arxiv.org/abs/1209.6571) · [Common-basis reconfiguration](https://arxiv.org/abs/2304.13217) · [Yang and Cao](https://doi.org/10.1016/j.dam.2007.08.045) · [Gao et al.](https://arxiv.org/abs/2304.01764) · [Bornholt et al.](https://homes.cs.washington.edu/~arvind/papers/fsmodel.pdf)

Run the independent state-space and modular arithmetic checks from the workspace root.

    python3 -B algebra/arithmetic-spare-slots/check.py
