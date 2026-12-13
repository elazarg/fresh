# A reversible register is a fair betting problem

[ER51 model](small-width.md) · [Critical limit](scaling.md) · [Solver and checks](check_wagers.py)

**ER55.** Start with one coin and a cap of $W$ coins. At capital
$k$, choose any integer stake $0\le r\le\min(k,W-k)$. A fair coin
takes the capital to $k+r$ or $k-r$. The player may use history
and private randomness. Write $r_j$ for the stake at tick $j$.

Then the optimal guaranteed last-bit bias for a $W$-state
reversible register with a free random program is exactly

$$
                  b(n,W)=\max_{\rm policies}\min_{1\le j\le n}
                  \mathbb E r_j .
$$

Capital is a number of **ranks**, not a physical state or a
record of errors. The fairness constraint emerges from the two
permutations of a reversible update. The expectation at any
time is at most one since $r_j$ never exceeds capital. A player
who goes broke stays broke.

More generally, the two models have the same feasible vectors
of nonnegative lower bounds, one per tick. Thus any tradeoff
between times is preserved.

## First remove the worst input

For each deterministic program, take the vector of mean signed
scores on independent fair input bits. A correct prediction scores
$+1$, an error $-1$. Include all mixtures of these vectors.
Every guarantee valid at each fixed prefix is valid on average.
Conversely, give the program a fresh independent uniform bit
mask at every position. XOR the mask into the input and undo
it on readout. For every fixed prefix the masked prefix is
uniform, and the signed scores are preserved. These choices
are legal under the free-program convention. The result need
not apply with a charged private seed.

Both models give compact convex sets of vectors by mixing finitely
many deterministic policies. For every nonnegative weight vector
$\lambda$ we will show equality of their maximum weighted sums.
This identifies their downward closures by separation, since a
linear functional bounded above on such a closure must have
nonnegative coefficients. Equivalently, for the common guarantee
one can apply finite minimax against an adversary choosing the tick.

## A backward step that only sorts numbers

Under fair input bits, consider the maximum future weighted score
as a function of the current state law $p$. By induction it is
$\sum_i p_i^\downarrow v_i$ for decreasing coefficients $v$.
There is one future program attaining this simultaneously for
every law in the same order. Initially, going backward from
the end, $v=0$.

With current weight $\lambda$, form the list of $2W$ numbers

$$
                    v_j+\lambda,\quad v_j-\lambda,\quad 1\le j\le W.
$$

Sort decreasingly and average consecutive pairs. The resulting
$W$ numbers are the new coefficients.

To see the upper bound, order destination states by their next
probabilities. For each of the two possible input bits a
permutation sends one source state into each destination. One
incoming edge scores $+\lambda$ there and the other $-\lambda$.
Each edge carries half its source probability. Pairing the
sorted list of scores with two copies of each sorted source
probability divided by two maximizes the sum.

For equality, make a bipartite multigraph. Each source gets
two consecutive entries from the sorted list and connects to
their named destinations. Every degree is two. Alternately
color edges around each even cycle, including double edges.
The two colors give the two input permutations. At each
destination predict the color assigned to the plus entry.
Use the future program with state names in the prescribed
destination order. Its expected score for each named state
is $v_j$ by the simultaneous construction, irrespective of the
new law. Thus the calculated value is attained. The proof never
needs to assign a permutation that depends on the realized state.

## Why a wager appears

Let $V(k)=\sum_{i\le k}v_i$, with $V(0)=0$. The first $2k$
entries of the sorted list take a prefix of each sign, with
at least as many plus as minus entries by tie breaking. Write
their lengths as $k+r$ and $k-r$. Maximizing over these choices
gives the new prefix sums

$$
 (\mathcal T_\lambda V)(k)=
 \max_{0\le r\le\min(k,W-k)}
 \left(\lambda r+\frac{V(k-r)+V(k+r)}2\right).
$$

The register starts in one known state given the program, hence
its optimum is the final backward value at $k=1$. The recursion
is exactly that of the betting problem. This proves ER55.

## An exact finite computation

Minimize the weighted optimum over $\lambda_j\ge0$ summing to
one. The result is $b(n,W)$. Introduce variables for each
backward value at each capital and time. Require each value to
dominate the right hand side for **every** legal stake, setting
the terminal values to zero. Minimize the initial value at one.
Backward induction proves equivalence. There are $O(nW)$
variables and $O(nW^2)$ inequalities with rational coefficients.
The corresponding forward program routes occupation mass over
capital and stakes and lower bounds the mean stake at each time.

| States | 4 ticks | 8 ticks |
|---|---:|---:|
| 2 | $1/4$ | $1/8$ |
| 3 | $2/5$ | $2/9$ |
| 4 | $4/7$ | $1/3$ |
| 5 | $8/13$ | $8/21$ |
| 6 | $2/3$ | $10/23$ |
| 7 | $22/31$ | $128/271$ |
| 8 | $3/4$ | $56/111$ |

Run `.venv/bin/python -B complexity/erasure/check_wagers.py 8 7`
for eight ticks and seven states. The checker verifies the value
using both a weighted upper bound and a feasible forward flow,
with exact rational arithmetic.

## Which martingale question is this?

At weights all equal to one the objective is expected total
absolute variation of a bounded martingale with symmetric
integer jumps. Compare [Mertens and Zamir on bounded martingales](https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/maximal-variation-of-a-bounded-martingale/6658F899F9792EA2516A39854317B6FA)
and [Neyman on probability-valued martingales](https://arxiv.org/abs/1208.3164).
Here the starting capital is one, the cap and horizon can grow
together, and the guarantee is for each individual tick. For
example, at $W=3,n=2$ the maximum total variation is $3/2$.
Its average $3/4$ exceeds the attainable uniform bias $2/3$.
