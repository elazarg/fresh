# A width that counts a crossing in both directions

Candidate 2 of [`../../SURVEY.md`](../../SURVEY.md) (section 4.3, shortlist row 2). 3 December 2026.

**The object.** A *network* is a graph G in which every edge is a *wire* of λ bits: the two ends
hold copies of a λ-bit string and the edge's factor checks that they agree. This is the format of
Definition 3 of Anthropic's ETH paper, "A 2^o(n) time algorithm for 3-SAT". The value of the
network is a sum of products. The cut-based price contracts the network along one tree whose
leaves are the nodes. Its exponent is λ·cw(G), where cw is the carving width: the minimum over
such trees, with inner nodes of degree 3, of the largest number of edges cut by a tree edge.

The paper adds one move. Take two wires p–q and r–s with no common end. By the eight-square
identity (Lemma 2), the product of their two factors is a signed sum of *pieces* A_0, …, A_t,
where λ = 3t. Each piece is a single factor on the four ends. Every piece is cheap across one
of the two splits {p,r}|{q,s} ("o1") and {p,s}|{q,r} ("o2"), and its costs across the two splits
add up to 11/12 of the 4λ they cost without the move. Each term of the sum is then contracted
in its own order.

**Tags.** **proved** means the argument is in this file. **computed** means `check.py`, in exact
integer arithmetic unless a float tolerance is written out. **read** means the source was opened
this session, at the place given. **searched** means only the abstract or a search summary was
seen. **recalled** means from memory, not looked up. **conjecture** and **open** mean what they
say. None of the ETH paper's proofs was verified here, so everything that uses its Lemma 1,
Proposition 3 or Algorithm 1 is conditional on them.

**Units.** Costs are counted in wires, where one wire is λ bits, in the limit λ → ∞. In the
paper's count (Lemma 2(b), (c)), a pair cut in both wires costs:

* (5/3, 2) at one end of the useful range of pieces;
* (11/6, 11/6) in the middle;
* (2, 5/3) at the other end.

Pieces outside the range cost more in both splits. The pieces of the paper's Appendix B instead
cost (2 cos a, 2 sin a); at the ends of their range one of the two costs is 0.

## Statement

**In short.** One level of the paper's move on a sparse network has an exact formula (item 1). On
the k × k lattice the method gains nothing over the cut-based price. This holds for the natural
one-level width, for the paper's Lemma 1 bound and for its Algorithm 1 as written (items 3–5).
On bounded-degree expanders it does gain, conditionally on the paper; this is the paper's own
application, sparse 3-CNF (item 6). So the gain needs **expansion**: the cut-based cost must be
a constant fraction of all the bits. Density is not what matters. A width that counts both
directions is easy to define (item 7). It lies within a factor 11/12 of carving width on every
graph, equals carving width up to 1 on lattices, and is strictly smaller on K4, K5, the triangular
prism, the octahedron and K9.

