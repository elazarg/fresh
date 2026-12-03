# A difference you can see only through certain mistakes

An observer can inspect the states exactly \(k\) bit flips away from some true state. The observer sees the union of those states and has no record of which state or flips produced each one. In the eight-bit example below, two disjoint sets of true states give identical observations after one flip, different observations after two, and identical observations after four. In general the depths depend on the pair labels.

## The exact depths that reveal a shift

Let the true states be \(W_b=\{x\in\mathbb F_2^n:Hx=b\}\), where \(H\) has distinct columns \(T\) and \(b\) lies in its image. Write \(S_k\) for the sums of \(k\) distinct columns. The observer sees the states whose syndromes belong to \(b+S_k\). Indeed, for a state \(y\) and a flip mask \(e\) of weight \(k\), the state \(y+e\) has syndrome \(b\) exactly when \(Hy=b+He\). All of these syndromes lie in the image of \(H\), so equality of observations is equivalent to equality of the two syndrome sets.

Fix a nonzero shift \(t\) invisible at depth one. This means \(T+t=T\), so the columns occur in pairs \(\{s,s+t\}\). In particular, \(t\) lies in the image of \(H\) and \(n\) is even. Each pair has a distinct label in the quotient by \(\langle t\rangle\). Let \(d\) be the size of the shortest nonempty even set of pair labels summing to zero, with \(d=\infty\) if there is none. Then the observer distinguishes \(W_b\) from \(W_{b+t}\) exactly when
\[
k\text{ is even}\qquad\text{and}\qquad \min(k,n-k)<d.
\]

For odd \(k\), translating every selected column by \(t\) adds \(t\) to the sum. For even \(k\), any selection using exactly one member of some pair can exchange that member for its partner and add \(t\). Selections consisting of whole pairs all have the same sum \((k/2)t\), where the coefficient is taken modulo two. Thus the only possible asymmetry is within \(\{0,t\}\), and a whole-pair selection always supplies one of those two syndromes.

A selection using some pairs partially has sum in \(\{0,t\}\) exactly when its partially used labels sum to zero in the quotient. There must be an even number \(p\) of such labels, since \(k\) is even. Each consumes one selected column and one unselected column, so \(p\le\min(k,n-k)\). Conversely, if \(d\le\min(k,n-k)\), use one member from each of the \(d\) labels in a shortest relation and fill the remaining \(k-d\) slots with whole pairs. The bound \(d\le n-k\) ensures enough whole pairs are available. Exchanging one partial choice supplies both syndromes and makes the entire observation invariant under \(t\).

## Eight bits and arbitrary cutoffs

Take \(T=\mathbb F_2^2\times\mathbb F_2\), with \(t=(0,0,1)\). The four pair labels \(00,01,10,11\) sum to zero, and distinctness rules out a two-label relation, so \(d=4\).

| Number of flips \(k\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| Distinguishes \(W_0\) from \(W_t\) | Yes | No | Yes | No | No | No | Yes | No | Yes |

At depth two, the eight columns produce every nonzero three-bit syndrome. Distinctness excludes zero. The two observations therefore omit different fibers of \(H\). At depth four, selecting one column from each pair can give syndrome zero, and exchanging one of those columns for its partner also gives \(t\).

Every even \(d\ge4\) occurs. Use the \(d\) labels
\[
0,\ e_1,\ldots,e_{d-2},\ e_1+\cdots+e_{d-2}.
\]
A zero sum involving the last label must use every basis vector. This uses \(d-1\) labels, so an even relation must also use zero. A zero sum omitting the last label uses no basis vectors. The displayed list therefore has exactly one nonempty even zero-sum subset. Appending basis vectors in fresh coordinates increases \(n\) without changing the relation, widening the middle range where the shift stays invisible. An affinely independent set of labels gives \(d=\infty\), making the shift visible at every even depth. Depth zero recovers the original fiber, and depth \(n\) translates it by the all-ones mask.

The minimum-distance parameter \(d\) is the minimum nonzero weight in the kernel of the matrix with the pair labels as columns and an additional all-ones parity row. [Verifier coalitions](verifier_coalitions.md) also uses a minimum-weight binary dependency, there to measure how many checks expose an inconsistency. The dependency here measures when extra flips conceal an affine shift again.

The [checker](exact_errors_check.py) enumerates the observed states and syndromes in the eight-bit example. It also checks the formula on every nonempty set of labels in \(\mathbb F_2^3\) and checks examples with larger cutoffs.
