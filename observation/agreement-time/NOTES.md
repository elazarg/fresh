# What the instant of agreement remembers

*Maybe an argument leaves its clearest record at the instant both people forget what it was about.*

Two people rank the same labeled names. Whenever a name is called, both move it to the front of their list. Each name $i$ has an independent Poisson clock of known rate $w_i>0$. We hear one click at the first time $T$ the lists agree. We can reset the two hidden lists to their original orders and repeat with fresh clocks. The only observation in each run is $T$.

For example, start from $ABC$ and $BCA$. Calling $A$ makes the lists agree immediately. Calling $B$ leaves $BAC$ and $BCA$, so a later call to either $A$ or $C$ is still needed. In general the click remembers which labeled pairs were in dispute. How well it remembers them depends dramatically on whether we know the timing law exactly or have to estimate it from clicks.

## Which disagreements can be recovered?

**Theorem 1 (proved).** One fixed choice of rates distinguishes all possible labeled disagreement graphs from the exact law of $T$ if and only if the sums $w_i+w_j$ for $i<j$ are pairwise distinct. If either original list is supplied, the recovered graph determines the other list.

The vertices are the names. An edge means the two lists order that pair differently. After any sequence of calls, the called names form a common prefix in order of most recent call. The uncalled names keep their respective original orders. Hence $T>t$ exactly when some disagreement edge has both endpoints uncalled. In particular the two lists themselves are generally ambiguous when both are hidden. Any two identical lists, for example, give $T=0$.

**Proof.** Write $S_G(t)=\Pr_G(T>t)$. For a nonempty set $A$ of edges, let $V(A)$ be their endpoints and $w(V(A))$ their total rate. Inclusion-exclusion gives

$$
S_G(t)=\sum_{\varnothing\ne A\subseteq E(G)}
             (-1)^{|A|+1}e^{-w(V(A))t}.
$$

Compare graphs $G,H$ and choose the edge $e$ of least pair sum $s$ on which they differ. All terms involving only common edges cancel. A term involving a differing edge and any other edge has exponent strictly larger than $s$, since it contains at least one additional positive-rate vertex beyond that differing edge. Distinct pair sums now give
$$
\lim_{t\to\infty} e^{st}\big(S_G(t)-S_H(t)\big)=
\begin{cases}1 & e\in G,\\ -1 & e\in H.\end{cases}
$$
This gives a decoder. Visit the pairs in increasing order of rate sum, subtract the survival function of the edges already found, and take the same scaled limit. A one adds the pair and a zero skips it. Conversely, any single edge can occur on its own by swapping adjacent names. Its clock is exponential with rate equal to the pair sum, so a collision of sums makes two such swaps indistinguishable. ∎

The necessity statement lets both initial lists vary between hypotheses. Fix the first list as $ABCD$ and give those names rates $(1,2,3,4)$. Pairs $AD$ and $BC$ have the same sum. Even so, all 24 choices for the second list give different **mean** agreement times. The checker integrates each survival polynomial exactly, using $\int_0^\infty e^{-kt}\,dt=1/k$. Thus a known reference ranking can make recovery possible at rates that fail the universal criterion.

A subtlety shows up already at rates $(1,2,4,6)$. Move the first name from first place to last. It disagrees with all three others. The edge of rate sum $7$ contributes $+e^{-7t}$ and the intersection of the first two edge events contributes $-e^{-7t}$. The observable coefficient is zero. Subtraction in the decoder recovers the missing edge.

## Ten names and 36 million clicks

**Finite certificate (exact arithmetic).** Give names $0,\ldots,9$ the rates $w_i=1+a_i/52$, with
$$
(a_0,\ldots,a_9)=(0,1,2,4,7,12,20,29,38,52).
$$
All 45 pair sums are distinct. Consider two possible disagreement graphs.

| World | Five disputed pairs |
|---|---|
| A | 07, 18, 29, 35, 46 |
| B | 06, 19, 28, 37, 45 |

For either row, write the five pairs consecutively to make one list, then reverse each pair in place to make the other. Every name has a different disputed partner in the two worlds. Even if told these are the only two possibilities, with equal prior probabilities **every decision rule has success below $2/3$ after 36,000,000 independent, exactly timed clicks**.