1. **One level on any network** (proved; computed). Place the nodes in the cells of a g × g grid,
   with any number of nodes per cell. Classify the edges into four kinds:
   * I: both ends in the same cell;
   * H: ends in the same row of cells;
   * V: ends in the same column of cells;
   * D: all other edges, the *diagonals*.

   A diagonal (a,j)–(a',j') can only be paired with an edge (a,j')–(a',j) of the same rectangle.
   So at most D_p = Σ over rectangles of 2·min(d, d') diagonals can be paired, where d and d'
   count the edges on the rectangle's two diagonals. Rewrite all D_p/2 pairs. Let each term merge
   rows or columns, whichever leaves fewer wires, and let the adversary pick the term. The wires
   left between merged nodes are then

   before = D + min(H, V),    after = before − max(0, D_p/12 − |H − V|/2).

   For K_{g²} with one node per cell, H = V and D = D_p. This gives after = H + 11D/12 ≤
   (11/12 + 1/g)·(all wires), which is the paper's level (read: proof of Proposition 3). The
   formula agrees with enumeration over all terms (computed) for:
   * K9 on 3 × 3;
   * K6 on 2 × 3, where the imbalance |H − V|/2 cancels the whole gain;
   * six random sparse placements.

2. **What item 1 gives on sparse graphs.**
   * **k × k lattice** (proved; computed).
     - Any placement by contiguous blocks has D = 0. There is nothing to rewrite, and the level
       changes nothing.
     - Placements with many pairs exist. Node (i,j) ↦ cell (i+j mod k, i−j mod k), for odd k,
       pairs all but 2(k−1) edges (computed: k = 5, 9, 17, 33). But then all 2k(k−1) wires join
       merged nodes, against cw ≤ k + 1.
     - In general, if every merged row holds k²/g nodes and g ≥ 4, at least k√g wires join
       different merged rows. The same holds for columns. This is the edge-isoperimetric
       inequality of the grid (Bollobás–Leader, recalled; computed for k ≤ 5).
     - With one node per cell, random placements pair only 0.235, 0.022 and 0.009 of the
       diagonals for k = 4, 8, 16 (computed).
   * **3-regular graph** (computed, n = 4096; Poisson model proved). A constant fraction of
     pairs needs Θ(1) edges per pair of diagonal cells, that is, about √(n/d) or more nodes per
     cell. The paired fraction is then E min(X, X')/μ for independent Poisson(μ) variables X, X'.
     This is 1 − 1/√(πμ) + o(…) for large μ, and agrees with the counts within 0.02. At g = 4
     (256 nodes per cell), 93% of the diagonals pair and 90% of the paper's saving D/12 returns.
     But 75% of all wires still join merged parts. With coarse cells a sparse graph behaves like
     the paper's clique.

3. **Theorem L (the one-level width on the lattice).** Proved for every k ≥ 2; computed, all sets
   of nodes, for k ≤ 5. Let G be the k × k lattice, and fix any pairing of its edges. Some term of
   the paper's pieces costs at least k wires on every cut A with k²/3 ≤ |A| ≤ 2k²/3. Every tree
   has such a cut, so every tree for that term has width ≥ k. Hence tdw(G) ≥ k ≥ cw(G) − 1,
   where cw(G) ≤ k + 1 (proved: row-major order) and cw = 2, 4, 4 for k = 2, 3, 4 (computed).
   * The same holds for any family of pieces that offers, for every pair, the costs
     (2, 2 − 2d₁), (2 − 2d₁, 2) and (2 − 2d₂, 2 − 2d₂) with d₁ ≤ 1/5 and 2d₂ ≤ d₁. The paper's
     count has d₁ = 1/6 and d₂ = 1/12.
   * For k ≤ 5 the minimum is exactly k also with the true flattening ranks of the pieces,
     d₁ = 0.351 and d₂ = 0.099 (computed). The proof does not cover that case.
   * For Appendix-B pieces (d₁ = 1) the same adversary certifies nothing (computed). There tdw
     lies between k/√2 and k + 1 (open).

4. **Lemma 1's bound on the lattice** (proved from Lemma 1 as stated, read: §3; computed:
   arithmetic). Let k ≥ 4, let K ≥ 2 be any integer, and cluster the lattice in any way into
   g = 3K⁸ clusters. Then the additive term 2gP/K of Lemma 1's exponent e(U + gP/K) + 2gP/K is
   at least 6.9k wires. So Lemma 1 never gives less than 2^{6.9kλ}, for any e ≥ 0. A row-by-row
   transfer method costs 2^{(k+2)λ}·poly (proved: each step touches at most k + 2 wires).

5. **Algorithm 1 as written, on the lattice** (proved from §8, Algorithm 1 and (26), (38), read;
   computed: arithmetic). For every k ≥ 3 and every choice of the level ℓ, Algorithm 1 run on the
   lattice performs at least 2^{(k+1)λ} ≥ 2^{λ·cw} operations. So it never goes below the
   one-tree barrier.

6. **Expanders** (conditional on Lemma 1 and Proposition 3; arithmetic proved and computed).
   Take a d-regular network in which every balanced cut has at least φS of its S wires. Its
   cut-based exponent is at least φSλ. With balanced clusters, Lemma 1 and Proposition 3 give an
   exponent at most (2e_ℓ(1 + 1/K_ℓ) + 4/K_ℓ)·Sλ, with e_ℓ ≤ 0.56·(11/12)^ℓ (read: §8). This is
   below φSλ for ℓ large enough, provided n ≥ 3K_ℓ⁸.
   * Sample: a random 3-regular graph with n = 600 has φ ≤ 0.119 (spectral order). So it needs
     at least 25 levels, and log₂ K₂₅ ≈ 2^103.
   * Even on cliques, (11/12)^ℓ first drops below the one-tree barrier 4/9 (read: Appendix G) at
     ℓ = 10.

   This sparse case is what the paper does: its networks come from sparsified 3-CNF (read: §6).

7. **The width.** For a pairing P, a term τ (one piece per pair) and a set A of nodes, define
   f_τ(A) in wires as the sum of:
   * 1 for each unpaired edge cut by A;
   * for each pair:
     - 0 if A does not separate its four ends;
     - 1 if A separates one end from the other three;
     - the piece's o1 or o2 cost if A cuts both wires;
     - δ if A separates {p,q} from {r,s}, cutting neither wire. Here δ = 2, the trivial count.

   Then

   **tdw(G) = min over P of max over τ of cw(f_τ),**

   where cw(f) is the least width of a tree when the edge cut is priced by f. Rewriting the pairs
   of P and contracting every term along its own best tree costs 2^{λ·tdw(G) + o(λ)}, in the
   max-cut convention of Appendix G (see Limits); the number of terms, (t+1)^{|P|}, is 2^{o(λ)}. The empty pairing gives cw(G). Properties (proved):
   * **P1.** (11/12)·cw ≤ tdw ≤ cw with the paper's pieces, and cw/√2 ≤ tdw ≤ cw with
     Appendix B's.
   * **P2.** With the paper's pieces, deleting an edge does not increase tdw. The proof fails for
     Appendix B's pieces.
   * **P3.** An end piece of Appendix B has exactly the cut function of a *rewired* pair: p–s,
     q–r or p–r, q–s. So with those pieces tdw(G) ≥ min over P of max over the 2^{|P|} rewirings
     G′ of cw(G′). The adversary may turn each crossing either way.
   * **P4.** The splits o1, o2 and {p,q}|{r,s} pairwise cross. So one tree cuts a pair in at most
     one of them. This makes the per-term cost model consistent, and it means that **one tree
     for all terms gives exactly cw(G)**. Any gain comes from letting the tree depend on the
     term. This is the counterpart of Appendix G's remark that a sum of networks contracted in
   one order is a single network, which is subject to the one-tree barrier.

   Values (computed; δ = 2; exact, because the lower and upper bounds meet; † marks values from
   `--full`):

   | graph | cw | tdw, paper's pieces | tdw, Appendix-B pieces |
   |---|---|---|---|
   | C5 | 2 | 2 | 2 |
   | K4 | 4 | 23/6 | 2 + √2 |
   | prism C3 × K2 | 4 | 23/6 | 2 + √2 |
   | K3,3 | 4 | 4 | 4 |
   | cube Q3 | 4 | 4 † | 4 † |
   | Wagner graph | 4 | 4 † | 4 † |
   | K5 | 6 | 35/6 | 4 + √2 |
   | octahedron K2,2,2 | 6 | 35/6 † | 4 + √2 † |
   | K9, only the paper's 3 × 3 pairing | 18 | between 17 1/3 and 17 2/3 | not computed |

   Where there is a gain, it is one pair's saving at the critical cut: 1/6 of a wire, or 2 − √2.
   The four graphs without gain are exactly the triangle-free ones. This is an observation on
   eight graphs, not a conjecture.

## Argument

### 3.1 Pieces and what they cost (computed, section A)

The eight-square identity R + C = 2·[x = v][y = u] holds on 8-valued blocks, where x, y, u, v
sit at the ends (a,j), (a,j'), (a',j), (a',j') (read: (12), Lemma 2). The flattening ranks
across the seven splits are:

| | {x,y}\|{u,v} (o1) | {x,u}\|{y,v} (o2) | {x,v}\|{y,u} | one end |
|---|---|---|---|---|
| R | 8 | 64 | 29 | 8 |
| C | 64 | 8 | 29 | 8 |

The pieces A_i are sums of tensor products of i blocks C and t − i blocks R. Across a split that
isolates one end, every piece has full rank 2^λ. In detail, per block over the other three ends,
RRᵀ = CCᵀ = 64·I and RCᵀ = −48·I. So A_iA_iᵀ = c·I with c = Σ C(t,i)C(i,j)C(t−i,j)·64^{t−2j}·48^{2j}
> 0 (computed for t ≤ 40).

So a cut through one wire costs exactly 1, and the model's "1" is correct. The paper's bit counts
are min(2λ, 4t + 3i) and min(2λ, 7t − 3i). The true ranks across o1 and o2 come from the spectrum
of R (Appendix H). They are 0.9006 of 2λ for the balanced piece and 0.6491 for the
piece i = t/8, the cheapest piece whose other split still has full rank asymptotically
(computed). Across {x,v}|{y,u}, A_0 = R^{⊗t} has rank 29^t,
that is 0.8097 of 2λ. At t = 2 the middle piece has rank 785, 0.8014 of 2λ (computed, `--full
diag`).

### 3.2 One level (proved; computed, section B)

Merging rows makes H internal and leaves V + D wires; merging columns leaves H + D. A pair with
piece i adds c_row(i) or c_col(i) instead of 2. In the useful range, c_row + c_col = 11/3 and
each lies in [5/3, 2]. Write X for the sum of the c_row over the D_p/2 pairs. The term then costs

min(V + (D − D_p) + X, H + (D − D_p) + 11D_p/6 − X),   with X ∈ [5D_p/6, D_p].

The adversary maximizes over X. If equalizing is possible, the value is (H + V)/2 + D − D_p/12;
otherwise it puts every pair at its full price on the cheaper side and nothing is saved. This
gives the formula of item 1.

Poisson: two diagonal cells of a rectangle receive independent, approximately Poisson(μ) numbers
of edges. A rectangle pairs 2·min of the two.

Isoperimetric bound: each merged row is a set of k²/g ≤ k²/4 nodes. It has at least 2k/√g
boundary edges, and summing over the g rows counts each joining wire twice.

### 3.3 Proof of Theorem L

**The adversary's term.** Orient horizontal edges left to right and vertical edges top to bottom.
For a pair of two parallel edges, the adversary picks the piece that costs 2 when A holds both
tails or both heads, and 2 − 2d₁ when A holds the tail of one and the head of the other
("antiparallel"). For a pair of one horizontal and one vertical edge, it picks (2 − 2d₂, 2 − 2d₂).
Diagonal splits cost δ ≥ 0, and only δ ≥ 0 is used, so the theorem does not depend on δ.

**The cost at a set A.** Let h and v be the numbers of horizontal and vertical edges cut. Let n_L
be the number of cut horizontal edges whose tail is in A, and n_R the number whose head is in A;
similarly n_T and n_B. Let ℓ, r, τ, β be the numbers of nodes of A in the left column, right
column, top row and bottom row.

*Telescoping.* Along a row, the cut edges alternate between tail-in-A and head-in-A. So
n_L − n_R = ℓ − r, and likewise n_T − n_B = τ − β (computed on all A for k ≤ 5).

*Discount.* Suppose a antiparallel horizontal pairs, b vertical ones and m mixed pairs are cut in
both wires. Then a ≤ min(n_L, n_R), b ≤ min(n_T, n_B) and m ≤ min(h − 2a, v − 2b), and the
discount is 2d₁(a + b) + 2d₂m. Lowering a by one raises the bound on m by at most 2, and since
2d₂ ≤ d₁ that does not help. So the discount is largest at a = min(n_L, n_R), b = min(n_T, n_B).
With x = |ℓ − r|, y = |τ − β| and B = h + v, this gives

f_τ(A) ≥ (1 − d₁)·B + d₁·max(x, y) + (d₁ − 2d₂)·min(x, y) ≥ (1 − d₁)·B + d₁·max(x, y),

whatever the pairing (closed form computed for k ≤ 5).

**Lemma.** For k²/3 ≤ |A| ≤ 2k²/3, we have B ≥ k and 4B + max(x, y) ≥ 5k.

The theorem follows from the lemma: f_τ(A) ≥ (1 − 5d₁)B + d₁(4B + max(x, y)) ≥ k.

*Proof of the lemma.* Call a row *full* if it lies inside A, *empty* if it is disjoint from A,
*mixed* otherwise, and *monotone* if it is mixed with exactly one cut edge; likewise for columns.
Complementing A and transposing preserve B and max(x, y).

* (α) A full row and an empty row both exist. Then every column is mixed. If the full row lies
  above the empty one, every monotone column has A at the top. With c monotone columns,
  v ≥ 2k − c and y ≥ c − (k − c). So 4B + max ≥ 7k − 2c ≥ 5k, and B ≥ v ≥ k. The same works
  for columns.
* Otherwise, up to complement and transpose, one of the following holds.
  - All rows and all columns are mixed: B ≥ 2k.
  - All rows are mixed and some column is full. The mixed columns contain the complement A^c, so
    there are at least k/3 of them, and B ≥ 4k/3.
  - (β) A full row and a full column both exist. Let there be m mixed rows and m' mixed columns.
    A^c lies in their intersection, so mm' ≥ k²/3. Say u of the mixed rows are monotone and q
    are not, so h ≥ u + 2q; likewise w, q' and v ≥ w + 2q'. Put s = q + q'.

    If s ≥ k/10, then B ≥ 2√(mm') + s ≥ (2/√3 + 0.1)k ≥ 1.25k, and we are done.

    Otherwise, a monotone row meets the full column inside A. So its part of A^c lies wholly to
    the right of that column (if A is a prefix of the row) or wholly to the left (a suffix).
    Similarly, a monotone column has its part of A^c wholly below or wholly above the full row.
    Hence each cell of A^c that lies in a monotone row and a monotone column falls in one of four
    quadrants, each fixed by a row type and a column type. Grouping the quadrants by left/right
    and by top/bottom gives

    k²/3 − sk ≤ Σ_Q a_Q b_Q ≤ min( (u + x₀)·w/2, (w + y₀)·u/2 ),

    where x₀ = |#prefix − #suffix| ≤ x + q and y₀ ≤ y + q'.

    Next, minimize 4(u + w) + max(x₀, y₀) under (u + x₀)w ≥ 2C, (w + y₀)u ≥ 2C, x₀ ≤ u and
    y₀ ≤ w. The minimum is 9√C. Take u ≤ w; the second constraint binds and forces w ≥ C/u. The
    objective is then at least 4u + 3w + 2C/u, which is at least 7u + 2C/u ≥ 9√C for u ≥ √C,
    and at least 4u + 5C/u ≥ 9√C for u ≤ √C. Equality holds at u = w = x₀ = y₀ = √C (computed:
    2·10⁵ random points).

    So 4B + max(x, y) ≥ 9√(k²/3 − sk) + 7s. This is concave in s, equals 5.196k at s = 0 and
    5.047k at s = k/10, so it is at least 5k (computed). ∎

Every tree whose leaves are the n nodes has an edge with at least n/3 leaves on each side. To
find it, walk from a leaf toward the larger side while that side has more than 2n/3 leaves
(recalled, standard). So cw(f_τ) ≥ k.

The bound is tight: a straight cut has B = k and max(x, y) = k. The rule cannot work for
d₁ > 1/2, because a vertical band then costs (1 − d₁)·2k < k. For Appendix-B pieces d₁ = 1, and
the band costs 0.

### 3.4 Lemma 1 on the lattice (proved)

Lemma 1 takes a network on [g] with parameters P and U (read: Definition 2, Lemma 1). Here P is
at least every cluster's setting length, which counts λ for each edge end in the cluster. P is
also at least every cluster's shared bits (condition (i)). There are three cases:

* Some cluster has at least k nodes (any g): P ≥ 2kλ, so 2gP/K ≥ 12K⁷k ≥ 6.9k.
* g ≤ n and every cluster has fewer than k nodes: the largest has at least n/g and at most k²/4
  nodes. So it shares at least 2√(n/g)·λ bits, and 2gP/K ≥ 4√3·K³·k ≥ 6.9k.
* g > n and every cluster has fewer than k nodes: K⁸ > k²/3. Every nonempty cluster is a
  proper subset, so it shares at least 2 wires, so 2gP/K ≥ 12K⁷ >
  12(k²/3)^{7/8} ≥ 6.9k for k ≥ 4.

### 3.5 Algorithm 1 on the lattice (proved)

Follow one branch: the all-balanced term at every level. The algorithm's cost is at least the
cost of the brute force at the bottom of that branch.

**Per level, at least 0.81 of the bits survive.** At a level the network is a K-clique on a
g × g grid. The row network keeps the V side edges, a 1/(g+1) fraction, and 11/12 of the
diagonals. The next grouping pads to a (K', L')-clique with L' ≥ (U + gP/K')/K'² − 1, where U is
twice the bits. So it keeps (1 − 1/K' − o(1)) of what is left. In total the factor is at least
(11/12)(1 − 7/64) > 0.81, since K ≥ 64.

**At the top.** One of the following holds.

* Some group has at least (k+1)/2 nodes. Then its table (26) sums over at least 2^{(k+1)λ}
  settings per query.
* Every group is smaller. Then the clique has (a) at least C(K_ℓ, 2)·λ bits, since an edge
  between groups forces L ≥ λ and padding gives every pair L bits. It also has (b) at least
  k^{1.5}·λ bits, since by isoperimetry the bits between groups total at least
  Σ√m_γ ≥ k²/√((k+1)/2).

**No level wins.** Going below (k+1)λ bits at the bottom needs both 0.81^ℓ·C(K_ℓ, 2) < k + 1
and 0.81^ℓ·k^{1.5} < k + 1. Since K_ℓ ≥ 2^{6·16^ℓ}, the first gives 10·16^ℓ < log₂(k+1), and the
second gives log₂(k+1) < 0.61ℓ + 3. Together they say 10·16^ℓ < 0.61ℓ + 3, which is false for
every ℓ ≥ 0 (computed, and checked numerically for k ≤ 2^100).

### 3.6 The width (proved; computed, sections C–E)

**Upper bound in P1.** Take the empty pairing.

**Lower bound in P1.** Take the term whose pieces are all balanced. Pointwise it costs at least
11/12 (or 1/√2) of the original cut, since 1 ≥ 11/12, 11/6 = (11/12)·2 and δ ≥ 0; and cw is
monotone and homogeneous.

**P2.** Drop the pair containing the deleted edge e, so its partner e' becomes unpaired. Every
term of G − e is dominated pointwise by a term of G, because a piece costs at least 1 on any cut
through e'. With Appendix B's end pieces a cut through both wires can cost 0, so the argument
fails there.

**P3.** Check the pair costs on all 16 subsets of the four ends (computed, section D). The end
piece (2, 0) with δ = 2 equals the cut function of the edges p–s and q–r, and (0, 2) equals that
of p–r and q–s.

**P4.** Fix a tree. For each pair, choose the piece that costs 2 in the one orientation the tree
realizes. Then f_τ ≥ f_G on every edge of the tree.

**How the table is computed.**
* Lower bound: the adversary is restricted to the three pieces (5/3, 2), (11/6, 11/6), (2, 5/3).
* Upper bound: every piece in a half-range is replaced by the coordinatewise maximum over that
  half-range, (11/6, 2) or (2, 11/6). Pieces outside the range are dominated by these.
* Carving width is computed by a subset DP, tested against listing all trees.
* When the two bounds meet, the value is exact.

Two more checks:
* Cube: for every pairing, the adversary of 3.3 makes every cut with 3 to 5 nodes on each side
  cost at least 4. This uses only δ ≥ 0.
* 39 random networks on 5 or 6 nodes: the P1 lower bound, the balanced-term domination and P2
  hold.

## Limits

* **Counts, not ranks.** All widths use the paper's bit counts and δ = 2 for the split that cuts
  neither wire. The true ranks are lower (3.1).
  - With true ranks, the table's values can only go down.
  - Theorem L and the cube bound for the paper's pieces use only δ ≥ 0, so they stand.
  - "No gain" for Appendix-B pieces on the cube and the Wagner graph depends on δ = 2. The
    simple adversary gives 0 there.
* **Max-cut convention.** I price a tree by its largest cut, as Appendix G does. Executing a
  contraction can cost up to 1.5 times that exponent, because each merge touches the wires of
  three cuts.
* **One level only.** tdw is one level. The paper's real gain comes from iterating, through
  Lemma 1's padding to a clique, and that step prices total bits rather than cuts; this is why
  it loses on lattices and wins on expanders. A multi-level width that keeps the structure would
  need rewriting rules for the 4-ary pieces of the terms. I did not define one.
* **Lattice, Appendix-B pieces:** tdw lies between k/√2 and k + 1. Undecided.
* **Lattice, true ranks:** checked only for k ≤ 5.
* **Exact values** were computed only on graphs with at most 8 nodes and 12 edges. K9 was tried
  only with the paper's pairing.
* **Algorithm 1 as written:** one case of item 5 uses the table sum (26) as written, which
  enumerates all settings of a group. An implementation that evaluates the tables more cleverly
  is not covered by that case.
* **Expanders:** item 6 is conditional on the paper, and it needs n ≥ 3K_ℓ⁸ with K_ℓ doubly
  exponential in ℓ.
* **Related, recalled.** The Kauffman bracket writes a knot crossing as the sum of its two
  smoothings, which are the two rewirings of P3. For the swap of two λ-bit wires no such two-term
  identity exists (proved): at x = v = 0, y = u = 1 the swap is 1 and both rewirings vanish. This
  is why the paper's identity needs a range of pieces between the two rewirings.
* **Dias and Lima** (arXiv:2611.00517, searched: abstract only) show the same blindness to
  structure for a form of OpenAI's interpolation scheme. Its cost is 2^{Ω(√tw)}, and
  2^{Ω(n^{1/3})} even on path formulas that dynamic programming counts in polynomial time.

## Searches (novelty)

No definition of a width with a separate tree per term after rewriting crossings was found in the
searches I ran:

1. "tensor network contraction signed sum of networks different contraction orders beat
   branchwidth lower bound"
2. "width parameter crossing two equality constraints rewiring "carving width" eight-square
   identity sparse graphs"
3. "Kauffman bracket smoothing crossings reduce treewidth contraction complexity state sum each
   term different decomposition"
4. ""signed sum" OR "linear combination" of tensor networks below treewidth "contraction" lower
   bound Austrin Kaski Kubjas tensor network complexity extension"
5. The arXiv abstract page of 2611.00517.

The nearest results, seen only in search summaries:
* Markov–Shi: contraction complexity is the treewidth of the line graph.
* Ellenberg–Newman–Sawin–Shi (arXiv:1303.7179): the Kauffman bracket in 2^{O(√n)} via tangles.
* arXiv:2609.39556: decoding by rank-decomposition DP beyond treewidth.
* Chen–Jiang–Hangleiter–Schuch (arXiv:2404.19023): sign problem in tensor-network contraction.

All of these use one decomposition for the whole sum.

## Reproduce

From the workspace root (13 s, one core, under 1 GB):

    .venv/bin/python -B complexity/galactic-hints/followups/two-direction-width/check.py

Sections A–G print one or two lines each and the script ends with `ALL PASS`. Optional slow
runs, one core each: `--full octahedron` (12 s), `--full wagner` (3.5 min) and `--full cube`
(3.5 min), each under 100 MB; `--full diag` (about 1 min, under 1 GB; the ranks 841 and 785).

## Sources

* Anthropic, "A 2^o(n) time algorithm for 3-SAT", eth/paper.pdf in github.com/anthropics/formal-math
  (read: Definitions 2–3, Lemmas 1–2, Proposition 3, §§6, 8, Appendices B, G, H).
* F. Dias, Y. Lima, "Limits and Constants of OpenAI's Claimed ETH Refutation", arXiv:2611.00517
  (abstract).
* P. Austrin, P. Kaski, K. Kubjas, "Tensor network complexity of multilinear maps" (2022), as
  summarized in Appendix G of the ETH paper (not opened).
* B. Bollobás, I. Leader, the edge-isoperimetric inequality in the grid (recalled).
