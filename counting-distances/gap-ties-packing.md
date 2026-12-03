# A packing bound for fixed positive gap alphabets

Let \(d_t=F^t d_0\), with \(d_0\) a finite ultrametric and positive atomic weights summing to one. Write \(G(d_t)\) for the gap between the two largest distinct distance values, on ticks where both exist. Fix two symbols \(0<a<b\) and put \(h=\min(a,b-a)/2\). On consecutive odd ticks reading these symbols, there are at most \(\lfloor 2/h\rfloor-1\) symbol changes, independent of the size or height of the initial tree. The same bound applies to consecutive even ticks starting at tick two. In particular, no fixed positive alphabet can read arbitrary finite words with an intervening delimiter in the ultrametric-start class.

## Packing the merger blocks

Use the independent equal-mass quotient at each original tree node from [the cascade calculation](equal-mass-cascade.md). A merger block is the union produced by a merger of at least two currently active equal-mass blocks. Take these sets across the whole orbit and all original tree nodes. They are laminar. At one original node the successive partitions coarsen. Between two original nodes, a merger at the ancestor either misses the descendant node or contains the entire original child that houses it. Every merger block spans multiple original children of its own node, so it occurs at a unique node, and is produced only once there.

If \(A\subsetneq B\) are merger blocks, \(A\) is contained in one constituent of the merger forming \(B\). This follows from the coarsening at a common original node and from containment in one original child at different nodes. Consequently \(\mu(B)\ge 2\mu(A)\). Keep just the blocks of mass at least \(h\), and make their inclusion forest. Each leaf has mass at least \(h\). At any vertex with exactly one child, its mass outside that child is at least \(h\) by the factor-two inequality. The leaves and these residual sets are mutually disjoint. If there are \(l\) leaves and \(u\) vertices with one child, then \(l+u\le 1/h\). The number of branching vertices is at most \(l-1\) if the forest is nonempty. The total is therefore at most \(\lfloor 2/h\rfloor-1\).

## Odd ticks and ties

From one odd tick to the next, the distance of a pair can only increase. At its original least common ancestor, it is either already frozen, freezes at its previous value when the two active groups join, or is the sum of the masses of its two active groups at each tick. If all mergers at the intervening stage have mass less than \(h\), each group mass that changes increases by less than \(h\). Thus every pair distance increases by less than \(2h\).

More generally suppose every pair distance moves by an amount in \([0,\eta]\) and both gaps exceed \(\eta\). The set of pairs attaining the maximum is then identical before and after. Indeed, an old nonmaximal pair stays strictly below the old maximum, and at least one old maximal pair reaches the new maximum. All the other old maximal pairs now lie within \(\eta\) of the new maximum. The new gap forces them all to attain it. On the common set of maximizers and on its complement, the maximum in each set increases by an amount in \([0,\eta]\). The two gaps therefore differ by at most \(\eta\). This accounts for ties without requiring the runner-up to come from one fixed pair or one fixed node.

Apply this with \(\eta\) the largest increase of any pair in the transition. In the absence of a merger of mass at least \(h\), we have \(\eta<2h\le a\) and \(\eta<b-a\). A symbol change is impossible. Each symbol change thus consumes a separate stage with a merger counted by the packing bound.

## Even ticks

From tick two onward, the even distance spectrum consists of the frozen values and the masses of original nodes whose quotient still has at least two active groups. A merger introduces a frozen value equal to twice its constituent mass, which is at most the mass of the merger block. An original node mass can disappear from this description only when the quotient becomes a single block, which requires a merger of that whole node. In the absence of a merger of mass at least \(h\), the part of the even spectrum at or above \(h\) is identical on both even ticks. If both gaps are at least \(a\), the maximum lies in that common part. If the common part contains two or more distinct values, the two gaps agree. If it contains only the maximum, the runner-up is below \(h\) on both ticks, so the gaps differ by less than \(h\). A symbol change again requires a merger of mass at least \(h\). The arbitrary initial metric scale at tick zero is excluded from this argument.

## Scope and finite check

The bound restricts symbol changes. Long constant runs and arbitrarily delayed individual changes are compatible with it. For the alphabet \(\{g,2g\}\), an alternating word of length \(L\) requires \(g\le 4/L\) when read on the odd ticks. This leaves a gap between the packing bound and the inverse-square scale of the cumulative-mass construction.

An exact integer check compared the quotient mergers with direct full-matrix witness updates on 2,000 random weighted ultrametrics with 4–20 points. It verified laminarity, the factor-two nesting and threshold packing, and the per-transition odd distance bound over 3,928 odd transitions, including 398 changes in the largest distinct gap.
