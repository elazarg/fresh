# Four rounds with nine cards

With nine cards partitioned into three triples at each of four rounds, an exact encoder with a returned seed exists precisely when every positive seed atom probability occurs a multiple of three times. This extends the [three-round result](seed_mass.md). The four-round proof uses a finite enumeration of parity patterns on 84 triples.

## Context sums and test families

A cell is a triple of cards. A context is a partition of the nine cards into three cells. A length-\(n\) exact selector is a set \(S\) of cell tuples that meets every product of \(n\) contexts in exactly one tuple. Its trace on \(n\) test families is the number of its tuples in their product. Each test family consists of the four triples in a given four-card set.

If a function \(p\) on cells sums to a constant over every context, then
\[
p(E)=c+\sum_{x\in E}t_x.
\]
This holds over the reals and modulo three. To see it, fix distinct cards \(x,y\). For disjoint pairs \(A,B\) avoiding them, exchanging \(x,y\) between \(A+x\) and \(B+y\) gives \(p(A+x)-p(A+y)=p(B+x)-p(B+y)\). For pairs that overlap, use a third pair avoiding both and \(x,y\). The difference \(D(x,y)\) therefore depends only on the exchanged cards. Computing differences with a common pair gives \(D(x,y)+D(y,z)=D(x,z)\), which yields \(D(x,y)=t_x-t_y\). The formula follows because single-card exchanges connect all triples.

For a one-round selector, apply the real formula to its indicator. Any difference between unequal weights is \(1\) or \(-1\), by comparing cells with a common pair. Thus there are at most two distinct weights. If each weight occurred at least twice, two triples with a common third card could have indicator values differing by \(2\). The selector is nonconstant, so one weight occurs on a single card. A context has one cell containing that card and two omitting it. Since exactly one cell is selected, the selector is the family of all cells containing the card. Its trace on any test family is zero or three.

For the induction, suppose every \((n-1)\)-round selector has trace divisible by three. Fix test families in \(n-1\) coordinates and let \(p(E)\) count selected tuples with cell \(E\) in the remaining coordinate. For any context \(M\) in that coordinate, restrict \(S\) to cells of \(M\) and project onto the other coordinates. The result is an exact selector. No projected tuple has two preimages, since each of its cells extends to a context. Hence \(\sum_{E\in M}p(E)\) is zero modulo three by the induction hypothesis. The formula for constant context sums gives
\[
p(E)\equiv c+\sum_{x\in E}t_x\pmod3,\qquad
\sum_x t_x\equiv0\pmod3.
\]
In a test family each card occurs in three triples. The sum of \(p\) on it is therefore \(c\) modulo three. As the argument applies in every coordinate, \(c\) is the same for every choice of all \(n\) test families.

For \(n=2\), fix the first test family. For each of its four cells, extend it to a context and project, yielding a one-round selector that contains the section of \(S\) at that cell. These four one-round selectors have at most four distinct center cards. A second test family on four cards avoiding all those centers gives zero trace.

For \(n=3\), the parity checker below also computes the following least-residue minima. If \(c=1\), every \(p\) in the displayed formula has total at least \(57\). If \(c=2\), every such \(p\) has total at least \(60\). These estimates already contradict the mean total \(448/9\) over independent uniform choices of the first two test families. Indeed, each selector has \((84/3)^n\) tuples by counting incidences with context products. Each cell is equally likely in a uniform test family, with inclusion probability \(4/84\). Thus the mean total at \(n=3\) is \((84/3)^3(4/84)^2=448/9\).

## Five overlapping test families

Fix the first two test families of a four-round selector and fix a five-card set \(B\) in the third coordinate. Index its five test families by \(i\in B\), so test family \(i\) consists of the four triples in \(B\setminus\{i\}\). For each fourth cell \(E\), let \(p_i(E)\) be the count of selected tuples in the first two test families and test family \(i\), with fourth cell \(E\). The preceding induction applies since all three-round traces vanish modulo three. It gives
\[
p_i(E)\equiv c+\sum_{x\in E}t_{i,x}\pmod3,\qquad
\sum_x t_{i,x}\equiv0\pmod3,
\]
with the same \(c\) for all five families.

