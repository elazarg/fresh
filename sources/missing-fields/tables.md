# When is a partially revealed law forced?

Start with $n$ labels and no distinguished identity. Someone chose a group law on them. Reveal the $n^2$ ordered cells in uniformly random order. A cell tells you $xy=z$, so it mentions up to three labels. Call a label **unseen** if it has never been mentioned in any role. A completion must be a group law on these very labels. Even an isomorphic law counts as different if a cell differs.

**Hitting-time theorem.** For every sequence of finite groups with $n\to\infty$, with probability tending to one, the first time the law is uniquely determined is exactly the first time at most one label is unseen.

In the independent model with retention probability
$$p=\frac{\log n+c}{3n},$$
for fixed real $c$, the number of completions converges in distribution to $Z!$ for a Poisson variable $Z$ of mean $e^{-c}$. In particular the limiting probability of uniqueness is
$$e^{-e^{-c}}(1+e^{-c}).$$
At $c=0$ this is $2/e$. The number of observed cells is then about $n\log n/3$. The result concerns uniqueness, with no efficiency guarantee for finding the completion.

## The stronger statement

Give each cell an independent uniform arrival time in $[0,1]$. Put
$$w=\log\log\log n,\qquad p_\pm=(\log n\pm w)/(3n).$$
Fix $C\ge1$. With high probability, simultaneously at **all times** $t\ge p_-$ and for **all** groups $H$ of size at most $n^C$, every map $f:G\to H$ satisfying all revealed equations agrees off the currently unseen labels with a genuine homomorphism. Conversely the values on unseen labels are arbitrary. The homomorphism is unique.

Three different effects enter the proof. A few equations reduce the number of candidate maps, uniform sampling rules out large errors, and a small set of errors cannot survive a single equation touching it just once.

### 1. Reduce the candidate list before testing it

Use a first independent round of probability $p_-/2$ and a second of probability $(p_-/2)/(1-p_-/2)$ so the union has probability $p_-$. Choose a subset $A\subset G$ of size $\lceil n/(\log n)^{1/4}\rceil$ in advance. For each label $y$ outside $A$ look at equations $ay=z$ with $a,z\in A$. We want all but $o(n)$ labels to have one such revealed equation.

To justify the choice, average first over a uniform $A$ of that size $s$. For fixed $y\ne1$, the permutation $a\mapsto ay$ is fixed-point free. From its cycles choose at least $n/3$ disjoint directed pairs. The count of pairs inside $A$ has mean $\ge s(s-1)/(3(n-1))$ and variance at most its mean by negative correlation for disjoint pairs under sampling without replacement. With probability $1-o(1)$ there are at least $s^2/(8n)$ such pairs. The chance all corresponding cells are missed is then at most $\exp(-p_-s^2/(16n))=o(1)$. The identity can simply be counted as an exception. Thus a deterministic choice of $A$ has expected exception count $o(n)$ over the first round. With high probability this count is $o(n)$ by Markov's inequality.