Here is a reproducible certificate. For a matching $M$, the first call to either endpoint of each edge has an independent exponential time. The overall click is the last of these times, so its cumulative distribution is
$$
F_M(t)=\prod_{ij\in M}(1-e^{-(w_i+w_j)t}).
$$
Put $s_{ij}=52(w_i+w_j)$, which is an integer. The transformed click $X=e^{-T/52}$ has the law of the minimum of five block maxima, where a block of size $s_{ij}$ contains independent uniform $[0,1]$ samples. Indeed each maximum has CDF $x^{s_{ij}}$. Both worlds have $d=685$ uniform samples in total.

Reveal the samples from smallest to largest. Let $R$ be the rank where the first block is fully revealed. The random ordering of the labels is independent of the sorted sample values. Thus even an observer given $R$ can simulate $X$ by drawing the $R$th order statistic of $d$ fresh uniforms. Bounding the distinguishability of the ranks suffices for observers given the times.

The first $k$ revealed labels form a uniform $k$-subset. Counting those that complete no block gives
$$
b_k=\Pr(R>k)=
\frac{[z^k]\prod_{s}((1+z)^s-z^s)}{\binom{d}{k}},
\qquad \Pr(R=k)=b_{k-1}-b_k.
$$
Let $p$ and $q$ be the resulting rank laws in A and B. The checker verifies $q_k=0$ wherever $p_k=0$ and certifies
$$
D=\sum_{k:p_k>0}\frac{(q_k-p_k)^2}{p_k}
\le \frac{96\,457\,477}{10^{16}} < 10^{-8}.
$$
An independent check computes the same mass at each of the 685 ranks by inclusion-exclusion over completed blocks. For a collection of blocks containing $r$ labels in total, the probability that its last label arrives at rank $k$ is $\binom{k-1}{r-1}/\binom{d}{r}$ for $k\ge r$, and zero otherwise. Summing this over nonempty collections with alternating signs gives $\Pr(R=k)$ by differencing the inclusion-exclusion formula for $\Pr(R\le k)$.

For $N$ independent ranks the likelihood ratio under A has mean one and second moment $(1+D)^N$. Cauchy–Schwarz bounds total variation by $\frac12\sqrt{(1+D)^N-1}$. At $N=36\,000\,000$ we have $(1+D)^N<e^{0.36}<13/9$, giving total variation below $1/3$. Simulating times can only decrease it. The best success probability for two equally likely worlds is $(1+\mathrm{TV})/2$. This proves the stated lower bound.

**Change just the calling rates.** Give names 0 and 7 rate one and all the other names rate two. At $t=\log 2$, put $x=e^{-t}=1/2$. The probabilities of agreement by $t$ are $(1-x^2)(1-x^4)^4=151875/262144$ in A and $(1-x^3)^2(1-x^4)^3=165375/262144$ in B. In **75 runs**, choose B if 46 or more clicks arrive by the deadline, and A otherwise. The two binomial error probabilities are about $0.317804$ in A and $0.329170$ in B. Exact rational sums certify that each is below $1/3$. This setting uses the two specified hypotheses.

## Why a more cleverly chosen fixed setting still has hard cases

