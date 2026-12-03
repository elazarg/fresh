# Coded external-memory sorting: an update and an oblivious corollary

Research date: 2026-12-01. This note distinguishes a newly found published update from a deduction made here. The deduction is conditional on the correctness of the cited preprints; their full proofs and Lean developments were not independently verified.

## 1. The published exponent is now almost 1/2

Baochun Li, Zongpeng Li, and Sirui Liu, **Undirected Multiple-Unicast Network Coding and Faster External-Memory Integer Sorting**, arXiv:2610.20079v4, 25 November 2026, Appendix E, replaces the original tiny saving by every fixed `0 < ε < 1/2`:

\[
Q(N,M,B)=O_\varepsilon\left(\frac NB\left[1+
\frac{\log N}{(\log(M/B))^{1-\varepsilon}(\log M)^\varepsilon}
\right]\right),\qquad 2B\le M\le N.
\]

In particular, with `M=2B` and `N=B²`, Corollary E.1 gives

\[
Q=O_\delta\bigl(B(\log B)^{1/2+\delta}\bigr)
\]

for every fixed `0<δ<1/2`. The proof substitutes the November 24 OpenAI address-field interchange algorithm into the existing sorting reduction. The formal-verification statement in the introduction explicitly covers the original `ε=1.5×10⁻⁵`; it does not claim the improved Appendix E bound was included.

Primary manuscript, read in full relevant sections: https://borowiecki.dev/pdf/2610.20079 (authors' manuscript mirror). Canonical identity: https://arxiv.org/abs/2610.20079v4. Relevant locations: introduction pp. 2–3; Lemma 6.1 and its proof pp. 21–26; Section 7 pp. 26–29; Appendix A pp. 33–37; Appendix E pp. 40–42.

## 2. Deduction: data-oblivious sorting when memory is a fixed power of input size

### Statement

Fix `c>1` and `0<δ<1/2`. For `2B≤M≤N≤M^c`, there is a deterministic external-memory algorithm sorting `N` records of `O(log N)` bits whose entire sequence of disk block addresses and read/write operations depends only on the public dimensions, not on the input values. Its I/O complexity is

\[
\boxed{\quad
O_{c,\delta}\left(\frac NB\left[1+
\left(\frac{\log M}{\log(M/B)}\right)^{1/2+\delta}
\right]\right).
\quad}
\]

It uses at most `M` private words and polynomial disk space. This is a corollary of the existing coded-interchange and Columnsort constructions, with a small modification to their control flow. I did not locate this explicit corollary in the papers or focused searches. That is not a claim of research priority.

For the benchmark `M=2B, N=B²`, this yields data-oblivious sorting in `Oδ(B(log B)^(1/2+δ))` I/Os. Thus the statement that no improved oblivious sorting algorithm exists needs a model qualification: a restricted external-memory version already follows. This does not settle the usual small-private-memory/word-RAM version or sorting-circuit size.

The bound is an asymptotic improvement over comparison sorting, for example, when `N≥M^(1+η)` for a fixed `η>0` and `log M/log(M/B)→∞`. If `B=M^β` for a fixed `β<1`, that ratio is constant, so this theorem promises no growing-factor gain. It is chiefly useful when memory holds relatively few blocks, such as `M/B=O(1)`.

### Why the paper's whole algorithm cannot simply be declared oblivious

The literal proof of Lemma 7.2 splits a constant-factor boundary range into subarrays, sorts them, and performs two-way merges. A standard merge reads its two inputs according to their values. Appendix A.3 repeats this device when adjusting memory parameters. Section 8 also uses a value-dependent outer radix partition. Consequently the published full algorithm is not data-oblivious just because its main permutations are fixed.

The modification is to use recursive Columnsort throughout the polynomial-memory range, including those constant-factor boundary cases. A few more fixed recursion levels replace the merges. No outer radix partition is needed.

### Proof

Let `α=1/2+δ` and `a=log(M/B)`. The improved interchange routine in Appendix E swaps two public address fields of width `u` in an array of bit volume `V` for