Values on $A$ and the exceptions determine every candidate map, since $f(y)=f(a)^{-1} f(z)$. For one representative of each target isomorphism type there are at most $\exp(o(n\log n))$ candidates in total. Here we use the bound $\exp(O((\log N)^3))$ on the number of group types of order at most $N$, from [Pyber's enumeration theorem](https://www.math.mcgill.ca/goren/Algebra3/NumberOfGroups.pdf). Relabelling the target preserves the assertion.

Condition on the first round. A candidate wrong on at least $\epsilon n^2$ cells survives the second with probability at most $\exp(-\epsilon p_-n^2/2)$. A union bound works for every fixed $\epsilon>0$. This is why counting all $n!$ relabellings at the start would waste too much.

### 2. Replace a nearly correct map by a homomorphism

For completeness take $\epsilon=1/100$. For fixed $x$ put $D_x(y)=f(xy)f(y)^{-1}$. With $y,z$ uniform independent, $D_x(y)=D_x(yz)$ unless the equation at $(xy,z)$ or $(y,z)$ fails. The two arguments $y,yz$ are independent uniform, so some value $h(x)$ has mass at least $1-2\epsilon$ by the collision probability bound. For any $x,b$ the identity
$$D_{xb}(y)=D_x(by)D_b(y)$$
gives $h(xb)=h(x)h(b)$, since the three majority events intersect. The disagreement set $S=\{x:f(x)\ne h(x)\}$ has size at most $\epsilon n/(1-2\epsilon)<n/50$ by counting failed equations row by row. This is the usual [homomorphism testing argument](https://eccc.weizmann.ac.il/report/2004/052/).

### 3. Rule out every small nontrivial set of errors

Count positions with multiplicity in $(x,y,xy)$. If exactly one position lies in $S$, cancellation forces agreement there too. Thus no such cell has arrived. For a fixed $k$-set $S$ the number of these cells is at least $3kn-6k^2$. Indeed there are $3kn$ incidences and exactly $k^2$ cells for each pair of specified positions in $S$. Subtracting twice the number of position pairs is sufficient even for a triple hit. At most $3k^2$ cells touch the set twice or more.

The probability that some set of size $1\le k\le n/50$ has no single hit at $p_-$ but has a multiple hit by $p_+$ is at most
$$
 \sum_{k\le n/50}\binom nk
 \exp[-p_-(3kn-6k^2)]\,\min(1,3k^2p_+).
$$
The two types of cells are disjoint, hence independent. For $k\le n/\log^2 n$ the first two factors are at most $a^k/k!$ with $a=e^{w+2/\log n}$. Their total after the last factor is at most $3p_+(a^2+a)e^a=o(1)$ since $a\sim\log\log n$. For larger $k$, $\log(en/k)\le1+2\log\log n$ while $p_-(3n-6k)\ge0.96(\log n-w)$, giving a vanishing tail.

Consequently throughout $[p_-,p_+]$ all errors are unseen. With high probability no unseen labels remain at $p_+$ by the first moment below. All later maps then already satisfy the conclusion. Two homomorphisms agreeing on more than half the group coincide because their equalizer is a subgroup.

### 4. Count the surviving completions

The number of cells mentioning any one of a specified set of $j$ labels is $3jn+O(j^2)$ by the same pair count. Hence the $j$th falling factorial moment of the unseen count at fixed $c$ is
$$
 (n)_j(1-p)^{3jn+O(j^2)}\longrightarrow e^{-cj}.
$$
This gives the Poisson law. The same estimates for $j=1,2$ show that at $p_-$ the unseen count is asymptotic in probability to $e^w$ and at $p_+$ it vanishes with high probability. In particular throughout the window fewer than half are unseen.

For a competing law take $H$ to be that group and $f$ the identity on labels. The resulting $h$ is injective on more than half the labels, hence an isomorphism. So the alternatives are precisely the laws transported by permutations of unseen labels. Two such permutations cannot give the same law unless equal, since a nonidentity automorphism fixes at most half the group. With $j$ unseen labels there are exactly $j!$ completions. Earlier than the window the two or more completions already present at $p_-$ remain possible. This proves both assertions.

## Why this might be a subject

The [quadrangle criterion literature](https://www.sciencedirect.com/science/article/pii/S0195669801905487) treats reconstruction from damaged group tables. Here a random revelation process singles out a stopping time and constrains maps to many other algebras at once. There are two distinct frontiers.

* **Algebra.** Which finite quasigroups or other classes of algebras have the same last-unseen-label law? The counting of single hits only needs unique solution in every slot. The correction of nearly valid maps and the count of target types need separate arguments.
* **Computation.** Can the unique group be reconstructed in randomized polynomial time in this same window, uniformly in its isomorphism type? The shortlist in the proof can still be exponentially large. For a known elementary abelian group, solve the revealed equations over its prime field. After removing unseen variables the solution space is the restrictions of all linear functionals by the stronger statement. A basis gives coordinates for seen labels and the remaining labels receive the unused vectors in any order.

An unrestricted target would ask whether the partial group presentation itself has stabilized, a much stronger question. The proof gives no such conclusion.
