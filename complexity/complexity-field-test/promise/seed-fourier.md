# How much can a tiny machine learn from the wrong table entries?

## TM14 · The two-sided answer for agreeing address blocks

In [TM4](private.md) take $N=2^m$ addresses and $r=N$ blocks.
For **each fixed width** $w$, any machine with worst-case error at
most $1/3$ needs public seed support
$$
                          K=\Omega_w(N\log N).
$$
This allows arbitrary seed probabilities, stochastic transitions and
fresh private coins. Thus the public bit cost at sufficiently large
constant width is **$m+\log_2 m+O(1)$**, by the matching TM4 upper
bound. The lower bound also holds for $r\le C N$ with a constant
depending on $C$. The proof concerns the table lookup example only.

[TM11](seed-lists.md) forced one-sided machines to target short
address lists by tracing possible paths. With two-sided error a path
may occur under both answers and have very different probabilities.
Instead, feed in random tables with the addressed bit fixed. For a
small machine there are only constantly many addresses per block
that matter substantially, in a sense precise enough to survive
$N$ successive tests.

### 1. A bound uniform in the table length

Fix the seed and block. For any state $s$ just after the address and
state $t$ after the table, let $f(y)\in[0,1]$ be the transition
probability from $s$ to $t$ on table $y$. For a uniform table $Y$ put
$$
     p=\mathbb E f(Y),\qquad
     h_x=\mathbb E[f(Y)(2Y_x-1)].
$$
Fixing bit $x$ to one or zero gives transition probabilities
$p+h_x$ and $p-h_x$ respectively. Use zero for $h_x^2/p$ if $p=0$.

**Tail bound.** For any $\epsilon>0$ there is a $k=k(w,\epsilon)$
independent of $N$ such that outside the $k$ largest $|h_x|$,
$$
                       \sum_x h_x^2/p\le\epsilon .
$$

