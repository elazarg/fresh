# Two-state programs, their laws and the questions that identify them

Seeds 4 and 9 can be tested on the same finite population. A binary Mealy machine starts in state 0, reads a finite word from left to right and emits one bit per input bit. At each of its four state/input pairs it chooses a next state and an output. The 256 labeled tables give 148 distinct maps on words. We identify maps with exactly the same input/output behavior. The two laws below hold on words of *every* length. [Enumeration and decision-tree checker](check.py)

| Law on the map $F$ | Labeled tables | Distinct maps |
|---|---:|---:|
| $F^2=F$ | 114 | 33 |
| $F^2=1$ | 66 | 12 |
| Both (identity map) | 28 | 1 |
| Neither | 104 | 104 |

To test either law, run two copies in series. The second reads the output of the first. Visit every reachable state pair and compare the second output with the first output or the original input, respectively. For semantic equality, an unreachable second state or two states with the same immediate output for both input bits give a one-state map. Every remaining table is accessible and minimal, with unique state names once the initial state is fixed. As an independent check, output profiles on length-three words already separate all 148 representatives.

**Image sizes.** An idempotent fixes precisely the words in its image. In the table below a profile counts those words at lengths zero through five. The nine rows distinguish the *entire* counting sequences. To see this, keep only transitions that copy the bit and let $M$ count them by state pair. The generating function is the initial row of $(I-zM)^{-1}$ times the all-ones column. Its numerator has degree at most one and its denominator at most two with constant term one. Equality of the first four coefficients forces equality of the rational functions by cross multiplication.

| Fixed-word counts beginning at length zero | Number of distinct idempotents |
|---|---:|
| 1, 1, 1, 1, 1, 1 | 6 |
| 1, 2, 3, 5, 8, 13 | 6 |
| 1, 1, 2, 3, 5, 8 | 6 |
| 1, 2, 3, 4, 5, 6 | 4 |
| 1, 1, 2, 4, 8, 16 | 4 |
| 1, 1, 2, 2, 4, 4 | 2 |
| 1, 2, 2, 4, 4, 8 | 2 |
| 1, 2, 2, 2, 2, 2 | 2 |
| 1, 2, 4, 8, 16, 32 | 1 |

**Adjoints.** Give equal-length bit strings their coordinatewise order. Suppose left-to-right machines $F,G$ satisfy $F(x)\le y$ exactly when $x\le G(y)$ on every length. Then $F$ zeroes a fixed set of positions, and $G$ sets those positions to one. Indeed a left adjoint preserves unions and the empty set, so is determined at each length by the images of the singleton inputs. Causality allows an input at position $i$ to affect only positions $j\ge i$. By adjunction, output bit $i$ of $G(y)$ tests whether the entire singleton image lies in $y$. Causality of $G$ forces all those $j\le i$. The image is therefore empty or the singleton itself, and prefix compatibility makes this choice independent of the word length once position $i$ exists. With finite memory, the mask is ultimately periodic, as seen by running $F$ on all ones. Every ultimately periodic mask gives such a finite-state pair. Two states allow exactly six masks, namely the two constants, the two alternating masks, and either choice of an initial bit followed by its opposite forever.

## Which one-bit questions distinguish the programs?

In one query choose any nonempty finite word. Ask either for its last emitted bit, or whether the entire word is fixed. The machine restarts at state 0 for each query. A column counts behaviors distinguishable by that language. Its depth is the minimum worst-case number of adaptive queries to identify the behavior within that quotient. Words may be arbitrarily long.

| Hidden family | Distinct maps | Last bit, classes | Depth | Fixed word, classes | Depth |
|---|---:|---:|---:|---:|---:|
| Idempotents | 33 | 33 | 6 | 27 | 5 |
| Involutions | 12 | 12 | 4 | 5 | 3 |

For each family, traverse the joint state of all candidate machines. In the fixed-word experiment record a permanently failed component whenever it emits the wrong bit. Each reachable one-bit extension contributes the exact set of machines answering yes. This finite search enumerates *all* possible query partitions. Merge machines with identical answers, then try all partitions recursively on the remaining candidates. All four depths reach the binary information bound for their respective classes. In particular five fixed-word queries identify the image of an idempotent, while even infinitely many can fail to determine how it maps an input onto that image.

There is a simple growing family in which the choice of language costs exponentially many queries. For each secret $k$-bit prefix $u$, let $F_u$ flip bit $k+1$ exactly when the input begins with $u$ and has that bit, copying everything else. Each map is a finite-state involution. For either individual-word language above, every query has the ordinary copy response on all but at most one secret. Exact identification costs $2^k-1$ in the worst case, attained by enumerating prefixes. If a query may ask whether *some* changed input extends a specified prefix, the first $k$ bits can be recovered in $k$ binary queries, which is optimal. This is an instance of the established distinction between point membership and set queries. The two-state census is finite evidence about this particular grammar. It gives no claim of historical priority or general classification of sortable structures. [Angluin, *Queries and Concept Learning*](https://doi.org/10.1023/A%3A1022821128753)
