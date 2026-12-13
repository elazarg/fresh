# Intersecting codes for partition queries at minimum appearance cost

There are $n$ labeled items in at most three anonymous groups. Each pool of at most $b$ items reports the parity of its number of same-group pairs. All pools are fixed before their answers arrive. A batch that identifies every partition needs at least $n-1$ appearances per item. The following explicit batches attain that minimum exactly. [Appearance lower bound](partition-certainty.md)

| Nonanchor items $k^h$ | Queries $q^h$ | Largest pool $w^h$ for $h\ge1$ | Exponent $\log_k q$ |
|---:|---:|---:|---:|
| $2^h$ | $3^h$ | $2^h$ | 1.58496 |
| $6^h$ | $15^h$ | $4^h$ | 1.51139 |
| $10^h$ | $29^h$ | $6^h$ | 1.46240 |
| $19^h$ | $76^h$ | $6^h$ | 1.47082 |

Each row uses one more item as the anchor, so $n=k^h+1$ and the total appearance count is $n(n-1)$. For 101 items the ten-item base gives 841 questions with maximum pool size 36. Testing all pairs takes 5,050 questions. Both designs use exactly 10,100 appearances. For 362 items the 19-item base gives 5,776 questions, 130,682 appearances and maximum pool size 36. Testing all pairs there takes 65,341 questions.

## What the coding problem asks for

Write one column per pool and one row per nonanchor item. A column records a pool's incidence vector on these items. Start with a binary systematic generator $G=[I_k\mid P]$. Replace each singleton identity column by the comparison of that item with the anchor. The anchor answers reveal its whole class. The other items have at most two types.

A binary code is intersecting if every two nonzero words share a coordinate equal to one. The word $1_D G$ records which columns intersect $D$ oddly. Thus an intersecting code supplies a column meeting any two disjoint nonempty sets $D,E$ oddly. Such a column is in $P$ because no singleton hits both sets. If a competing residual assignment flips precisely $D$ and leaves $E$ unchanged, that pool changes the parity by $|S\cap D|\,|S\cap E|=1\pmod2$. The batch therefore identifies the partition and the [binary rank decoder](partition-volume.md) recovers it.

The converse holds for batches using all $k=n-1$ anchor comparisons at the exact budget. These comparisons exhaust the anchor's load. Replace them by the identity columns to obtain $G$. For disjoint nonempty $D,E$, let the anchor's class include all other items, and compare the partitions where $D,E$ are merged or separate. Universal recovery requires some column meeting both oddly. For overlapping messages the identity already supplies a common coordinate. Consequently $G$ generates an intersecting code. Each row has weight exactly $k$, since replacing its anchor comparison by a singleton preserves its load. Thus achieving $O(n)$ questions with the exact budget in this anchor design amounts to finding linear-length systematic intersecting codes with every generator row of weight $k$, in the required dimensions.

## Published bases and their provenance

