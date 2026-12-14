# When a binary observation first shows the arrow of time

A stationary biased walk on an $n$-cycle can hide its direction from every binary block shorter than $\lfloor 2n/3\rfloor$. For $n\ge6$ this delay is sharp among all binary labelings. A walk that records whether it is on one of three marked sites attains the bound, and its signal at the first distinguishing block is available in closed form.

## Three marks

Write the distinct clockwise gaps between the marks as $a<b<c$, choosing the orientation so the successive gaps occur in that order. Put $s=a+b$ and $L=s+1$. Start at a uniformly random vertex and first suppose each step is clockwise.

The first asymmetric contiguous block has length $L$. Indeed, all-one moments of order one and two are invariant under reversal on a stationary binary cycle. A shorter block cannot contain all three marks, since the shortest arc covering them has $s$ steps. All moments of order three or higher therefore vanish on these blocks, and inclusion-exclusion gives equality of the full forward and reversed laws. At length $L$, the all-one event at offsets $0,a,s$ has probability $1/n$ forward and zero in reverse. At offsets $0,b,s$ these values exchange. Every other all-one moment agrees. If two of the three gaps coincide, the marking has a reflection axis and every block is reversible.

The maximum of $L=n-c+1$ over three distinct gaps on the $n$-cycle is $\lfloor 2n/3\rfloor$ for every $n\ge6$. Distinctness gives $n\le 3c-3$. For $n=3m,3m+1,3m+2$, respectively, the increasing triples ($m-1,m,m+1$), ($m-1,m,m+2$), and ($m-1,m+1,m+2$) attain the bound. Exactly three probes suffice at the displayed unequal offsets. Two probes at any lag have a symmetric joint law, since stationarity makes their marginals equal.

## A sharp bound for every period

Let $w$ be a circular word of length $n$. Write $C(v)$ for the number of starts at which the contiguous word $v$ occurs, and write $v^R$ for its reversal. If $w^R$ is a rotation of $w$, every block law is reversible. Otherwise some block law differs from its reversal, since the length-$n$ blocks are precisely the rotations of $w$ counted with multiplicity. Let $L$ be the first length at which the counts differ. Length-one counts always agree.

Put $\ell=L-2$. For a core $u$ of length $\ell$, form the matrix indexed by letters $a,b$
$$
D_u(a,b)=C(aub)-C(bu^Ra).
$$
The row sums are $C(au)-C(u^Ra)$ and the column sums are $C(ub)-C(bu^R)$. They vanish by symmetry at length $L-1$. Choose $u$ with $D_u\ne0$. A nonzero matrix with zero row sums has at least two nonzero columns. The equal forward and reflected column totals imply that each such column $b$ has $C(ub)>0$. Thus $u$ has at least two distinct right extensions. Since $D_{u^R}=-D_u^{\mathsf T}$, the same holds for $u^R$.

Let $P(j)$ count the distinct length-$j$ factors, with $P(0)=1$. Every factor has at least one right extension and each length-$(j+1)$ factor has a unique length-$j$ prefix. Consequently $P(j+1)-P(j)$ is the sum over length-$j$ factors of the number of their right extensions minus one.

If $u\ne u^R$, let $t$ be their longest common suffix length. Their longest common prefix also has length $t$. Reversal pairs the first mismatch with a distinct mismatch, so $2t+2\le\ell$. The suffixes of $u$ and $u^R$ of every length $j$ from $0$ to $\ell$ each have at least two right extensions. They supply one such factor for $j\le t$ and two for $j>t$. Summing the resulting increments gives
$$
n\ge P(\ell+1)\ge 1+(\ell+1)+(\ell-t)\ge \frac{3(\ell+2)}2=\frac{3L}2.
$$

If $u=u^R$, the matrix is skew-symmetric. A nonzero row must contain two nonzero off-diagonal entries because its sum is zero. Skew-symmetry then gives at least three nonzero columns, so $u$ and every suffix of $u$ have at least three right extensions. This case requires at least three letters, and it gives $n\ge P(\ell+1)\ge 1+2(\ell+1)=2L-1\ge 3L/2$. For example, the ternary circle $00102$ first differs at length three, with $D_0(0,1)=D_0(1,2)=D_0(2,0)=1$.

Thus any circular word that differs from its reflection up to rotation has a distinguishing block of length at most $\lfloor 2n/3\rfloor$. The three-mark words attain the bound for every $n\ge6$ over any alphabet that allows two symbols.

## Lazy walk and observation noise

Now let the walk step clockwise with probability $p$, counterclockwise with probability $q$, and stay put with probability $1-p-q$, all strictly positive. The stationary reversal swaps $p,q$. For a fixed step path, lift its successive locations to integers relative to the start. Take $L$ to be the first asymmetric deterministic block length for any labeling, and put $s=L-1$. When the lifted locations span at most $L-2$, the observation law is a marginal, possibly reordered or with repeated coordinates, of a deterministic block of length at most $L-1$. Its law therefore equals the law for the path with all step signs reversed. For any block shorter than $L$ this pairs all contributions. At length $L$, only the two strictly monotone paths remain, so the forward-minus-reverse probability vector is the deterministic difference multiplied by $p^s-q^s$. Consequently for $p\ne q$ the walk has exactly the same first asymmetric block length as the circular word, for every labeling. A reflection-symmetric word gives symmetric blocks at every length by the same pairing. The hidden chain is mixing and has relative entropy rate $(p-q)\log(p/q)$ against its reversal.