\[
O_\delta\left(1+\frac{V}{Bw}\left[1+(u/a)^\alpha\right]\right)
\]

I/Os, where `w=Θ(log N)`. Its dimensions, temporary-stream sizes, and schedule are public; the justification for this property is given separately below.

Reserve a fixed fraction of memory for sorting a leaf column and the rest for buffering and control. For a subproblem of `z` records too large for this reserved memory, set

\[
t=\lceil(\log_2 z)/4\rceil,\quad s=2^t,\quad r=s^3.
\]

Append public `+∞` padding to reach `rs=2^(4t)<16z` records. Perform the eight-step Columnsort reduction of Proposition 7.1, recursively handling every column sort. The even steps use six public address-field interchanges and a constant number of sequential scans. The padding tags and their counts are public. Every odd-step column has size

\[
r<8z^{3/4}.
\]

After `d` levels, the maximum subproblem size is at most

\[
2^{12}N^{(3/4)^d}.
\]

Choose a constant depth bound `D` with `c(3/4)^D≤1/2`, for example `D=ceil(log_(4/3)(2c))`. Since `N≤M^c`, the displayed size is at most `4096√M` and therefore fits into the reserved fraction of memory for all sufficiently large `M`. The remaining bounded `M` range also has bounded `N`, because `c` is fixed; a fixed oblivious sorting schedule handles it with a constant absorbed into the bound.

One expanded node has `4s+1` child columns across its four sorting rounds. Their total record volume is at most `5rs<80z`. The total processed volume over at most `D` levels is consequently `O_c(N)`. Every interchange width is `O(log N)=O_c(log M)`. Summing the interchange and scan costs proves the claimed bound.

There is a buffering detail: individual leaf columns can be smaller than one disk block. Charge a complete round of consecutive in-memory column sorts as one buffered scan, as in the proof of Lemma 7.2. This avoids a separate startup I/O for each tiny column. Expanded recursive children have size above the reserved memory threshold, so their startup costs are absorbed by their volume costs.

Obliviousness follows by induction. A leaf scans a publicly specified interval in and out of memory; any data-dependent computation stays inside private memory. An internal node has a public matrix shape, padding count, list of child calls, and permutation schedule. No input value affects any disk address. Appendix A.2's recursion suspension and A.3's fixed-factor logical-block simulation preserve this property; the latter can be used directly without its data-dependent merge workaround. The original polynomial-space argument survives because Columnsort adds only a constant number of levels and a constant volume factor for fixed `c`.

### Why the improved address-interchange primitive also has a public trace

For the original primitive, Li–Li–Liu explicitly say at the end of the Lemma 6.1 proof (p. 26) that read/write positions are determined by dimensions independently of stored values.

For the improved primitive, I inspected OpenAI, **The logarithmic exponent of integer multiplication on tapes**, November 24 2026, Sections 2.1–2.5, not merely its theorem statement:

- Stream copying, splitting, merging, and lower-triangular address changes depend on the public address counters (§2.1).
- The rectangle decomposition, scalar matrices, bases, and endpoint instructions are fixed (§§2.2–2.4).
- The spectral repair table is selected by the sign pattern of the address, not by the symbols stored at those addresses (§2.4).
- Scalar operations are fixed finite tables. They can change symbols without changing scan locations.
- The recursive subdivision, batching, padding, and suspension depend only on the current dimensions (§2.5).

Thus all scan movements can be fixed from the public shape. Appendix E's block-window simulation and public-width cutoff preserve the property. This is an inference from the construction; neither Theorem 2.1 nor Corollary E.1 explicitly states an obliviousness theorem.

Primary source: https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/build/main.tex . Readable manuscript mirror: https://mathcommunity.github.io/oai-math-revised/papers/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/paper.pdf .

### Immediate applications of this deduction

For constant-word payloads, the same bound gives **oblivious arbitrary permutation**: attach each record's destination index and sort by that index. It gives **stable sorting** by sorting `(key, original_index, payload)`, and **stable binary compaction** by using a one-bit key and the original index. The tags add only `O(log N)` bits. These are standard reductions, not independent new techniques. They inherit the same polynomial-memory restriction.

