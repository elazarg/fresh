# How much reversible memory can one final bit force?

A review note on [ER9](binary.md#next-question), with a [standalone checker](check_er9_review.py). This is a proposed proof for independent review. The four-state induction and the finite optima for five and six states use enumeration. The unrestricted ceiling and the seven-state construction have short direct proofs.

Use the exact model of [ER1](README.md#counting-copies). The input consists of $n$ unrestricted bits, read once in order with the position known. There is one Boolean output at the end. Each update must be injective for a fixed input bit, and terminal garbage counts. Write $F_k(n)$ for the largest minimum reversible width among tasks of ordinary width at most $k$. Width counts **states**. Reversible width cannot decrease during a computation, so it suffices to count terminal states.

## Proposed answer

| Ordinary state cap | Maxima for lengths 1 through 10 | Limiting fraction of $2^n$ |
|---|---|---|
| 4 | 2, 3, 6, 11, 22, 43, 84, 166, 328, 652 | $5/8$ |
| 5 | 2, 3, 6, 11, 22, 43, 86, 171, 340, 678 | Between $0.6602268$ and $0.6602282$ |
| 6 | 2, 3, 6, 11, 22, 43, 86, 172, 343, 686 | $343/512$ |
| 7 or more | 2, 3, 6, 11, 22, 43, 86, 172, 344, 688 | $43/64$ |

For $n\ge 5$ the four-state formula is
$$
 F_4(n)=5\cdot 2^{n-3}+
 \begin{cases}
 2^{(n-3)/2} & n\text{ odd},\\
 3\cdot 2^{(n-6)/2} & n\text{ even}.
 \end{cases}
$$
For $n\ge9$, $F_6(n)=343\cdot 2^{n-9}$. For $n\ge6$ and any $k\ge7$, $F_k(n)=43\cdot 2^{n-6}$. The recurrence below gives exact finite values for five too. Its limiting constant remains unidentified.

Thus the cap matters even after reaching exponential base two. The differences disappear on rounding up to bits. Already the four-state maximum requires $n$ bits for every $n\ge1$.

## Run the copy count backward

For each destination residual choose the incoming letter whose predecessor masses we will count. ER1 takes the larger of two sums. All later coefficients are nonnegative, so maximizing over these choices at every step reproduces the terminal total exactly. Start with weights $(1,1)$ on the two outputs. Given weights $v$ on a layer, choose labels $b_i\in\{0,1\}$ there. A predecessor with successors $i,j$ on letters zero and one has weight
$$
             (1-b_i)v_i+b_jv_j .
$$
Form this matrix for **all ordered pairs**, including $i=j$. Retain its $k$ largest entries, or all entries if fewer, keeping multiplicities. Repeat $n$ times, trying every label choice. The largest first coordinate obtainable is $F_k(n)$.

Indeed, distinct residuals at the earlier layer are precisely distinct ordered pairs of successor functions. Any selection of distinct pairs is realizable. Taking the largest weights for a fixed labeling dominates every other selection coordinate by coordinate after sorting. Any remaining construction can be relabeled to use those coordinates, since it only needs distinct successor functions. Extra unused functions can be dropped at the end by restricting to nodes reachable from the selected root. Their incoming masses are zero in the forward calculation. This proves both directions, including when the number of reachable nodes near the root is small.

**Pruning.** Let $S_j(v)$ denote the sum of the largest $j$ coordinates, padding with zeros for this sum only. At a given depth all candidate vectors in the algorithm have the same length. Discard $v$ if another vector $w$ has $S_j(w)\ge S_j(v)$ for all $j$. To see why, fix the remaining number of backward steps. Before any greedy selections the objective is the maximum over all allowed earlier layers, labels and roots of nonnegative linear forms in these coordinates. The set of forms is invariant under permutations of the coordinates. For each form we can therefore sort its coefficients in descending order against the sorted vector. Its value is a nonnegative combination of the prefix sums by telescoping. This proves pruning is exact for all remaining horizons. A discarded vector need not have a single surviving successor that dominates every one of its successors.

## Why no number of states can beat 43/64

After one step the sorted weights are bounded by one of $(2,1,1,0)$ and $(1,1,1,1)$. After two steps the first five prefix sums are at most
$$
                       (3,6,8,10,11).
$$
For the first vector, a three requires the two and an oppositely labeled one. There are at most two threes. With both threes present the two ones have the same label and only two further entries can reach two, by pairing the two with itself or the zero. With at most one three the five largest sum to at most eleven. The all-ones case has maximum entry two.

Here is a useful general bound. Write $a=S_1(v)$ and use primes for the following backward step. Then
$$
 S'_j\le (j-1)a+S_{j+1}\quad (1\le j\le3),\qquad
 S'_4\le\max(2S_4,3a+S_5).
$$
View the selected matrix cells as edges of a simple bipartite graph on rows and columns. Each weight occurs at just one vertex, on the side selected by its label. All other vertices have weight zero. The sum is degree times weight summed over vertices. With $j\le3$ edges the graph is a forest, so there are at least $j+1$ incident vertices. The sorted degree prefix sums are bounded by those of $(j,1,\ldots,1)$ with $j$ ones, since the total degree is $2j$. The same argument applies to four edges unless they form a four-cycle, whose degrees are all two. Dropping cells cannot increase the bound.

Iterating gives upper bounds on prefix sums as follows.

| Backward steps | $S_1$ | $S_2$ | $S_3$ | $S_4$ |
|---|---:|---:|---:|---:|
| 3 | 6 | 11 | 16 | 20 |
| 4 | 11 | 22 | 32 | |
| 5 | 22 | 43 | | |
| 6 | 43 | | | |

Each further step can at most double the maximum coordinate.

## Witnesses that keep doubling

Use seven slots. Each row below takes the preceding sorted weights, labels them in order and keeps the seven highest matrix entries. Break ties arbitrarily among distinct pairs.

| Labels | Result |
|---|---|
| 01 | 2 1 1 0 |
| 0111 | 3 3 2 2 1 1 1 |
| 0110111 | 6 5 5 4 4 4 4 |
| 0111111 | 11 11 10 10 10 10 6 |
| 0111101 | 22 21 21 21 21 20 20 |
| 0111111 | 43 43 43 43 42 42 22 |

Four equal leaders suffice forever. Assign two label zero and two label one. Their four cross pairs have twice the leading weight. For six slots the checker verifies the finite upper bound at depth nine by the recurrence and constructs four leaders of weight 343 there. This proves both exact tails. The entries above also attain the unrestricted upper bounds through length six.

For five slots the normalized maximum is nonincreasing by the doubling bound. Any four leaders with sum $S$ give a lasting lower bound. Split them two against two and use their four cross pairs, whose sum is $2S$. Repeat this operation. The largest is always at least the average. At depth 30 this traps the limiting fraction between $2835652608/2^{32}$ and $2835658112/2^{32}$.

## The four-state induction

At odd $n\ge7$ put $M=5\cdot 2^{n-3}$ and $D=2^{(n-3)/2}$. Two attainable vectors suffice for all remaining horizons.
$$
 A=(M+D,M+D/2,3M/4+D,3M/4+D/2),\qquad
 B=(M+D,M,M,M-D).
$$
At seven the recurrence and pruning give exactly these two vectors. From these the best one-step leading value is $2M+3D/2$. After two steps both displayed forms with parameters $(4M,2D)$ occur, and each candidate is dominated in all prefix sums by one of those forms. The pruning argument then gives the induction.

The finite certificate for this last claim is the function `induction()` in the checker. By homogeneity scale $D$ to four, so $M=80+4x$ for some real $x\ge0$. Each score is stored as its intercept and slope. Among the 16 cells at each step the routine verifies that every selected cell dominates every later one in **both** coefficients. This justifies the sort for the entire half-line. Complementing all labels transposes the matrix, leaving eight choices for each vector. The routine checks all $2\cdot8^2$ two-step cases, verifying occurrence of both targets and prefix-sum domination coefficient by coefficient. No sampling of $x$ is used.

## Reproduction and remaining question

Run `python3 -B erasure/check_er9_review.py` from the complexity directory with assertions enabled. It also compares the backward recurrence with direct forward copy counts for every Boolean truth table on one through four bits and runs the six- and seven-state witnesses forward. These are checks of the reasoning above. Independent review of the recurrence and induction would still be valuable.

Why does the five-state case approach its limit so differently? A natural next test is to characterize when a fifth coordinate can re-enter the top four and increase their normalized sum. A bound on the total future gains from such entries could determine the limiting constant.
