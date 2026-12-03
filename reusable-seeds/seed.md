# A random bit that can be reused indefinitely

Someone pairs six numbered cards behind a screen and hands you one uniformly chosen pair. They fix the sequence of pairings in advance, and the pairing may differ from round to round. You see the two cards in your pair. Can you emit a fair trit on every round, even to someone who knows all the pairings?

One fair bit suffices for arbitrarily many rounds. Use it to pick the smaller or the larger card. Label the six cards by the six possibilities (trit, bit). Emit the trit and carry the new bit into the next round. For each possible pairing, the three pair choices and the two bit choices visit all six cards exactly once. Consequently the whole trit string is uniform, and the final bit is fair and independent of it, conditional on every fixed sequence of pairings. The bit may be correlated with the hidden history. Its law and its independence from the output and pairings are what the experiment returns.

**Without a seed, no deterministic procedure can obtain the full string of fair trits at any finite block length.** It makes no difference if it waits until it has seen all the pairs and chooses all the trits together. Even a slightly biased two-state seed fails if it must come back with its original law and independent of the output. These statements concern exact uniformity.

## A general seed criterion

Fix \(k\ge3\), \(q\ge2\), and \(n\ge1\). A context is a partition of \(kq\) labeled objects into \(k\) unordered cells of size \(q\). For any fixed tuple of \(n\) contexts, draw one uniform cell independently from each. The encoder sees the cells and an independent, finite random seed with positive atom probabilities \(\pi_b\). It must deterministically produce an element of \([k]^n\) and a new seed. Conditional on every tuple of contexts, the target law is uniform on \([k]^n\) times the original law of the seed. For each distinct atom probability \(\lambda\), let \(s_\lambda\) count the atoms having that probability.

* **Necessary at block length \(n\).** Each \(s_\lambda k^{n-1}\) is divisible by \(q\).
* **Sufficient at every block length.** Each \(s_\lambda\) is divisible by \(q\).
* **Consequently, if \(k\) and \(q\) are coprime, there is an exact test for every \(n\).** The seed works precisely when every positive atom mass occurs a multiple of \(q\) times. Equivalently, it can be relabeled as an independent fair \(q\)-sided die and a residual random variable.
* **The same exact test holds for the stated \(k,q\) through two rounds and for every length when \(k>q\).** A second argument sums the occurrences of an output over carefully chosen cell tuples modulo \(q\). For eight cards in four pairs the proof gives an odd-versus-even contradiction at every block length. No script enumerates this eight-card result. [Modular proof](seed_traces.md)

This realizes any prescribed minimum number of equiprobable seed atoms \(q\) by taking \(k=q+1\). For the six cards, \(k=3,q=2\), so a seed with many distinct atom masses can have far more than one bit of entropy and still fail. For example a three-state seed of probabilities \(1/2,1/3,1/6\) fails, while two equiprobable states succeed.

### Why one fixed output must select a star