For two nonanchor items the generator has columns $10,01,11$. Its $h$th tensor power is the full vertex–face incidence matrix of the binary cube. Proposition 3 and Example 5 of Cohen and Lempel give precisely this product and family, crediting Miklós. Example 2 gives a binary intersecting $[15,6,6]$ code with nonzero weights 6, 8 and 10. The particular systematic supports below are from the supplied review. Its row weights and its application to exact-budget partition recovery were verified here. Historical priority for the partition application remains unverified. [Cohen and Lempel (1985)](https://doi.org/10.1016/0012-365X(85)90190-6) · [Miklós (1984)](https://doi.org/10.1016/0166-218X(84)90018-0)

For the six-item generator, take one singleton for each of $1,\ldots,6$. The nine other columns are the supports $1456,124,235,1356,456,26,1234,2345,136$ in this one-based notation. Each row has weight six, and the maximum column weight is four. Direct enumeration gives the weight enumerator $1+30z^6+15z^8+18z^{10}$. Two disjoint nonzero words would have a sum of weight at least 12, which is impossible. The corresponding seven-item batch gives distinct transcripts on all 365 allowed partitions.

## A ten-item base from a published code

Start with the first generator matrix on page 17 of Chubenko and Kurz. Form ten new rows by XORing the published rows selected by the masks $1,4,8,16,32,38,288,356,416,772$, in that order. Bit zero selects the first published row. The masks come from the supplied review. [Chubenko and Kurz, *Divisible minimal codes*, p. 17](https://arxiv.org/pdf/2312.00885v3#page=17)

Every new row has ten ones. The singleton columns for the ten rows occur at positions $20,12,23,24,17,21,19,26,27,29$ in the published column order, counting from one. They certify that the change of basis has full rank. Replace those singletons by anchor comparisons. The remaining pools have sizes four (nine pools), five (six pools), and six (four pools). Direct enumeration gives different 29-bit answer records for all 29,525 partitions of 11 items into at most three groups.

For the square, arrange 100 nonanchor items in a ten-by-ten grid. Take all $29^2$ Cartesian products of base columns, using the original singleton columns at this stage. Each grid cell appears in $10^2$ products. Exactly 100 products are singletons, one per cell. Adding the anchor to each of these gives it the same 100 appearances. The largest product has $6^2=36$ cells. Universal recovery follows from the intersection argument below.

## A 19-item cyclic construction

Label the nonanchor items by the residues modulo 19. Include all 19 singleton columns and all 19 cyclic translates of each of these three sets:
$$
\{0,1,2,8,9,12\},\qquad
\{0,3,4,5,8,12\},\qquad
\{0,3,7,10,14,15\}.
$$
These are 76 distinct columns. A point occurs in six translates of each set, so its row weight is $1+3\cdot6=19$. The identity gives dimension 19, and the maximum column weight is six. This generator was found by a finite search over triples of six-subsets, using binary rank tests. The following independent verification establishes the intersection property.

For each mask $D$, compute a 57-bit signature $s(D)$ marking which nonsingleton columns meet it oddly. For every nonempty proper $D$ and every nonempty $E$ in its complement, test that $s(D)$ and $s(E)$ have a common set bit. It suffices to take one $D$ per cyclic orbit, since simultaneous rotation permutes the columns, leaving $E$ free to range over the entire complement. Every nonconstant mask has orbit size 19 because 19 is prime. The checker covers $(2^{19}-2)/19=27,594$ choices of $D$ and $(3^{19}-2\cdot2^{19}+1)/19=61,116,468$ ordered disjoint-pair representatives. All passed. Overlapping messages share a singleton. The minimum distance from the exhaustive weight computation is 19. This is a finite computational proof for the base and supplies a binary intersecting $[76,19,19]$ generator with the stated support constraints. Priority for this specific generator is unverified.

## Tensor powers and arbitrary pool caps

Tensoring preserves intersection. To see this for two factors, write each of two nonzero messages as a matrix. Pick a nonzero row from each, and use intersection in the inner code to find a column coordinate where both encoded rows are one. The corresponding intermediate columns in the two matrices are now nonzero. Encoding those columns with the outer code gives a common one in a single tensor coordinate. Tensoring also multiplies row weights, column weights and numbers of columns. The only singleton columns of these generators are the systematic ones. Substituting the anchor comparisons therefore gives the counts in the table, with a polynomial-time decoder.

For a base of dimension $k$, length $q$, row weight $k$ and maximum column weight $w$, let $m=n-1$ and choose the largest $B=k^t\le m$ with $2w^t\le b$. Divide the nonanchor items into full blocks of size $B$ and expand the remainder in base $k$. Each smaller power occurs at most $k-1$ times. Use nonsingleton tensor columns within each block. For a pair of blocks of sizes $a\ge s$, tile the larger into $a/s$ sets of size $s$. For each tile query the union of each size-$s$ column with the corresponding column in the smaller block, including singleton columns. Each union has size at most $2w^t\le b$. A single full tensor block only needs its own cap $w^t$.

A block containing both sides of a residual flip has an internal witness by intersection. If the sides lie in separate blocks, choose a tile in the larger block containing an item of its side. The two nonzero messages on the shared tile labels have intersecting encoded words. The corresponding union meets both sides oddly. Each item receives exactly its own block size in appearances from its internal pools and anchor comparison, and exactly the size of every other block from the unions. This gives $L=n(n-1)$ for all $n,b$.

Set $\alpha=\log_k q$. A pair $a\ge s$ uses $a s^{\alpha-1}$ queries. Full/full block pairs cost $O(m^2 B^{\alpha-2})$. Because the smaller sizes are powers with bounded multiplicity, summing $s^{\alpha-1}$ over them costs $O(B^{\alpha-1})$. All other pairs and the internal pools plus anchor comparisons thus cost $O(m B^{\alpha-1})$. Since $B=\Theta(\min\{m,b^{\log_w k}\})$ for each fixed base and $1<\alpha<2$, altogether
$$
Q=O\!\left(n^\alpha+n^2/b^\eta\right),
\qquad \eta=(2-\alpha)\log_w k=\log_w(k^2/q).
$$
For the six-item base $\eta=\log_4(12/5)\approx0.63152$. For the ten-item base $\eta=\log_6(100/29)\approx0.69087$. For the 19-item base $\eta=\log_6(19/4)\approx0.86962$. The ten-item base gives the smallest unrestricted exponent in the table. The 19-item base gives the strongest cap-dependent term. The optimal query count at the exact appearance minimum remains unresolved here. [Earlier cube construction](partition-faces.md)

Run `python3 -B complexity/algorithm-first/query-languages/check_intersecting_bases.py` from the project root. It checks the three base certificates, all seven- and eleven-item transcripts, the first two tensor powers of each base, and 36 capped mixed-block batches. [Base verifier](check_intersecting_bases.py) · [Batch generator](check_exact_appearances.py)
