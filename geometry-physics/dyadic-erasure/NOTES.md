# How the read budget changes erasure recovery in a planar binary word

Impose the Ledrappier rule on a binary array indexed by $\mathbb Z^2$:
$$
 x_{i,j}+x_{i+1,j}+x_{i,j+1}=0\quad\text{in }\mathbb F_2.
$$
Condition on the origin being erased. Make every other site visible independently with probability $p$. The decoder knows the locations of visible sites in the square $[-R,R]^2$ at no read cost. Its budget $b$ counts only the values it reads. A certificate is a choice of at most $b$ visible positions whose values determine the target for **every** array satisfying the rule. The model supplies visible locations before any queries.

For fixed confidence $\gamma\in(0,1)$, let $R_b(p,\gamma)$ be the least integer radius for which a random mask admits such a certificate with probability at least $\gamma$. As $p\downarrow0$, the **logarithm** of this radius satisfies
$$
 \log R_b(p,\gamma)=\Theta_{b,\gamma}(p^{-b/(b-1)})\qquad (b\ge2\text{ fixed}).
$$
Each additional read changes the sparsity exponent. In particular, the exponents for two and three reads are $2$ and $3/2$. On the infinite lattice, independent masks admit two-read recovery at every target and simultaneously at every time under independent Poisson refresh, for any $p>0$. By contrast, there are deterministic periodic masks with visible density arbitrarily close to one that conceal a bit even with unlimited reads.

