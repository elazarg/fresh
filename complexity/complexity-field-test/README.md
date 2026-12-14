# Memory across cuts, with and without input promises

[Project map](../README.md) · [TM dependencies](../RESULTS.md#tm) · [Literature](../LITERATURE.md#streams-and-promises)

The [primer](primer/what-must-an-algorithm-remember.tex) explains the residual-state method. The [field report](field-notes.tex) evaluates predictions on examples. The [original record](README.txt) preserves the commitments, hashes and replay commands. PDF names in that record refer to builds of the TeX sources.

## What survives a change of machine?

All binary strings have a specified answer in these examples. Error
is at most one third for each input. A cut hands the entire prefix
to one party and the entire suffix to another. A streaming algorithm
has to maintain a state as the boundary moves.

| Question | Result |
|---|---|
| What transfers to direct powers of every nonabelian group? | [TM54–56](group-powers.md) turn communication into a low-degree approximation and prove a square-root lower bound for testing a three-party product. |
| What would sublinear communication require locally? | [TM58–60](split-factor.md) force high nonnegative rank on three sides of the same accepting leaf. |
| Can identical input-output tables hide different memory costs? | [TM44–46](total-cuts.md) match every table from any fixed number of cuts up to local relabeling. One task needs constant space, another linear, even with overwrites. |
| Can the same quantity govern interactive protocols and reversible memory? | [TM47–50](three-blocks.md) give a rank formula for three vectors and a sharp tradeoff for any fixed sequence of whole-block visits. |
| Can a single extra visit change the space class? | [TM52–53](extra-visit.md) give an exponential separation using a table whose requested entry becomes known too late. |

## Why a promise changes the question

The [first example](promise/tradeoff.tex) has incompatible local optima. Two partial histories can agree whenever both have a legal continuation, yet a choice to merge them now can force distinctions later. Compare [total inputs](../what-crosses-the-cut/README.md).

| What can the machine keep? | Result or next question |
|---|---|
| One state trajectory on the promised input | [TM1](promise/timing.md) realizes arbitrary monotone memory schedules. With no mandatory block, every isolated cut needs only one bit. |
| A random choice shared across blocks | [TM2](promise/fractional.md) uses fractional hitting sets. For agreeing address lookups at constant width, [TM4](promise/private.md) and [TM14](promise/seed-fourier.md) give exactly $m+\log_2 m+O(1)$ public bits at $2^m$ blocks. [TM18](promise/seed-repetition.md) needs the width bound only at address checkpoints. [TM13](promise/seed-lists.md) prices extra time and states with one-sided error. |
| Which measurements a run can select | With one random sign per table, [TM20–22](promise/seed-probes.md) separate identification from usable probe access. The [second bank](promise/linear-bank.md) requires linearly many available probes at any time horizon. |
| Working memory for signs | [TM26–33](promise/menu-entropy.md) settle TM25 for the original cosine bank and price time, menu entropy and memory at saturation. [TM34–35](promise/menu-memory.md) give the full curve at each fixed width. [TM36–38](promise/counter-deadline.md) price each fixed polynomial deadline up to a gap at cubic time. |
| An arbitrary finite menu | [TM39–41](promise/observation-value.md) price one-bit decisions at every horizon and give a coin comparison at arbitrary memory schedules. [TM42–43](promise/measurement-kernels.md) characterize one-use substitution at bounded width. |
| Fresh private coins only | [TM3](promise/private.md) relates repetition to weak success on one block. [TM5](promise/comparisons.md) gives the two-state comparison cost. |
| A few more states across agreeing comparisons | [TM6–8](promise/repetition.md) combine a spanning-tree argument with coin discrimination. [TM10](promise/ordered.md) improves the three-state lower exponent from $1/4$ to $2/7$. |
| Three states and many blocks | [TM9](promise/amplifiers.md) asks for the sharp exponent. Distinguish changing inputs with a common value from identical repeated words. |

To follow the proof dependencies, use the [register view](../RESULTS.md#tm). The numbers reflect when work was recorded. For instance, TM6 uses TM8.
