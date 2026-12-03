# The seam number is unbounded

For a balanced circular word of length $2n$, give each gap the height of the signed walk at that gap. A gap can be clean exactly when the largest cyclic spacing between occurrences of its height is at most $n$. Each stitch that cleans a gap cleans gaps of only one height, and every height that can be cleaned admits one stitch that cleans all its gaps. Thus the seam number is infinite if any height fails the spacing test. Otherwise it is exactly the number of distinct gap heights.

## Proof

Assume $n\ge 1$ and take shorter arcs by step count, as for equally spaced vertices. Let $s_1,\ldots,s_{2n}\in\{+1,-1\}$ be the signs in clockwise order. Gap $g_i$ follows vertex $i$, with $g_0=g_{2n}$. Put $H_i=\sum_{j=1}^i s_j$, so $H_0=H_{2n}=0$, and extend the heights periodically. Spacings count steps from gap to gap, including the wrap-around spacing. For a height occurring once the spacing is $2n$. Choosing another starting gap adds a constant to the height labels after reindexing.

Take a stitch with a clean gap and cut there. This gives the vertices a linear order. For any matched pair, its arc along the linear order avoids the cut. The complementary arc crosses the cut. Therefore the linear arc must have strictly fewer than $n$ steps. Equality would mark the cut under the rule for diametrical pairs. In particular, the interval of vertices from one endpoint through the other has at most $n$ vertices.

Associate this closed vertex interval with each matched pair. Intervals of two different pairs are nested or disjoint because their endpoints cannot interleave. The maximal intervals thus partition the linear vertex order into consecutive blocks. Every vertex of a block is paired within it. Each block has sum zero and at most $n$ vertices. The outer pair of each block marks every internal gap of that block, and every pair has its marked arc within its own block. The clean gaps are exactly the boundaries between the blocks, counting the cut only once on the circle. Their heights are all equal to the height $h$ of the cut, since each block has sum zero. The cyclic distances between consecutive clean gaps are the block sizes. Inserting the other occurrences of $h$ among these boundaries can only subdivide the distances. Consequently the largest cyclic spacing for $h$ is at most $n$.

Conversely, suppose all cyclic spacings for a height $h$ are at most $n$. Use every $h$-gap as a boundary. Each resulting block is a first-return excursion from $h$. The walk stays strictly above or strictly below $h$ at internal gaps, since steps have size one and the block ends at the next occurrence of $h$. If it stays above, match each minus to the latest unmatched plus using a stack. If it stays below, exchange the roles of plus and minus. This yields a perfect matching inside each block because the reflected excursion has nonnegative relative height and ends at zero. The stack yields nested or disjoint pairs, and disjoint blocks preserve noncrossing. A block of size $d\le n$ has internal linear arcs of length at most $d-1<n$, so all its pairs mark those internal arcs. Its first and last signs are matched to each other because the excursion first returns at its last step. This pair marks every internal gap of the block. Together the blocks therefore give an actual stitch whose clean set is exactly the set of $h$-gaps.

If any height fails the spacing test, none of its gaps can be covered. Otherwise the constructed stitches cover all gaps using one stitch per height, and the restriction to one height per stitch gives the matching lower bound. The attained heights are all integers from $\min H$ to $\max H$, so the finite answer is $1+\max H-\min H$. A single pass collecting the first and latest positions of each height and its largest spacing, followed by the wrap-around checks, computes the answer in $O(n)$ time using an array indexed by height. The proof constructs the stitches if requested.

## Unbounded family and boundary cases

For each $k\ge 1$, use the circular word $(+^k-^k)^2$, of length $4k$. Its gap heights are $0,1,\ldots,k$. Each occurrence repeats after exactly $2k=n$ steps, so the spacing test holds at every height. Its seam number is $k+1$. In particular, at the extreme heights the block size is exactly $n$, and the outer pair has arc length $n-1$, strictly below the diametrical length. These examples attain a simple size bound for even $n$. In any finite instance, choose a minimum-height gap and the two consecutive maximum-height gaps on either side of it. The spacing between them is at least $2(\max H-\min H)$, since both legs between a minimum and a maximum require that many steps in total. The spacing is at most $n$, giving seam number at most $1+\lfloor n/2\rfloor$.

For six alternating signs, both heights have spacing 2 and the seam number is 2. For `+++---`, the unique stitch is the nested pairing $(1,6),(2,5),(3,4)$ in the written order. In general a grouped word $+^n-^n$ forces this reversal, since any two pluses paired in the same order as their minus partners would give interleaving endpoints. Here $(2,5)$ is diametrical, so all gaps are marked and no gap can be cleaned. For $n=1$, the single pair is also diametrical and the seam number is infinite. If the model instead uses uneven angular spacings, the correct test for an excursion block is that its arc between the first and last vertices be strictly shorter than half the circumference. The step-count formula here concerns the equally spaced circular word.

## Finite verification

Run `python3 seam_check.py --max-n 8`. The checker enumerates all 17,576 indexed balanced words with $1\le n\le 8$, without quotienting by rotation or reflection. Its exact oracle recursively enumerates actual noncrossing bichromatic matchings by choosing the first vertex's partner and solving the independent interior and exterior intervals. It computes marked arcs directly and uses breadth-first search on unions of clean sets to find an optimal cover. It compares exact cover sizes and the union of all clean gaps to the predictions, checks that each nonempty clean set is contained in one height class, and checks the constructed stitches for perfectness, opposite signs, noncrossing and exact clean sets. The same command checks the family witnesses up to $k=100$. The exhaustive results below corroborate the proof.

| $n$ | Finite seam number → indexed word count | Infinite |
|---:|:---|---:|
| 1 | none | 2 |
| 2 | 2 → 2 | 4 |
| 3 | 2 → 2 | 18 |
| 4 | 2 → 2, 3 → 4 | 64 |
| 5 | 2 → 2 | 250 |
| 6 | 2 → 2, 3 → 40, 4 → 6 | 876 |
| 7 | 2 → 2, 3 → 56 | 3374 |
| 8 | 2 → 2, 3 → 268, 4 → 128, 5 → 8 | 12464 |

## Related work and priority limits

Savić and Stojaković prove the balanced-interval criterion for feasible edges and define a clockwise successor by taking the first balanced interval starting at a vertex. For the signed walk, each of their vertex orbits consists of all crossings of one half-integer height. The stack stitch at gap height $h$ pairs successive crossings at each such half-integer in the direction that encloses an excursion away from $h$. This relates the construction to their orbit-wise alternating choices for the bottleneck objective. See Lemma 2, Definition 3 and the proof of Theorem 34. [Structural Properties of Bichromatic Non-crossing Matchings](https://arxiv.org/pdf/1802.06301)

An adjacent formulation appears in Lemma 3.3.2 of *Algorithms for Sequence Similarity Measures*, which discusses an uncovered point as a place to cut the circle for a minimum-cost many-to-many matching. [Algorithms for Sequence Similarity Measures, §3.3](https://central.bac-lac.gc.ca/.item?app=Library&id=TC-OKQ-6202&op=pdf)

The targeted search located these antecedents for the balanced-interval, orbit and cut arguments. Priority for the particular minimum cover of all gaps, its exact formula, and the unbounded family remains unverified.