The parity rule is the classical [Ledrappier shift](https://pascal-francis.inist.fr/vibad/index.php?action=getRecordDetail&idt=PASCAL7930134475). The move here is to distinguish a *local constraint* from a *local read*. The permitted reads may be distant, but their count is bounded and their locations can depend on the visible mask.

## All possible two-read decoders

Use the vector space
$$
 V=\mathbb F_2[u^{\pm1},v^{\pm1}]/(1+u+v).
$$
The monomial $u^i v^j$ represents evaluation at $(i,j)$. Every allowable array defines a linear functional on $V$, and every linear functional on $V$ defines an allowable array. This follows since the translated rules generate the ideal as a vector space. For a fixed set of queried positions, a target is determined precisely when its monomial belongs to the span of their monomials. If it does not, choose a linear functional which vanishes on every queried monomial but takes value one at the target. Its array and the zero array agree on the reads and differ at the target. This argument also rules out a decoder adapting its query to earlier bits unless the mask admits a fixed witnessing set within the budget. Follow the decoder on the all-zero branch and choose the separating functional for precisely those positions.

The quotient embeds in $\mathbb F_2(t)$ by $u=t$ and $v=1+t$. Indeed the quotient is the localization $\mathbb F_2[t,t^{-1},(1+t)^{-1}]$. Distinct positions give distinct monomials there, by taking valuations at $t=0,1$. One visible value therefore cannot determine the target at any radius. A two-read identity at the target is thus $U+W=1$ with $U=t^a(1+t)^b$ and $W=t^c(1+t)^d$ for integer exponents.

If all four exponents are even, take the unique square root in this expression and repeat until one is odd. The logarithmic derivatives $U'/U,W'/W$ have common denominator $t(1+t)$ and respective numerators $A,B$ in $\{0,1,t,1+t\}$. They cannot have exactly one zero numerator, since $U'+W'=0$. Their numerators cannot coincide and be nonzero, since $U+W=1$. So $A,B$ are nonzero and distinct, and the two equations give $U=B/(A+B), W=A/(A+B)$. Because $A,B,A+B$ are exactly $\{1,t,1+t\}$, the resulting relation is a translated unit triangle, followed by raising all monomials to a common power of two to undo the square roots.

Consequently there are exactly three recovery pairs at each scale $s=2^k$, $k\ge0$:
$$
 \{(s,0),(0,s)\},\quad
 \{(-s,0),(-s,s)\},\quad
 \{(0,-s),(s,-s)\}.
$$
Every pair lies in range precisely when $s\le R$. Their endpoints are all distinct across pairs and scales. For $R\ge1$, with $L=\lfloor\log_2R\rfloor+1$, the exact failure probability for two reads is
$$
 (1-p^2)^{3L}.
$$
For example, at radius one there are three pairs, and with $p=1/2$ the recovery probability is $37/64$. If the array itself is Haar-uniform on the compact group of allowable arrays, a mask with no witnessing pair leaves the target fair conditioned on every feasible two-read transcript, even for adaptive reads. Translation by the separating array preserves Haar measure and interchanges the target without changing the transcript. The optimal bit error probability is then half the failure probability above.

The triangle classification is established prior work. Arenas-Carmona, Berend and Bergelson give the exact Laurent-polynomial classification as Lemma 5.6. Derksen and Masser give the equivalent $S$-unit description in §4, crediting Leitner. [Arenas-Carmona, Berend and Bergelson](https://people.math.osu.edu/bergelson.1/abb.pdf), [Derksen and Masser](https://sites.lsa.umich.edu/hderksen/wp-content/uploads/sites/614/2018/05/A.I.a.55.pdf).

## Why the third read changes the exponent

Apply a dyadic triangle at the origin, then split its vertex $(2^n,0)$ using a second triangle. This gives
$$
 x_{0,0}=x_{0,2^n}+x_{2^n+2^m,0}+x_{2^n,2^m}.
$$
The three positions $(0,1),(3,0),(1,2)$ witness recovery already at $R=3$, and none of their pairs witnesses it.

For $R\ge2^\ell$, let $n,m$ vary in two disjoint sets of exponents within $0,\ldots,\ell-1$, of sizes $N,M$ as nearly equal as possible. All sites are in range. For a given $n$, the $M$ pairs formed by the last two terms are disjoint. Those pair sites are also disjoint across different $n$, since the horizontal coordinate $2^n+2^m$ uniquely specifies its two exponents and the disjoint ranges specify their order. The first read $(0,2^n)$ is separate from all other sites. Thus the probability that **none of these witnesses** is visible is exactly
$$
 \left(1-p[1-(1-p^2)^M]\right)^N.
$$
If $\ell p^{3/2}\to c>0$, this probability tends to $\exp(-c^2/4)$, while the two-read success probability tends to zero.

For the matching necessity in order, any witness with three distinct visible bits and no smaller witnessing subset must give a Laurent polynomial of length four in $(1+u+v)$, counting the target. Proposition 4.1 of Arenas-Carmona, Berend and Bergelson classifies all these relations as integer translations and dyadic dilations of ten families. Their definition of a special four-gon is exactly this four-term Laurent relation, as their footnote to Definition 5.2 explains. One family consists of a fixed shape. Each of the other nine is indexed by a single dyadic scale $2^j$, and its diameter is bounded below by a fixed positive multiple of $2^j$. A relation inside the radius-$R$ square has diameter at most $2R$, so both the base-family index and the common dilation exponent are $O(\log(2R))$. Given the dilated shape, at most four translations place a vertex at the target. There are therefore $O((\log(2R))^2)$ candidate triples. A union bound gives three-read success probability at most
$$
 O(p^2\log(2R)+p^3(\log(2R))^2).
$$
Taking a small enough constant in $\log R\asymp p^{-3/2}$ makes this upper bound smaller than any prescribed positive confidence. Taking a large enough constant in the explicit lower construction achieves that confidence. This proves the sharp exponent, without identifying the optimal leading constant. The pair of glued triangles belongs to the known shape families. The calculation retained here concerns simultaneous visibility of many such shapes under a fixed read budget. [Proposition 4.1 and Definitions 5.2–5.3](https://people.math.osu.edu/bergelson.1/abb.pdf).

The splitting construction extends to a fixed budget $b\ge2$. Partition available exponents into $b-1$ disjoint groups of size $M$, and choose an exponent $n_j$ from group $j$. With $S_0=0$ and $S_j=\sum_{i\le j}2^{n_i}$, telescoping along the horizontal axis gives the $b$-read witness consisting of $(S_{j-1},2^{n_j})$ for $1\le j\le b-1$ and the terminal site $(S_{b-1},0)$. Binary representation and the disjoint exponent groups ensure that every successive prefix gives a different off-axis site and that the terminal sites are distinct. Shared reads occur exactly for shared prefixes. The deepest choice succeeds with probability $q_1=1-(1-p^2)^M$. Recursively $q_{j+1}=1-(1-pq_j)^M$, up to $q_{b-1}$. At $M p^{b/(b-1)}\to c>0$, the first $b-2$ levels give $q_j\sim M^jp^{j+1}$ and the outer level gives $q_{b-1}\to1-e^{-c^{b-1}}$. All sites fit within $R=2^{(b-1)M}$ by using the first $(b-1)M$ exponents. This proves sufficiency of $\log R=O(p^{-b/(b-1)})$.

## Matching necessity for every fixed read budget

A minimal witness using $j$ visible bits yields a nondegenerate solution of a homogeneous $S$-unit equation with $j+1$ terms, including the target. Nondegeneracy here means that no proper nonempty subsum vanishes. If such a subsum contains the target, it gives a smaller witness. If it excludes the target, its complement gives a smaller witness. Let $G=\langle t,1+t\rangle\subset\mathbb F_2(t)^\times$. Its radical in this field is itself. If a power of a rational function belongs to $G$, its divisor is supported at $0,1,\infty$, so it belongs to $G$ as well, since the only nonzero constant is one.

Apply Derksen and Masser's Theorem 3(2) to $X_0+\cdots+X_j=0$ in projective $j$-space. It covers the nondegenerate solutions over $G$ by finitely many families of coordinatewise products of one fixed tuple and $h\le j-1$ independently varying Frobenius powers of fixed tuples. Normalize the coordinate of the target to one. Taking the valuations at $0$ and $1$ of the other coordinates gives the $2j$ position exponents as vectors
$$
 v_0+\sum_{i=1}^h q^{e_i}v_i,\qquad e_i\ge0,
$$
where $q$ is a fixed power of two and each $v_i$ is a fixed integer vector in a given family. [Derksen and Masser, Theorem 3(2) and Eq. (1.14)](https://arxiv.org/pdf/1010.4519).

Here is a count that accounts for cancellation between large exponents. A family with $h=0$ consists of one output. Otherwise, let $B=\max_i\|v_i\|_\infty$ for $i\ge1$ and choose an integer $D\ge1$ with $q^D>2hB$. Sort the exponents and split them at gaps larger than $D$. Remove any highest group whose vector sum is zero, and repeat until the highest retained group is nonzero or all groups are gone. If the highest retained group's smallest exponent is $e$, that group sums to $q^e$ times a nonzero integer vector, whose sup norm is at least $q^e$. All lower groups together have norm less than $q^e/2$ by their gap from $e$. Thus an output in the radius-$R$ box implies $q^e\le2(R+\|v_0\|_\infty)$. The largest exponent in the retained groups is at most $e+(h-1)D$. Allowing any of the finitely many subsets left after removing zero groups gives at most $O((1+\log(2R))^h)$ distinct positions in this family. This argument bounds the distinct outputs even when some representations use arbitrarily large canceling terms.

Hence the number of minimal anchored $j$-read witnesses in range is $O_j((\log(2R))^{j-1})$. A union bound over $2\le j\le b$ gives recovery probability at most
$$
 O_b\!\left(\sum_{j=2}^b p^j(\log(2R))^{j-1}\right).
$$
At $\log R=c p^{-b/(b-1)}$, each $j<b$ term tends to zero, and the remaining bound is a constant depending on $b$ times $c^{b-1}$. Taking $c$ small enough supplies the necessary radius scale at any fixed positive confidence. Together with the exact split-witness recursion, this proves the asserted order for every fixed budget.

## Dynamic and periodic masks

Let each non-target site's mask be refreshed by a rate-one Poisson clock, independently, to Bernoulli $p$. Start in its stationary product law. A fixed dyadic pair is visible throughout $[0,T]$ with probability at least $p^2e^{-2T}$, by demanding initial visibility and no refresh. For each target there are infinitely many disjoint pairs, hence almost surely at least one such pair supplies the missing bit for the entire interval. Countable intersection over targets and positive integers $T$ gives simultaneous recovery for every time. This is a claim about existence of reads at each time on the infinite lattice. It imposes no bounded radius or finite mask-search guarantee uniform in time. The independent-refresh model is the site analogue of the original edge model. [Häggström, Peres and Steif](https://archive.numdam.org/item/AIHPB_1997__33_4_497_0/).

A dense periodic mask can do much worse. Take $q=2^k-1$ for $k\ge2$, a circular row of length $q$, its one-step shift $S$, and a coordinate bit $\delta$. Starting with $(1+S)\delta$, evolve each row by $1+S$. In characteristic two,
$$
 (1+S)^{q+1}=1+S^{q+1}=1+S,
$$
since $S^q=1$. The pattern is therefore periodic of period $q$ in both directions. For powers $1\le j<q$, the row $(1+S)^j\delta$ contains $2^{\operatorname{popcount}(j)}$ ones, by factoring into dyadic powers. The final row $j=q$ has two fewer ones because the terms at powers zero and $q$ cancel on the circle. Summing gives $3^k-3$ ones in $q^2$ sites. Reveal exactly the zeros of this nonzero periodic array and place the target on its support by translation. The all-zero array then agrees on every visible site and differs at the target. The visible density $1-(3^k-3)/(2^k-1)^2$ tends to one. The periodic code mechanism is classical Rule 60 on a Mersenne circumference. Here it separates density alone from independent visibility. [Carmona-Pírez et al.](https://arxiv.org/abs/2407.19898).

## Draw and scope

The retained crossing treats a binary word constraint (68W32, PDF p. 178) as a removability question (32D20, p. 76), then makes word visibility itself percolate in time (82C43, p. 202). A separate crossing combined planar convex sets (52A10, p. 137) and group cohomology (20J06, p. 60). It asks what a rotational coboundary of a support function reveals about the original body. The classical circle cohomological equation already supplies the small-divisor obstruction. A possible extra step uses uneven-grid trapezoid quadrature and the bounded variation of the support derivative to estimate stability. The retained erasure model has a distinct, discrete read-cost operation. [Circle cohomology antecedent](https://www.professores.uff.br/kocsard/wp-content/uploads/sites/8/2017/07/6.pdf).

To reproduce the draw, split the output of `pdftotext -layout msc2020.pdf -` on form feeds. On each physical PDF page, match `^[ \t]*(\d\d[A-Z]\d\d)[ \t]+([^\n]+)` with multiline mode. Skip codes ending in `99` and key the entries by code. Sort the distinct two-digit prefixes and call `random.Random("msc2020-third-cinder").sample(prefixes, 8)`. Use the same generator to choose uniformly from sorted codes in each chosen prefix. The 4,969 extracted codes yield the following sequence. Page numbers are 1-based PDF indices.

| Code | PDF page | Label |
|---|---:|---|
| 68W32 | 178 | Algorithms on strings |
| 46H25 | 121 | Normed modules and Banach modules, topological modules (if not placed in 13-XX or 16-XX) |
| 82C43 | 202 | Time-dependent percolation in statistical mechanics [See also 60K35] |
| 52A10 | 137 | Convex sets in 2 dimensions (including convex curves) [See also 53A04] |
| 32D20 | 76 | Removable singularities in several complex variables |
| 83C47 | 204 | Methods of quantum field theory in general relativity and gravitational theory [See also 81T20] |
| 20J06 | 60 | Cohomology of groups |
| 30C85 | 70 | Capacity and harmonic measure in the complex plane [See also 31A15] |

The shape classifications, dyadic triangles, and periodic codewords have the precedents cited above. The search did not establish priority for the exact probe-budget comparison, the erasure experiment, or the simultaneous-time formulation. Run the exact finite checks with `python3 geometry-physics/dyadic-erasure/check.py`.
