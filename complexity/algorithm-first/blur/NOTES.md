# What survives a blurred address?

Take a word of length \(n\) over a finite alphabet. On a query at \(i\), an adversary may return any symbol within distance \(r\) of \(i\), clipped at the two ends. It may choose anew on every query. An exact statistic must be correct for every possible answer sequence. We also treat the literal “\(i\pm1\)” rule, which excludes the queried cell. The difference matters at the boundary.

**Classification for closed windows.** Suppose \(r\ge1\) and every maximal constant run has length at least \(L\). For \(n\ge2L\) the following table gives the *most informative* exactly computable statistic. Every other exact answer factors through it.

| Minimum run length | Information preserved |
|---|---|
| \(L\le r\) | Only constants |
| \(r<L\le2r\) | The ordered pair of endpoint symbols |
| \(L\ge2r+1\) | The word obtained by writing each run's symbol once |

For \(L\le n<2L\), only constant words meet the promise and one read identifies their symbol. Thus even a very long sequence of repeated queries cannot generally determine a run length. What becomes recoverable at the second threshold is the *order* of all its runs.

**Proof of maximality.** Join two promised words if their sets of possible answers intersect at every address. An adversary can give both words the same full transcript by selecting a common answer at each address. Thus every exact answer is constant on connected components. Conversely a single sweep identifies the component, since any two candidates compatible with the sweep are joined.

Moving a run boundary by one cell preserves the component, whenever the run lengths stay legal. At every address an unchanged cell is available. All run-length vectors for a fixed sequence of symbols communicate via these moves: move excess length to the first run one unit at a time through its neighbors. This gives the upper bound on surviving information in the last row.

If \(L\le2r\), shrink an interior run to length \(L\) and recolor it to match its predecessor. A window touching an endpoint has access to that unchanged endpoint, and a full window has more cells than the altered interval. This deletes interior runs until just the two endpoint symbols remain (or a single run when they coincide). For \(L>r\), reads at the endpoints return precisely those symbols. For \(L\le r\), an endpoint run of length \(L\) can itself be recolored using the same argument since a window centered at the endpoint reaches beyond that run. Any two constant words then communicate via a two-run word, which exists since \(n\ge2L\).

**An explicit decoder.** For \(L\ge2r+1\), put \(s=L-2r\). Query addresses \(1,1+s,1+2s,\ldots\) in order. Keep the first response. Subsequently keep the first new symbol different from the most recently kept symbol whose queried address is at least \(2r+1\) beyond the last kept address. Return the kept symbols.

Every run starting at \(a\) has a witness on the grid between \(a+r\) and \(a+r+s-1\), where the whole window is inside the run. Designate the first grid point in this interval. Consecutive witnesses are at least \(L-s+1=2r+1\) apart. The greedy rule keeps each run's label no later than its witness. Indeed, all kept windows are strictly ordered and disjoint, so a new symbol cannot come from an earlier run. By the witness for the next run a change is eligible and forced. No answer up to that witness can come from a later run, since the window's right edge is at most the next run's start plus \(L-1\). Induction proves recovery, with at most \(\lceil n/s\rceil\) queries.

For comparison with any adaptive decoder, challenge the all-constant input with a single interior run of a second symbol of length \(L\). There are \(n-3L+1\) possible starts when \(n\ge3L\). On a transcript of constant replies, one query can rule out at most \(s\) starts, those for which its entire window lies inside the altered run. At least \(\lceil(n-3L+1)/s\rceil\) queries are necessary. Near the threshold a linear scan really is necessary for arbitrary run patterns. On a promised monotone binary threshold the exact transition index still has indistinguishable neighbors.

**Nearest neighbor with the queried cell excluded.** For \(r=1\), \(n\ge3\), and \(L=1\), the maximal exact statistic is \((x_2,x_{n-1})\). The endpoint queries read these cells verbatim. Every other cell can be changed separately without losing a common answer to any query. For \(L\ge2\) the closed-window results for radius one continue to hold. Single-cell boundary moves leave the two forced cells intact, and removing an interior interval of length two cannot contain both neighbors of an interior query. The long-run decoder uses only window containment and the order of its chosen addresses, so it still works.

The proof uses a zero-error confusability graph. Related timing-channel work studies displaced events or symbols with restrictions on their relative order. Here neighboring queries can cross, the same physical cell can answer several queries, and the output is a function required on the whole promised domain. I found related run-length and shift-correction results; priority for the three regimes under this read rule is unverified. [Kovačević on run-length and shift errors](https://arxiv.org/abs/1803.06117) · [Kovačević and Popovski on bounded timing channels](https://arxiv.org/abs/1311.1339)

Run `python3 -B complexity/algorithm-first/blur/check.py` from the repository root. It constructs the confusability components independently for 180 small parameter choices and tests the decoder against all transcripts on its grid in the long-run cases. [Checker](check.py)
