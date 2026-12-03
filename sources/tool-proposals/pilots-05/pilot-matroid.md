# Single-element availability loops of minimum-weight matroid bases

Under the fixed-value premise in V10, every admissible step leaves the entire set of optima unchanged. Even if the minimum value can vary between steps, every loop under the equal-count and unique-matching promises still induces the identity permutation. In that second setting, a step can change every optimum, but the change must replace the same element in every optimum.

## Model

Let $M$ be a finite matroid of rank $r$ on $E$, with one fixed weight function $w:E\to \mathbb R$. For $S\subseteq E$, the feasible policies are the bases of $M$ contained in $S$. Use only availability sets containing at least one basis. Write $v(S)$ for the minimum of $w(B)=\sum_{x\in B}w(x)$ and $\mathcal O(S)$ for the set of minimizing bases. A step adds or removes one available element. The switching cost between two bases is the number of exchanges $d(A,B)=|A\setminus B|=|A\triangle B|/2$. The step bijection minimizes the sum of these costs. Both optimum sets have the same positive cardinality, and the minimizing bijection is unique.

## Constant minimum value

For the two ends of a step write $T=S\cup\{e\}$ with $e\notin S$. Feasibility is nested, so $v(T)\le v(S)$. If $v(T)=v(S)$, every optimum at $S$ is still optimal at $T$. Equal cardinalities then give $\mathcal O(S)=\mathcal O(T)$. The identity has cost zero, and every other bijection moves at least one basis at positive cost.

This argument works for any finite family of feasible policies whose feasible sets are nested at each step, with a common objective and a switching cost that vanishes exactly on the diagonal. The triangle in V10 has successive optimum sets that overlap without either containing the other. A fixed-value single-element availability step with equal counts cannot have that form.

## Changing minimum value

Suppose $v(T)<v(S)$. Then every optimum at $T$ contains $e$. Put $\delta=v(S)-v(T)>0$ and increase only the weight of $e$ by $\delta$, for this edge analysis. In $M|T$, all bases avoiding $e$ keep their original weights, and all bases containing $e$ increase in weight by $\delta$. Thus the minimum bases for the adjusted weights are exactly
$$
\mathcal O(S) \sqcup \mathcal O(T).
$$
They form the bases of a matroid $N$ on $T$. To see this, take two minimum bases $A,B$ and $a\in A\setminus B$. By symmetric basis exchange there is $b\in B\setminus A$ for which both $A-a+b$ and $B-b+a$ are bases. Their adjusted weights sum to those of $A,B$, and each is at least the minimum. Both therefore attain the minimum, which gives the basis-exchange axiom for the displayed family.

The following cut criterion applies to any finite matroid $N$. Write $\mathcal A,\mathcal B$ for its bases avoiding and containing $e$, respectively, and assume $0<|\mathcal A|=|\mathcal B|$. With exchange distance, the cheapest bijection $\mathcal A\to \mathcal B$ is unique if and only if $e$ has a parallel mate $f$ in $N$. In this case every basis contains exactly one of $e,f$, and the bijection is $A\mapsto A-f+e$.

**Necessity.** Let $\pi:\mathcal A\to \mathcal B$ be a unique cheapest bijection. Since $e$ is a nonloop, each $A\in \mathcal A$ has at least one exchange neighbor in $\mathcal B$. Form a directed graph on $\mathcal A$, drawing $A\to A'$ for $A'\ne A$ if $d(A,\pi(A'))=1$. If every vertex had positive outdegree, finiteness would give a directed cycle of length at least two. Reassigning each basis on the cycle to the current partner of its successor gives a different bijection. Each new pair on that cycle costs one, and each old pair costs at least one because the two sides are disjoint. The reassignment would contradict optimality or uniqueness.

A vertex with no outgoing arc has exactly one exchange neighbor, its own partner. For that basis $A$, the neighbors are obtained by removing any element other than $e$ from the fundamental circuit of $e$ in $A+e$. Consequently this circuit consists of $e$ and one element $f$. The elements $e,f$ are parallel.

**Sufficiency.** Parallel elements can replace one another in any basis containing one of them. Swapping $e$ for $f$ therefore gives a bijection from $\mathcal B$ onto the bases in $\mathcal A$ that contain $f$. Equal counts imply that all of $\mathcal A$ contains $f$. Each such basis has exactly one neighbor on the other side, because adding $e$ creates the circuit $\{e,f\}$. The resulting bijection attains the lower bound $|\mathcal A|$ on total cost and is the only one that attains it. In particular, a valid value-changing step may occur. Take the direct sum of rank-one uniform matroids on $\{e,f\}$ and $\{a,b\}$, with $w(f)=1$ and all other weights zero. Adding $e$ to $\{f,a,b\}$ drops the minimum from one to zero and sends $\{f,a\},\{f,b\}$ to $\{e,a\},\{e,b\}$, respectively.

## Consequence for loops

Define the common part $C(S)=\bigcap_{B\in \mathcal O(S)}B$. On a value-changing step from $S$ to $T$, the cut criterion gives
$$
C(T)=C(S)-f+e,\qquad
\pi(B)\setminus C(T)=B\setminus C(S)\quad (B\in \mathcal O(S)).
$$
Here $f$ belongs to every starting optimum and $e$ belongs to none. The reverse step uses the inverse bijection, by symmetry of distance and uniqueness. Constant-value steps preserve the same set difference because they are identities. Hence along any path the part of a transported basis outside the common intersection remains the same subset of $E$. On a loop the common intersection also returns to its original value, so each basis returns to itself. This holds whether the minimum is fixed at every step or is simply required to return to its original value with the availability set.

Value-changing loops with distinct availability sets do exist. Add a third rank-one summand on $\{g,h\}$ to the example, with $w(h)=1$ and $w(g)=0$. Start at $S=\{f,a,b,h\}$ and successively add $e$, add $g$, remove $e$, and remove $g$. The minimum values are $2,1,0,1,2$. Each step has two optima on each side and a unique cheapest bijection. The loop preserves the choice between $a$ and $b$.

If the model instead uses bases of each restriction even when its rank drops, exchange-only distance requires an additional convention for comparing bases of different sizes. Under the explicit extension $d(A,B)=|A\triangle B|/2$, a rank-increasing step adds a coloop $e$ of the larger restriction. Its entire optimum family is obtained by adjoining $e$ to each old optimum. That bijection uniquely attains the lower bound of $1/2$ per pair and preserves the same set difference. Removing such a coloop gives the inverse step.

## Relation to the exchange-graph literature

Feder and Mihail study the same bipartite cut of a matroid's bases-exchange graph. For balanced matroids, their Corollary 3.3 gives a fractional matching across the cut, and in the equal-cardinality case it yields a perfect matching by Hall's theorem. The cut criterion above uses uniqueness of the minimum-distance assignment on the complete bipartite graph and requires no balance hypothesis. In particular, the directed-cycle argument does not presume that the exchange cut has a perfect matching. [Feder and Mihail, *Balanced Matroids*, STOC 1992, Corollary 3.3](https://www.math.cmu.edu/~af1p/Teaching/MCC17/Papers/balmat.pdf).
