# RU9 · The exact price of finding all the marks

The [single-bit memory lower bound](probes.md) reduces a streaming
machine to a different task. Recover all $N$ hidden bits of a
read-only table. Each row has one marked cell among $M$ columns.
A probe returns blank or the bit in that cell. Let $T$ be the total
probe budget, with arbitrary adaptive choices and free local work.

Suppose all $(2M)^N$ tables are equally likely. With no preprocessing
advice the best probability of recovering **every** bit is exactly
$$
 p(T)=2^{-N}\left(1+\sum_{k=1}^N
               2^{k-1}\Pr(U_1+\cdots+U_k\le T)\right)
$$
where the $U_i$ are independent uniform integers in $[1,M]$.
One optimal strategy finishes searching each row before opening the
next. In fact the same strategy maximizes the probability of at
least $k$ discoveries simultaneously for every $k$.

For example with four rows, four columns and four probes the optimal
probability is $97/512$ or about $18.9\%$.
The elementary transcript bound in RU8 need not be tight.

## Proof by remaining lengths

Never repeat a probe or inspect a row whose mark is known. Given
any transcript, remaining marks in unfinished rows are independent,
each uniform on the untested cells of its row. Their bits are still
independent fair coins. This follows by conditioning on the exact
queries and replies, which impose separate restrictions on each row.
For randomized strategies first fix the coins.

If $K$ marks are found, the best conditional probability of a correct
whole vector is $2^{K-N}$. Since
$2^K=1+\sum_{k=1}^K2^{k-1}$, it suffices to maximize all the tail
probabilities of $K$ at once.

For unfinished rows with sorted remaining lengths
$d_1\le\cdots\le d_l$, the maximum chance of at least $k$ further
discoveries in $t$ probes equals the probability that independent
uniform ranks on $[1,d_1],\ldots,[1,d_k]$ sum to at most $t$.
Use the trivial boundary values for $k=0$, $k>l$ and $t=0$.
Processing shortest rows first attains the formula.

To prove optimality, induct on $t$. A first query in any of the
first $k$ rows gives exactly the proposed probability under optimal
continuation. A hit removes that row and leaves the other $k-1$
among the shortest. A miss decreases its length by one and leaves
the same $k$ shortest rows available. These are the two terms from
conditioning that row's uniform rank on whether it is one.

Compare probing a row $j>k$ to probing row $k$.

* On a hit both strategies now need $k-1$ successes and have the
  same $k-1$ shortest lengths.
* On a miss the sorted $k$ shortest lengths after probing $j$ are
  coordinatewise at least as large as after probing $k$. The chance
  given by the induction formula can only decrease.
* The hit probability $1/d_j$ is at most $1/d_k$. The continuation
  after a hit on row $k$ is at least as favorable as after a miss,
  since the latter adds one more positive rank to the required sum.
  If $d_k=1$ a hit is certain and the same comparison follows by
  dropping the additional positive rank on a miss in row $j$.

Thus no outside choice helps. This proves the simultaneous claim
and the formula for $p(T)$.

## From average success to worst-case advice

Let $A(T)$ be the least number of bits a preprocessor must supply
for a fixed program to solve every table with $T$ probes. The advice
can depend on the whole table and is readable for free. Write
$L=(2M)^N$. Then
$$
 \left\lceil\log_2\frac1{p(T)}\right\rceil
 \le A(T)\le \min\left\{N,\,
 \left\lceil\log_2\left\lceil\frac{1+\ln L}{p(T)}\right\rceil
                                               \right\rceil\right\}.
$$
The lower bound follows by a union bound over the programs selected
by each advice string. For the upper bound, the table space admits
a transitive symmetry group. Independently permute columns within
each row and optionally complement its bit. An algorithm can query
the transformed table with one actual probe per transformed probe
and undo the complements on its guessed output.

Transform the optimal deterministic algorithm independently at random
$J=\lceil(1+\ln L)/p(T)\rceil$ times. For any fixed table each version
succeeds with probability $p(T)$ by transitivity. The expected number
of tables missed by all versions is at most $Le^{-Jp(T)}<1$. Fix
a list missing none. The preprocessor supplies the index of a working
version. This proves the upper bound, including the option of just
sending all bits. The list may be enormous. Program storage is free
here and must be independent of the actual table.

For $M=N$ the bounds differ by $O(\log N)$ advice bits over the entire
tradeoff. This upper bound concerns recovering the whole vector with
a **total** budget. Only the lower bound transfers automatically to
the streaming problem, which has to recover each coordinate separately
from its own prefix.

The [separate-budget analysis](local.md) and [streaming tradeoff](advice.md)
address the restriction to one requested row at a time. The
[pooled asymptotic](pooled.md) evaluates the leading rate of this
whole-vector formula.

[Exact dynamic programming checks](check_short.py) · [Streaming reduction](probes.md)