**Theorem 2 (proved).** For all sufficiently large even $n$, for *every* fixed choice of $n$ rates in $[1,2]$, two realizable perfect matchings differ in the partners of at least half the names and have click laws at total variation distance at most
$$
\exp(-c\sqrt{n\log n})
$$
for an absolute $c>0$. Consequently, distinguishing all possible disagreements with success at least $2/3$ takes at least $\exp(c'\sqrt{n\log n})$ independent clicks in the worst case, even with exact timestamps. The choice of hard matchings can depend on the rates.

**Proof.** Write $n=2m$ and match the first $m$ names bijectively to the last $m$. There are $m!$ choices. Greedily select a family of permutations at pairwise Hamming distance at least $m/2$. Each selection removes at most $\sum_{j\le m/2}\binom mj j!\le 2^m m^{m/2}$ candidates. Stirling's estimate gives a family of size $\exp(\Omega(m\log m))$. Each differing position changes the partner of one name on each side.

For a matching, write $s$ for each of its $m$ edge rates, all in $[2,4]$. Record the $K$ moments $P_j=\sum_s(s-3)^j$ for $1\le j\le K$, rounding each down to a multiple of $2^{-K}$. Each lies in $[-m,m]$ before rounding. There are at most $(2m2^K+2)^K$ possible records. Take $K=\lfloor a\sqrt{m\log m}\rfloor$ for a sufficiently small absolute $a>0$. The logarithm of the number of records is at most $K^2\log 2+O(K\log m)$, smaller than the logarithm of the family size. Two selected matchings have the same record. Their moments through $K$ differ by at most $2^{-K}$ each, and $P_0=m$ agrees exactly.

For $t\ge1$, consider these two functions of the complex variable $z$:
$$
g_t(z)=\log(1-e^{-tz}),\qquad h_t(z)=\partial_t g_t(z)=\frac{z}{e^{tz}-1}.
$$
On $|z-3|\le2$, we have $\Re z\ge1$ and $|z|\le5$. The logarithm defined by its power series in $e^{-tz}$ and the geometric series for $h_t$ give $|g_t|,|h_t|\le C e^{-t}$ there. Their Taylor coefficients around $3$ are bounded by $C e^{-t}2^{-j}$ by Cauchy's estimate.

Sum each Taylor series over the $m$ edge rates and compare the two matchings. The matched moments through $K$ contribute at most $C e^{-t}2^{-K}$ in absolute difference. The tail costs at most $2Cm e^{-t}2^{-K}$ because $|s-3|\le1$. Thus, writing $L=\log F$ and $\widetilde L=\log\widetilde F$, both $|L-\widetilde L|$ and $|L'-\widetilde L'|$ are at most $C' m e^{-t}2^{-K}$. The bound on the derivative matters because exact timestamps can distinguish distributions even when their CDFs are uniformly close.

We have $|F-\widetilde F|\le |L-\widetilde L|$ since both logarithms are nonpositive. Also $|L'|\le Cm e^{-t}$. Using $F'=FL'$ and integrating gives
$$
\int_1^\infty |F'-\widetilde F'|\,dt \le C'' m^2 2^{-K}.
$$
Below time one each distribution has mass at most $(1-e^{-4})^m$. These estimates bound total variation by $\exp(-c\sqrt{n\log n})$ after absorbing polynomial factors and adjusting $c$. For $N$ independent times total variation is at most $N$ times its one-run value, by coupling the runs independently. The testing bound follows. ∎

**If the rates can be changed between batches, polynomially many runs suffice for any graph.** For each candidate pair $i,j$, give its endpoints rate one and every other name rate two. Observe whether the click comes after $t=\log(8n)$ and write $x=e^{-t}=1/(8n)$. If the pair is disputed, this late-click probability is at least $x^2$ because the two names might both be uncalled. If it is absent, a union bound over edges touching one or zero of those names gives at most
$$
2(n-2)x^3+\binom{n-2}{2}x^4 < x^2/3.
$$
Classify the pair by comparing the observed late fraction with $2x^2/3$. For a disputed pair the lower-tail Chernoff bound gives error at most $\exp(-N x^2/18)$ after $N$ runs. For an undisputed pair the count is dominated by a binomial with success probability $x^2/3$, and the upper-tail bound at twice its mean gives error at most $\exp(-N x^2/9)$. A union bound over the pairs gives recovery with probability at least $1-\delta$ in $O(n^4\log(n/\delta))$ runs total for $0<\delta<1$. All settings can be specified in advance.

**Open here.** What is the best worst-case exponent when a single fixed setting in $[1,2]$ is chosen optimally? Theorem 2 gives a lower bound on the number of runs. A matching upper bound remains open here.

## Sources and verification

The shared move-to-front coupling is classical. Diaconis describes it for the Tsetlin library. Marichal and Mathonet treat the reliability polynomial and the rank distribution of the component that causes failure, called the system signature. The finite certificate above uses that rank representation. Distinct off-diagonal pair sums are the weak Sidon condition for distinct rates. The targeted literature search did not establish priority for either inverse theorem. [Diaconis, *From shuffling cards to walking around the building*](https://ems.press/content/book-chapter-files/27104) · [Marichal and Mathonet, *Computing system signatures through reliability functions*](https://arxiv.org/abs/1209.3163) · [*Largest Sidon subsets in weak Sidon sets*](https://arxiv.org/abs/2602.23282)

Run `python3 observation/agreement-time/check.py` from the repository root. It exhausts all 576 pairs of four-name lists at rates with a three-name resonance and certifies both ten-name testing bounds with rational arithmetic. The asymptotic result uses the proof above.