For fixed \(E\), each selected tuple with third cell in \(B\) contributes to precisely two of the counts \(p_i(E)\). The two indices are the cards of \(B\) missing from its third cell. Thus \(\sum_i p_i(E)\) is even. Write \(r_i(E)\in\{0,1,2\}\) for the least residue of \(p_i(E)\). Each \(p_i(E)-r_i(E)\) is a nonnegative multiple of three. Whenever \(\sum_i r_i(E)\) is odd, at least three must be added to make the count even. Consequently
\[
\sum_{E,i}p_i(E) \ge \sum_{E,i}r_i(E)
  +3\bigl|\{E:\sum_i r_i(E)\text{ is odd}\}\bigr|.
\]

The mean of the left side over independent uniform first and second test families and uniform \(B\) is
\[
2(84/3)^4(4/84)^2(10/84)=26880/81<332.
\]
Here \(10/84\) is the chance that the tuple's third cell lies in \(B\), and the factor of two counts the two test families containing it. It suffices to show that the parity bound is at least \(332\) for every five residue patterns with common \(c=1\) or \(c=2\).

## Finite parity check

For each residue \(c\), enumerate the counts \((a,b,h)\) of cards of weights \(0,1,2\), with \(a+b+h=9\) and \(b+2h\) divisible by three. Adding the same weight to every card leaves the residue on each triple unchanged, so use the lexicographically smallest cyclic rotation. For each count triple, assign weights in sorted order and compute the least residues across the 84 cells. Relabeling cards gives all patterns with those counts.

For \(c=1\), the smallest mass \(\sum_E r_i(E)\) is \(57\), attained only at the canonical count triple \((0,3,6)\). Every other mass is at least \(84\). For \(c=2\), the smallest mass is \(60\), attained only at \((0,6,3)\), and every other mass is at least \(78\). These statements are checked by the enumeration. In either case the lowest-mass patterns are exactly
\[
r_i(E)=[c+(3-c)|E\cap D|]_3
\]
for a distinguished triple \(D\). In this representation the weights are \(3-c\) on \(D\) and zero elsewhere. For \(c=1\) its counts \((6,0,3)\) rotate to \((0,3,6)\). For \(c=2\) its counts \((6,3,0)\) rotate to \((0,6,3)\). If at least two patterns have higher mass, the total mass is already at least \(332\), since \(3\cdot57+2\cdot84=339\) and \(3\cdot60+2\cdot78=336\).

For five lowest-mass patterns, fix the first distinguished triple by relabeling and enumerate multisets of four more distinguished triples. For one higher-mass pattern, fix its weights in sorted order and enumerate multisets of four distinguished triples. The contribution of odd rows is three times the population count of the XOR of the five bitsets recording which triples have odd residue. The argument is permutation invariant in the five patterns, and the enumeration allows repetition.

Build and run [the checker](seed_four_rounds_check.cpp) from this directory.
```sh
g++ -std=c++20 -O3 seed_four_rounds_check.cpp -o /tmp/seed_four_rounds_check
/tmp/seed_four_rounds_check
```

The output lists the base mass and the minimum parity bound for each case where the mass alone is below \(332\).
```text
residue weight-counts least-residue-sum parity-bound
1 all-low 285 342
1 009 312 402
1 063 339 mass alone
1 117 312 372
1 144 312 372
1 225 312 342
1 333 312 366
2 all-low 300 348
2 009 408 mass alone
2 036 327 366
2 117 345 mass alone
2 144 318 360
2 225 327 384
2 333 327 390
```

Every case contradicts the mean below \(332\). Thus four-round selectors have traces divisible by three on every test product.

## Returned seeds

In a fixed context product, the equally sized input and output supports force a correct deterministic encoder to be a bijection and to preserve each seed atom probability. For a class of \(s\) seed atoms with a common probability, each output label, including its returned seed, defines an exact selector. Each cell tuple belongs to precisely \(s\) selectors in the class. Summing their four-round traces over any test product therefore gives \(s4^4\). The traces are divisible by three, so \(s\) is divisible by three. The [carrying construction](seed.md) proves sufficiency at every length.

The four-round check uses triples on nine cards. The parity bound here does not establish necessity at longer block lengths. For five rounds the analogous mean rises by \(4/3\) to \(35840/81\), about \(442.47\), already above every bound in the table.
