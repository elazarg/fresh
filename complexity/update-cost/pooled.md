# RU13 · What is unused search time worth?

Start with $N$ rows and $N$ columns, one marked cell in each row.
Positions and hidden bits are independent and uniform. The score is the
probability of getting **every** bit right. Fix a total allowance of
$Nq$ probes. Does it matter who can spend the unused probes when a
search ends early?

For $q\to\infty$ with $q=o(N^{1/5})$ the exact leading rates are

| Budget rule | Natural log of success probability relative to blind guessing |
|---|---|
| $N$ separate algorithms, each with $q$ probes of any cells | $q+o(1)$ |
| One algorithm with $Nq$ probes | $\lambda q+O(1)$ |

Here $\lambda=1.593624260\ldots$ is the unique positive solution of
$$
                  \lambda=2(1-e^{-\lambda}).
$$

Thus pooling multiplies the success probability by
$\exp((\lambda-1)q+O(1))$. Both absolute probabilities are still
small, since blind guessing succeeds with probability $2^{-N}$.
For $q=\ln N+O(1)$ the improvement factor is of order
$N^{0.593624260\ldots}$.

Two examples give a sense of scale.

* On **two rows of three cells**, four reads split two apiece give
  optimal success $25/36$ by [exhaustive tree search](check_local.py).
  With one pool of four, the first mark is certain and the second
  is found for six of the nine possible pairs of positions.
  Guessing on the other three gives $30/36$, optimal by RU9.
* On the square table with just **one read per row**, the separate
  gain over guessing tends to $e$. The pooled gain is exactly
  $(1+(1+2/N)^N)/2$ since $\Pr(S_k\le N)=\binom Nk/N^k$ in the
  notation below. Thus the limiting ratio is $\cosh(1)$.

The [separate budget theorem](local.md) allows each algorithm to look
outside its row. By the [exact shared-budget optimum](search.md), the
pooled machine attains its bound simply by finishing one row before
searching the next. So the improvement can be realized entirely by
transferring unused probes, without sophisticated joint decoding.

## Proof for the pooled machine

Use an infinite sequence of independent uniforms $U_i$ on
$\{1,\ldots,N\}$ for the number of probes to finish successive rows.
Let $S_k=\sum_{i=1}^k U_i$ and stop at
$\tau=\min\{k:S_k>Nq\}$. The number of marks found in the finite
problem is $\min(N,\tau-1)$. By RU9 the improvement over guessing
is the expectation of two to this power.

Choose $\lambda_N>0$ so that
$$
             \frac2N\sum_{j=1}^N e^{-\lambda_N j/N}=1 .
$$
The left side decreases continuously from two to zero. On a fixed
neighborhood of its limiting root it differs from the integral
$2\int_0^1 e^{-\lambda x}\,dx$ by $O(1/N)$, by monotonicity of
the integrand. The integral has strictly negative derivative there.
Hence $\lambda_N=\lambda+O(1/N)$.

Change the probabilities of the independent $U_i$ to
$(2/N)e^{-\lambda_N j/N}$ at value $j$. Write $\mathbb E_*$ for
expectation under this new law. For any event $A$ determined by
the stopped sequence, multiplying the probability ratios gives
$$
 \mathbb E[2^{\tau-1}{\bf1}_A]
     =\tfrac12\mathbb E_*[e^{\lambda_N S_\tau/N}{\bf1}_A].
$$
This is a finite sum since $\tau\le Nq+1$. The overshoot beyond
$Nq$ is at most $N$. Take $A$ to be the full space for an upper
bound and $\{\tau\le N\}$ for a lower bound on the finite problem.

Under the new law, each sequence of $N$ ranks has probability
at most $(2/N)^N$. At most $\binom{Nq}N$ positive integer sequences
have sum at most $Nq$, by recording their increasing partial sums.
Thus $\Pr_*(\tau>N)\le(2e q/N)^N$. The finite improvement factor lies
between
$$
   \tfrac12 e^{\lambda_N q}\big(1-(2e q/N)^N\big)
           \quad\text{and}\quad
   \tfrac12 e^{\lambda_N(q+1)} .
$$
This proves the pooled estimate throughout $q=o(N)$.

## What the constant predicts about preprocessing

At a fixed target probability $1-\epsilon$ over the random table,
a family of strategies selected by advice needs at least
$\log_2((1-\epsilon)/p)$ bits if one strategy succeeds with
probability at most $p$. Conversely take
$\lceil\ln(1/\epsilon)/p\rceil$ random symmetries of an optimal
strategy. The same transitivity argument as in [RU9](search.md)
gives a fixed list covering at least $1-\epsilon$ of the tables.
For separate budgets one can use independent row translations and
bit complements, preserving the row indices. For fixed
$0<\epsilon<1$ the advice saving relative to the $N$-bit vector is
therefore $q/\ln 2+O(1)$ separately and $\lambda q/\ln 2+O(1)$
when pooled. On covered tables the answers are exact.

[Streaming application](advice.md) · [Checks](check_local.py)
