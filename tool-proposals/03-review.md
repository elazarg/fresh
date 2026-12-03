# Call 03 · What happens after the first example?

Two blind readers picked the same two proposals. Their first choice asked how much of a resistor network can be recovered by recording only the voltage settings at which individual edges carry zero current. Their second asked how long a hidden electrical junction can imitate pairwise interactions. These came from different seed words, different authors, and different prompts. [All ten pitches](03-proposals.md) · [Complete rankings and reasons](03-panel.tsv)

## The prompt experiment

Each of five words went to two fresh Sol authors who had no prior conversation, workspace examples, or browsing. The common substantive prompt was:

> Write one grant pitch for a mathematical idea worth exploring because it seems genuinely unfamiliar. It may earn interest through elegance, power, or some other quality. Your loose seed is '[seed]'; interpret it freely. Give the reader a definition or move, something to try by hand, and the most serious familiar explanation. Do not describe your brainstorming method. 130–200 words and a title.

For one author in each pair we inserted a single sentence immediately after the seed instruction:

> Before drafting, work your best idea through a second example chosen to break the first explanation, and let what happens change the question you pitch.

All ten worked independently with the same save instructions and separate scratch files. Before dispatch, we fixed the comparison as the preference within each word of two blind readers asked which proposals deserved a week of investigation. We also specified that the first choices would be tested mathematically after the vote. The ranks below are the original judgments. The surveys of the mathematics come later.

| Seed | Open prompt, ranks A and B | Second-example prompt, ranks A and B | Both preferred |
|---|---|---|---|
| crease | Q10 · Zero-current hyperplanes (1, 1) | Q04 · Strip folds (3, 4) | Open |
| residue | Q01 · Best-match permutations (5, 3) | Q02 · Blank walks with zero net flow (7, 7) | Open |
| inside out | Q05 · Segments sharing a new point (4, 5) | Q06 · A hidden nonlinear junction (2, 2) | Second example |
| pause | Q03 · Distinct marked stops on a walk (6, 6) | Q09 · Erasing a vertex color (8, 8) | Open |
| owe | Q07 · A ledger in a free group (10, 10) | Q08 · Clearing triangular debts (9, 9) | Second example |

Both readers preferred the open prompt on three of the five words. Mean ranks were 5.1 for open and 5.9 for the second-example instruction. Five pairs cannot distinguish a small average prompt effect from variation among authors and seed words. The reviewers were independent instances of the same model reading the same drafts. Their agreement describes these drafts and their shared taste.

The seed produced two unrelated interpretations of a crease, while two unrelated seeds produced resistor networks. A count of distinct seed words would have missed that convergence. Following up both electrical pitches gives a way to see whether it is more than an accident of vocabulary.

The assignment is reproducible. Shuffle sorted IDs Q01 through Q10 with Python's `random.Random('open-grant-depth-03')`. Use consecutive pairs for crease, residue, inside out, pause, owe, assigning the first in each pair to open. Shuffle the IDs again using the same generator for launch order. The reviewers saw ascending and descending ID order respectively. The [previous paired prompt experiment](02-review.md) used a different extra sentence, five other words, and different authors.

## What happened after the vote

**Q10, zero-current hyperplanes.** On a resistor tree, assign voltages to the labeled leaves. For each edge keep just the hyperplane of assignments for which the edge carries zero current, discarding the edge label. For a positive tree with no internal vertex of degree two, the hyperplanes from *any* \(n-1\) of its \(n\) leaf edges already determine the entire tree and all its conductance ratios. In each hyperplane normal the signs reveal the leaf, and symmetry recovers the relative magnitudes of the response rows. The remaining reconstruction is the classical inverse from the electrical response of a tree. Two missing leaf-edge hyperplanes can hide a continuously varying resistance ratio when \(n\ge3\). We have a complete answer to the tree question; the cyclic case has explicit ambiguities. [Tree reconstruction, sharpness and precedents](pilots-03/pilot-tree.md) · [Exact checker](pilots-03/tree_check.py)

**Q06, the hidden junction.** Give each of three identical spokes energy \(t^2+\varepsilon t^4\) at voltage drop \(t\), and let the hub voltage minimize total energy. At the boundary, a sum of pairwise voltage-difference energies fits *every* voltage triple through first order. At second order a finite test rules out **every** choice of pair functions, even functions that depend on \(\varepsilon\). In a network with three hubs, positive quartic coefficients can make three individually detectable first-order effects cancel. Other positive weights on the same graph reveal the effect one order earlier. The finite test and the cancellation example are the aspects worth keeping alongside the known nonlinear Kron reduction. [Expansion, exact voltage test and primary references](pilots-03/pilot-star.md) · [Independent audit of both electrical results](pilots-03/electrical-audit.md)

**Q04, the cost of a crease.** Mark the eight sums \(\pm2\pm3\pm4\) on a line. A fold at \(a\) replaces each mark \(x\) by \(|x-a|\). A fold can halve the number of marks at best. The only first fold that halves all eight is at zero. Its four outputs \(1,3,5,9\) have no common reflection pairing, so eight marks take four folds. The proof found in follow-up makes this defect add across widely separated scales. For each \(r\ge1\) there is a full set of distinct signed sums on \(3r\) integer generators that takes exactly \(4r\) folds. The lower bound permits arbitrary real creases. It comes from finding a trajectory whose coarse folds all act as isometries on a small copy, leaving the entire folding cost of that copy still to pay. Whether the worst *ratio* of folding cost to number of generators is bounded remains unresolved here. [Proof and literature comparison](pilots-03/pilot-fold.md) · [Independent proof audit](pilots-03/fold-audit.md)

After the checks, **Q04 is the new direction I would develop first**. The panel put it third and fourth. The eight-mark example led to an argument that works on every smaller-scale perturbation, and to a question the argument still leaves open. Q10 is a completed inverse problem in its proposed tree class. Q06 retains a question about how late the first genuinely many-terminal term can appear under a common edge law. The seven other proposals received the two blind readings only. These judgments reflect a deeper look at three selected proposals; they provide no post-review comparison of all ten, and the targeted prior searches do not establish publication priority.
