# Can one batch of collision tests identify hidden groups?

There are $n$ labeled items. Each has one hidden type, with at most $k$ types present, $2\le k\le n$. The goal is to recover the partition up to renaming types. Let $e(S)$ count unordered pairs of items of the same type in a chosen pool $S$. Compare two one-bit reports on exactly the same inputs:

| Report | Answer |
|---|---|
| Any collision | $[e(S)>0]$ |
| Collision parity | $e(S)\bmod 2$ |

The reports agree on every pool of at most three items. A triple contains zero, one, or three same-type pairs. Four items of one type give the first disagreement: all six pairs collide. The reports lead to quadratic versus linear one-batch complexity for three groups. All bounds below count binary oracle calls. A nonadaptive batch must be fixed before seeing any answer.

| Protocol | Worst-case number of queries |
|---|---:|
| Any collision, one batch, any pool size, $k\ge3$ | $\Theta(n^2)$, even with bounded error |
| Collision parity, one batch, unrestricted pool size | $\Theta(n\log k)$ |
| Any collision, adaptive, pools of size at most $b$, $2\le b\le n$ | $\Theta(n\log k+nk/b^2)$ for deterministic exact recovery |

For parity there is both an efficient randomized decoder with success at least 2/3 on each partition and a deterministic exact batch of the same asymptotic size with an exhaustive decoder. For $k=2$ either language only needs $n-1$ pair queries: compare all other items to one anchor. This is exact since there are $2^{n-1}$ partitions with at most two classes.

## Why large pools can become useless

Fix two items $i,j$. Give all other items one common type. Either give $i,j$ a second common type or give them two separate types. To distinguish the alternatives with an any-collision test, the pool must contain both $i,j$ and at most one other item. Larger pools already have a collision among the background items. A single preselected test can cover at most three candidate pairs in this way. A deterministic batch therefore needs at least $\binom n2/3$ tests, and all pairs suffice.

For a randomized batch couple the runs on the two inputs using the same coins. If each succeeds with probability at least 2/3, both succeed simultaneously with probability at least 1/3. This requires covering the chosen pair. Summing over pairs gives the lower bound $\binom n2/9$ on the worst-case batch size. Adaptivity changes the three-type case completely. Compare an anchor to everyone, remove its class, and compare one remaining anchor to its peers. Two batches and fewer than $2n$ tests suffice.

For **exactly three nonempty types**, choose a uniform exceptional triple $T$ ($n\ge4$), give its complement one type, and choose uniformly which pair in $T$ shares a second type. Give its remaining member the third type. Reveal $T$ after the batch has been fixed. Only a queried pair inside $T$, or a queried triple with exactly two items in $T$, can distinguish the three possibilities. An individual test is informative with probability at most $3(n-2)/\binom n3$. Until an informative pool appears success is at most one third, even with $T$ revealed. A union bound over tests proves the randomized quadratic lower bound in this exact-three model.

## How parity assigns names to classes it has never seen

Choose a random pool $S$ by including each item independently with probability one half. For every item $i$ ask the parity query $Q(S\mathbin\triangle\{i\})$, which toggles just that item. Form
$$
 t_i=Q(S\mathbin\triangle\{i\})\mathbin\oplus [i\in S]
     = Q(S)\mathbin\oplus (|S\cap C_i|\bmod 2),
$$
where $C_i$ is the hidden class of $i$. Toggling $i$ changes exactly its pairs with the other sampled members of its class. The correction $[i\in S]$ accounts for the exclusion of $i$ itself. The unknown bit $Q(S)$ flips everyone's answer together and does not affect grouping.

The raw class parities $|S\cap C|\bmod 2$ are independent fair bits: they depend on disjoint, nonempty sets of independent coin flips. Every item in a class thus receives the same bit, and each pair of different classes has probability one half of receiving matching bits. With $m$ independent masks, group items with equal $m$-bit signatures. All $mn$ queries can be issued at once. For $h$ actual classes, the probability of exact recovery is the probability that $h$ independent uniform strings are distinct, $\prod_{j=0}^{h-1}(1-j/2^m)$ for $h\le2^m$, and zero otherwise. The failure probability is at most $\binom k2 2^{-m}$. With exactly three classes four masks give success $105/128=82.03125\%$ independently of $n$, using exactly $4n$ toggled questions as listed, with no query for a base mask. Observing three distinct signatures certifies recovery under the three-class promise; fewer indicates a collision. For exactly three classes the number of hypotheses is $(3^n-3\,2^n+3)/6$, giving a linear information lower bound even with bounded error.

