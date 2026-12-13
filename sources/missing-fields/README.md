# What mathematical operations have we forgotten to apply?

A survey of [MSC2020](../msc2020.pdf), 12 December 2026. The seven proposals below are questions about how to organize research. The names describe the questions. They are not claims to have established new disciplines.

**The strongest bet is to study when an algebraic law becomes forced by random evidence.** The sharpest conceptual surprise came from asking what a collection of independent systems can observe that no one system can observe. The most literal instance of transferring a field is the inclusion theory of summability methods applied to statistical experiments.

[Live research register](../../research/README.md) · [Decisions and handoffs](../../research/LOG.md). The register tracks progress since this survey, including a solution to the faster-clock Ramsey question.

[Second survey](second/README.md) adds four directions, including a theorem prescribing all the possible generation counts behind a final population law.

## The transfers

Each row specifies what to keep from the source question. The linked notes give the working definitions, arguments, neighbors in the literature, and unresolved tests.

| Existing operation | New input | What to study | First result or diagnostic |
|---|---|---|---|
| Percolation asks when random local data force a global event. MSC 82B43, p. 201 | A multiplication law, 20P05, p. 62 | [Random reconstruction of algebraic laws](tables.md). Compare the time the last local ambiguity disappears with the time the law becomes unique. | For every growing family of finite groups these times coincide with high probability. All but one label must have appeared in some role. |
| Take independent copies, then seek exact quotients. Reverse the order of those operations. | Markov chains, 60J10, p. 162 | [Minimum copies for autonomous observations](copies.md). Minimize the number of independent copies admitting any exact binary Markov readout. | A biased walk on a prime cycle first succeeds at $p-1$ copies. Its reversible version takes half as many. Almost every positive transition matrix on at least three states fails forever. |
| Inclusion of summation methods, 40D25, p. 110 | Statistical experiments, 62B15, p. 164 | [Comparison under random sample counts](clocks.md). Which changes of sample-count distribution preserve every Blackwell comparison? | Even two arbitrarily close coin biases between one and two samples are incomparable. A polynomial divisibility obstruction applies to general finite clocks with a one-sample term. |
| Inverse Galois theory and coverings of curves, 12F12 and 14H30, pp. 28 and 36 | Noncooperative games, 91A10, p. 209 | [Permutations of equilibria along real payoff loops](games.md). Which permutation actions can a regular family realize on all its Nash equilibria? | Two scalar controls suffice for $S_n\times S_{n-1}$ acting on $2n-1$ fully mixed equilibria, with bounded interaction size and logarithmically many binary players. |
| Removability of singularities, 32D20, p. 76 | Mechanism design, 91B03, p. 210 | [Exceptional sets for incentives](holes.md). How much payment inconsistency can a set hide under a globally Lipschitz allocation? | In two dimensions maximum hidden circulation is comparable to area. In higher dimensions a positive-volume dust can hide failure of truthfulness while every circulation is zero. |
| Ramsey theory, 05D10, p. 13 | Exact Markov quotients, 60J10, p. 162 | [Ramsey degrees of observations](ramsey.md). Color all sensors having the same output law. On a smaller exact copy of the dynamics, how few colors can remain? | For noisy bits and a particular change of speed the exact number is 13. Here ordinary Ramsey theory already explains much of the answer. |
| The Hasse principle, 14G12, p. 36 | Bilinear algorithms, 15A69, p. 41 | [Local and global algorithm costs](arithmetic.md). Compare the rational cost with the worst cost over the reals and all $p$-adic fields. | A linear additive gap follows from known universality machinery. Exponential rates on powers agree. The unexplained quantity is the gap on intermediate scales. |

## Which of these could become fields?

A pair of subjects can generate one amusing example almost for free. I would invest in a field when there is a recurring invariant, a supply of examples, and a hard distinction that survives reduction to existing subjects.

