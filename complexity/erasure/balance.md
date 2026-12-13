# A small seed that defeats an entire family of counting arguments

Can one design around the [nonuniform seed bound](reweight.md)?
There is a distinction between matching a channel's answer
frequencies and implementing those answers with little memory.

**ER25.** For three-letter equality at any fixed $0<p<1/2$,
there are deterministic schedules driven by a single private
initial state with the following properties.

* Every question at every time on every word has error at most $p$.
* The initial state has $O(\log n)$ possible values and bounded
  entropy. No further random choices are made.
* The distribution of the answer sheet on each fixed prefix
  is within $O(1/n)$ in total variation of the optimal channel.
* The sum $\sum_i\mathbb E\exp(G_i)$ in [ER24](reweight.md#a-bound-that-uses-the-actual-paths)
  is bounded independently of $n$. Thus every test law in ER24
  gives at most constant excess.

Nevertheless **any reversible realization of these schedules
needs at least $3^n$ states**. They are a counterexample to the
sufficiency of the tests. They do not settle whether bounded
entropy suffices at optimal width.

At $p=\sqrt5-2$ this also places the seed support required just
to pass those tests between order $\ln n/\ln\ln n$ and order
$\ln n$. The uniform-seed tests at the same tolerance always
give at least half a logarithm of excess up to constants.

## Work in coordinates relative to the last letter

Number letters modulo three. The possible relative sheets are
the six singleton and pair subsets of $\{0,1,2\}$. A relative
sheet $A$ on letter $x$ means the actual sheet $x+A$. The
optimal law $P$ of relative sheets is independent of $x$ by
[permutation symmetry](equality.md#why-these-numbers-decide-it).
All six masses are positive because both sizes have positive
weight at three letters and the tilt is finite. Its mean score
$g(0,A)$ is zero. Each of the three errors has probability $p$.

Let $T$ be the point mass on $\{0\}$, always truthful, and $W$
the point mass on $\{1\}$, always wrong about the true letter.
Write $g_W=g(0,\{1\})<0$. Choose a fixed constant $C$ with
$Cp>4$ and let $J=\lceil\log_2 n\rceil$. We work at sufficiently
large horizons. At level $j=1,\ldots,J$ prescribe the law

$$
P_j=(1-C/n-j/n)P+(C/n)T+(j/n)W.
$$

The first perturbation creates accuracy slack. The second allows
a rare seed at a high level to incur a slightly worse total score.
Without that second adjustment, summing a constant contribution
over the growing number of levels could give a divergent bound.

## Rounding in two directions

Choose a constant integer $h$ so large that $hP_j(A)>20$ for
all levels and sheets at large $n$. Put $h$ seeds at each level,
each with weight $2^{-j}/h$, and give one last seed the remaining
weight $2^{-J}$. This has bounded entropy since
$\sum_{j\ge1}j2^{-j}=2$.

Divide time into blocks of $h$ ticks, with a possibly incomplete
last block. In each block $b$ we want a list of $h$ sheets at
each level. The following rounding has two simultaneous effects.
At one fixed time the errors in the weighted mixture telescope
across levels. For one fixed seed they telescope over time.

For five sheets separately put $f_{0,A}=0$ and

$$
f_{j,A}=\{2f_{j-1,A}+hP_j(A)\},
\qquad
e_{j,A,b}= f_{j,A}-
(\lfloor b f_{j,A}\rfloor-\lfloor(b-1)f_{j,A}\rfloor),
$$

where braces denote fractional part and $b$ starts at one.
Take $e_{0,A,b}=0$. Each error has magnitude at most one and
its sum over any initial string of blocks lies in $[0,1)$.
For the sixth sheet choose its error to make the six errors sum
to zero. Its magnitude and the magnitude of its partial sums
are at most five.

Use the counts

$$
N_{j,A,b}=hP_j(A)+2e_{j-1,A,b}-e_{j,A,b}.
$$

The fractional-part recursion makes the first five counts
integers. The sixth is an integer since all six sum to $h$.
They are nonnegative by the choice of $h$. In a block, cycle
the list of these counts through the $h$ seeds at that level,
one position per tick. Thus at any tick the frequency at the
level is $N_{j,A,b}/h$ and over a complete block each seed
sees that same multiset. The last seed always uses $W$.

## Checking the two directions

**For a fixed request.** The difference between the actual
mixture and $\sum_{j=1}^J2^{-j}P_j+2^{-J}W$ in each sheet
coordinate is exactly $-2^{-J} e_{J,A,b}/h$.
The sum of the absolute errors is at most $10/(hn)$.
We may take $h>20$. Since $\sum j2^{-j}\le2$ and $2^{-J}\le1/n$,
each error probability is at most

$$
p-(1-2^{-J})Cp/n+2/n+1/n+10/(hn)\le p
$$

for sufficiently large $n$. The same estimates give the total
variation claim. None of these bounds average over input words.

**For a fixed seed.** Across complete blocks the cumulative
discrepancy in each sheet count relative to $P_j$ is at most
15. The incomplete block changes that by at most $h$.
Consequently every seed at level $j$ has total score

$$
G_i=n\,\mathbb E_{P_j} g(0,A)+O(1)
=C g(0,\{0\})+j g_W+O(1).
$$

This holds on every word since the score is translation invariant.
Summing exponentials gives at most a constant times
$h\sum_{j\ge1}e^{j g_W}$ plus $e^{n g_W}$, which is bounded.
Finitely many small horizons can answer exactly.

## Why the example is expensive

Given the seed and time, the relative sheet is fixed. Its three
translates are distinct. The actual answer sheet therefore identifies
the last letter. Knowing the last letter and the current state,
invert one transition and repeat. Even one fixed seed requires
$3^n$ distinct terminal states. Storing the word and seed suffices
to implement the schedules reversibly.

The example also makes the number of pair sheets fixed by the
seed, which [ER26](hidden.md) independently rules out for a
constant-excess solution. It is possible to pass the test of
individual error sets and yet fail to use the input to regulate
the computation.
