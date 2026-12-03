# What the ordinary prefix-table string matcher reports under arbitrary comparisons

Knuth–Morris–Pratt string search saves work by reusing a matched suffix as a matched prefix. Under an arbitrary letter test, the reused letters acquire a precise meaning. Draw an arrow between pattern letters whenever preprocessing treats the first as matching the second. A text letter can appear under a given pattern letter in a reported occurrence exactly when it would truly match some pattern letter reachable by arrows. This is a statement about a single aligned position over all patterns and texts. There is a separate exact test for a particular pattern below.

## Specify the two comparisons

Use a nonempty pattern of length $m$, finite pattern and text alphabets, and two fixed predicates. Pattern letter $a$ accepts a set $S_a$ of text letters. During pattern preprocessing the test between an earlier prefix letter $a$ and a later pattern letter $b$ is $C(a,b)$. A true occurrence is a window in which each text letter belongs to the corresponding $S_a$.

Use the ordinary, unoptimized prefix-function implementation, often taught as KMP and called Morris–Pratt in the strict-border terminology. Starting with $\pi[0]=0$, compute $\pi[i]$ by trying $q=\pi[i-1]$, repeatedly falling back to $\pi[q-1]$ while $q>0$ and $C(p_q,p_i)$ fails, then adding one to $q$ if $C(p_q,p_i)$ holds. At search time the same loop uses membership in $S_{p_q}$. Report every full match, including overlapping ones, and reset $q$ to $\pi[m-1]$ after each report. The usual linear comparison bound still holds since a fallback decreases $q$ and each read increases it by at most one. [Knuth, Morris and Pratt](https://doi.org/10.1137/0206024) · [Distinction between the ordinary and optimized failure tables](https://doi.org/10.1007/s00224-013-9522-8)

Call a letter live if $S_a$ is nonempty. Any pattern containing a dead letter has no real or reported occurrence. To reach a full match the prefix length must first cross the position of that letter, which requires an actual successful text comparison there. We can therefore restrict the following graph to live letters.

## The best possible coordinatewise meaning

Draw $a\to b$ for $C(a,b)$ on live letters. For each $a$, define $U_a$ as the union of $S_b$ over letters $b$ reachable from $a$, including $a$ itself.

**Envelope theorem.** Every reported occurrence aligns each $a$ with a text letter in $U_a$. Conversely, for every $x\in U_a$ there is a pattern beginning with $a$ and a text on which the algorithm reports a window consisting solely of copies of $x$. Thus shrinking any one of these sets invalidates the guarantee.

For the upper bound, $a\to b$ implies $U_b\subseteq U_a$. Every constructed failure link therefore certifies positionwise containment of the suffix's sets in the prefix's sets. To see this during preprocessing, a fresh successful comparison adds one containment. A fallback composes the containments already certified for the current suffix and for the shorter prefix. This is an induction on the table construction, including its internal loop. During the scan a fresh match puts the text letter in $S_a\subseteq U_a$, and a fallback preserves membership by the same inclusions.

For attainment, choose a path $a=a_0\to a_1\to\cdots\to a_k=b$ with $x\in S_b$, and use the path as the pattern. Every prefix of positive length has a computed failure link exactly one shorter, because every consecutive pair passes preprocessing. Feed one genuinely matching copy ending in $x$, then append $k$ more copies of $x$. Each new $x$ completes another reported occurrence. The last is $x^{k+1}$.

In the common model of a single reflexive symmetric comparison on pattern and text, the sets $U_a$ are the graph's connected components. Even the three-letter path $a\sim b\sim c$, $a\not\sim c$, can give a report wrong at every position except the last. For pattern $a^{m-1}b$, feed $a^{m-1}c$ and then $m-1$ more copies of $c$. The final report is $c^m$. The last position of every report was freshly compared, so $m-1$ is the sharp Hamming-error bound.

The same graph gives poor recall on a constant stream. For pattern $a^{m-1}c$ and text $b^n$, every length-$m$ window is a real occurrence. The final preprocessing link is zero because $a$ and $c$ do not match, so the algorithm reports only every $m$th endpoint. The fraction reported tends to $1/m$.

## Which alphabets preserve all answers?

**Universal soundness.** All reports are real, for every pattern and text, exactly when every edge $a\to b$ of the live graph satisfies $S_b\subseteq S_a$. This is equivalent to $U_a=S_a$ for every live $a$. If one edge violates inclusion, take pattern $ab$ and text $uxw$ with $u\in S_a$, $x\in S_b\setminus S_a$ and $w\in S_b$. Its second report is spurious.

**Universal exactness.** Every real occurrence is reported and every report is real, for every pattern and text, exactly when the nonempty sets $S_a$ are pairwise equal or disjoint and, on live letters, $C(a,b)$ holds exactly when $S_a=S_b$.

For necessity, universal soundness supplies the edge inclusion. If $S_a$ and $S_b$ share a letter $x$ but $C(a,b)$ fails, the same pattern $ab$ in the text $uxw$, with $u\in S_a$ and $w\in S_b$, has two real occurrences. After reporting the first, the search resets to zero and misses the second. Applying this test in both orders forces equal supports for every overlapping pair. Disjoint live supports cannot have an edge by soundness. Conversely, replace each live pattern letter by its support class and each text letter by its unique such class, or by an unused symbol if it belongs to none. Both comparisons become ordinary equality. The classical correctness theorem applies. Every failure of universal exactness has a two-letter pattern and three-letter text witness. These lengths are also minimal.

The support condition is called *difunctionality* in relation algebra. The bipartite relation between pattern and text letters is a union of rectangles with disjoint projections on both sides. The preprocessing rule is then forced on all live symbols. [Backhouse and Oliveira on difunctional relations](https://people.cs.nott.ac.uk/psarb2/MPC/OnDifunctions.pdf)

**One reflexive predicate.** When pattern and text use the same reflexive relation, universal soundness is precisely transitivity. Universal completeness alone already forces an equivalence relation. Indeed $aCb$ makes $b$ a shared accepted text letter by reflexivity, so the missed-occurrence test in reverse forces $bCa$. Once symmetry holds, the same test forces transitivity along each path of length two. In particular a non-symmetric preorder guarantees sound reports but can skip overlaps.

For a single shared predicate with no axioms, one can count every safe alphabet. Choose $k$ live letters among $n$ and partition them into $t$ classes. Each nonlive letter, used as text, is accepted by one class or by none. Writing $\left\{ {k\atop t}\right\}$ for the number of set partitions into $t$ blocks, the count is
$$
\sum_{k=0}^n\binom nk\sum_{t=0}^k\left\{ {k\atop t}\right\}(t+1)^{n-k}.
$$
This gives 2, 7, 33 and 186 universally exact predicates on one through four labeled letters.

## Exact audit for one fixed pattern

**Sharp finite witness.** If a length-$m$ pattern ever gives a spurious report, or ever misses an occurrence, there is an example of the same error on a text of length at most $2m-1$. This bound is attained separately for each type of error, for every $m\ge2$, even with one reflexive symmetric predicate.

An erroneous endpoint must have at least $m$ letters behind it, including itself. Keep those final $m$ letters. Immediately before them the matcher occupied a state $q\in\{0,\ldots,m-1\}$. Any reachable such state has an access word of length $q$ by feeding a genuinely matching copy of that pattern prefix. Its letters are live because a successful comparison was necessary for the original run to cross each of the first $q$ positions. Replacing the earlier text by this access word preserves the final report and the true final window.

This gives an exact polynomial-time test under arbitrary predicates. Construct the transition and reporting table on states $0,\ldots,m-1$. Begin with all reachable states, then advance for $m$ layers over every possible text letter, recording just the matcher state and whether the new window has matched its pattern positions so far. At the last step compare the emitted flag to the window flag. The table and decision take $O(m^2 |\Sigma_{text}|)$ time in total and $O(m|\Sigma_{text}|)$ working space. The transition rows can reuse their already computed fallback row. The reference checker stores witness words explicitly for readability.

For sharpness take $p=a\,u_2\cdots u_{m-1}\,b$, with distinct internal symbols each matching itself alone. Give all symbols loops. To realize the missed-occurrence bound add just the undirected edges $a$–$c$ and $c$–$b$. Two real copies can share $c$ at the join. The matcher resets to zero after the first and misses the second. Every proper fallback throughout this pattern is zero, including at a full match. Before reaching the last pattern position, a character accepted by the first symbol can only be consumed at the first position or retried there on failure. A missed occurrence must therefore begin on the last character of an earlier report, at position at least $m$. Its ending position is at least $2m-1$. For a spurious report instead use just $a$–$b$ and $b$–$c$. The only positive failure link is the one after a full report, which retains length one. A true copy ending in $c$, followed by $u_2\cdots u_{m-1}b$, yields the first possible false report at $2m-1$.

## Checks and prior work

The [checker](check_strings.py) compares the layered audit with literal enumeration, for each pattern of length one through three, under all 512 shared three-letter predicates and all 256 independent two-pattern/two-text predicate pairs. Of these, respectively 33 and 69 give universal exactness. For every predicate, actual aligned pairs attained in these finite searches give precisely the predicted reachability envelope. The checker also computes shortest errors on the extremal families through $m=14$. Run `python3 -B complexity/algorithm-first/off-contract/check_strings.py`.

Nontransitive indeterminate-letter matching and the failure of ordinary borders are established. Published modified KMP algorithms use additional information to choose shifts. The closely related relation-algebra characterization of difunctionality is also classical. The scope here is the behavior of the unchanged ordinary prefix-table routine, its sharp alignment envelope, its all-pattern contract, and the finite witness for checking an individual pattern. Historical priority for those exact formulations is unresolved. [Dehghani, Mhaskar and Smyth, *Practical KMP/BM Style Pattern-Matching on Indeterminate Strings*](https://arxiv.org/abs/2204.08331)