**1. Laws from fragments.** For a class of finite algebras track three times during random revelation. When are relabellings of untouched elements the only explanation for ambiguity? When is the completion unique? When can it be computed efficiently? The group proof separates three hypotheses that could vary independently elsewhere. These are correction of approximate maps, a bound on the number of possible target structures, and unique recovery of any missing slot in an equation. Compare quasigroups, vector spaces with several named operations, and semigroups. A useful classification should explain when the three times diverge. The nearby [quadrangle criterion](https://www.sciencedirect.com/science/article/pii/S0195669801905487) and [homomorphism testing](https://eccc.weizmann.ac.il/report/2004/052/) provide different parts of the picture.

**2. New observables from copies.** The binary restriction is essential. Occupancy counts already give obvious many-valued quotients. Once the number of output states is fixed, vary the number of copies, precision, output memory, and whether copies update together or one at a time. On a prime cycle the arithmetic of the Fourier factors decides the answer. The same question for noncommuting transitions should separate theories based on spectra from those based on which eigenvectors are partitions. A first decision problem is whether a given rational chain ever works at any finite power.

**3. A calculus of observation budgets.** In [large-sample Blackwell theory](https://arxiv.org/abs/1906.02838) the experiment changes with the sample count. Here the objects being compared are the sampling rules themselves. Random batching is a sufficient operation for inclusion. Is every inclusion generated that way? Try the same question with sequential stopping rules. This proposal has a specific algebraic obstruction and a missing converse.

**4. Continuation of real solutions under admissibility constraints.** In a game a complex or negative solution does not count. A real loop must stay among regular games, including the equilibria the constructor did not intend to track. Similar constraints arise for positive solutions, stable equilibria, and feasible optima. A general problem is to determine which permutations of solutions remain possible after imposing inequalities and a bound on how many parameters can vary. The natural comparison is [universality of totally mixed equilibria](https://arxiv.org/abs/math/0301001). Static realization alone does not specify the action of loops.

**5. Separate exactness from convexity.** If a putative gradient is observed outside a bad set, the price can fail to exist or the price can exist and still fail to incentivize honesty. The example in [the note](holes.md) separates the two defects. Extending this distinction to proper scoring rules would be a good test of how far it travels. In the finite-outcome case the domain is a simplex, so merely changing coordinates to an expected-score potential would add little. Restricting which reports may be compared is a more demanding version.

I would defer proposing independent fields for the last two rows. Both have plausible next questions, but the current examples owe much of their content to known reductions.

## How the survey was done

The PDF has 224 pages. The replay script extracts 6,006 distinct five-character entries, including general headings such as 20-01. Dropping hyphen codes and catch-all entries ending in 99 leaves 4,969 entries across 63 two-digit families. I looked for operations recurring in different subjects, and also for operations with remarkably narrow naming. These are case-insensitive **first-line label** counts, including any cross-reference text there. They measure the vocabulary of the index only.

| Substring | Entries | Two-digit families |
|---|---:|---:|
| stochastic | 70 | 19 |
| inverse problem | 23 | 14 |
| deform | 22 | 12 |
| scattering | 14 | 9 |
| Galois | 16 | 8 |
| homogeniz | 6 | 5 |
| summability | 19 | 4 |
| percolation | 3 | 2 |
| removab | 2 | 1 |
| Ramsey | 2 | 1 |

The matches suggested questions. Selecting the transfers and developing proofs was qualitative. I did not test all pairs or read 6,006 literatures. A useful alternative to transferring one operation is to take two that already apply and ask whether their order matters, as in the independent-copy question.

**Checks against rediscovery.** Three initially attractive transfers are already explicit research subjects. Tropicalizing statistical inference leads to [Pachter and Sturmfels](https://arxiv.org/abs/q-bio/0311009). Arithmetic on orbits leads to [arithmetic dynamics](https://arxiv.org/abs/2408.01559), already 37P in this PDF. Homogenizing transport on discrete periodic media leads to [work on transport on periodic graphs](https://arxiv.org/abs/2110.15321). More subtly, [removable sets for convex functions](https://arxiv.org/abs/1309.1304) and [local incentive constraints](https://doi.org/10.3982/ECTA9454) already exist, so the proposed question isolates a quantitative failure of integrability. None of the targeted literature searches establishes priority.

## Evidence and reproduction

The linked notes contain proposed proofs and references. They have not had independent peer review or Lean verification. Run the following from the workspace root with Poppler and the repository's Python environment.

~~~sh
.venv/bin/python -B sources/missing-fields/check.py
~~~

The script repeats the PDF inventory, enumerates all 65,536 observation masks for each of the two order-four group types, computes the example's decision comparisons in rationals, tracks roots numerically in a five-equilibrium family, checks walk transition probabilities and the smallest prime example's lower bound, enumerates the 13 ordered sensor types, and checks small algebraic inputs to the last proofs. The group examples deliberately show that the asymptotic claim is not an exact statement at order four. The computations check examples and do not substitute for the proofs.
