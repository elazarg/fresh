# Can a reversible rule make its invariant hard to find?

Take a register of \(n\) bits. At each step choose any listed mask and flip the bits in that mask. Applying a mask twice restores the state. The masks span a binary vector space \(V\), so the states reachable from \(x\) are precisely the coset \(x+V\).

Given an initial state \(x\) and a forbidden state \(y\), a safety invariant contains \(x\), excludes \(y\), and is preserved by every listed action. Since each action is its own inverse, the invariant must contain all of \(x+V\) and exclude all of \(y+V\). Gaussian elimination decides whether \(y\) is reachable and, if it is unreachable, finds a separating parity check \(h\in V^\perp\) with \(h\cdot(x+y)=1\).

The choice of representation changes the difficulty. Let \(d\) be the minimum number of bits in such a separating check. Among all inductive invariants in conjunctive normal form over the register bits, the minimum width is \(d\) and the minimum number of clauses is \(2^{d-1}\). The same parity check attains both bounds. Finding this minimum width is polynomial-time for masks that flip at most two bits and NP-complete for masks that flip at most three bits, even when the forbidden state is promised unreachable.

## Exact width and clause count

A parity check of size \(d\) gives an invariant by imposing \(h\cdot u=h\cdot x\) on state \(u\). Each of the \(2^{d-1}\) assignments of the \(d\) selected bits with the opposite parity is excluded by one width-\(d\) clause. This is the standard direct CNF for parity. An XOR circuit represents the same check with \(d-1\) gates. [Emdin, Kulikov, Mihajlin and Slezkin, *CNF Encodings of Parity*](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2022.47)

For the lower bound use clauses on the original register bits, with no auxiliary variables. Tautological clauses can be removed. Each clause of an invariant is satisfied on \(x+V\). Consider one that rejects some state in \(y+V\). Its variables form a set \(S\), and it rejects just one assignment on \(S\). The projections of the two cosets onto \(S\) must therefore differ. Two distinct cosets of the same subspace can be separated by a linear functional. Extending this functional by zeros gives a separating check supported on \(S\), so \(|S|\ge d\).

Choose such a check \(h\) with inclusion-minimal support \(T\subseteq S\). The projection of \(V\) onto \(T\) has rank \(|T|-1\). Indeed, \(h\) supplies one linear relation. If there were another nonzero relation \(g\) supported on \(T\) and independent of \(h\), at least one of \(g\) and \(h+g\) would still separate the cosets and have strictly smaller support. This contradicts the choice of \(T\).

The projection onto \(S\) has rank at least \(|T|-1\ge d-1\). A uniformly chosen state of \(y+V\) therefore takes any particular assignment on \(S\) with probability at most \(2^{1-d}\). Each clause can reject at most that fraction of the forbidden coset. To reject the whole coset takes at least \(2^{d-1}\) clauses.

For example, let the bits sit on a path, with each action flipping the two endpoints of an edge. The even-parity configurations form one orbit and the odd-parity configurations form the other. Starting from all zeros and forbidding any odd-parity state requires \(2^{n-1}\) CNF clauses over the original bits. An XOR chain has \(n-1\) gates.

## Two-bit and three-bit actions

The decision problem asks whether there is an inductive CNF invariant of width at most \(k\). A separating check of weight at most \(k\) is a polynomial-size certificate, even when its direct CNF would have exponentially many clauses. The verifier checks that the check is orthogonal to every mask and has odd inner product with \(x+y\). If the forbidden state is reachable, there is no such certificate or invariant.

For masks of size at most two, each two-bit mask \(\{i,j\}\) imposes \(h_i=h_j\). These pairs form a graph, so \(h\) is constant on each component. Any single-bit mask \(\{i\}\) forces \(h_i=0\), pinning its component to zero. The minimum weight is the size of the smallest unpinned component on which \(x+y\) has odd parity. If no component qualifies, separation is impossible. This gives a linear-time algorithm in the register and mask list.

For masks of size at most three, reduce from binary syndrome decoding. An instance consists of a matrix \(A\), a syndrome \(s\), and a weight budget \(k\). It asks for \(e\) with \(Ae=s\) and \(|e|\le k\). [Berlekamp, McEliece and van Tilborg, *On the Inherent Intractability of Certain Coding Problems*](https://authors.library.caltech.edu/records/aw9vs-ann16)

Introduce a bit \(b\) and write \(Ae=sb\) as homogeneous binary linear equations. Split each long equation into a chain of equations with at most three bits by introducing partial sums. Let \(M\) be the total number of partial-sum bits. Replace each \(e_i\) by \(M+1\) equal copies, retaining one representative in the equations and enforcing equality with the others through two-bit equations. Use each equation's variable set as one flip mask. Thus the solutions of the equations are exactly \(V^\perp\).

Set \(x=0\) and \(y\) equal to the unit vector at \(b\), so separation requires \(b=1\). Any separating check now has weight
\[
1+(M+1)|e|+r,\qquad 0\le r\le M.
\]
The width threshold \(1+(M+1)k+M\) accepts exactly when the decoding instance has a solution of weight at most \(k\). The construction has polynomial size. If \(Ae=s\) is consistent, a separating check exists, so the target forbidden state is unreachable whether or not the answer meets the width threshold. Inconsistent source instances can be detected by Gaussian elimination and sent to a fixed safe no-instance. Two bits with one mask flipping both bits, with initial state \(00\), forbidden state \(01\), and width threshold one give such an instance.

## Finite check

Run `python3 -B reversible_invariants_check.py` from this directory. The checker enumerates the 67 binary subspaces on four bits and all 765 pairs of a subspace and a forbidden state outside it. It finds the optimal width and clause count by enumerating clauses and solving the resulting finite cover problem. This is independent of the separating-check formula used for comparison. The locality result above uses a separate reduction. Priority for the general invariant theorem and the locality threshold has not been verified.