The guaranteed privacy here is an input-independent disk access trace. An encrypted-storage implementation would additionally need ordinary encryption of the intermediate blocks; that security claim is separate from the combinatorial I/O statement.

### A concrete obstruction to extending this proof to tiny memory

When `c=log N/log M` grows with `N`, the constant-depth argument fails. Even in an idealized unpadded execution, Columnsort performs four sorting rounds per level while reducing the log of each subproblem's size by a factor `3/4`. Its depth is about

\[
d=\log_{4/3}(\log N/\log M),
\]

and repeated sorting inflates processed volume by roughly

\[
4^d=(\log N/\log M)^{\log_{4/3}4},
\qquad \log_{4/3}4\approx4.819.
\]

Padding only worsens this naive analysis. This is an obstruction to this direct recursive construction, not a lower bound for oblivious sorting itself. It explains why the restricted corollary does not supply sub-`N log N` word-RAM oblivious sorting or a smaller Boolean sorting circuit. Local work is free in the I/O model; turning each private-memory leaf into a circuit also incurs the cost of its internal sorting.

## 3. Additional findings and limits

### A recent independent result about oblivious communication

Qi Dong, Yilei Wang, and Ke Yi, **Communication-Oblivious Permutation and Sorting**, arXiv:2610.39922v1, 29 October 2026, proves tight leading communication `(2−2/p)n±o(n)` for permutation and sorting in a BSP model with `p=o(n^(1/3))`; upper bounds use constant rounds and balanced per-processor load. Unstable binary sorting has a strictly smaller coefficient determined by an LP. The paper explicitly models communicated items as indivisible; it is not a coded-sorting consequence and its lower bound is not a lower bound for arbitrary encoding.

Primary manuscript read: https://borowiecki.dev/pdf/2610.39922 . Canonical identity: https://arxiv.org/abs/2610.39922 . Important portions: §2 model, §3 Theorem 3.1 and the fractional-routing relaxation.

### What the 182-vertex gap does and does not automatically yield

Braverman–He prove the F9 code with 182 vertices, 157 independent sessions, coding rate at least one and fractional-routing rate at most 147/157. Braverman–Garg–Schvartzman (ITCS 2017) amplifies any strict finite gap to an infinite family with a positive power of `log |G|` advantage. Its graph product multiplies gaps but also enlarges the graph. This is not by itself an external-memory sorting reduction: one still needs a fixed computation whose transfers admit the special address-interchange embedding. Li–Li–Liu's own finite gadget is different and had a much smaller local numerical gap; the structured embedding, not merely the raw gap ratio, makes it useful for sorting.

Primary sources read:

- https://borowiecki.dev/pdf/2610.10108 , Braverman–He, 7 October 2026, especially introduction and protocol definitions.
- https://drops.dagstuhl.de/storage/00lipics/lipics-vol067-itcs2017/LIPIcs.ITCS.2017.18/LIPIcs.ITCS.2017.18.pdf , Braverman–Garg–Schvartzman, Theorems 1–2 and the graph-product construction outline.

The advantage also does not remove cut constraints. Every coding rate still obeys cut bounds. In networks where cut constraints already characterize feasible multicommodity flows (in particular, trees), coding cannot improve the rate. A claim that every indivisibility-based lower bound must fail would therefore be too strong.

### Novelty and verification status

- **Published update:** v4's Appendix E exponent improvement is already a theorem in the source, not a discovery here.
- **Derived here:** the explicit polynomial-memory data-oblivious sorting corollary, with a proof addressing the published data-dependent merge edge cases. Its ingredients are established in the cited constructions. Focused searches found no explicit prior statement; priority is unestablished.
- **Standard transfers:** oblivious permutation, stability, compaction by tagged sorting.
- **Unresolved by this argument:** arbitrary-memory oblivious sorting, sorting circuit size, cache-obliviousness, and practical crossover constants.

No end-to-end coded sorter was implemented. The new result is a proof-level reduction, not an experimental claim. The existing deep interchange construction has been inspected sufficiently to identify public versus data-dependent control, but its full algebraic correctness was not reverified.