Return now to the three marked sites. Write $\delta_i$ for point mass at $i$ and $D=\delta_1-\delta_0$. The deterministic signed difference at $L$ has factors $D$ at offsets $0,s$, $\delta_1\otimes\delta_0-\delta_0\otimes\delta_1$ at offsets $a,b$, and $\delta_0$ at all other offsets, with overall coefficient $1/n$. Its all-one moments agree with the two signed moments above, which determines the measure. Its total variation norm as a difference of probability laws is half its $\ell^1$ norm, or $4/n$.

Under independent bit flips with probability $\epsilon$, each of the endpoint differences and the two-site antisymmetric factor is multiplied by $1-2\epsilon$. The remaining factors are probability measures, so the first distinguishing TV for $p\ne q$ and $\epsilon\ne1/2$ is exactly
$$
\frac{4}{n}\,\left|p^s-q^s\right|\,\left|1-2\epsilon\right|^3.
$$
The signed difference for the specific all-one event at offsets $0,a,s$ is $(p^s-q^s)(1-2\epsilon)^3/n$.

## Continuous time

Give clockwise and counterclockwise jumps rates $\lambda,\mu>0$, with $\lambda\ne\mu$. The difference between the all-one probabilities at times $0,t,3t$ and $0,2t,3t$ is
$$
\frac{(\lambda^s-\mu^s)(2^b-2^a)}{n\,a!\,b!}\,t^s + O(t^{s+1}).
$$
Paths with fewer than $s$ jumps cancel against the reflected step paths, since their spatial span is shorter than $s$. At exactly $s$ jumps, only monotone paths can reach all three marks. Monotone paths making all $s$ jumps in one time interval can also register three positive readings by sampling a mark twice. The two placements contribute equally in total to both schedules because the interval lengths are swapped. This cancellation also covers the extra arc when $c=a+b$. Among paths visiting three distinct marks only the splits $(a,b)$ and $(b,a)$ remain in the subtraction. The clockwise path across the two smaller gaps uses $a$ jumps in the first segment and $b$ in the second, with weights proportional to $1^a2^b/(a!b!)$ at the first set of times and $2^a1^b/(a!b!)$ at the reflected times. Counterclockwise interchanges $a,b$. Paths with more jumps have total probability $O(t^{s+1})$. The three probes thus distinguish the time orientations for all sufficiently small positive $t$. The discrete delay survives as the exponent of the short-time signal.

## Scope and related reconstruction results

A length-$k$ deterministic observation law is the cyclic multiset of contiguous $k$-mers divided by $n$. Reflection equality of all probes on at most $k$ positions is equality of the cyclic $k$-decks of the mark set and its reflection. The latter compares translated position sets, with arbitrary offsets. [Ota and Manada on circular substring reconstruction](https://doi.org/10.1587/transfun.2023TAP0015) and [Keleti and Kolountzakis on the cyclic 3-deck](https://arxiv.org/abs/math/0603415).

Every triple with distinct positive gaps fits in a contiguous window of length $\lfloor 2n/3\rfloor$, by cutting its largest gap. Triples with repeated gaps have reflection symmetry as translation classes. Hence reversal invariance of the contiguous window at that length implies equality of the full cyclic 3-decks. Keleti and Kolountzakis show that equality of full cyclic 3-decks alone forces reflection symmetry of the mark set when $n$ is a power of an odd prime, a product of at most three odd primes counted with multiplicity, or in $\{2,4,6,8,10\}$. [Keleti and Kolountzakis](https://arxiv.org/abs/math/0603415).

Pebody's cyclic 6-deck reconstructs mark sets at every period. Any set of six offsets fits inside a window of length $\lfloor 5n/6\rfloor+1$, which gives a longer contiguous bound that applies to reconstruction up to rotation. The biased ring also appears in earlier work on entropy production, where the reported observable uses the signed displacement. [Pebody](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/reconstructibility-of-finite-abelian-groups/AC34CE37E4EADC905C023A24E93C9951) and [Knotz, Muenker, Betz and Krüger](https://arxiv.org/abs/2302.07709).

For a structural approach, form the directed de Bruijn multigraph whose vertices are $(k-1)$-mers and whose edge copies are the observed $k$-mers. Reading its Euler tours gives all circular words with that spectrum. The arrow question asks whether reversal can produce a different spelling when the spectrum is reversal-invariant. Related reconstruction results use interleaved maximal repeats or, for linear factors, $k$-switchings. Any use of a repeat criterion here must distinguish tour permutations that spell the same circle. For example, a single mark at position $n-3$ gives pairs of maximal zero repeats at starts $(0,n-2)$ and $(n-2,n-1)$ of lengths $n-3$ and $n-2$. They interleave under the convention allowing a shared start. Yet every spectrum already gives the total number of marks, and one mark determines the circle up to rotation. [Shomorony, Courtade and Tse on interleaved repeats](https://people.eecs.berkeley.edu/~courtade/pdfs/ReadErrorsDNA_ISIT2015) and [Karhumäki, Puzynina, Rao and Whiteland on $k$-abelian equivalence](https://arxiv.org/abs/1605.03319).

Run `python3 arrow_check.py` for the exact discrete and continuous calculations and the exhaustive necklace checks through period 17 for binary words and period 8 for ternary words. Add `--extended` for the separate bit-packed check of the upper bound at periods 18 through 22.

## Related experiment

[One calibrated displacement](../../complexity/foundations/pair-dials.md#the-same-dials-test-the-direction-of-time)
changes the passive experiment. Read the sign before a random step
and again after applying a known clockwise step. The pair law detects
bias for every marking that is not fixed by shifting twice.
