# How long a frustrated loop can an Ising spectrum hide?

One magnet has a frustrated triangle, another has no cycle shorter than six, and their entire classical zero-field energy histograms agree. Each has 18 spins, 20 bonds and maximum degree three. The doubling is the largest possible discrepancy for three cycles. With more cycles the sharp discrepancy grows exponentially. The variance of a single random bond-flip experiment recovers every cycle length and its sign.

## The model and its spectral invariants

A cactus is a connected simple graph in which each edge belongs to at most one simple cycle. Give every bond a sign $J_e\in\{-1,1\}$. At zero external field the energy and partition function are
\[
H(x)=-\sum_{uv\in E} J_{uv}x_ux_v,\qquad Z(\beta)=\sum_{x\in\{-1,1\}^{V}}e^{-\beta H(x)}.
\]
Call a cycle negative, or frustrated, when its bond signs multiply to $-1$. Write $g$ for the length of a shortest negative cycle when one exists. The data in the inverse problem are the multiplicities of all energies, equivalently $Z(\beta)$ for all $\beta>0$ by linear independence of exponentials.

Let $v=|V|$, $m=|E|$, $r=m-v+1$, and let $p_l,n_l$ count positive and negative cycles of length $l$. There are $r$ cycles. Indeed, removing one edge of each cycle leaves a spanning tree. The spectrum determines $v$ from the total multiplicity $2^v$ and $m$ from the uniform-spin mean of $H^2$. In this mean every pair of distinct edges contributes zero, since at least one spin appears exactly once.

The sign of the product of $J_{uv}x_ux_v$ on a cycle is fixed. Thus every negative cycle needs an unsatisfied bond. One can choose exactly one such bond per negative cycle and satisfy every other bond. To see this, propagate spins on a spanning tree from either choice of root spin. The prescribed satisfaction pattern extends across every deleted edge by the cycle parity condition. Consequently the minimum energy is $-m+2q$ with $q=\sum_l n_l$, and its multiplicity is $2\prod_l l^{n_l}$. In particular $q$ and the product of all negative cycle lengths are spectral invariants.

