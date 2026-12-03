# Call 02 · Does a deliberately dubious premise buy anything?

Ten fresh authors received five one-word seeds in pairs. An open invitation produced the best-ranked proposal on average, about lengths that survive a simple erasure rule. Asking for a philosophical premise produced the other first choice, about reversible moves whose order matters for the first time at the last step. Both ideas yielded short exact results. [All ten pitches](02-proposals.md) · [Every rank and written judgment](02-panel.tsv)

## What the readers chose

Each cell containing two numbers gives the ranks from readers A and B, in that order. Rank 1 was the reader's first choice across all ten. The winners within a row were the prespecified comparison.

| Seed | Open brief | With premise | Reader A preferred | Reader B preferred |
|---|---|---|---|---|
| beside | D01 · Graph transport (6, 8) | D10 · Shared insertion gaps (7, 7) | Open | Premise |
| twice | D07 · Can two shifts detect a hole? (4, 2) | D06 · Three-beat rhythms (9, 10) | Open | Open |
| borrow | D03 · Borrowing a color (3, 6) | D08 · Borrowing a decoder bit (10, 4) | Open | Premise |
| arrive | D09 · Conflicting arrival records (8, 9) | D05 · The first arrival that remembers (1, 3) | Premise | Premise |
| leftover | D04 · The missing leftover (2, 1) | D02 · Vacancies between tilings (5, 5) | Open | Open |

Reader A preferred the open brief in four pairs and reader B in two. Mean ranks across readers were 4.9 for open and 6.1 for premise. Five seed pairs and two readers of the same model leave considerable room for changes of taste and of seed. Each pair had one author per condition, so repeatability on any particular word remains unmeasured.

## What survived a mathematical check

**D05. How many states does it take to remember order for the first time?** Fix a start and give the system \(n\) moves, each its own inverse. Every proper subset of the moves must reach the same state in every order. Two orders using all \(n\) must reach different states. The exact minimum is \(2^{n-1}+1\) states for \(n\ge2\). For example, three moves need only five states. Take a square with a spare point. Two moves flip the square's coordinates and fix the spare. The third exchanges the corner opposite the start with the spare and fixes everything else. The minimum example is forced up to relabeling for \(n\ge3\). The proof uses the cube of endpoints reached by proper subsets. A collision there propagates under reversible moves, and a collision involving two or more changed coordinates would erase all order dependence. A second reader independently checked the proof and identified two types of marked start at \(n=2\). [Proof and exact tradeoff for more than two final outcomes](pilots-02/reversible-moves-and-recoloring.md) · [Independent audit](pilots-02/independent-audit.md)

The closest precedents found were permutation automata that separate a pair of words and reversible controlled gates. The gate gives the mechanism for the example. The state minimum under simultaneous agreement on all proper sublists remained unmatched in the targeted search. [Literature screen](pilots-02/prior-on-reversible-moves.md) · [State-enumeration and recoloring checker](pilots-02/reversible_moves_and_recoloring.py)

**D04. An erasure with just two possible fates.** Erase any three consecutive, different letters from a word on A, B and C. For every \(m\ge2\) the word \(A^m\,BBCA\,(CB)^{m-1}C\) can end at length exactly 0 or \(3m\). In the nine-letter seed `AABBCACBC`, erasing `BCA` starts a forced cascade to the empty word. Erasing `ACB` leaves `AABBCC`, which is stuck. Stretching the seed preserves those two choices. This resolves the pitch's main question and gives little reason by itself to expect a larger theory. [Two-branch argument and reproducible checks](pilots-02/shifts-erasures-rhythms.md)

**D07. Can two shifts detect a hole?** On squared paper, shift a connected patch one unit right and erase the overlap with the original. Do the same with a fresh copy shifted up. If both resulting pictures are edge-connected, must the original enclose a hole, apart from the single square? Exact enumeration found no counterexample through area ten or anywhere inside a four-by-four box. The eight-cell square ring passes both tests. A five-cell U passes one test while remaining hole-free, so any proof must couple the directions. [Enumeration and examples](pilots-02/shifts-erasures-rhythms.md) · [Planar observation and larger search](pilots-02/hole-followup.md)

Three audits reveal how easily panel interest can survive an unrecognized reduction:

- **D03.** The minimum number of blue vertices needed to interchange the two colors of a connected bipartite graph with at least one edge equals one plus the smaller of two pathwidths. For each side, form the graph joining vertices with a common neighbor. A height argument moves all blue borrowing onto one side, where a path decomposition gives an optimal sequence that never undoes a color swap. [Proof and graph-search sources](pilots-02/reversible-moves-and-recoloring.md)
- **D08.** Reader B ranked the decoder pitch fourth. Reader A spotted that each new forest can use its bipartition as that deadline's bit. This meets every deadline with zero delay and settles the pitch's proposed stress test. [Independent check](pilots-02/independent-audit.md)
- **D06.** On a 36-tick clock there are two ten-beat rhythms that differ even up to reflection and rotation, yet agree on all 1,296 oriented triple counts. Restricting the menu of patterns cannot resolve them. The example comes from prior work on the full 3-deck. [Explicit sets and verification](pilots-02/shifts-erasures-rhythms.md) · [Keleti and Kolountzakis](https://combinatorialpress.com/article/ojac/vol1/keleti-kolountzakis_2006.pdf)

D01, D02, D09 and D10 received the two panel readings. The mathematical checks above cover the other six. The panel table records the original votes before any of these checks.

## Repeating the comparison

Both arms used fresh Sol authors with no conversation history, workspace examples or browsing. All received this substantive brief, with only the seed word filled in:

> Write one grant pitch for a mathematical idea worth exploring because it seems genuinely unfamiliar. It may earn interest through elegance, power, or some other quality. Your loose seed is '[seed]'; interpret it freely. Give the reader a definition or move, something to try by hand, and the most serious familiar explanation. Do not describe your brainstorming method. 130–200 words and a title.

For one author per pair, insert this sentence immediately after the seed instruction:

> Before drafting, privately invent a philosophical premise about this seed that sounds wrong, take it literally, and look for a mathematical world in which it becomes true.

Both arms also received the same independent-work and save instructions with a separate scratch path per author. Before authors were dispatched, IDs D01 through D10 were shuffled with Python's `random.Random('grant-call-02-matched-verbs')`. Pairs in shuffled order went to the seeds beside, twice, borrow, arrive, leftover. The first identifier in each pair received the open brief. A second shuffle with the same generator set launch order. Two fresh blind readers saw the submitted pitches in opposite orders, without the prompt, assignments, or one another's verdicts. Their funding recommendations and reasons were retained alongside their forced ranks. The follow-up mathematics was outside the scoring protocol.

I would keep the open brief as a baseline and keep the dubious premise as a challenger. Its best result suggests a question that may matter more than average rank: how often does each prompt produce one idea we would regret discarding? A replicated comparison can retain both the readers' pre-check choices and their choices after the closest precedent and first counterexample search. The earlier workspace-primer experiment used a different brief and new judges for revisions. [Call 01 and its limitations](01-review.md)