To prove this, use [Steinke, Vadhan and Wan, Theorem 6.1](https://theoryofcomputing.org/articles/v013a012/v013a012.pdf#page=41)
(also the scalar recurrence in Lemmas 6.3–6.4). Their first-level
Fourier bound applies to every fixed width $w\ge2$ of read-once
oblivious branching programs. For **any** set $I$ of $\ell\ge1$ bits,
$$
       \sum_{x\in I}|h_x|\le C_w(1+\ln\ell)^{w-2}.
$$
Indeed, fix the other bits uniformly and freeze the private randomness,
sampling deterministic transitions in advance at every layer, state
and bit. Compose away all fixed layers. Each resulting indicator of
reaching $t$ is computed on just $\ell$ bits at width at most $w$.
The displayed bound follows by averaging the coefficients and using
the triangle inequality. This restriction step puts $\ell$ in the
logarithm even for a very long table.

In decreasing order the $\ell$-th magnitude is therefore at most
$C'_w\ell^{-3/4}$, since any fixed power of $1+\ln\ell$ is
$O_w(\ell^{1/4})$ for the exponent here. Thus the squared tail is
$O_w(k^{-1/2})$. Dividing by $p$ needs care for rare states.
If $\|h\|_2>0$ put $Z=\sum_x h_x(2Y_x-1)/\|h\|_2$.
Independence gives $\mathbb E Z^4\le3$ by expanding the fourth
power. Hölder gives
$$
       \|h\|_2=\mathbb E[fZ]\le p^{3/4}3^{1/4},
       \qquad \sum_x h_x^2/p\le\sqrt{3p}.
$$
The normalized tail is bounded by the smaller of $\sqrt{3p}$ and
$O_w(1)/(p\sqrt k)$. Splitting at $p=k^{-1/3}$ bounds it uniformly
by $O_w(k^{-1/6})$, proving the claim.

### 2. Choose the addresses before drawing any tables

Let $\lambda_j$ be the weight of seed $j$. Write
$$
   c_{ji}(x)=\sum_{s,t} h_{jist,x}^2/p_{jist}
$$
for the sum over state pairs in block $i$ for that seed. Take
$\delta=1/1024$, choose $k$ for $\epsilon=\delta/w^2$, and let
$A_{ji}$ be the union of the exceptional coordinates of all pairs.
Then $|A_{ji}|\le a=w^2 k$ and
$\sum_{x\notin A_{ji}}c_{ji}(x)\le\delta$.
For each column $i$ keep the set $G_i$ of addresses satisfying
$$
       \sum_{j:\ x\notin A_{ji}}\lambda_j c_{ji}(x)\le 2\delta/N .
$$
At least $N/2$ addresses remain by averaging. This step charges small
residual effects across **all** seeds before choosing a subset.

Suppose a subset $S$ of mass greater than $3/4$ leaves an address
$x_i\in G_i$ uncovered in every column, so $x_i\notin A_{ji}$ for
every $j\in S$. We show this contradicts correctness. Use these fixed
addresses under both labels. Under label $b$, take the tables
independently and uniformly subject to $Y_{i,x_i}=b$.
These legal input distributions may depend on the program but are
independent of its actual seed and private coin draws.

### 3. Information accumulated along a path

For distributions $P,Q$ use squared Hellinger distance
$H^2(P,Q)=1-\sum_z\sqrt{P(z)Q(z)}$. It is also half the sum of the
squared differences of square roots. For the two transition rows
from the same post-address state $s$,
$$
  H^2=\sum_t \left(p_{jist}-\sqrt{p_{jist}^2-h_{jist,x_i}^2}\right)
       \le c_{ji}(x_i).
$$
The same bound applies for every possible $s$. Look at the entire
state path at block boundaries and after each address, conditional
on seed $j$. Address transitions are identical under both labels.
Each table is independent of past states given the label, so the row
estimate applies after every common path prefix. Extending a path
decreases its total affinity $\sum\sqrt{PQ}$ by the sum over prefixes
of $\sqrt{P(\text{prefix})Q(\text{prefix})}$ times their conditional
$H^2$. The weights sum to at most one. Hence path $H^2$ is at most
$\sum_i c_{ji}(x_i)$, including identical initialization and final
decision rules.

Total variation is at most $\sqrt{2H^2}$ by Cauchy–Schwarz applied to
the sum and difference of square roots. Averaging over seeds, the
difference in acceptance probabilities is at most
$$
   1-\lambda(S)+\sqrt{2\sum_{j\in S}\lambda_j\sum_i c_{ji}(x_i)}
     \ \le\ 1/4+\sqrt{4r\delta/N}\ <\ 1/3
$$
at $r=N$. Here we used Cauchy–Schwarz again and the choice of $G_i$.
Correctness requires a gap at least $1/3$, a contradiction.
For $r\le CN$ take $\delta=1/(1024\max(1,C))$ throughout.

### 4. Count the seeds

Every subset of mass greater than $3/4$ must therefore cover some
$G_i$ with its lists in column $i$. Include seeds independently with
probability $7/8$. Their expected mass is $7/8$, so with probability
at least $1/2$ the mass exceeds $3/4$. By the product bound in
[TM12](seed-lists.md), writing $d_x$ for the number of lists in one
column containing $x$, we have
$$
 \Pr[\text{cover } G_i] \le \prod_{x\in G_i}(1-8^{-d_x})^{1/a}
 \le \exp\!\left(-\frac{|G_i|}{a}\,8^{-aK/|G_i|}\right)
 \le \exp(-D\,8^{-K/D}),\qquad D=N/(2a).
$$
Only the list size $a$ enters the Hölder exponent. The middle bound
uses $\sum_{x\in G_i} d_x\le aK$. The union bound yields
$$
          \tfrac12\le r\exp(-D\,8^{-K/D}),
          \qquad K\ge D\log_8\frac{D}{\ln(2r)}.
$$
Since $a$ is constant for fixed $w,C$, this proves the result.

The width restriction during **table reading** is essential to the
table Fourier tail estimate here. Bounding only the checkpoint after each address
would permit arbitrary decoders, for example majority on an odd
number of table bits, whose first-level squared weight stays spread
over those bits. Indeed, on $2d+1$ bits each coefficient for the
majority indicator is $\binom{2d}{d}/2^{2d+1}=\Theta(1/\sqrt d)$,
by conditioning on a tie among the other bits. Also, the size of the exceptional set here depends
on $w$ and $r/N$. The growing-width and long-time two-sided tradeoffs
are strengthened in [TM17–19](seed-repetition.md). Applying a
Fourier estimate to the sequence of transitions lets us remove
the restriction on workspace between address checkpoints entirely.


## TM15 · What survives if time or memory grows?

Keep the two-sided error allowance. With $K=O(N)$ the preceding
proof gives two necessary conditions.

* At $r=N$, width satisfies $w\ln(w+1)=\Omega(\ln\ln N)$.
* At fixed width $w\ge2$, the number of agreeing blocks satisfies

$$
 r=\Omega_w\left(N\frac{\sqrt{\ln N}}
                          {(1+\ln\ln N)^{w-3/2}}\right).
$$

Constants can also depend on the bound for $K/N$. These are
lower bounds only. [TM13](seed-lists.md) gives sufficient budgets,
with substantial gaps.

To see both, take $L=\max(1,r/N)$ and use $\delta=1/(1024L)$ in
steps 2–4. It suffices to consider $r\le N\ln N$. The counting
inequality then requires $a=w^2 k=\Omega(\ln N)$. Indeed if
$a\le\ln N$, then $\ln(D/\ln(2r))=\Omega(\ln N)$, so
$K=\Omega(N\ln N/a)$. Here $k$ can be **any** cutoff making
every normalized tail at most $1/(1024Lw^2)$.

For growing width and $L=1$, the recurrence in Lemmas 6.3–6.4
of [Steinke, Vadhan and Wan](https://theoryofcomputing.org/articles/v013a012/v013a012.pdf#page=42)
starts at a constant for width two and bounds each successive mass
by $\lceil1+2\log_2\ell\rceil$ times one plus the previous mass.
Thus the $\ell$-th magnitude is at most
$[C(1+\ln\ell)]^w/\ell$ for an absolute $C$.
Maximizing $(1+x)^w e^{-x/4}$ over $x\ge0$ shows that the constant
in front of $\ell^{-3/4}$ is at most $(C' w)^w$.
The tail proof in step 1 therefore works with
$k=\lceil(C''w)^{20w}\rceil$ for a sufficiently large absolute
$C''$. Taking logarithms of $w^2 k=\Omega(\ln N)$ proves the first
claim.

For growing time use the more precise magnitude bound at fixed
width. Summing its square on dyadic intervals beyond $k$ gives
an unnormalized tail $O_w((1+\ln k)^{2w-4}/k)$, since the interval
costs decay geometrically up to a fixed polynomial in the interval
index. For small $p$ improve the fourth moment argument. Under
the table law with density $f/p$ relative to uniform, $Z$ from
step 1 has mean $\|h\|_2/p$. Jensen and
$\mathbb E e^{tZ}\le e^{t^2/2}$ under uniform bits give

$$
 t\|h\|_2/p\le t^2/2+\ln(1/p)
$$

for $t>0$, using $f\le1$ and $\cosh u\le e^{u^2/2}$.
Optimizing yields $\|h\|_2^2/p\le2p\ln(1/p)$.
For large $k$ split at $p_0=(1+\ln k)^{w-5/2}/\sqrt k$.
Below $p_0$ use the small-probability estimate, above it divide
the squared tail by $p_0$. Both give a normalized tail of order
at most $(1+\ln k)^{w-3/2}/\sqrt k$.
Consequently $k=\lceil C_w L^2(1+\ln L)^{2w-3}\rceil$ suffices
with a large enough constant. Since $L\le\ln N$ and
$w^2 k=\Omega(\ln N)$, the second bound follows.

[Finite checks](check_seed_fourier.py) · [One-sided tradeoff](seed-lists.md) · [Complexity map](../../README.md)