Set $t=\tanh\beta$. Expanding each exponential as $\cosh\beta(1+tJ_{uv}x_ux_v)$ and summing over spins keeps precisely the even edge subsets. Each is a unique union of whole cycles, since even subsets decompose into simple cycles and cactus cycles are edge-disjoint. Hence
\[
Z(\beta)=2^v(\cosh\beta)^m P(t),\qquad
P(t)=\prod_l(1+t^l)^{p_l}(1-t^l)^{n_l}.
\]
The high-temperature expansion is classical, and graphs with identical Ising spectra have long been studied. Here the interaction signs permit cancellations between cycles. The bounds below concern finite signed cacti with equal bond magnitudes. [Cipra, *An Introduction to the Ising Model*, §2](https://www2.stat.duke.edu/~scs/Courses/Stat376/Papers/isingIntro.pdf) · [Vinci et al., *Hearing the Shape of the Ising Model*](https://www.nature.com/articles/srep05703)

Replace each $1+t^l$ by $(1-t^{2l})/(1-t^l)$. The exponents in the resulting rational product $P=\prod_l(1-t^l)^{e_l}$ are
\[
e_l=n_l-p_l+p_{l/2},
\]
where nonintegral subscripts count as zero. They are unique. If two exponent lists differed first at $l$, the coefficient of $t^l$ in the ratio of the products would be the negative of that exponent difference. This proves a complete test for equality of the zero-field spectra of signed cacti. The test is equality of $v,m$ and every $e_l$.

## Sharp distortion of the shortest negative cycle

**Theorem.** Fix a cycle rank $r$ and a number $1\le q\le r$ of negative cycles. Over pairs of signed cacti with identical spectra and these parameters, the greatest possible ratio of the larger to the smaller $g$ is
\[
\begin{cases}
1 & (q=1),\\[2pt]
2^{r-q} & (q\ge2).
\end{cases}
\]
The maximum is attained by graphs of maximum degree at most three with identical degree sequences.

For $q=1$, the ground-state multiplicity equals $2g$. For $q\ge2$, label the pair $A,B$ with $g_A=L\le g_B$. On a doubling chain $l=u2^i$ for odd $u$, sum the exponent formula from $u$ to $l$ in steps of doubling. Equality of the spectra gives
\[
p_l^A-p_l^B=\sum_{j=0}^{i}(n_{u2^j}^A-n_{u2^j}^B).
\]
Take $l=L,2L,4L,\ldots$ while $l<g_B$. At each such length the sum on the right contains a negative cycle of $A$ and no negative cycle of $B$. Thus $A$ has a positive cycle of every one of those lengths. There are only $r-q$ positive cycles, so $g_B\le 2^{r-q}L$.

For equality put $d=r-q$, take any $L\ge3$ and set $M=2^dL$. Make two lists of signed cycles as follows.

| Graph | Two negative cycles | $d$ positive cycles | Additional $q-2$ negative cycles |
|---|---|---|---|
| $A$ | $L$, $2^dM$ | $L,2L,\ldots,2^{d-1}L$ | all of length $M$ |
| $B$ | $M$, $M$ | $M,2M,\ldots,2^{d-1}M$ | all of length $M$ |

For $d=0$ both positive lists are empty. Using
\[
(1-z)\prod_{j=0}^{d-1}(1+z^{2^j})=1-z^{2^d}
\]
gives the common polynomial $(1-t^M)^{q-1}(1-t^{2^dM})$. Its degree is the total cycle length in either graph. Take vertex-disjoint cycles and join consecutive cycles by a bridge, using distinct attachment vertices in each interior cycle. This gives equal vertex counts, equal bond counts, and exactly $2(r-1)$ vertices of degree three in each graph. All remaining vertices have degree two. Their shortest negative cycles have lengths $L$ and $M$ respectively.

Taking $r=3,q=2,L=3$ gives the 18-spin example. Its signed cycles have lengths $3^-,3^+,12^-$ and $6^-,6^-,6^+$. The common normalized polynomial is $(1-t^6)(1-t^{12})$, the minimum energy is $-16$, and both models have 72 ground states. Over all unbalanced cacti of rank $r\ge2$, the sharp ratio is $2^{r-2}$.

## A random bond reveals the missing cycles

Choose one of the $m>0$ bonds uniformly and reverse its interaction sign. For each temperature, let $P_e$ be the normalized polynomial of the perturbed system. The mean over bond choices is already determined by the original curve through differentiation.
\[
\frac1m\sum_e P_e(t)=P(t)-\frac{2t}{m}P'(t).
\]
In the even-subgraph expansion each monomial of degree $k$ changes sign for exactly $k$ choices, proving the identity for arbitrary simple signed graphs.

**Recovery theorem.** On a cactus, the original curve and the variance of the perturbed partition function over the random bond, as functions of temperature, determine every $p_l,n_l$.

The known common normalization converts the measured variance to that of $P_e$. Together with the mean, it therefore gives the rational function $S(t)=\sum_e(P_e/P-1)^2$. A bridge contributes zero. An edge on a cycle of length $l$ and sign $s$ replaces $1+st^l$ by $1-st^l$. Thus
\[
\frac{S(t)}4=\sum_l l\,t^{2l}\left(\frac{p_l}{(1+t^l)^2}+\frac{n_l}{(1-t^l)^2}\right).
\]
Recover successive lengths in ascending order. After subtracting the terms of known smaller lengths, the coefficient of $t^{2l}$ gives $l(p_l+n_l)$. From $e_l-p_{l/2}$ one already knows $n_l-p_l$. Together these two integers determine both counts. This uses only the variance at each temperature and requires no persistent edge labels across measurements.

For the 18-spin pair the variance first distinguishes the two at degree six in $t$. In graph $A$ the two triangles contribute $3+3=6$ to $[t^6]S/4$, while graph $B$ first contributes at degree twelve. The averages agree identically.

A next test is to allow two cycles to share a path, starting with three internally disjoint paths between the same terminals. An edge flip can then change two cycle terms simultaneously. Does the variance curve still determine the signed cycle-length histogram for graphs whose blocks are cycles or such three-path graphs?

Run `python3 geometry-physics/ising-frustration/check.py` to enumerate both 18-spin energy histograms, compare every bond flip by direct integer counts, and check the dyadic bounds on a census of short cycle lists.