For deterministic exact recovery by a different decoder, every partition has a distinct quadratic polynomial $Q$ over the field of two elements. Any two differ on at least one quarter of all inputs. Indeed, fix all coordinates except a pair whose degree-two coefficient differs. The XOR of the four remaining evaluations of their difference is one. Hence some collection of $O(\log M)$ fixed pools separates all $M$ admissible partitions by a union bound over pairs, and exhaustive decoding suffices. This existence argument does not make a short fixed list of masks valid for the signature decoder on every partition.

Finally $\log_2 M=\Theta(n\log k)$. The upper bound follows from $M\le k^n$. For $k\ge4$ take $\lfloor k/2\rfloor$ distinct anchors and assign each other item independently to one anchor. The two-class family gives the bound for $k=2,3$. Each binary query contributes at most one bit; for bounded-error algorithms under the uniform input distribution, a fixed depth-$d$ tree can be right on at most $2^d$ inputs.

## Pool size needed for adaptive collision testing

Put $s=\lfloor b/2\rfloor$ and process consecutive batches of at most $s$ items. Within each batch maintain one representative per class seen locally. Testing a new item together with all these distinct representatives tells whether any class matches, and if so binary search locates it. This takes $O(n\log k)$ queries in total.

To reconcile one batch with the classes discovered previously, split the old global representatives into chunks of at most $s$. The unresolved local representatives are mutually distinct, as are the members of an old chunk. Thus their union signals a collision precisely when there is a match *between* the two lists. If it does, halve the local list until one matching item is found, then halve the old list to locate its partner. Remove that local item and retest. Each success is charged once to an item and costs $O(\log k)$ queries. Each batch/chunk comparison needs at most one final negative query. There are at most $\lceil n/s\rceil\lceil k/s\rceil$ such comparisons, of order $O(n+nk/b^2)$ because $b\le n$. Remaining local representatives become new global classes. Every pool respects the cap.

The information bound supplies $\Omega(n\log k)$. A test on at most $b$ items can be simulated by at most $\binom b2$ ordinary pair comparisons. The established deterministic $\Omega(nk)$ pair-query lower bound therefore gives $\Omega(nk/b^2)$. For unrestricted partitions ($k=n$) this lower bound also follows directly: on the all-distinct input every possible pair must have appeared somewhere to exclude a partition merging just that pair. Thus the threshold pool size for information-order adaptive recovery is of order $\sqrt{k/\log k}$, subject to $b\ge2$. [Pair-query lower bound](https://arxiv.org/abs/2112.07897) · [Bounded subset models and the at-most-$k$ convention](https://arxiv.org/abs/2505.05009)

## Precedents and checks

Any-collision is the usual graph OR query on a union of cliques, or the complement of the independence query of a simple partition matroid. Chakrabarty and Liao already give the $O(n\log k)$ adaptive algorithm with unrestricted independence queries. Black, Mazumdar and Saha study bounded pools with oracles that return the number of represented groups or their whole restricted partition. Black, Lee, Mazumdar and Saha prove the nonadaptive randomized quadratic pair-query lower bound for at most three groups in Appendix C.1. It transfers to collision queries because those on four or more items are constant under this promise, and the others cost at most three pair tests. Their hard instances use two versus three groups. Their subset-query algorithm also uses anchors and multiple pool sizes. Montanaro and Shao study the graph OR and parity queries; Lemma 16 uses finite differences of the quadratic graph parity polynomial in a quantum algorithm. These precedents cover both a closely related lower bound and the algebra behind the classical fingerprint. I did not locate a published statement of this particular classical comparison for exactly three nonempty groups. [Black et al., NeurIPS 2024](https://papers.nips.cc/paper_files/paper/2024/file/66f09010d989c83faeeac2617464b6a4-Paper-Conference.pdf) · [Montanaro and Shao, Lemma 16](https://doi.org/10.4230/LIPIcs.TQC.2022.1) · [Partition matroid learning](https://doi.org/10.4230/LIPIcs.FSTTCS.2024.16) · [Bounded subset learning](https://arxiv.org/abs/2505.05009)

The [bounded-pool parity result](partition-volume.md) counts both questions and item appearances for up to three types. It gives a polynomial-time one-batch decoder attaining both optimal bounds simultaneously.

Run `python3 -B complexity/algorithm-first/query-languages/check_partitions.py`. The [checker](check_partitions.py) implements the adaptive procedure against literal pool answers for every partition and cap through seven items. Independently, it computes collision parity by listing all equal pairs and verifies the toggle identity on every item and every pool. It also counts each vector of raw class parities to test the uniformity assertion.