Suppose a family of \(q\)-subsets selects exactly one cell in every partition. Two disjoint cells can occur in the same partition, so the family is intersecting. Each \(q\)-set appears in the same number of partitions. Counting selected cells therefore gives the family size \(\binom{kq}{q}/k=\binom{kq-1}{q-1}\). Since \(kq>2q\), the equality case of Erdős–Ko–Rado says the family consists of all cells containing a single specified object. Such a family is called a star. [Erdős, Ko and Rado](https://doi.org/10.1093/qmath/12.1.313) · [Hilton and Milner, strict bound for non-star families](https://doi.org/10.1093/qmath/18.1.369)

For the six cards this needs no external theorem. A family of pairwise intersecting edges of a complete graph is contained in a star or a triangle. Once two edges \(ab,ac\) are chosen, an edge omitting \(a\) must be \(bc\), after which only the three triangle edges can intersect them all. Our family has five edges, so it is a full star.

### Why collecting more records cannot remove the obstruction

Fix a context tuple. Both input and output have \(k^n|\operatorname{supp}\pi|\) possible states of positive mass. A correct deterministic encoder must be a bijection on this tuple, and must preserve each atom mass. Consequently atoms of probability \(\lambda\) map exclusively to output seeds of probability \(\lambda\). Restrict to that class and write \(s=s_\lambda\). Its output palette has \(s k^n\) labels, each of which occurs once per tuple of contexts.

Now freeze contexts 2 through \(n\), allowing their chosen cells to vary. For every candidate first cell \(E\), collect the output labels possible with first cell \(E\) and a seed in the chosen class. There are exactly \(s k^{n-1}\) distinct labels in this set: extend \(E\) to any first context and use bijectivity. For every first context, the label sets on its \(k\) cells partition the whole palette. Thus for each output label, the first cells supporting it form a star by the preceding argument.

Let \(a_i\) count how many labels have star center \(i\). Each \(q\)-set \(E\) satisfies

\[
                 \sum_{i\in E} a_i = s k^{n-1}.
\]

Exchanging one object in \(E\) shows that all \(a_i\) are equal. Hence \(q\mid s k^{n-1}\). This covers every deterministic block encoder, including ones that look ahead arbitrarily far within the block.

For sufficiency, within each mass class write a seed as (residual label, slot in \([q]\)). The residual label is kept. Number the objects of the universe by \([k]\times[q]\) and order each observed cell. The slot selects an object in the cell. That object's two coordinates give the output symbol and next slot. For every context the update is a bijection from its \(k\) cells times \(q\) slots to \([k]\times[q]\). Induction gives a bijection on each mass class for any length \(n\), hence the required law. Independent fresh cell choices permit continued use of the returned slot.

For \(k=2\), every context consists of a cell and its complement. Choose an orientation of each complementary pair once and output the side of the selected cell. This yields an unseeded fair bit in each round and lets any independent seed pass through unchanged. Here a selector can choose arbitrarily within complementary pairs and the star argument does not apply.

### Relation to known tools

For symbols distributed on arbitrary side-information contexts, Witsenhausen's graph formulation encodes confusability by adjacency. Here it gives the Kneser graph of disjoint \(q\)-sets. A uniform seed supplies multiple labels per cell, and one round reduces exactly to tight multiple coloring of that graph. Stahl studied the multichromatic numbers of Kneser graphs. For multiple rounds the graph on cell tuples is the strong product. Freezing the other contexts cuts out a multiple coloring of a single Kneser graph and exposes the divisibility obstruction. I found precedents for these graph ingredients. In one round a tight coloring uses \(sk\) colors with \(s\) colors per vertex. Double counting forces every color class to have maximum size and hence to be a star. Counting their centers gives \(q\mid s\). The finite-block constraint with a returned seed is the separate question here, and its priority is unverified. [Witsenhausen](https://doi.org/10.1109/TIT.1976.1055607) · [Stahl's work on multiple coloring](https://www.sciencedirect.com/science/article/pii/0095895676900101)

There is also a direct application of the divisibility criterion in [order.md](order.md). For this application take the history uniform over compatible (context tuple, selected cells, initial seed), with an equiprobable seed. The second observer sees the cells and seed. Each fiber of that view has the same size \(b\), the number of context tuples compatible with its cells. Requesting a second uniform payout of size \(b\), conditional also on the first label, forces that label to be constant on each fiber. Any split leaves a nonempty part with cardinality strictly between zero and \(b\). Conversely a constant first label on each fiber permits enumerating the \(b\) compatible context tuples for the second payout.

When \(k\) and \(q\) share a prime, the one-coordinate divisibility test alone can be inconclusive. At \(k=4,q=2,n=2\), it permits 16 unseeded outputs. The modular proof rules them out because each output occurs an even number of times on a product of two edge triangles, whereas the triangles supply nine inputs in total. The proof works at every finite number of rounds. For nine cards in three triples, a residue-count bound gives the exact seed criterion through three rounds, and a parity count on five overlapping test families extends it through four. Five rounds remain open here. [Three-round bound](seed_mass.md) · [Four-round proof and checker](seed_four_rounds.md)

An earlier approach to the eight-card problem produced the following necessary condition on any one output fiber. Fix one of its 16 labels and call its fiber \(S\). For each first pairing \(M\), the second pairs which can produce the label form a star with a center \(c(M)\). For a second pair \(ij\), the indicator of \(c(M)\in\{i,j\}\) equals \(\sum_{e\in M}1_S(e,ij)\). At most one term contributes because \(ij\) can be extended to a second context. These indicators are linear in the edge indicators of \(M\). Taking half the sum of the indicators for \(ij,ih\) minus the indicator for \(jh\) shows that the event \(c(M)=i\) is also Boolean of degree at most one. The same holds for any union of centers. Dafni et al. classify such Boolean functions on perfect matchings: a nonconstant one either depends on the partner of one vertex or on whether the matching meets a fixed triangle. In particular, under a uniform pairing of eight objects, each center has probability an integer multiple of \(1/7\). This constrains the possible two-round codes before any search. [Dafni et al., Theorem 1.4](https://yuvalfilmus.cs.technion.ac.il/Papers/measures.pdf)

Run the [finite checker](seed_check.py) with Python 3. It enumerates all one-round exact selectors on six cards and tests the carrying rule on every fixed sequence of up to three pairings. It also checks the exact joint law with a four-state nonuniform seed at two rounds.
